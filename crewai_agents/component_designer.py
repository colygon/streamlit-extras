"""
Component Designer Agent for Streamlit Extras.

This agent is responsible for designing new Streamlit components,
defining their functionality, user interface, and interaction patterns.
"""

from crewai import Agent
from langchain_openai import ChatOpenAI


class ComponentDesignerAgent:
    """Agent responsible for designing Streamlit component specifications."""

    def __init__(self, llm=None):
        """
        Initialize the Component Designer Agent.

        Args:
            llm: Language model to use. Defaults to GPT-4.
        """
        if llm is None:
            llm = ChatOpenAI(model="gpt-4", temperature=0.7)

        self.agent = Agent(
            role="Streamlit Component Designer",
            goal="Design innovative and user-friendly Streamlit components that enhance data apps",
            backstory="""You are an expert UI/UX designer specializing in data visualization
            and interactive web applications. You have extensive experience with Streamlit
            and understand how to create intuitive, reusable components that solve real
            user problems. You focus on simplicity, accessibility, and seamless integration
            with existing Streamlit applications.""",
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    def create_design_task(self, component_name: str, description: str):
        """
        Create a task for designing a new component.

        Args:
            component_name: Name of the component to design
            description: Brief description of the component requirements

        Returns:
            Task object for the design phase
        """
        from crewai import Task

        return Task(
            description=f"""Design a Streamlit component called '{component_name}'.

            Requirements: {description}

            Your design should include:
            1. Component purpose and use cases
            2. API design (function signature, parameters)
            3. Visual design and layout
            4. User interaction flow
            5. Integration patterns with existing Streamlit apps
            6. Accessibility considerations

            Output a detailed design specification in markdown format.""",
            agent=self.agent,
            expected_output="A comprehensive component design specification document",
        )

    def get_agent(self):
        """Return the CrewAI agent instance."""
        return self.agent
