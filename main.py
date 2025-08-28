import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from colorama import init, Fore, Style #adding for styling output

import textwrap
from functions.get_files_info import schema_get_files_info
from prompts import *
from call_function import call_function, available_functions
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python import schema_run_python
from config import MAX_ITERS



init(autoreset=True)# Initialize colorama and reset colors after each print

def main():
    load_dotenv()  # Load environment variables from .env file
    ascii_art = '''
                /|  /|  ---------------------------
                ||__||  |                         |
            /   O O\\__  Agentic AI                |
            /      \\     \\        TomcatPrime     |
            /   _    \\     \\ ----------------------
        /    |\\____\\     \\      ||
        /     | | | |\\____/      ||
        /       \\| | | |/ |     __||
        /  /  \\   -------  |_____| ||
    /   |   |           |       --|
    |   |   |           |_____  --|
    |  |_|_|_|          |     \\----
    /\\                  |
    / /\\        |        /
    / /  |       |       |
___/ /   |       |       |
|____/    c_c_c_C/ \\C_c_c_c
    '''

    print(Fore.BLUE + ascii_art)

    verbose = "--verbose" in sys.argv
    args =[]
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)


    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables.")
        sys.exit(1)

    
    client = genai.Client(api_key=api_key)
    user_promp = " ".join(args)

    #Define and keep track of user messages
    messages = [types.Content(role="user", parts=[types.Part(text=user_promp)])]

    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached.")
            sys.exit(1)
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final response:")
                print(Fore.GREEN + final_response)
                break
        except Exception as e:
            print(Fore.RED + f"Error in generate_content: {e}")
            sys.exit(1)


    #Define response and tokens
def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),

    )

    # check for flags
    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        print(Fore.MAGENTA + f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(Fore.CYAN + f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)
        
    if not response.function_calls:
        return response.text

    function_responses = []
    for function_call_parts in response.function_calls:
        function_call_result = call_function(function_call_parts, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("empty function call result")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])
        
    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    messages.append(types.Content(role="user", parts=function_responses))    
if __name__ == "__main__":
    main()
