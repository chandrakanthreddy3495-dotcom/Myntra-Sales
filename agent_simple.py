"""
Simplified Myntra Sales Agent - Direct LLM tool calling
"""

import os
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from data_handler import DataHandler
from config import LLM_MODEL, LLM_TEMPERATURE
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
            return f"No exact records found for brand '{brand_name}'. Similar brands found:\n{data_handler.format_results(similar.head(3))}"
        return f"No records found for brand '{brand_name}'."
    return data_handler.format_results(results.head(5))

@tool
def search_product_description(description: str) -> str:
    """
    Search products by description keyword.
    """
    results = data_handler.partial_search(description, search_field='pants_description')
    if results.empty:
        return f"No records found with description containing '{description}'."
    return data_handler.format_results(results.head(5))

@tool
def search_by_price_range(min_price: float = 0, max_price: float = 100000) -> str:
    """
    Search products within a price range.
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
    """
    results = data_handler.numeric_search('ratings', '>=', min_rating)
    if results.empty:
        return f"No records found with rating >= {min_rating}."
    return data_handler.format_results(results.head(5))

@tool
def search_by_discount(min_discount: float) -> str:
    """
    Search products with minimum discount percentage.
    """
    results = data_handler.numeric_search('discount_percent', '>=', min_discount)
    if results.empty:
        return f"No records found with discount >= {min_discount*100}%."
    return data_handler.format_results(results.head(5))

@tool
def get_dataset_info() -> str:
    """
    Get information about the dataset.
    """
    info = data_handler.get_columns_info()
    brands_str = ", ".join(info['brands'][:10])
    if len(info['brands']) > 10:
        brands_str += f", and {len(info['brands']) - 10} more brands"
    
    return f"""Dataset has {info['total_records']} products.
Columns: {', '.join(info['columns'])}
Sample brands: {brands_str}"""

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

def run_agent(query: str, max_iterations: int = 5) -> str:
    """
    Run the agent with a user query using tool calling.
    """
    messages = [
        HumanMessage(
            content=f"""You are a Myntra Sales Data Assistant. Answer the user's query precisely using only the tools provided.
Do not hallucinate - only provide information from the tools.
If no match is found, say so and provide similar records if available.

User Query: {query}"""
        )
    ]
    
    for iteration in range(max_iterations):
        # Call LLM with tools
        response = llm_with_tools.invoke(messages)
        
        # Add response to messages
        messages.append(response)
        
        # Check if LLM wants to use tools
        if not hasattr(response, 'tool_calls') or not response.tool_calls:
            # No more tool calls, return the final response
            return response.content
        
        # Process tool calls
        from langchain_core.messages import ToolMessage
        
        for tool_call in response.tool_calls:
            tool_name = tool_call['name']
            tool_input = tool_call['args']
            
            # Find and execute the tool
            for tool in tools:
                if tool.name == tool_name:
                    try:
                        result = tool.invoke(tool_input)
                        result_str = str(result) if not isinstance(result, str) else result
                    except Exception as e:
                        result_str = f"Error: {str(e)}"
                    
                    # Add tool result to messages
                    messages.append(
                        ToolMessage(
                            content=result_str,
                            tool_call_id=tool_call['id'],
                            name=tool_name
                        )
                    )
                    break
    
    return "Unable to process query - max iterations reached."
