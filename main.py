import os
from dotenv import load_dotenv

from crewai import Crew, Task, LLM
from google import genai

from agents.researcher import create_researcher
from agents.analyzer import create_analyzer
from agents.writer import create_writer

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# CrewAI-compatible Gemini LLM wrapper
# CrewAI-compatible Gemini LLM wrapper
class GeminiLLM(LLM):
    provider = "gemini"   # ⭐ IMPORTANT

    def __init__(self, model: str):
        super().__init__(model=model)
        self.model = model

    def call(self, prompt: str, **kwargs) -> str:
        response = client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        return response.text


# Create LLM instance
llm = GeminiLLM(model="gemini-1.5-flash-latest")

# Create agents
researcher = create_researcher(llm)
analyzer = create_analyzer(llm)
writer = create_writer(llm)


def run_research(query: str):
    research_task = Task(
        description=f"""
Research the technology topic: {query}

Collect:
- Latest developments
- Key technologies
- Applications
- Real-world examples
- Challenges
- Future trends
""",
        expected_output="Detailed research notes about the topic",
        agent=researcher
    )

    analysis_task = Task(
        description=f"""
Analyze and synthesize the research findings about: {query}

Identify:
- Main insights
- Important trends
- Key takeaways
""",
        expected_output="Summarized analysis and insights",
        agent=analyzer,
        context=[research_task]
    )

    writing_task = Task(
        description=f"""
Write a structured technology research report about: {query}

Sections:
- Overview
- Key Technologies
- Applications
- Challenges
- Future Trends
- Conclusion
""",
        expected_output="Final structured research report",
        agent=writer,
        context=[analysis_task]
    )

    crew = Crew(
        agents=[researcher, analyzer, writer],
        tasks=[research_task, analysis_task, writing_task],
        verbose=True
    )

    result = crew.kickoff()
    save_report(query, result)
    return result


def save_report(query: str, content: str):
    os.makedirs("knowledge_base", exist_ok=True)
    filename = query.replace(" ", "_") + ".md"
    path = os.path.join("knowledge_base", filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"\nReport saved to {path}")


if __name__ == "__main__":
    topic = input("Enter technology topic: ")
    report = run_research(topic)

    print("\n===== FINAL REPORT =====\n")
    print(report)