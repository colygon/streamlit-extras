# CrewAI Examples for Streamlit Extras

This directory contains examples demonstrating how to use CrewAI agents to develop Streamlit components.

## Overview

The CrewAI integration provides three specialized agents that work together to develop Streamlit components:

1. **Component Designer Agent** - Designs the component's functionality and user interface
2. **Code Generator Agent** - Implements the component in Python with proper documentation
3. **Documentation Writer Agent** - Creates comprehensive documentation and examples

## Prerequisites

Before running these examples, make sure you have:

1. Installed the required dependencies:
   ```bash
   pip install crewai>=0.86.0 langchain-openai>=0.3.0
   ```

2. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

## Examples

### 1. Basic Usage (`basic_usage.py`)

Demonstrates the complete component development workflow using the `ComponentDevelopmentCrew` class.

**Usage:**
```bash
python examples/crewai/basic_usage.py
```

**What it does:**
- Designs a progress timeline component
- Generates the implementation code
- Creates comprehensive documentation

### 2. Quick Prototype (`quick_prototype.py`)

Shows how to quickly prototype a component without going through the full documentation phase.

**Usage:**
```bash
python examples/crewai/quick_prototype.py
```

**What it does:**
- Designs an emoji reaction component
- Generates implementation code
- Skips documentation for faster iteration

### 3. Custom Agents (`custom_agents.py`)

Advanced example showing how to use individual agents with custom LLM configurations.

**Usage:**
```bash
python examples/crewai/custom_agents.py
```

**What it does:**
- Uses different temperature settings for each agent
- Demonstrates manual task orchestration
- Shows how to customize agent behavior

## Customization

You can customize the agents by:

1. **Changing the LLM model:**
   ```python
   from langchain_openai import ChatOpenAI
   llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
   crew = ComponentDevelopmentCrew(llm=llm)
   ```

2. **Modifying agent behavior:**
   Edit the agent files in `crewai_agents/` to change roles, goals, or backstories.

3. **Adding new agents:**
   Create new agent classes following the same pattern as existing agents.

## Expected Output

Each example will:
- Display progress as agents work
- Show the design specification
- Generate Python code for the component
- Create documentation (if applicable)
- Print the final results

## Tips

- Start with `quick_prototype.py` for fast iteration
- Use `basic_usage.py` for complete component development
- Use `custom_agents.py` when you need fine-grained control
- Adjust LLM temperature settings to control creativity vs precision

## Troubleshooting

**"Please set OPENAI_API_KEY environment variable"**
- Make sure you've exported your OpenAI API key

**Import errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`

**Slow execution**
- The agents use GPT-4 by default which can be slower; consider using GPT-3.5-turbo for faster results

## Next Steps

After generating a component:
1. Review the generated code
2. Test it in a Streamlit app
3. Refine the design and regenerate if needed
4. Add tests and integration with streamlit-extras

For more information, see [CREWAI_UPGRADE.md](../../CREWAI_UPGRADE.md).
