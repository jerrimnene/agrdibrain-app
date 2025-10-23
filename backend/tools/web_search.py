#!/usr/bin/env python3
"""
Web search and content extraction for AgriBrain
Fetches and cites web sources like Open Evidence with trusted Zimbabwe sources
"""

import requests
from bs4 import BeautifulSoup
try:
    from ddgs import DDGS
except ImportError:
    from duckduckgo_search import DDGS
import time
from urllib.parse import urlparse
import json
from pathlib import Path

class WebSearchTool:
    """Search web and extract content with citations prioritizing trusted Zimbabwe sources"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        
        # Load trusted domains
        config_path = Path(__file__).parent.parent / 'config' / 'trusted_domains.json'
        try:
            with open(config_path) as f:
                config = json.load(f)
                self.trusted_domains = config.get('trusted_domains', [])
                print(f"✅ Loaded {len(self.trusted_domains)} trusted Zimbabwe agriculture domains")
        except Exception as e:
            print(f"⚠️ Could not load trusted domains: {e}")
            self.trusted_domains = []
    
    def search(self, query: str, max_results: int = 3, trusted_only: bool = False):
        """
        Search the web using DuckDuckGo
        Returns list of results with title, url, snippet
        """
        try:
            # Add Zimbabwe context to search
            search_query = f"{query} Zimbabwe agriculture site:.zw OR site:.org"
            results = []
            
            print(f"🔍 Searching: {search_query}")
            
            with DDGS() as ddgs:
                for r in ddgs.text(search_query, max_results=max_results * 2):  # Get extra in case we filter
                    url = r.get('href', '') or r.get('link', '')
                    if not url:
                        continue
                    
                    domain_found = urlparse(url).netloc
                    
                    # Filter to trusted if requested
                    if trusted_only and self.trusted_domains:
                        if not any(trusted in domain_found for trusted in self.trusted_domains):
                            continue
                    
                    results.append({
                        'title': r.get('title', 'Untitled'),
                        'url': url,
                        'snippet': r.get('body', '') or r.get('description', ''),
                        'domain': domain_found
                    })
                    
                    if len(results) >= max_results:
                        break
            
            print(f"✅ Found {len(results)} web results")
            return results
            
        except Exception as e:
            print(f"⚠️ Search error: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def extract_content(self, url: str, max_chars: int = 3000):
        """
        Extract main content from a URL
        Returns cleaned text and metadata
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "aside"]):
                script.decompose()
            
            # Get text from main content areas
            main_content = soup.find('main') or soup.find('article') or soup.find('body')
            
            if main_content:
                text = main_content.get_text(separator=' ', strip=True)
            else:
                text = soup.get_text(separator=' ', strip=True)
            
            # Clean up text
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            text = ' '.join(lines)
            
            # Limit size
            if len(text) > max_chars:
                text = text[:max_chars] + "..."
            
            domain = urlparse(url).netloc
            
            return {
                'text': text,
                'url': url,
                'domain': domain,
                'title': soup.title.string if soup.title else domain
            }
        
        except Exception as e:
            print(f"Error extracting from {url}: {e}")
            return None
    
    def search_and_extract(self, query: str, max_results: int = 3):
        """
        Search and extract content from top results
        Returns list of documents with full text and citations
        """
        search_results = self.search(query, max_results=max_results)
        
        documents = []
        for i, result in enumerate(search_results):
            print(f"📥 Fetching: {result['url']}")
            content = self.extract_content(result['url'])
            
            if content and content['text']:
                documents.append({
                    'citation_number': i + 1,
                    'title': result['title'],
                    'url': result['url'],
                    'domain': content['domain'],
                    'text': content['text'],
                    'snippet': result['snippet']
                })
            
            time.sleep(0.5)  # Be polite
        
        return documents


def test_web_search():
    """Test the web search functionality"""
    tool = WebSearchTool()
    
    query = "maize planting dates Zimbabwe"
    print(f"🔍 Searching for: {query}\n")
    
    docs = tool.search_and_extract(query, max_results=3)
    
    for doc in docs:
        print(f"\n[{doc['citation_number']}] {doc['title']}")
        print(f"    URL: {doc['url']}")
        print(f"    Preview: {doc['text'][:200]}...")


if __name__ == "__main__":
    test_web_search()
