import os, sys
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from google import genai
from google.genai import types
from call_function import available_functions, call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API key not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
i = 0
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(10):
        # call the model, handle responses, etc.
    i+=1
    function_results = []    
    
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt)

    response = client.models.generate_content(
        model="gemini-2.0-flash", contents=messages, config=config
    )

    for item in response.candidates:
        messages.append(item.content)

    if response.usage_metadata is None:
        raise RuntimeError("No metadata, API request probably failed")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
        print("Response tokens: ", response.usage_metadata.candidates_token_count)

    if response.function_calls is None:
        print(response.text)
        sys.exit(0)

    for function_call in response.function_calls:
        function_call_result = call_function(function_call, args.verbose)   
        if len(function_call_result.parts) ==0:
            raise Exception("Parts list empty")
        if function_call_result.parts[0].function_response is None:
            raise Exception("Function response None")
        if function_call_result.parts[0].function_response.response is None:
            raise Exception("Response response None")
        function_results.append(function_call_result.parts[0])

        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    if function_results:
        messages.append(types.Content(role="user", parts=function_results))

print("Max iterations reached: No solution found")
sys.exit(1)