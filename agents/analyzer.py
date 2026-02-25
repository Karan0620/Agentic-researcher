from crewai import Agent

def create_analyzer(llm):
    return Agent(
        role="Research Analyst",
        goal="Analyze and synthesize collected information",
        backstory="Specialist in extracting insights from technical content",
        llm=llm,
        verbose=True
    )