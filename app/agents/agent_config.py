import os
from llama_index.tools.wolfram_alpha import WolframAlphaToolSpec
from crewai_tools import LlamaIndexTool

class AgentConfig:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "default_key")
        self.wolfram_api_key = os.getenv("WOLFRAM_API_KEY", "default_key")
        self.model_name = os.getenv("OPENAI_MODEL_NAME", "gpt-4-turbo")

    def get_wolfram_tools(self):
        wolfram_spec = WolframAlphaToolSpec(app_id=self.wolfram_api_key)
        wolfram_tools = wolfram_spec.to_tool_list()
        return [LlamaIndexTool.from_tool(t) for t in wolfram_tools]
