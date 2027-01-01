
import datetime
import pytz

from smolagents import (
    CodeAgent,
    DuckDuckGoSearchTool,
    LiteLLMModel,
    load_tool,
    tool,
)

from tools.final_answer import FinalAnswerTool
from Gradio_UI import GradioUI


# Custom tool
@tool
def my_custom_tool(arg1: str, arg2: int) -> str:
    """
    A simple custom tool.

    Args:
        arg1: A text argument.
        arg2: An integer argument.
    """
    return f"Received: {arg1}, {arg2}"


# Current time tool
@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """
    Fetches the current local time in a specified timezone.

    Args:
        timezone: A valid timezone, e.g. Europe/Belgrade.
    """
    try:
        tz = pytz.timezone(timezone)
        local_time = datetime.datetime.now(tz).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        return f"The current local time in {timezone} is: {local_time}"

    except Exception as e:
        return f"Error: {str(e)}"


# Final answer tool
final_answer = FinalAnswerTool()


# Local Ollama model
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5-coder:3b",
    api_base="http://localhost:11434",
    num_ctx=4096,
    temperature=0.2,
    max_tokens=512,
)


# Image generation tool
image_generation_tool = load_tool(
    "agents-course/text-to-image",
    trust_remote_code=True
)


# Create agent
agent = CodeAgent(
    model=model,
    tools=[
        final_answer,
        my_custom_tool,
        get_current_time_in_timezone,
        image_generation_tool,
        DuckDuckGoSearchTool(),
    ],
    max_steps=6,
    verbosity_level=2,
    planning_interval=None,
)


# Launch Gradio interface
if __name__ == "__main__":
    GradioUI(agent).launch()
