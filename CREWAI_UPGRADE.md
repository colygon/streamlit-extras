# CrewAI Upgrade for Streamlit Extras

**Agent 28 - CrewAI Integration**

This document describes the CrewAI upgrade to the streamlit-extras library, enabling AI-powered component development through collaborative agent workflows.

## Overview

The CrewAI upgrade introduces three specialized AI agents that collaborate to design, implement, and document Streamlit components. This automation streamlines the component development process and ensures consistency across the library.

## What's New

### 1. Three Component Development Agents

#### Component Designer Agent
- **Role**: Streamlit Component Designer
- **Responsibility**: Designs component specifications including functionality, UI/UX, and API design
- **Expertise**: UI/UX design, data visualization, accessibility, and Streamlit patterns
- **Output**: Comprehensive design specifications in markdown format

#### Code Generator Agent
- **Role**: Python Code Generator
- **Responsibility**: Implements components based on design specifications
- **Expertise**: Python best practices, Streamlit development, HTML/CSS, performance optimization
- **Output**: Production-ready Python code with type hints, docstrings, and error handling

#### Documentation Writer Agent
- **Role**: Technical Documentation Writer
- **Responsibility**: Creates comprehensive documentation, examples, and tutorials
- **Expertise**: Technical writing, developer documentation, example creation
- **Output**: Complete markdown documentation with API reference and usage examples

### 2. Crew Orchestration

The `ComponentDevelopmentCrew` class orchestrates the three agents in a sequential workflow:

1. Designer creates the component specification
2. Code Generator implements the design
3. Documentation Writer creates comprehensive docs

The crew supports both full development workflows and quick prototyping modes.

### 3. Example Scripts

Three example scripts demonstrate different use cases:

- **basic_usage.py**: Full component development workflow
- **quick_prototype.py**: Rapid prototyping without documentation
- **custom_agents.py**: Advanced usage with custom LLM configurations

## Installation

### Dependencies

The CrewAI upgrade adds two new dependencies:

```toml
dependencies = [
  ...existing dependencies...
  "crewai >= 0.86.0",
  "langchain-openai >= 0.3.0",
]
```

### Setup

1. Install streamlit-extras with CrewAI support:

```bash
pip install streamlit-extras
# or from source
cd /path/to/streamlit-extras
pip install -e .
```

2. Set your OpenAI API key:

```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

### Quick Start

```python
from crewai_agents import ComponentDevelopmentCrew

# Initialize the crew
crew = ComponentDevelopmentCrew()

# Develop a complete component
result = crew.develop_component(
    component_name="my_component",
    description="Component requirements and specifications",
    process_type="sequential"
)

print(result)
```

### Basic Example

```python
from crewai_agents import ComponentDevelopmentCrew

crew = ComponentDevelopmentCrew()

result = crew.develop_component(
    component_name="progress_timeline",
    description="""
    Create a timeline component that shows progress through multiple stages.
    Requirements:
    - Display horizontal timeline with multiple steps
    - Support custom colors and icons
    - Add animations for status changes
    - Responsive design
    """
)
```

### Quick Prototyping

```python
from crewai_agents import ComponentDevelopmentCrew

crew = ComponentDevelopmentCrew()

# Skip documentation for faster iteration
result = crew.quick_prototype(
    component_name="emoji_reaction",
    description="Social media-style emoji reactions"
)
```

### Custom Agent Configuration

```python
from langchain_openai import ChatOpenAI
from crewai_agents import (
    ComponentDesignerAgent,
    CodeGeneratorAgent,
    DocumentationWriterAgent,
)
from crewai import Crew, Process

# Custom LLMs with different settings
design_llm = ChatOpenAI(model="gpt-4", temperature=0.8)  # More creative
code_llm = ChatOpenAI(model="gpt-4", temperature=0.2)    # More precise
docs_llm = ChatOpenAI(model="gpt-4", temperature=0.5)    # Balanced

# Initialize agents
designer = ComponentDesignerAgent(llm=design_llm)
code_generator = CodeGeneratorAgent(llm=code_llm)
doc_writer = DocumentationWriterAgent(llm=docs_llm)

# Create tasks
design_task = designer.create_design_task("my_component", "description")
code_task = code_generator.create_implementation_task("{design_spec}")
doc_task = doc_writer.create_documentation_task("{code}", "{design}")

# Set dependencies
code_task.context = [design_task]
doc_task.context = [design_task, code_task]

# Create and run crew
crew = Crew(
    agents=[designer.get_agent(), code_generator.get_agent(), doc_writer.get_agent()],
    tasks=[design_task, code_task, doc_task],
    process=Process.sequential,
    verbose=True,
)

result = crew.kickoff()
```

## Architecture

### Agent Structure

```
crewai_agents/
├── __init__.py                  # Package exports
├── component_designer.py        # Designer agent
├── code_generator.py            # Code generation agent
├── documentation_writer.py      # Documentation agent
└── crew_manager.py              # Crew orchestration
```

### Workflow

```
User Request
    ↓
Component Designer Agent
    ↓ (Design Specification)
Code Generator Agent
    ↓ (Python Implementation)
Documentation Writer Agent
    ↓ (Complete Documentation)
Final Output
```

### Task Dependencies

- **Design Task**: Independent, runs first
- **Implementation Task**: Depends on design output
- **Documentation Task**: Depends on both design and implementation

## Configuration

### LLM Settings

Each agent can use different LLM configurations:

```python
# More creative for design
design_llm = ChatOpenAI(model="gpt-4", temperature=0.8)

# More precise for code
code_llm = ChatOpenAI(model="gpt-4", temperature=0.2)

# Balanced for documentation
docs_llm = ChatOpenAI(model="gpt-4", temperature=0.5)
```

### Process Types

- **Sequential**: Agents work one after another (default)
- **Hierarchical**: Manager agent coordinates the workflow

```python
crew.develop_component(
    component_name="my_component",
    description="requirements",
    process_type="sequential"  # or "hierarchical"
)
```

## Examples

### Example 1: Progress Timeline Component

```python
crew = ComponentDevelopmentCrew()

result = crew.develop_component(
    component_name="progress_timeline",
    description="""
    Create a timeline component showing progress through stages.
    - Horizontal timeline with multiple steps
    - Status: pending, in_progress, completed
    - Custom colors and icons
    - Animations on status changes
    - Responsive design
    """
)
```

### Example 2: Data Comparison Slider

```python
crew = ComponentDevelopmentCrew()

result = crew.develop_component(
    component_name="data_comparison_slider",
    description="""
    Slider for comparing two datasets side-by-side.
    - Before/after or A/B comparison
    - Support images, dataframes, charts
    - Smooth transitions and animations
    - Customizable slider style
    - Mobile responsive
    """
)
```

### Example 3: Emoji Reaction Component

```python
crew = ComponentDevelopmentCrew()

result = crew.quick_prototype(
    component_name="emoji_reaction",
    description="""
    Social media-style emoji reactions.
    - Row of emoji buttons
    - Track reaction counts
    - Highlight selected reactions
    - Session state storage
    - Customizable emoji list
    """
)
```

## Benefits

### For Component Developers

1. **Faster Development**: Automate design, implementation, and documentation
2. **Consistency**: Standardized component structure and documentation
3. **Best Practices**: Agents follow Streamlit and Python best practices
4. **Rapid Prototyping**: Quick iteration with prototype mode

### For the Streamlit Extras Library

1. **Quality Assurance**: Consistent code quality across components
2. **Complete Documentation**: Every component gets comprehensive docs
3. **Scalability**: Easy to generate multiple components
4. **Maintainability**: Well-structured, documented code

## Limitations

1. **API Key Required**: Requires OpenAI API key (paid service)
2. **Internet Connection**: Needs active internet for LLM API calls
3. **Generation Time**: Can take several minutes per component
4. **Review Needed**: Generated code should be reviewed and tested
5. **Model Limitations**: Quality depends on LLM capabilities

## Best Practices

### 1. Provide Clear Requirements

```python
# Good: Specific requirements
description = """
Create a timer component.
- Count up or down
- Custom start time
- Pause/resume functionality
- Alert on completion
- Format: HH:MM:SS
"""

# Less ideal: Vague requirements
description = "Make a timer"
```

### 2. Review Generated Code

Always review and test generated components:
- Verify functionality
- Check error handling
- Test edge cases
- Validate performance
- Review security implications

### 3. Iterate as Needed

Use quick prototype mode for iteration:

```python
# First iteration
result1 = crew.quick_prototype("timer", "basic timer")

# Review and refine
result2 = crew.quick_prototype("timer", "timer with more features")

# Final version with docs
result3 = crew.develop_component("timer", "final requirements")
```

### 4. Customize for Your Needs

Adjust LLM settings based on component complexity:
- Simple components: GPT-3.5-turbo (faster, cheaper)
- Complex components: GPT-4 (better quality)
- Creative components: Higher temperature (0.7-0.8)
- Technical components: Lower temperature (0.2-0.3)

## Troubleshooting

### "Please set OPENAI_API_KEY environment variable"

**Solution**: Export your OpenAI API key:
```bash
export OPENAI_API_KEY="sk-..."
```

### Import Errors

**Solution**: Install required dependencies:
```bash
pip install crewai>=0.86.0 langchain-openai>=0.3.0
```

### Slow Generation

**Solution**: Use faster models for development:
```python
llm = ChatOpenAI(model="gpt-3.5-turbo")  # Faster than GPT-4
crew = ComponentDevelopmentCrew(llm=llm)
```

### Poor Quality Output

**Solution**:
- Provide more detailed requirements
- Increase temperature for creativity
- Use GPT-4 instead of GPT-3.5-turbo
- Review and refine the component description

### API Rate Limits

**Solution**:
- Add delays between requests
- Use lower-tier models
- Upgrade OpenAI API plan

## Future Enhancements

### Planned Features

1. **Testing Agent**: Automatically generate unit tests
2. **Performance Agent**: Optimize component performance
3. **Accessibility Agent**: Ensure WCAG compliance
4. **Integration Agent**: Test component integration
5. **Local LLM Support**: Support for local models (Llama, Mistral)
6. **Component Library**: Store and reuse generated components
7. **Version Control**: Track component iterations
8. **Batch Generation**: Generate multiple components at once

### Contributing

To contribute to the CrewAI integration:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## Resources

### Documentation

- [CrewAI Documentation](https://docs.crewai.com/)
- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)

### Examples

- [Basic Usage Example](examples/crewai/basic_usage.py)
- [Quick Prototype Example](examples/crewai/quick_prototype.py)
- [Custom Agents Example](examples/crewai/custom_agents.py)

### Support

- [GitHub Issues](https://github.com/arnaudmiribel/streamlit-extras/issues)
- [Streamlit Forum](https://discuss.streamlit.io/)
- [CrewAI Discord](https://discord.gg/crewai)

## License

This CrewAI integration maintains the same Apache-2.0 license as streamlit-extras.

## Credits

- **Agent 28**: CrewAI integration and agent development
- **Streamlit Extras**: Original library by Arnaud Miribel and contributors
- **CrewAI**: Multi-agent framework by CrewAI team
- **LangChain**: LLM integration framework

## Changelog

### Version 0.7.8 - CrewAI Integration

- Added three specialized AI agents for component development
- Implemented ComponentDevelopmentCrew orchestration
- Created example scripts for different use cases
- Added crewai>=0.86.0 and langchain-openai>=0.3.0 dependencies
- Comprehensive documentation and usage guides

---

For questions or issues, please open an issue on GitHub or reach out to the community.

**Happy component building with AI!**
