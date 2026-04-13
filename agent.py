from typing import Annotated, Any, TypedDict
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage, ToolMessage
from data_handler import DataHandler
from config import LLM_MODEL, LLM_TEMPERATURE, MAX_ITERATIONS
import os
import json
import re

# Load API key from environment or key files
def load_api_key():
    env_key = os.getenv('OPENAI_API_KEY') or os.getenv('openapi_key')
    if env_key:
        return env_key.strip()

    possible_paths = ['key.env', 'key.py']
    patterns = [
        r'openapi_key\s*=\s*["\']([^"\']+)["\']',
        r'OPENAI_API_KEY\s*=\s*["\']([^"\']+)["\']',
        r'openapi_key\s*=\s*([^\n\r]+)',
        r'OPENAI_API_KEY\s*=\s*([^\n\r]+)',
        r'(sk-[A-Za-z0-9_-]{20,})'
    ]

    for path in possible_paths:
        try:
            with open(path, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            continue
        except Exception as e:
            raise Exception(f"Error loading API key from {path}: {str(e)}")

        for pattern in patterns:
            match = re.search(pattern, content)
            if match:
                key = match.group(1).strip().strip('"\'')
                if key.startswith('sk-'):
                    return key

    raise FileNotFoundError(
        "OpenAI API key not found. Please set OPENAI_API_KEY or add a valid key to key.env or key.py."
    )

openapi_key = load_api_key()
if not openapi_key:
    raise ValueError("OpenAI API key is required.")

# Initialize data handler
data_handler = DataHandler("myntra_sales.csv")

class AgentState(TypedDict):
    messages: list

# Define tools for the agent
@tool
def search_brand_products(brand_name: str) -> str:
    """
    Search products by brand name.
    Use this to find all products from a specific brand.
    """
    results = data_handler.get_records_by_brand(brand_name)
    if results.empty:
        similar = data_handler.partial_search(brand_name)
        if not similar.empty:
            return f"No exact records found for brand '{brand_name}'. Similar brands: {data_handler.format_results(similar.head(3))}"
        return f"No records found for brand '{brand_name}'."
    return data_handler.format_results(results.head(5))

@tool
def search_product_description(description: str) -> str:
    """
    Search products by description.
    Use this to find products with specific descriptions or keywords.
    """
    results = data_handler.partial_search(description, search_field='pants_description')
    if results.empty:
        return f"No records found with description containing '{description}'."
    return data_handler.format_results(results.head(5))

@tool
def search_by_price_range(min_price: float = 0, max_price: float = 100000) -> str:
    """
    Search products within a price range.
    Use this to find products between minimum and maximum price.
    """
    results = data_handler.df[
        (data_handler.df['price'] >= min_price) & 
        (data_handler.df['price'] <= max_price)
    ].head(5)
    
    if results.empty:
        return f"No records found in price range {min_price} to {max_price}."
    return data_handler.format_results(results)

@tool
def search_by_rating(min_rating: float) -> str:
    """
    Search products with minimum rating.
    Use this to find highly rated products.
    """
    results = data_handler.numeric_search('ratings', '>=', min_rating)
    if results.empty:
        return f"No records found with rating >= {min_rating}."
    return data_handler.format_results(results.head(5))

@tool
def search_by_discount(min_discount: float) -> str:
    """
    Search products with minimum discount percentage.
    Use this to find products with good discounts.
    """
    results = data_handler.numeric_search('discount_percent', '>=', min_discount)
    if results.empty:
        return f"No records found with discount >= {min_discount*100}%."
    return data_handler.format_results(results.head(5))

@tool
def get_dataset_info() -> str:
    """
    Get information about the dataset structure and available brands.
    Use this to understand what products and columns are available.
    """
    info = data_handler.get_columns_info()
    brands_str = ", ".join(info['brands'][:20])
    if len(info['brands']) > 20:
        brands_str += "..."
    
    return f"""Dataset Information:
Total Records: {info['total_records']}
Available Columns: {', '.join(info['columns'])}
Available Brands: {brands_str}"""

# Create agent
llm = ChatOpenAI(
    model=LLM_MODEL,
    temperature=LLM_TEMPERATURE,
    api_key=openapi_key
)

tools = [
    search_brand_products,
    search_product_description,
    search_by_price_range,
    search_by_rating,
    search_by_discount,
    get_dataset_info
]

llm_with_tools = llm.bind_tools(tools)

def agent_node(state: AgentState) -> dict:
    """Agent processing node"""
    messages = state['messages']
    response = llm_with_tools.invoke(messages)
    return {"messages": messages + [response]}

def process_tool_calls(state: AgentState) -> dict:
    """Process tool calls from agent response"""
    messages = state['messages']
    last_message = messages[-1]
    
    if not hasattr(last_message, 'tool_calls') or not last_message.tool_calls:
        return {"messages": messages}
    
    from langchain_core.messages import ToolMessage
    
    tool_results = []
    for tool_call in last_message.tool_calls:
        tool_name = tool_call['name']
        tool_input = tool_call['args']
        
        # Find and execute the tool
        for tool in tools:
            if tool.name == tool_name:
                try:
                    result = tool.invoke(tool_input)
                    # Ensure result is a string
                    result_str = str(result) if not isinstance(result, str) else result
                    tool_results.append(
                        ToolMessage(
                            content=result_str,
                            tool_call_id=tool_call['id'],
                            name=tool_name
                        )
                    )
                except Exception as e:
                    tool_results.append(
                        ToolMessage(
                            content=f"Error executing {tool_name}: {str(e)}",
                            tool_call_id=tool_call['id'],
                            name=tool_name
                        )
                    )
                break
    
    return {"messages": messages + tool_results}

def should_continue(state: AgentState) -> str:
    """Determine if we should continue processing"""
    messages = state['messages']
    last_message = messages[-1]
    
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    return "end"

# Build the graph
workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)
workflow.add_node("tools", process_tool_calls)

workflow.add_edge(START, "agent")
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        "end": END
    }
)
workflow.add_edge("tools", "agent")

graph = workflow.compile()

def run_agent(query: str) -> str:
    """
    Run the agent with a user query
    
    Args:
        query: User's question about the dataset
    
    Returns:
        Agent's response
    """
    messages = [
        HumanMessage(
            content=f"You are a Myntra Sales Data Assistant. Answer this query about our product dataset. Be precise and factual. Do not hallucinate. Only use the information from the tools provided. Query: {query}"
        )
    ]
    
    state = {"messages": messages}
    
    result = graph.invoke(state)
    
    # Extract the final response
    messages = result['messages']
    for msg in reversed(messages):
        if isinstance(msg, AIMessage) and msg.content and not hasattr(msg, 'tool_calls'):
            return msg.content
    
    # If no proper response found, check the last message
    if messages:
        last_msg = messages[-1]
        if hasattr(last_msg, 'content'):
            return last_msg.content
    
    return "Unable to process your query. Please try again."
