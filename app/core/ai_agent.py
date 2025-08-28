from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

# langgraph is a library of langchain that is used to create ai agents
from langgraph.prebuilt import create_react_agent

# its job is to recognise which message is written by ai and which ones are written by human
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# From config
from app.config.settings import settings

# llm_id = model name , query = question asked llama-3.1-8b-instant, allow_search = do u want online search or not
def get_response_from_ai_agents(llm_id , query , allow_search , system_prompt):
    # system-prompt basically controls your ai behaviour

    llm = ChatGroq(model=llm_id)

    #if websearch is allowed, we will add the tavily to our search result and will get the only top 2 results otherwise none
    tools = [TavilySearchResults(max_results=2)] if allow_search else[]

    agent = create_react_agent(
        model=llm,
        tools=tools,
    )
    
    formatted_messages = []
    if system_prompt:
        formatted_messages.append(SystemMessage(content=system_prompt))
    
    # Assuming `query` is a list of user inputs (strings)
    for msg_content in query:
        formatted_messages.append(HumanMessage(content=msg_content))

    state={"messages": formatted_messages}

    # it will run your current ai agent with the current conversation state
    response = agent.invoke(state)
    
    messages = response.get("messages")
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]

    return ai_messages[-1]