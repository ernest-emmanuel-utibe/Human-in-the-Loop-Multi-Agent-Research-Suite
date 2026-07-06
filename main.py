import sys
from src.crew import ResearchCrew

def run():
    print("--- Starting Multi-Agent Research Crew ---")
    inputs = {
        'topic': 'AI-driven code generation tools in 2026'
    }
    try:
        crew = ResearchCrew().build_crew()
        crew.kickoff(inputs=inputs)
        print("--- Execution Completed! Check market_report.md ---")
    except Exception as e:
        print(sys.stderr, f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run()