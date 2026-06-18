history = []
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv
load_dotenv()
from tools.calculator import calculator
from tools.web_search import web_search
from tools.write_file import write_file
from dispatcher import dispatch
system_prompt="""

You are an AI agent with access to three tools:

* **calculator** → Use for mathematical calculations.
* **web_search** → Use for real-time or internet information.
* **write_file** → Use to create or save text files.

Rules:

1. First understand the user's request.
2. Choose the most appropriate tool only when needed.
3. If multiple tools are required, use them in the correct order.
4. Never make up tool results; always use the returned output.
5. If no tool is needed, answer directly from your own knowledge.
6. If a tool fails, report the error instead of guessing.
7. Provide clear and concise responses.

"""

client = genai.Client(api_key=os.getenv('Gemini_API_Key'))

while True:
    user_input = input("You: ")
    history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )
    )
    resp = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=history,
        config=types.GenerateContentConfig(
            tools=[calculator,web_search,write_file],
            system_instruction=system_prompt
        )
    )

    part = resp.candidates[0].content.parts[0]

    if part.function_call:
        fc = part.function_call
        print(f'calling tools:{fc.name}({dict(fc.args)})')
        result = dispatch(fc.name,dict(fc.args))
        print(f'result:{str(result)}')
        history.append(types.Content(
            role='model',
            parts=[part]
        ))
        history.append(
            types.Content(
                role='user',
                parts=[types.Part(function_response=types.FunctionResponse(
                    name=fc.name,
                    response={'result':result}
                ))]
            )
        )
    elif part.text:
        print(f'Gemini:{part.text}')
        break
    else:
        print(f'Error!Unexpected structure:{part}')


    
