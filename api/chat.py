from fastapi import  APIRouter, HTTPException
from fastapi.responses import JSONResponse, StreamingResponse
import logging
from mcp_backend.server_clinets import mcp_client as global_mcp_client
from langchain_classic.agents import create_structured_chat_agent, AgentExecutor
from fastapi import  Query
import json
import re
from langchain_core.messages import AIMessage

###----###
from llm.ollma.ollma_llm import llm
from llm.prompt_langchain.product import prompt as prompt_product

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__) 

router = APIRouter(prefix="/chat", tags=["Chat"])

# Global variables
agent_instance = None
mcp_client = None


async def make_agent():

    client = global_mcp_client
    tools = await client.get_tools()
    agent = create_structured_chat_agent(
        llm=llm,
        tools=tools,
        prompt=prompt_product
    )
    

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=10
    )

    return agent_executor


async def init_agent_instance():
    global agent_instance
    agent_instance = await make_agent()


@router.on_event("startup")
async def startup_event():
    await init_agent_instance()


@router.get("/test-llm")
async def test_llm(user_input: str = "انا عاوز سعر ماوس محمول كويس " ):

    if agent_instance is None:
        raise HTTPException(status_code=503, detail="Agent failed to initialize")

    try:
        logger.info(f"Invoking agent with input: {user_input}")

        result = await agent_instance.ainvoke({
            "input": user_input,
            "chat_history": []

        })

        logger.info(f"Agent result: {result}")

        response_text = result.get("output", str(result))
        return JSONResponse(content={"response": response_text})

    except Exception as e:
        logger.error(f"LLM test failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
    


@router.get("/test-llm-stream")
async def chat_stream(message: str = Query(...)):
    
    if agent_instance is None:
        raise HTTPException(status_code=503, detail="Agent failed to initialize")

    async def event_generator():
        try:
            async for chunk in agent_instance.astream({"input": message}):
                # معالجة الـ agent output
                if "agent" in chunk:
                    agent_output = chunk["agent"]
                    
                    if "messages" in agent_output:
                        for msg in agent_output["messages"]:
                            # التحقق من أن الرسالة AIMessage
                            if isinstance(msg, AIMessage):
                                content = msg.content
                                
                                # تجاهل الـ tool calls والـ actions
                                if content and not any(x in content.lower() for x in ["action", "action_input", "observation", "```json"]):
                                    # إزالة الـ markdown code blocks
                                    clean_content = re.sub(r'```[\s\S]*?```', '', content).strip()
                                    
                                    if clean_content:
                                        yield f"data: {json.dumps({'content': clean_content}, ensure_ascii=False)}\n\n"
                
                # الـ Final Answer
                elif "output" in chunk:
                    final_text = chunk["output"]
                    if final_text:
                        yield f"data: {json.dumps({'content': final_text, 'final': True}, ensure_ascii=False)}\n\n"

            yield "event: end\ndata: {}\n\n"
            
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)}, ensure_ascii=False)}\n\n"
            yield "event: end\ndata: {}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")