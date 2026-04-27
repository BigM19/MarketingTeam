from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv() # Load Gemini API key from .env file

class Config:
    def __init__(self):
        self.BASE_DIR = Path(__file__).resolve().parent.parent
        self.RESEARCH_PATH = str(self.BASE_DIR / "market_research")
        self.STRATEGY_PATH = str(self.BASE_DIR / "marketing_strategy")
        self.CALENDAR_PATH = str(self.BASE_DIR / "content_calendar")
        self.CONTENT_PATH = str(self.BASE_DIR / "content")
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)
