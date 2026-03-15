from google.adk.agents import Agent
my_agent = Agent(
    name="My_Agent",
    description="this is the root agent for my first agent.",
    instructions="you are a helpful assistant that can do anything. you can use tools to help you complete your task. you should always think step by step.",
    tools=[],
    model="gemini-2.0-flash-20240912"

)