from langgraph.prebuilt import create_react_agent
from langchain_openai import AzureChatOpenAI
from langchain_community.tools import tool
# Tracing
from phoenix.otel import register
from dotenv import load_dotenv
import os

load_dotenv()

tracer_provider = register(
    project_name="demo-app",
    auto_instrument=True,
    endpoint="http://localhost:6006/v1/traces"
) 

llm = AzureChatOpenAI(
    azure_endpoint = os.getenv("OPENAI_azure_endpoint"),
    api_version = os.getenv("OPENAI_api_version"),
    azure_deployment = os.getenv("OPENAI_azure_deployment"),
    api_key = os.getenv("OPENAI_API_KEY")
)

@tool
def calculate_average(numbers: list) -> float: # fonksiyon ismi (1) ve type hinting (2)
    """A tool that helps calculating the average of list of numbers, returns the average value.""" # function description (3)
    number_sum = sum(numbers)
    number_amount = len(numbers)
    average = number_sum / number_amount
    return average
agent = create_react_agent(llm, tools=[calculate_average])

def run():
    while True:
        user_input = input("Kullanıcı > ")
        if user_input.lower() in ["exit", "çık", "quit"]:
            break

        response = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]}
        )

        for message in response["messages"]:
            print(message.pretty_print()) # bir tık daha okunaklı, ama kompleks senaryolar için yeterince detaylı olmayabiliyor

if __name__ == "__main__":
    run()