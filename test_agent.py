"""
Test script for Myntra Sales Agent
"""

from agent_simple import run_agent

test_queries = [
    "Show WROGN products",
    "What products from Levis do you have",
    "Products under 1500 rupees",
    "Items with 4.5+ rating",
    "Products with 50% discount",
    "How many products in database"
]

print("=" * 80)
print("MYNTRA SALES AGENT - TEST SUITE".center(80))
print("=" * 80)

for i, query in enumerate(test_queries, 1):
    print(f"\n[Test {i}] Query: {query}")
    print("-" * 80)
    try:
        result = run_agent(query)
        print(result[:500])  # Print first 500 chars
        if len(result) > 500:
            print(f"... (truncated, total {len(result)} chars)")
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
    print("-" * 80)

print("\n✅ All tests completed!")
print("\nTo run the web app: streamlit run app.py")
print("To run interactive mode: python main.py")
