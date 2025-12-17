"""
Basic example of using CrewAI agents to develop a Streamlit component.

This example demonstrates how to use the ComponentDevelopmentCrew to
create a new Streamlit component from scratch.
"""

import os
from crewai_agents import ComponentDevelopmentCrew

# Make sure to set your OpenAI API key
# export OPENAI_API_KEY="your-api-key-here"

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("Please set OPENAI_API_KEY environment variable")


def main():
    """Main function to demonstrate basic CrewAI usage."""

    # Initialize the crew
    crew = ComponentDevelopmentCrew()

    # Define the component to develop
    component_name = "progress_timeline"
    component_description = """
    Create a timeline component that shows progress through multiple stages.

    Requirements:
    - Display a horizontal timeline with multiple steps
    - Each step should have a title, description, and status (pending, in_progress, completed)
    - Support custom colors and icons for each step
    - Add animations when status changes
    - Make it responsive and mobile-friendly
    - Support both horizontal and vertical layouts
    """

    print(f"Starting component development for: {component_name}")
    print(f"Description: {component_description}")
    print("\n" + "="*80 + "\n")

    # Run the full development process
    result = crew.develop_component(
        component_name=component_name,
        description=component_description,
        process_type="sequential"
    )

    print("\n" + "="*80 + "\n")
    print("Component development completed!")
    print("\nResults:")
    print(result)


if __name__ == "__main__":
    main()
