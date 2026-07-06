from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from src.config import Config

class ResearchCrew:
    def __init__(self):
        Config.validate()
        self.search_tool = SerperDevTool()

    def build_crew(self) -> Crew:
        # 1. Define Agents
        researcher = Agent(
            role='Lead Market Researcher',
            goal='Discover cutting-edge developments and competitive data in {topic}',
            backstory="""You are an expert researcher. You excel at finding hidden trends, 
            navigating search engines, and synthesizing raw data from across the web.""",
            tools=[self.search_tool],
            verbose=True
        )

        analyst = Agent(
            role='Business Intelligence Analyst',
            goal='Analyze raw research data to extract market opportunities and risks',
            backstory="""You are a seasoned data and business analyst. You look at raw text 
            and extract market gaps and competitive threats using SWOT frameworks.""",
            verbose=True
        )

        writer = Agent(
            role='Senior Technical Writer',
            goal='Compile analyzed insights into an executive-ready market report',
            backstory="""You transform complex data analyses into beautifully written, clear, 
            and scannable markdown reports.""",
            verbose=True
        )

        # 2. Define Tasks (With Human-in-the-Loop on the Research Task)
        research_task = Task(
            description='Search the web and gather comprehensive data regarding recent trends, key players, and news about {topic}.',
            expected_output='A raw bulleted list of data points, sources, and trends found.',
            agent=researcher,
            human_input=True # <--- This prompts the user in the CLI to approve/modify data before passing it along
        )

        analysis_task = Task(
            description='Analyze the raw research data collected. Identify 3 major market opportunities and 3 potential competitive threats.',
            expected_output='A structured breakdown separating market opportunities from threats.',
            agent=analyst
        )

        write_task = Task(
            description='Take the analysis and format it into a professional markdown executive summary report.',
            expected_output='A beautiful markdown document with a title, summary, opportunity section, and threat section.',
            agent=writer,
            output_file='market_report.md'
        )

        # 3. Assemble Crew
        return Crew(
            agents=[researcher, analyst, writer],
            tasks=[research_task, analysis_task, write_task],
            process=Process.sequential
        )