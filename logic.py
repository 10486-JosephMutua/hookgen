import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from llms import get_chat_model
# Load environment variables
load_dotenv()

# Define the structure for the output
class HookResponse(BaseModel):
    hook: str = Field(description="The generated LinkedIn hook")
    framework: str = Field(description="The framework used (e.g., AIDA, Contrarian)")
    score: int = Field(description="A virality score from 1-100")
    critique: str = Field(description="A 1-sentence explanation of why this hook works")

def generate_viral_hooks(topic: str, tone: str):
    """
    Generates viral hooks using Llama 3 via Groq.
    """
    
    try:
     
        llm = get_chat_model()  
        # Setup the JSON parser
        parser = JsonOutputParser(pydantic_object=HookResponse)

        # The Prompt Strategy
        template = """
        You are a generic LinkedIn Viral Content Expert.
        
        Task: Write 3 distinct hooks for a post about: "{topic}".
        Tone: {tone}
        
        Requirements:
        1. Use proven copywriting frameworks (AIDA, Negativity Bias, Storytelling).
        2. Keep hooks under 2 sentences.
        3. Assign a "Virality Score" (0-100) based on psychological impact.
        4. Briefly explain WHY it works (The Critique).

        {format_instructions}
        
        Return exactly 3 items in a JSON list.
        """

        prompt = PromptTemplate(
            template=template,
            input_variables=["topic", "tone"],
            partial_variables={"format_instructions": parser.get_format_instructions()}
        )

        # Build Chain
        chain = prompt | llm | parser

        # Execute
        response = chain.invoke({"topic": topic, "tone": tone})
        return response

    except Exception as e:
        return [{"hook": f"Error: {str(e)}", "framework": "Error", "score": 0, "critique": "API Error"}]