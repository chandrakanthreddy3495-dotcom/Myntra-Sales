# 🛍️ MYNTRA SALES AGENT - QUICK START GUIDE

Your AI agent is ready to use! Here are 3 ways to run it:

## 1️⃣ **Streamlit Web App** (Recommended)

```bash
streamlit run app.py
```

Or double-click: `run_app.bat`

**Features:**
- Beautiful web interface with search bar
- "OUR MYNTRA SALES AGENT" black-on-white header
- Search icon integrated in search bar
- Left sidebar showing last 10 chat history
- Instant results below search bar
- Click previous searches to rerun them

**Access:** Open browser to `http://localhost:8501`

---

## 2️⃣ **Interactive Mode**

```bash
python main.py
```

Type queries and get instant responses right in the terminal.

**Commands:**
- Type your question and hit Enter
- Type `help` for examples
- Type `quit` or `exit` to close

**Example:**
```
🔍 Your search: Show me WROGN products
```

---

## 3️⃣ **Single Query**

```bash
python main.py "Show all Levis jeans"
```

Pass your query as a command-line argument for a one-off search.

---

## 💡 Example Queries

Try these searches:

### **By Brand:**
- `Show WROGN products`
- `What do you have from Levis?`
- `Bene Kleed jeans`

### **By Price:**
- `Products under 1000`
- `Items between 1500 and 2000`
- `Anything under 1200`

### **By Rating:**
- `Show highly rated products (4.5+)`
- `Items with 4.0+ rating`
- `Best reviewed jeans`

### **By Discount:**
- `Products with 50% discount`
- `Show items on sale (40%+ off)`
- `Good deals today`

### **By Style:**
- `Slim fit jeans`
- `Relaxed fit products`
- `Loose fit options`

### **General:**
- `How many products do you have?`
- `What brands are available?`
- `What columns do you track?`

---

## ⚙️ Technical Details

**Architecture:**
- **Backend:** LangChain + OpenAI GPT-3.5-turbo
- **Data:** Pandas-based CSV search (52,000+ products)
- **Frontend:** Streamlit
- **API:** OpenAI (key in `key.py`)

**Dataset:**
- 52,000+ Myntra jeans/pants products
- Columns: brand, description, price, MRP, discount%, ratings, # of ratings

**Key Features:**
✅ Zero hallucination - exact data only
✅ Smart suggestions for partial matches  
✅ 6 specialized search tools
✅ Fast pandas-based filtering
✅ Conversation memory (last 10 chats)

---

## 🔧 Troubleshooting

**Port 8501 already in use?**
```bash
streamlit run app.py --server.port 8502
```

**Missing dependencies?**
```bash
pip install -r requirements.txt
```

**API rate limit?**
- Wait a minute and try again
- Check your OpenAI account for usage

**Data not loading?**
- Ensure `myntra_sales.csv` is in the same folder
- Check file permissions

---

## 📁 Project Structure

```
Langgraph/
├── app.py                  # Streamlit web interface
├── main.py                 # CLI & interactive mode
├── agent_simple.py         # AI agent logic (optimized)
├── data_handler.py         # CSV search & filtering
├── key.py                  # OpenAI API key
├── myntra_sales.csv        # Dataset
├── requirements.txt        # Python dependencies
├── run_app.bat             # Windows launcher
├── test_agent.py           # Test suite
├── README.md               # Full documentation
└── QUICKSTART.md           # This file
```

---

## 🚀 Ready to Start?

**Pick your method:**
1. **Web App:** `streamlit run app.py` → Open browser
2. **Interactive:** `python main.py` → Type queries
3. **One-off:** `python main.py "your query"` → Get result

**Need help?** Run interactive mode and type `help` for examples.

Enjoy exploring Myntra sales data! 🎉
