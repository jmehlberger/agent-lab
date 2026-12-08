import os
from dotenv import load_dotenv
from smolagents import CodeAgent, LiteLLMModel

load_dotenv()

model = LiteLLMModel(
    model_id=os.environ["MODEL_ID"],
    api_key=os.environ["GEMINI_API_KEY"],
)

agent = CodeAgent(tools=[], model=model)
print(agent.run("What is the 20th Fibonacci number? Compute it, don't guess."))