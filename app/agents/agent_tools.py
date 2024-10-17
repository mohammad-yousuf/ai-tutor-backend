from crewai import Agent, Task, Crew, Process
from .agent_config import AgentConfig

class AgentToolManager:
    def __init__(self):
        self.config = AgentConfig()
        self.crewai_wolfram_tools = self.config.get_wolfram_tools()

    def create_agent(self, role, goal, backstory, tools=None):
        if tools is None:
            tools = self.crewai_wolfram_tools
        return Agent(
            role=role,
            goal=goal,
            verbose=False,
            backstory=backstory,
            tools=tools
        )

    def create_task(self, description, expected_output, agent, tools=None, async_execution=False):
        if tools is None:
            tools = self.crewai_wolfram_tools
        return Task(
            description=description,
            expected_output=expected_output,
            tools=tools,
            agent=agent,
            async_execution=async_execution
        )

class CrewManager:
    def __init__(self, agents, process, tasks):
        self.crew = Crew(agents=agents, tasks=tasks, process=process, verbose=True, memory=True)

    def run(self, inputs):
        return self.crew.kickoff(inputs=inputs)

def initialize_crew():
    tool_manager = AgentToolManager()

    # Create Agents
    analyst = tool_manager.create_agent(
        role='Calculator',
        goal='Perform detailed calculations',
        backstory=(
            "A meticulous mathematician with expertise in leveraging computational tools "
            "to derive accurate mathematical calculations for {topic}"
        )
    )

    writer = tool_manager.create_agent(
        role='Writer',
        goal='Draft the final report',
        backstory='A skilled writer with a talent for crafting research reports'
    )

    # Create Tasks
    analysis_task = tool_manager.create_task(
        description=(
            "Provide actual in-depth calculation to this mathematical problem: "
            "Please include all calculations."
        ),
        expected_output='Detailed mathematical calculation.',
        agent=analyst,
        async_execution=True  # Make this task asynchronous
    )

    writing_task = tool_manager.create_task(
        description='Compose the report based on the question and provided calculations.',
        expected_output='Final thoughtful and relevant report. Return proper markdown format.',
        agent=writer,
        async_execution=False  # Ensure this task is synchronous
    )

    # Initialize Crew
    crew_manager = CrewManager(
        agents=[analyst, writer],
        tasks=[analysis_task, writing_task],
        process=Process.sequential
    )

    return crew_manager
