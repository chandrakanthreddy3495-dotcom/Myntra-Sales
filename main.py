"""
Myntra Sales Agent - Main Entry Point
This application provides an AI agent interface to query Myntra sales data
"""

from agent_simple import run_agent
import sys

def main():
    """Run the agent in interactive or CLI mode"""
    
    print("=" * 80)
    print("MYNTRA SALES AGENT".center(80))
    print("=" * 80)
    print("\nWelcome! I can help you find products from our Myntra sales database.")
    print("Ask me about brands, prices, ratings, discounts, and more!\n")
    print("Commands:")
    print("  - Type your query and press Enter")
    print("  - Type 'quit' or 'exit' to close")
    print("  - Type 'help' for available options\n")
    print("=" * 80)
    
    while True:
        try:
            query = input("\n🔍 Your search: ").strip()
            
            if not query:
                continue
            
            if query.lower() in ['quit', 'exit', 'bye']:
                print("\nThank you for using Myntra Sales Agent. Goodbye! 👋")
                break
            
            if query.lower() == 'help':
                print_help()
                continue
            
            print("\n⏳ Searching database...\n")
            result = run_agent(query)
            print("=" * 80)
            print(result)
            print("=" * 80)
            
        except KeyboardInterrupt:
            print("\n\nThank you for using Myntra Sales Agent. Goodbye! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try again with a different query.")

def print_help():
    """Print help information"""
    print("""
    AVAILABLE SEARCH OPTIONS:
    
    1. Search by Brand:
       "Show all products from WROGN"
       "What products do you have from Levis?"
    
    2. Search by Description:
       "Give me slim fit jeans"
       "Show relaxed fit products"
    
    3. Search by Price Range:
       "Products under 1000 rupees"
       "Show items between 1500 and 2000"
    
    4. Search by Rating:
       "Products with 4.5+ rating"
       "Highly rated items (4.0+)"
    
    5. Search by Discount:
       "Products with 50% discount"
       "Show items on sale (30%+ off)"
    
    6. Dataset Info:
       "What brands do you have?"
       "How many products are in your database?"
    """)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # If query provided as argument, run it directly
        query = " ".join(sys.argv[1:])
        print(f"Query: {query}\n")
        result = run_agent(query)
        print(result)
    else:
        # Run interactive mode
        main()
