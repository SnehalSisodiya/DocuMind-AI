"""
Sample Python code to demonstrate DocuMind AI capabilities
This is a simple web scraper example with classes and functions
"""

import requests
from typing import List, Dict, Optional
from datetime import datetime


class WebScraper:
    """
    A web scraper that fetches and processes web content
    """
    
    def __init__(self, base_url: str, timeout: int = 30):
        """
        Initialize the web scraper
        
        Args:
            base_url: The base URL for scraping
            timeout: Request timeout in seconds
        """
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.cache = {}
    
    def fetch_page(self, endpoint: str) -> Optional[str]:
        """
        Fetch a web page and return its content
        
        Args:
            endpoint: The endpoint to fetch
            
        Returns:
            Page content as string or None if failed
        """
        try:
            url = f"{self.base_url}/{endpoint}"
            
            # Check cache first
            if url in self.cache:
                return self.cache[url]
            
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            content = response.text
            self.cache[url] = content
            
            return content
        except requests.RequestException as e:
            print(f"Error fetching {endpoint}: {e}")
            return None
    
    def extract_links(self, content: str) -> List[str]:
        """
        Extract all links from HTML content
        
        Args:
            content: HTML content as string
            
        Returns:
            List of extracted URLs
        """
        links = []
        
        if not content:
            return links
        
        # Simple regex-based extraction (in real app, use BeautifulSoup)
        import re
        pattern = r'href=[\'"]?([^\'" >]+)'
        matches = re.findall(pattern, content)
        
        for match in matches:
            if match.startswith('http'):
                links.append(match)
        
        return links
    
    def clear_cache(self):
        """Clear the internal cache"""
        self.cache.clear()


class DataProcessor:
    """Process and analyze scraped data"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Raw text input
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        cleaned = " ".join(text.split())
        
        # Remove special characters
        cleaned = cleaned.strip()
        
        return cleaned
    
    @staticmethod
    def count_words(text: str) -> int:
        """
        Count words in text
        
        Args:
            text: Input text
            
        Returns:
            Word count
        """
        if not text:
            return 0
        
        words = text.split()
        return len(words)
    
    def analyze_content(self, content: str) -> Dict[str, any]:
        """
        Perform comprehensive content analysis
        
        Args:
            content: Content to analyze
            
        Returns:
            Analysis results as dictionary
        """
        cleaned = self.clean_text(content)
        word_count = self.count_words(cleaned)
        
        analysis = {
            'word_count': word_count,
            'character_count': len(cleaned),
            'timestamp': datetime.now().isoformat(),
            'has_content': word_count > 0
        }
        
        return analysis


def scrape_website(url: str, max_pages: int = 5) -> List[Dict]:
    """
    Main function to scrape a website
    
    Args:
        url: Website URL to scrape
        max_pages: Maximum number of pages to scrape
        
    Returns:
        List of scraped page data
    """
    scraper = WebScraper(url)
    processor = DataProcessor()
    results = []
    
    for i in range(max_pages):
        endpoint = f"page/{i}"
        content = scraper.fetch_page(endpoint)
        
        if content:
            # Extract links
            links = scraper.extract_links(content)
            
            # Analyze content
            analysis = processor.analyze_content(content)
            
            results.append({
                'page': i,
                'links': links,
                'analysis': analysis
            })
        else:
            break
    
    return results


def main():
    """Main execution function"""
    print("Starting web scraper...")
    
    # Scrape example website
    results = scrape_website("https://example.com", max_pages=3)
    
    # Print results
    for result in results:
        print(f"Page {result['page']}: Found {len(result['links'])} links")
        print(f"Analysis: {result['analysis']}")
    
    print("Scraping complete!")


if __name__ == "__main__":
    main()
