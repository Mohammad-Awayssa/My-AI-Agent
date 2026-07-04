import os
import argparse
import json
import sys

from prompts import system_prompt
from functions.call_function import available_functions
from functions.call_function import call_function

from dotenv import load_dotenv
from openai import OpenAI

def generate_content(client, messages):
    
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=messages,
        tools=available_functions,
    )
    return response

def main():
    
    parser = argparse.ArgumentParser(description="Gemini CLI Chatbot")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to the AI model")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError(
            "GEMINI_API_KEY not found. Make sure it is set in your .env file."
        )

    client = OpenAI(
        base_url = "https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=api_key
        )

    messages =[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    for i in range(20):
        response = generate_content(client, messages)

        if args.verbose:
            usage = response.usage
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage.prompt_tokens}")
            print(f"Response tokens: {usage.completion_tokens}")
        

        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            print("Final response:")
            print(message.content)
            return

        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)

            if not result_message["content"]:
                raise RuntimeError("Function returned no content")

            if args.verbose:
                print(f"-> {result_message['content']}")

            messages.append(result_message)
        
    print(f"Max iterations ({MAX_ITERATIONS}) reached without a final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()
