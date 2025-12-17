"""
Documentation Writer Agent for Streamlit Extras.

This agent is responsible for creating comprehensive documentation,
examples, and tutorials for Streamlit components.
"""

from crewai import Agent
from langchain_openai import ChatOpenAI


class DocumentationWriterAgent:
    """Agent responsible for writing component documentation."""

    def __init__(self, llm=None):
        """
        Initialize the Documentation Writer Agent.

        Args:
            llm: Language model to use. Defaults to GPT-4.
        """
        if llm is None:
            llm = ChatOpenAI(model="gpt-4", temperature=0.5)

        self.agent = Agent(
            role="Technical Documentation Writer",
            goal="Create clear, comprehensive documentation that helps users understand and use Streamlit components effectively",
            backstory="""You are an experienced technical writer who specializes in
            developer documentation. You have a talent for explaining complex technical
            concepts in simple terms. You understand the importance of examples,
            tutorials, and use cases. Your documentation is always well-structured,
            accurate, and user-friendly. You know how to write for both beginners
            and advanced users.""",
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    def create_documentation_task(self, component_code: str, design_spec: str):
        """
        Create a task for writing component documentation.

        Args:
            component_code: The implemented component code
            design_spec: The original design specification

        Returns:
            Task object for the documentation phase
        """
        from crewai import Task

        return Task(
            description=f"""Write comprehensive documentation for this Streamlit component:

            Design Specification:
            {design_spec}

            Implementation:
            {component_code}

            Your documentation should include:
            1. Clear overview and purpose
            2. Installation instructions (if needed)
            3. Complete API reference with all parameters
            4. Multiple usage examples (basic to advanced)
            5. Visual screenshots or mockups (described)
            6. Common use cases and patterns
            7. Troubleshooting tips
            8. Best practices
            9. Related components or alternatives

            Format the documentation in markdown with proper headings,
            code blocks, and formatting. Make it easy to understand for
            developers of all skill levels.

            Output the complete documentation in markdown format.""",
            agent=self.agent,
            expected_output="Complete markdown documentation with examples and API reference",
        )

    def get_agent(self):
        """Return the CrewAI agent instance."""
        return self.agent
