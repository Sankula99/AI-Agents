from smolagents import LiteLLMModel,CodeAgent, DuckDuckGoSearchTool, FinalAnswerTool, InferenceClientModel, load_tool, tool
import datetime
import requests
import pytz
import yaml

@tool
def get_current_date_time_in_timezone(timezone: str) -> str:
    """
    A tool that fetches the current loacl time in a specified timezone.
    Args:
        timezone: A string representing a valid timezone (e.g., 'Australia/Sydney')
    """
    try:
        #Create Timezone Object
        tz=pytz.timezone(timezone)

        #Get current time in that timezone:
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is {local_time}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}':{str(e)}"

model= LiteLLMModel(
    max_tokens = 2096,
    temperature=0.5,
    model_id = "ollama_chat/qwen2.5:7b",


    api_base = "http://localhost:11434",
)
agent = CodeAgent(
    tools=[
        get_current_date_time_in_timezone,
        DuckDuckGoSearchTool(),
        FinalAnswerTool(),
    ],
    model =model
)
if __name__=="__main__":
    result = agent.run("What time is it in Tokyo right now?")
    print(result)