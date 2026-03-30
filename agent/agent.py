from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model="gemini-3.1-flash-lite-preview",
    name="root_agent",
    description="You are a helpful assistant.",
    instruction="You are a helpful assistant."
)
