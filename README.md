# Myntra Sales Agent 🛍️

An AI-powered agent built with LangGraph and Streamlit that provides intelligent search over Myntra sales data with zero hallucination.

## Features

✨ **Key Features:**
- **Exact Data Matching**: Returns precise results from the dataset - no hallucination
- **Smart Search**: Searches across brands, descriptions, prices, ratings, and discounts
- **Chat History**: Keeps track of last 10 searches in the sidebar
- **Beautiful UI**: Modern Streamlit interface with intuitive search experience
- **Real-time Results**: Instant results with helpful suggestions when no exact match is found

## Project Structure

```
Langgraph/
├── app.py                 # Streamlit frontend application
├── agent.py              # LangGraph agent logic
├── main.py               # CLI/interactive mode
├── data_handler.py       # CSV data handling and search logic
├── key.py                # API keys configuration
├── myntra_sales.csv      # Dataset with ~52,000 products
└── requirements.txt      # Python dependencies
```

## Installation

1. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

2. **Configuration**:
   - The API key is already configured in `key.py` from your OpenAI account
   - The dataset `myntra_sales.csv` contains all Myntra product data

## Usage

### Option 1: Web Interface (Recommended)
Run the Streamlit application:
```bash
streamlit run app.py
```

The app will open in your browser with:
- **Top Bar**: "OUR MYNTRA SALES AGENT" with black text on white background
- **Search Bar**: Search icon integrated on the right side
- **Results**: Display below the search bar (nothing shown until you search)
- **Chat History**: Last 10 chats in the left sidebar for quick reference

### Option 2: Interactive CLI
Run the interactive agent:
```bash
python main.py
```

Type your queries and get instant results with helpful suggestions.

### Option 3: Direct Query
Run a single query:
```bash
python main.py "Show me all WROGN jeans"
```

## Example Queries

Try these searches in the agent:

**By Brand:**
- "What products do you have from Levis?"
- "Show all WROGN items"

**By Price:**
- "Products under 1000 rupees"
- "Items between 1500 and 2000"

**By Rating:**
- "Show me 4.5+ rated products"
- "Highly rated items"

**By Discount:**
- "Products with 50% discount"
- "Best deals (40%+ off)"

**By Description:**
- "Show me slim fit jeans"
- "Relaxed fit products"

## Dataset Information

The dataset contains:
- **Total Records**: ~52,000 products
- **Columns**: brand_name, pants_description, price, MRP, discount_percent, ratings, number_of_ratings
- **Data Source**: Myntra sales data

## Key Implementation Details

### Data Handler (`data_handler.py`)
- Loads CSV data efficiently into pandas DataFrame
- Provides exact search, partial search, and numeric range filtering
- Formats results in readable, structured output

### LangGraph Agent (`agent.py`)
- Uses OpenAI's GPT-3.5-turbo for understanding user queries
- Implements 6 specialized tools for different search types
- Maintains conversation state and provides contextual responses

### Streamlit App (`app.py`)
- Beautiful, responsive UI with custom CSS
- Real-time search results
- Chat history tracking (last 10 queries)
- Smart result display with suggestions for partial matches

## No Hallucination Policy

The agent:
- ✅ Returns only exact data from the CSV
- ✅ Provides helpful suggestions when no exact match found
- ✅ Uses temperature=0 for precise, deterministic responses
- ✅ Never invents data or products
- ✅ Always indicates when data is not found

## Troubleshooting

**ImportError for langgraph/langchain?**
```bash
pip install --upgrade langchain langgraph langchain-openai
```

**API Key Issues?**
- Verify `key.py` contains a valid OpenAI API key
- Check your OpenAI account has sufficient credits

**CSV Not Loading?**
- Ensure `myntra_sales.csv` is in the same directory as the script
- Check file permissions and disk space

## Technical Stack

- **LangGraph**: Agent orchestration and workflow
- **LangChain**: LLM integration and tool management
- **OpenAI GPT-3.5**: Natural language understanding
- **Streamlit**: Web UI framework
- **Pandas**: Data manipulation and search
- **Python 3.8+**: Runtime

## License

This project is created for Myntra Sales Data Intelligence.

---

**Ready to search?** Run `streamlit run app.py` to get started! 🚀
