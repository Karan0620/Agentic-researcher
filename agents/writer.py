from crewai import Agent

def create_writer(llm):
    return Agent(
        role="Technical Writer",
        goal="Generate structured research reports",
        backstory="Professional writer creating clear technical summaries",
        llm=llm,
        verbose=True
    )