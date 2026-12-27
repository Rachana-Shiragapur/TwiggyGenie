
import os
import sys
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Project paths and API key
PROJECT_DIR = Path(__file__).resolve().parent.parent
SERVER_FILE = PROJECT_DIR / "mcp_server" / "server.py"

load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


# Tools Gemini can request
gemini_tools = [
    types.Tool(
        function_declarations=[
            types.FunctionDeclaration(
                name="search_restaurants",
                description="Search restaurants in a city, optionally by cuisine.",
                parameters={
                    "type": "OBJECT",
                    "properties": {
                        "city": {"type": "STRING"},
                        "cuisine": {"type": "STRING"}
                    },
                    "required": ["city"]
                }
            ),
            types.FunctionDeclaration(
                name="get_restaurant_menu",
                description="Get a restaurant menu with optional diet and price filters.",
                parameters={
                    "type": "OBJECT",
                    "properties": {
                        "restaurant_id": {"type": "STRING"},
                        "diet": {"type": "STRING"},
                        "max_price": {"type": "NUMBER"}
                    },
                    "required": ["restaurant_id"]
                }
            ),
            types.FunctionDeclaration(
                name="add_to_cart",
                description="Add a dish to the customer's cart.",
                parameters={
                    "type": "OBJECT",
                    "properties": {
                        "dish_id": {"type": "STRING"},
                        "quantity": {"type": "INTEGER"}
                    },
                    "required": ["dish_id"]
                }
            ),
           
            types.FunctionDeclaration(
                name="view_cart",
                description="Show the customer's current cart.",
                parameters={
                    "type": "OBJECT",
                    "properties": {}
                }
            ),
            types.FunctionDeclaration(
                name="preview_order",
                description="Preview the customer's order and calculate the final bill.",
                parameters={
                    "type": "OBJECT",
                    "properties": {}
                }
            ),
           
            types.FunctionDeclaration(
                name="place_order",
                description="Place the order using the confirmation ID returned by preview_order, only after the customer confirms.",
                parameters={
                    "type": "OBJECT",
                    "properties": {
                        "confirmation_id": {
                            "type": "STRING",
                            "description": "The confirmation ID returned by the latest order preview."
                        }
                    },
                    "required": ["confirmation_id"]
                }
            )
,
            types.FunctionDeclaration(
                name="track_orders",
                description="Track the customer's placed orders.",
                parameters={
                    "type": "OBJECT",
                    "properties": {}
                }
            )

        ]
    )
]


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_FILE)],
        cwd=str(PROJECT_DIR)
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            available_tools = await session.list_tools()

            print("\nTwiggy Genie is ready!")
            print("Connected MCP tools:")

            for tool in available_tools.tools:
                print("-", tool.name)

            history = []

            while True:
                message = input("\nYou: ").strip()

                if message.lower() in ["exit", "quit", "bye"]:
                    print("Twiggy Genie: Goodbye! Happy eating!")
                    break

                history.append(
                    types.Content(
                        role="user",
                        parts=[types.Part.from_text(text=message)]
                    )
                )

                try:
                    response = client.models.generate_content(
                        model=MODEL,
                        contents=history,
                        config=types.GenerateContentConfig(
                            system_instruction=(
                                "You are Twiggy Genie, a friendly Indian food "
                                "ordering assistant. Use the available tools "
                                "when customers ask to search restaurants, "
                                "view menus, add dishes, or check their cart. "
                                "Never claim an action succeeded unless its "
                                "tool result confirms it. Do not place an order "
                                "without an available order-placement tool."
                            ),
                            tools=gemini_tools
                        )
                    )

                    # Handle Gemini tool requests
                    for _ in range(5):
                        if not response.candidates:
                            break

                        model_content = response.candidates[0].content
                        history.append(model_content)

                        function_calls = [
                            part.function_call
                            for part in model_content.parts
                            if part.function_call
                        ]

                        if not function_calls:
                            break

                        function_responses = []

                        for call in function_calls:
                            print(f"\nUsing tool: {call.name}")

                            result = await session.call_tool(
                                call.name,
                                arguments=dict(call.args)
                            )

                            if result.isError:
                                tool_data = {
                                    "error": "The tool could not complete the request."
                                }
                            elif result.structuredContent is not None:
                                tool_data = result.structuredContent
                            else:
                                tool_data = {
                                    "result": [
                                        item.text
                                        for item in result.content
                                        if hasattr(item, "text")
                                    ]
                                }

                            function_responses.append(
                                types.Part.from_function_response(
                                    name=call.name,
                                    response=tool_data
                                )
                            )

                        response = client.models.generate_content(
                            model=MODEL,
                            contents=history + [
                                types.Content(
                                    role="user",
                                    parts=function_responses
                                )
                            ],
                            config=types.GenerateContentConfig(
                                system_instruction=(
                                    "You are Twiggy Genie, a friendly Indian "
                                    "food ordering assistant. Explain tool "
                                    "results clearly. Never claim success "
                                    "unless confirmed by the tool."
                                ),
                                tools=gemini_tools
                            )
                        )

                    if response.text:
                        print("\nTwiggy Genie:", response.text)
                    else:
                        print("\nTwiggy Genie: I couldn't generate a response.")

                    history.append(
                        types.Content(
                            role="model",
                            parts=[types.Part.from_text(
                                text=response.text or "Tool operation completed."
                            )]
                        )
                    )

                except Exception as error:
                    print("\nError:", error)


if __name__ == "__main__":
    asyncio.run(main())
