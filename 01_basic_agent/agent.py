from google.adk.agents import LlmAgent

# Initialize your agent
root_agent = LlmAgent(
    name="RootAgent",
    description="This is the root agent that will manage sub-agents.",
    instruction="You are a helpful assistant",
    model="gemini-2.0-flash"
)