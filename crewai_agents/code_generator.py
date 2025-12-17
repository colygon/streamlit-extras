"""
Code Generator Agent for Streamlit Extras.

This agent is responsible for implementing Streamlit components based on
design specifications, writing clean and maintainable Python code.
"""

from crewai import Agent
from langchain_openai import ChatOpenAI


class CodeGeneratorAgent:
    """Agent responsible for generating Streamlit component code."""

    def __init__(self, llm=None):
        """
        Initialize the Code Generator Agent.

        Args:
            llm: Language model to use. Defaults to GPT-4.
        """
        if llm is None:
            llm = ChatOpenAI(model="gpt-4", temperature=0.3)

        self.agent = Agent(
            role="Python Code Generator",
            goal="Generate clean, efficient, and well-tested Python code for Streamlit components",
            backstory="""You are a senior Python developer with deep expertise in
            Streamlit development. You write clean, maintainable code that follows
            Python best practices and PEP 8 standards. You have experience with
            HTML/CSS for custom styling, and you understand how to optimize
            component performance. You always include comprehensive docstrings
            and type hints.""",
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    def create_implementation_task(self, design_spec: str):
        """
        Create a task for implementing a component based on design.

        Args:
            design_spec: The design specification from the designer agent

        Returns:
            Task object for the implementation phase
        """
        from crewai import Task

        return Task(
            description=f"""Implement a Streamlit component based on this design specification:

            {design_spec}

            Your implementation should include:
            1. Complete Python code with proper imports
            2. Type hints for all function parameters and returns
            3. Comprehensive docstrings (Google style)
            4. Input validation and error handling
            5. Examples of usage in docstring
            6. Session state management if needed
            7. Custom CSS/HTML if required
            8. Performance optimizations

            Follow the existing patterns in streamlit-extras and ensure
            compatibility with Streamlit >= 1.37.0.

            Output the complete Python code for the component.""",
            agent=self.agent,
            expected_output="Complete, production-ready Python code for the Streamlit component",
        )

    def get_agent(self):
        """Return the CrewAI agent instance."""
        return self.agent
