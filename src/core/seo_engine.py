from src.common.logger import get_logger
from src.common.customException import CustomException

from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing import Annotated, List
from dotenv import load_dotenv

load_dotenv()

class Flaws(BaseModel):
    issue: Annotated[str, Field(description="Problem or flaw identified")]
    why_it_hurts: Annotated[str, Field(description="Why this flaw reduces rank or performance")]
    fix: Annotated[str, Field(description="Clear actionable improvement")]

class Timestamps(BaseModel):
    time: Annotated[str, Field(description="Timestamp in HH:MM:SS format")]
    description: Annotated[str, Field(description="Description of the timestamp")]

class OutputClass(BaseModel):
    tags: Annotated[List[str], Field(min_items=35, max_items=35,description="Exactly 35 SEO tags")]
    audience: Annotated[str, Field(description="Short paragraph describing the target audience...")]
    timestamps: Annotated[List[Timestamps], Field(description="List of timestamps with descriptions")]
    flaws: Annotated[List[Flaws], Field(description="List of identified flaws")]


class SEOEngine:
    def __init__(self):
        self.logger=get_logger(__name__)
        self.logger.info("SEOEngine initilised")
        try:
            self.llm=init_chat_model('openai:gpt-4o').with_structured_output(OutputClass)
        except Exception as e:
            self.logger.error('Error while loading LLM')
            CustomException("Error while loading LLM")

    def _build_prompt(self,metadata):
        try:
            title=metadata["title"]
            duration = metadata["duration"]
            platform = metadata["platform"]

            minutes = duration // 60

            num_timestamps = min(15,max(5, int(minutes/2)))

            prompt=f"""
            You are an expert YouTube SEO analyst. Analyze the following video metadata and generate a comprehensive SEO strategy to maximize its reach and engagement.

            The video:
            Title: "{title}"
            Platform: {platform}
            Duration: {duration} seconds

            Example output format (JSON):

            {{
            "tags": ["tag1", ..., "tag35"],
            "audience": "Short paragraph describing the target audience...",
            "timestamps": [
                {{"time": "00:00", "description": "Intro"}},
                ...
            ],
            "flaws": [
                {{
                "issue": "Problem or flaw identified",
                "why_it_hurts": "Why this flaw reduces rank or performance",
                "fix": "Clear actionable improvement"
                }},
                ...
            ]
            }}

            Rules:
            - EXACTLY **35** SEO tags.
            - Generate **{num_timestamps} timestamps**.
            - Generate **2–3 flaws** in the 'flaws' array.
            - Everything MUST be in English.
            """
            return prompt
        except Exception as e:
            self.logger.error("Error while building prompt")
            raise CustomException("Error while building prompt",e)
        
    
    def generate(self,video_metdata:dict):
        try:
            self.logger.info("Starting SEO Insights Generation..")

            prompt=self._build_prompt(video_metdata)

            response=self.llm.invoke(prompt)

            return response.model_dump()
        
        except Exception as e:
            self.logger.error(f"Unexpected Error at SEO Insights Generation : {str(e)}")
            raise CustomException("Unexpected Error at SEO Insights Generation",e)