"""
Quick prototype example using CrewAI agents.

This example demonstrates how to quickly prototype a component
without going through the full documentation phase.
"""

import os
from crewai_agents import ComponentDevelopmentCrew

# Make sure to set your OpenAI API key
# export OPENAI_API_KEY="your-api-key-here"

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("Please set OPENAI_API_KEY environment variable")


def main():
    """Main function to demonstrate quick prototyping."""

    # Initialize the crew
    crew = ComponentDevelopmentCrew()

    # Define the component to prototype
    component_name = "emoji_reaction"
    component_description = """
    Create an emoji reaction component similar to social media reactions.

    Requirements:
    - Display a row of emoji buttons (like, love, laugh, wow, sad, angry)
    - Track reaction counts
    - Highlight selected reactions
    - Store reactions in session state
    - Make it easy to customize emoji list
    - Add hover effects
    """

    print(f"Quick prototyping: {component_name}")
    print(f"Description: {component_description}")
    print("\n" + "="*80 + "\n")

    # Run the quick prototype (design + code only)
    result = crew.quick_prototype(
        component_name=component_name,
        description=component_description
    )

    print("\n" + "="*80 + "\n")
    print("Prototype completed!")
    print("\nResults:")
    print(result)


if __name__ == "__main__":
    main()
