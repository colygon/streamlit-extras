"""
Crew Manager for coordinating component development agents.

This module orchestrates the three agents (Designer, Code Generator, and
Documentation Writer) to work together in developing new Streamlit components.
"""

from crewai import Crew, Process
from langchain_openai import ChatOpenAI

from .component_designer import ComponentDesignerAgent
from .code_generator import CodeGeneratorAgent
from .documentation_writer import DocumentationWriterAgent


class ComponentDevelopmentCrew:
    """Orchestrates the component development process using multiple agents."""

    def __init__(self, llm=None):
        """
        Initialize the Component Development Crew.

        Args:
            llm: Language model to use for all agents. Defaults to GPT-4.
        """
        if llm is None:
            llm = ChatOpenAI(model="gpt-4", temperature=0.5)

        # Initialize agents
        self.designer = ComponentDesignerAgent(llm=llm)
        self.code_generator = CodeGeneratorAgent(llm=llm)
        self.documentation_writer = DocumentationWriterAgent(llm=llm)

    def develop_component(
        self, component_name: str, description: str, process_type: str = "sequential"
    ):
        """
        Develop a complete Streamlit component from concept to documentation.

        Args:
            component_name: Name of the component to develop
            description: Description of the component requirements
            process_type: Process type - "sequential" or "hierarchical"

        Returns:
            CrewOutput containing the results from all agents
        """
        # Create tasks for each agent
        design_task = self.designer.create_design_task(component_name, description)
        implementation_task = self.code_generator.create_implementation_task(
            "{design_spec}"
        )
        documentation_task = self.documentation_writer.create_documentation_task(
            "{component_code}", "{design_spec}"
        )

        # Set up task dependencies
        implementation_task.context = [design_task]
        documentation_task.context = [design_task, implementation_task]

        # Create the crew
        process = Process.sequential if process_type == "sequential" else Process.hierarchical

        crew = Crew(
            agents=[
                self.designer.get_agent(),
                self.code_generator.get_agent(),
                self.documentation_writer.get_agent(),
            ],
            tasks=[design_task, implementation_task, documentation_task],
            process=process,
            verbose=True,
        )

        # Execute the crew
        result = crew.kickoff()

        return result

    def quick_prototype(self, component_name: str, description: str):
        """
        Quickly prototype a component with just design and basic implementation.

        Args:
            component_name: Name of the component
            description: Description of requirements

        Returns:
            Dictionary with design and code
        """
        design_task = self.designer.create_design_task(component_name, description)
        implementation_task = self.code_generator.create_implementation_task(
            "{design_spec}"
        )

        implementation_task.context = [design_task]

        crew = Crew(
            agents=[
                self.designer.get_agent(),
                self.code_generator.get_agent(),
            ],
            tasks=[design_task, implementation_task],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()

        return result
