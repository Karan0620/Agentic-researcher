from crewai import Agent

def create_researcher(llm):
    return Agent(
        role="Technology Researcher",
        goal="Research and gather accurate technology information",
        backstory="Expert technology analyst skilled in researching latest tech topics",
        llm=llm,
        verbose=True
    )