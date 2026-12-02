import os
from crewai import Agent, Crew, Process, Task, LLM, Memory
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from pydantic import BaseModel, Field
from crewai_tools import SerperDevTool
from .tools.push_tool import notify_tool
from dotenv import load_dotenv

load_dotenv(override = True)

llm = LLM(
    model = os.getenv("MODEL"),
)

memory = Memory(
    embedder = {
        "provider": "google-generativeai",
        "config": {
            "model": "gemini-embedding-001"
        }
    },
    llm = llm
)

class TrendingCompany(BaseModel):
    """ A company that is in the news and attracting attention """
    name: str = Field(description = "Company name")
    ticker: str = Field(description = "Stock ticker symbol")
    reason: str = Field(description = "Reason this company is trending in the news")

class TrendingCompanyList(BaseModel):
    """ List of multiple trending companies that are in the news """
    companies: list[TrendingCompany] = Field(description = "List of companies trending in the news")

class TrendingCompanyResearch(BaseModel):
    """ Detailed research on a company """
    name: str = Field(description = "Company name")
    market_position: str = Field(description = "Current market position and competitive analysis")
    future_outlook: str = Field(description = "Future outlook and growth prospects")
    investment_potential: str = Field(description = "Investment potential and suitability for investment")

class TrendingCompanyResearchList(BaseModel):
    """ List of multiple trending companies that are in the news """
    research_list: list[TrendingCompanyResearch] = Field(description = "Comprehensive research on all trending companies")


@CrewBase
class StockAnalyst():
    """StockAnalyst crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def company_picker(self) -> Agent:
        return Agent(
            config=self.agents_config['company_picker'], # type: ignore[index]
            verbose=True,
            tools = [SerperDevTool()],
            memory = True
        )

    @agent
    def financial_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_researcher'], # type: ignore[index]
            verbose=True,
            tools = [SerperDevTool()],
            memory = True
        )

    @agent
    def stock_picker(self) -> Agent:
        return Agent(
            config=self.agents_config['stock_picker'], # type: ignore[index]
            verbose=True,
            tools = [notify_tool],
            memory = True
        )

    @task
    def find_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['find_trending_companies'], # type: ignore[index]
            output_pydantic = TrendingCompanyList
        )

    @task
    def research_trending_companies(self) -> Task:
        return Task(
            config=self.tasks_config['research_trending_companies'], # type: ignore[index]
            output_pydantic = TrendingCompanyResearchList
        )

    @task
    def pick_best_company(self) -> Task:
        return Task(
            config=self.tasks_config['pick_best_company'], # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StockAnalyst crew"""
        
        manager_agent = Agent(
            config=self.agents_config["manager"],
            allow_delegation = True,
            llm = llm
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical,
            manager_agent = manager_agent,
            verbose=True,
            memory = memory,
            tracing = True
        )
