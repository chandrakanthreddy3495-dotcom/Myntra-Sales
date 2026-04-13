import pandas as pd
from difflib import SequenceMatcher
from typing import List, Dict, Any

class DataHandler:
    """Handle myntra sales data and provide search functionality"""
    
    def __init__(self, csv_path: str):
        try:
            self.df = pd.read_csv(csv_path)
            self.columns = self.df.columns.tolist()
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {csv_path}")
        except Exception as e:
            raise Exception(f"Error loading CSV file {csv_path}: {str(e)}")
    
    def exact_search(self, query: str, search_field: str = None) -> pd.DataFrame:
        """
        Perform exact search in the dataset
        
        Args:
            query: Search term
            search_field: Specific column to search in (optional)
        
        Returns:
            DataFrame with matching records
        """
        if not query or not query.strip():
            return pd.DataFrame()
        
        query = query.strip().lower()
        
        if search_field:
            if search_field not in self.columns:
                return pd.DataFrame()
            mask = self.df[search_field].astype(str).str.lower() == query
            return self.df[mask]
        
        # Search all text columns
        mask = False
        for col in self.columns:
            if self.df[col].dtype == 'object':
                mask |= self.df[col].astype(str).str.lower() == query
        
        return self.df[mask]
    
    def partial_search(self, query: str, search_field: str = None) -> pd.DataFrame:
        """
        Perform partial/fuzzy search in the dataset
        
        Args:
            query: Search term
            search_field: Specific column to search in (optional)
        
        Returns:
            DataFrame with matching records
        """
        if not query or not query.strip():
            return pd.DataFrame()
        
        query = query.strip().lower()
        
        if search_field:
            if search_field not in self.columns:
                return pd.DataFrame()
            mask = self.df[search_field].astype(str).str.lower().str.contains(query, regex=False, na=False)
            return self.df[mask].head(10)
        
        # Search all text columns
        mask = False
        for col in self.columns:
            if self.df[col].dtype == 'object':
                mask |= self.df[col].astype(str).str.lower().str.contains(query, regex=False, na=False)
        
        return self.df[mask].head(10)
    
    def numeric_search(self, column: str, operator: str, value: float) -> pd.DataFrame:
        """
        Perform numeric comparison search
        
        Args:
            column: Column name to search
            operator: '>', '<', '>=', '<=', '=='
            value: Numeric value to compare
        
        Returns:
            DataFrame with matching records
        """
        if column not in self.columns:
            return pd.DataFrame()
        
        try:
            if operator == '>':
                return self.df[self.df[column] > value].head(10)
            elif operator == '<':
                return self.df[self.df[column] < value].head(10)
            elif operator == '>=':
                return self.df[self.df[column] >= value].head(10)
            elif operator == '<=':
                return self.df[self.df[column] <= value].head(10)
            elif operator == '==':
                return self.df[self.df[column] == value].head(10)
        except (ValueError, TypeError, KeyError):
            return pd.DataFrame()
    
    def get_records_by_brand(self, brand: str) -> pd.DataFrame:
        """Get all records for a specific brand"""
        brand = brand.strip().lower()
        mask = self.df['brand_name'].astype(str).str.lower() == brand
        return self.df[mask]
    
    def get_columns_info(self) -> Dict[str, Any]:
        """Get information about dataset columns"""
        return {
            'columns': self.columns,
            'total_records': len(self.df),
            'brands': self.df['brand_name'].unique().tolist()
        }
    
    def format_results(self, df: pd.DataFrame) -> str:
        """Format DataFrame results as readable string - compact format"""
        if df.empty:
            return "No records found with those details."
        
        result = f"Found {len(df)} record(s):\n"
        for idx, row in df.iterrows():
            result += self._format_row(row)
        
        return result
    
    def _format_row(self, row) -> str:
        """Format a single row - compact format"""
        text = ""
        for col, value in row.items():
            if pd.notna(value):
                # Handle NaN and infinity values
                try:
                    if isinstance(value, float):
                        if value == float('inf') or value == float('-inf'):
                            text += f"{col}: N/A | "
                        else:
                            text += f"{col}: {value} | "
                    else:
                        text += f"{col}: {value} | "
                except:
                    text += f"{col}: {str(value)} | "
        return text.rstrip(" | ") + "\n"
    
    def get_similar_records(self, df: pd.DataFrame, limit: int = 3) -> str:
        """Get similar records if exact match not found"""
        if df.empty:
            return ""
        
        result = "\nBut here are similar records that match your search:\n"
        for idx, row in df.head(limit).iterrows():
            result += f"\n{self._format_row(row)}\n"
        
        return result
