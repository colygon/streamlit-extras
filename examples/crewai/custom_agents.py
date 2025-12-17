"""
Advanced example showing how to use individual agents with custom LLMs.

This example demonstrates how to use each agent independently
and with custom language models.
"""

import os
from langchain_openai import ChatOpenAI
from crewai_agents import (
    ComponentDesignerAgent,
    CodeGeneratorAgent,
    DocumentationWriterAgent,
)
from crewai import Crew, Process

# Make sure to set your OpenAI API key
# export OPENAI_API_KEY="your-api-key-here"

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("Please set OPENAI_API_KEY environment variable")


def main():
    """Main function demonstrating custom agent usage."""

    # Create custom LLMs with different configurations
    design_llm = ChatOpenAI(model="gpt-4", temperature=0.8)  # More creative
    code_llm = ChatOpenAI(model="gpt-4", temperature=0.2)    # More precise
    docs_llm = ChatOpenAI(model="gpt-4", temperature=0.5)    # Balanced

    # Initialize agents with custom LLMs
    designer = ComponentDesignerAgent(llm=design_llm)
    code_generator = CodeGeneratorAgent(llm=code_llm)
    doc_writer = DocumentationWriterAgent(llm=docs_llm)

    # Component specifications
    component_name = "data_comparison_slider"
    component_description = """
    Create a slider component for comparing two datasets side-by-side.

    Requirements:
    - Display two datasets (before/after, A/B comparison)
    - Interactive slider to reveal more of one dataset vs the other
    - Support for images, dataframes, and charts
    - Smooth transitions and animations
    - Customizable slider position and style
    - Mobile responsive
    """

    print("Creating component with custom-configured agents...")
    print(f"Component: {component_name}")
    print("\n" + "="*80 + "\n")

    # Step 1: Design
    print("Phase 1: Designing component...")
    design_task = designer.create_design_task(component_name, component_description)

    # Step 2: Implementation
    print("\nPhase 2: Generating code...")
    implementation_task = code_generator.create_implementation_task("{design_spec}")
    implementation_task.context = [design_task]

    # Step 3: Documentation
    print("\nPhase 3: Writing documentation...")
    doc_task = doc_writer.create_documentation_task(
        "{component_code}", "{design_spec}"
    )
    doc_task.context = [design_task, implementation_task]

    # Create and run crew
    crew = Crew(
        agents=[
            designer.get_agent(),
            code_generator.get_agent(),
            doc_writer.get_agent(),
        ],
        tasks=[design_task, implementation_task, doc_task],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff()

    print("\n" + "="*80 + "\n")
    print("Component development completed with custom agents!")
    print("\nFinal Result:")
    print(result)


if __name__ == "__main__":
    main()
