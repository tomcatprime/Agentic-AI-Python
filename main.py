import sys
import os
from dotenv import load_dotenv
from google import genai
from colorama import init, Fore, Style #adding for styling output
from google.genai import types
import textwrap



init(autoreset=True) # # Initialize colorama and reset colors after each print

def main():
    ascii_art = """
                /|  /|  ---------------------------
                ||__||  |                         |
            /   O O\__  Agentic AI                |
            /      \     \        TomcatPrime     |
            /   _    \     \ ----------------------
        /    |\____\     \      ||
        /     | | | |\____/      ||
        /       \| | | |/ |     __||
        /  /  \   -------  |_____| ||
    /   |   |           |       --|
    |   |   |           |_____  --|
    |  |_|_|_|          |     \----
    /\                  |
    / /\        |        /
    / /  |       |       |
___/ /   |       |       |
|____/    c_c_c_C/ \C_c_c_c
    """

    print(Fore.BLUE + ascii_art)

    if len(sys.argv) < 2: #check for argument
        print(Fore.RED + "Please provide a prompt")
        print(Fore.RED + "Usage: python main.py <prompt>")
        sys.exit(1)



    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    prompt = sys.argv[1]
    #variables
    client = genai.Client(api_key=api_key)
    modelGemini = "gemini-2.0-flash-001"

      #Define and keep track of user messages
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    #Define response and tokens
    respone = client.models.generate_content(
        model=modelGemini, 
        contents=messages,
        )
    


    token_count = respone.usage_metadata.prompt_token_count
    candidate_token_count = respone.usage_metadata.candidates_token_count

    #Define and keep track of user messages
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    # check for flags
    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        print(Fore.YELLOW + f"User prompt: {prompt}")
        print(Fore.GREEN + respone.text)
        print(Fore.MAGENTA + f"Prompt tokens: {token_count}")
        print(Fore.CYAN + f"Response tokens: {candidate_token_count}")
    else:
        print(Fore.GREEN + respone.text)
    


if __name__ == "__main__":
    main()
