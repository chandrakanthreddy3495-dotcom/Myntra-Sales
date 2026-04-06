"""
Configuration file for Myntra Sales Agent
Customize settings here without modifying code
"""

# LLM Settings
LLM_MODEL = "gpt-3.5-turbo"  # Model to use
LLM_TEMPERATURE = 0  # 0 for deterministic, 1 for creative
MAX_ITERATIONS = 5  # Maximum agent iterations
TOP_K_RESULTS = 5  # Number of results to return

# Search Settings
DEFAULT_MAX_PRICE = 100000  # Default max price for range searches
DEFAULT_MIN_RATING = 0  # Default minimum rating
DEFAULT_MAX_DISCOUNT = 1  # Default max discount (decimal)

# UI Settings
STREAMLIT_THEME = "light"  # "light" or "dark"
CHAT_HISTORY_LIMIT = 10  # Number of previous chats to show

# Data Settings
CSV_FILE = "myntra_sales.csv"  # Path to the dataset
SEARCH_COLUMN_PRIORITY = [
    "brand_name",
    "pants_description",
    "price",
    "ratings",
    "discount_percent"
]

# Prompt Settings
SYSTEM_PROMPT = """You are a Myntra Sales Data Assistant. 
Answer the user's query precisely using only the tools provided.
Do not hallucinate - only provide information from the tools.
If no match is found, say so and provide similar records if available.
Be helpful and precise."""

# API Settings
API_KEY_FILE = "key.py"  # File containing OpenAI API key
API_KEY_VARIABLE = "openapi_key"  # Variable name in the key file
