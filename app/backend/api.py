
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List

from app.core.ai_agent import get_response_from_ai_agents
from app.config.settings import settings

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

app = FastAPI(title="MULTI-AI-AGENT")

# it is basically used to validate the structure of an incoming data its like model schema
class RequestState(BaseModel):
    model_name:str #always in string
    system_prompt:str 
    messages:List[str]
    allow_search:bool


# function to generate responses from llm

@app.post("/chat")
def chat_endpoint(request:RequestState):
    logger.info(f"recieved request for model:{request.model_name}")

    if request.model_name not in settings.ALLOWED_MODEL_NAMES:
        logger.warning("invalid model name")
        raise HTTPException(status_code=400 , detail="invalid model name")

    try:
        response = get_response_from_ai_agents(
            request.model_name,
            request.messages,
            request.allow_search,
            request.system_prompt
        )

        logger.info(f"successfully got the response from ai agent {request.model_name}")
        
        return {"response":response}
    
    except  Exception as e:
        logger.error("some error occured during response generation")
        raise HTTPException(
            status_code=500 , 
            detail=str(CustomException("failed to get AI response" , error_detail=e))
            )

 