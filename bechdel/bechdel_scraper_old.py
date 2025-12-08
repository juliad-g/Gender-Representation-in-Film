#!/usr/bin/env python3
"""
Bechdel Test Website Comment Scraper
Extracts comments from movie pages and performs semantic analysis
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import re
from textblob import TextBlob
import sys
import time
import os
from pathlib import Path

class BechdelCommentScraper:
    def __init__(self, url):
        self.url = url
        self.comments_data = []
        self.base_url = "https://bechdeltest.com"
        # Create bechdel directory if it doesn't exist
        self.output_dir = Path("bechdel")
        self.output_dir.mkdir(exist_ok=True)
    
    def fetch_page(self, url):
        """Fetch webpage content"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def parse_comments(self, html_content, movie_title="Unknown Movie"):
        """Parse comments from a movie page"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Look for comment sections - try multiple selectors
        # Common patterns for comments on movie sites
        comment_selectors = [
            ('div', {'class': 'element-information'}),
            ('div', {'class': 'comment'}),
            ('div', {'class': 'review'}),
            ('li', {'class': 'comment'}),
            ('article', {'class': 'comment'}),
        ]
        
        comments = []
        for tag, attrs in comment_selectors:
            found = soup.find_all(tag, attrs)
            if found:
                comments = found
                print(f"Found {len(comments)} comments using {tag} with {attrs}")
                break
        
        if not comments:
            # Try to find any divs or sections that might contain comments
            print("No comments found with standard selectors. Searching for comment patterns...")
            # Look for text that says "comment" or "review"
            all_divs = soup.find_all(['div', 'section', 'article'])
            for div in all_divs:
                div_class = div.get('class', [])
                div_id = div.get('id', '')
                if any('comment' in str(c).lower() for c in div_class) or 'comment' in str(div_id).lower():
                    comments.append(div)
        
        if not comments:
            print(f"\n⚠️  No comments found on this page")
            print("This might be because:")
            print("  1. The page doesn't have comments yet")
            print("  2. Comments use a different HTML structure")
            print("  3. Comments are loaded dynamically with JavaScript")
            return []
        
        # Parse each comment
        for idx, comment_elem in enumerate(comments, 1):
            try:
                comment_data = {
                    'movie': movie_title,
                    'index': idx,
                    'name': self._extract_name(comment_elem),
                    'date': self._extract_date(comment_elem),
                    'comment_text': self._extract_comment_text(comment_elem),
                }
                
                # Perform semantic analysis
                if comment_data['comment_text']:
                    analysis = self.semantic_analysis(comment_data['comment_text'])
                    comment_data.update(analysis)
                    self.comments_data.append(comment_data)
                    print(f"  ✓ Parsed comment {idx} by {comment_data['name']}")
                else:
                    print(f"  ⚠️  Comment {idx} has no text content")
                
            except Exception as e:
                print(f"  ✗ Error parsing comment {idx}: {e}")
                continue
        
        return self.comments_data
    
    def _extract_name(self, element):
        """Extract commenter name"""
        # Try common name patterns
        name_elem = (
            element.find(class_=re.compile(r'(author|user|name|by)', re.I)) or
            element.find('cite') or
            element.find(class_='comment-author') or
            element.find('strong')
        )
        
        if name_elem:
            return name_elem.get_text(strip=True)
        
        return "Anonymous"
    
    def _extract_date(self, element):
        """Extract comment date"""
        # Try to find date elements
        date_elem = (
            element.find(class_=re.compile(r'(date|time|posted)', re.I)) or
            element.find('time')
        )
        
        if date_elem:
            # Check for datetime attribute first
            if date_elem.has_attr('datetime'):
                return date_elem['datetime']
            return date_elem.get_text(strip=True)
        
        # Try to find date patterns in text
        text = element.get_text()
        date_patterns = [
            r'\d{4}-\d{2}-\d{2}',  # 2024-01-15
            r'\d{1,2}/\d{1,2}/\d{2,4}',  # 1/15/2024
            r'\w+ \d{1,2},? \d{4}',  # January 15, 2024
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group()
        
        return "Date not found"
    
    def _extract_comment_text(self, element):
        """Extract the actual comment text"""
        # Try to find the comment body/content
        content_elem = (
            element.find(class_=re.compile(r'(content|text|body|comment-text)', re.I)) or
            element.find('p')
        )
        
        if content_elem:
            return content_elem.get_text(strip=True)
        
        # If no specific content element, get all text
        return element.get_text(strip=True)
    
    def semantic_analysis(self, text):
        """Perform semantic analysis on comment text"""
        try:
            blob = TextBlob(text)
            
            polarity = blob.sentiment.polarity
            subjectivity = blob.sentiment.subjectivity
            
            if polarity > 0.1:
                sentiment = "Positive"
            elif polarity < -0.1:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"
            
            return {
                'sentiment_polarity': round(polarity, 3),
                'sentiment_subjectivity': round(subjectivity, 3),
                'sentiment_category': sentiment,
                'word_count': len(text.split())
            }
        except Exception as e:
            print(f"Error in semantic analysis: {e}")
            return {
                'sentiment_polarity': None,
                'sentiment_subjectivity': None,
                'sentiment_category': None,
                'word_count': 0
            }
    
    def save_to_csv(self, filename='bechdel_comments_analysis.csv'):
        """Save data to CSV in the bechdel directory"""
        if not self.comments_data:
            print("No data to save!")
            return
        
        # Create full path in bechdel directory
        filepath = self.output_dir / filename
        
        fieldnames = [
            'movie',
            'index',
            'name',
            'date',
            'comment_text',
            'word_count',
            'sentiment_polarity',
            'sentiment_subjectivity',
            'sentiment_category'
        ]
        
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.comments_data)
        
        print(f"\n✓ Data saved to {filepath}")
        print(f"  Total comments: {len(self.comments_data)}")
        
        summary_filename = filename.replace('.csv', '_summary.txt')
        self._create_summary(summary_filename)
    
    def _create_summary(self, filename):
        """Create summary report in the bechdel directory"""
        if not self.comments_data:
            return
        
        # Create full path in bechdel directory
        filepath = self.output_dir / filename
        
        sentiments = [item['sentiment_category'] for item in self.comments_data]
        polarities = [item['sentiment_polarity'] for item in self.comments_data if item['sentiment_polarity'] is not None]
        subjectivities = [item['sentiment_subjectivity'] for item in self.comments_data if item['sentiment_subjectivity'] is not None]
        word_counts = [item['word_count'] for item in self.comments_data]
        
        sentiment_counts = {}
        for sentiment in sentiments:
            sentiment_counts[sentiment] = sentiment_counts.get(sentiment, 0) + 1
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("BECHDEL TEST COMMENTS - SEMANTIC ANALYSIS SUMMARY\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Total Comments Analyzed: {len(self.comments_data)}\n")
            f.write(f"Date of Analysis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Source URL: {self.url}\n\n")
            
            if sentiment_counts:
                f.write("SENTIMENT DISTRIBUTION:\n")
                f.write("-" * 40 + "\n")
                for sentiment in ['Positive', 'Neutral', 'Negative']:
                    count = sentiment_counts.get(sentiment, 0)
                    percentage = (count / len(sentiments)) * 100 if sentiments else 0
                    f.write(f"  {sentiment}: {count} ({percentage:.1f}%)\n")
                f.write("\n")
            
            if polarities:
                f.write("AVERAGE STATISTICS:\n")
                f.write("-" * 40 + "\n")
                f.write(f"  Average Polarity: {sum(polarities)/len(polarities):.3f}\n")
                f.write(f"  Average Subjectivity: {sum(subjectivities)/len(subjectivities):.3f}\n")
                f.write(f"  Average Word Count: {sum(word_counts)/len(word_counts):.1f}\n")
                f.write("\n")
            
            f.write("=" * 60 + "\n")
        
        print(f"✓ Summary saved to {filepath}")
    
    def run(self, csv_filename='bechdel_comments_analysis.csv'):
        """Main execution method"""
        print("=" * 60)
        print("BECHDEL TEST COMMENT SCRAPER & SEMANTIC ANALYZER")
        print("=" * 60)
        print()
        print(f"Output directory: {self.output_dir.absolute()}")
        print(f"Fetching: {self.url}")
        print("-" * 60)
        
        html_content = self.fetch_page(self.url)
        if not html_content:
            print("Failed to fetch page content.")
            return
        
        # Try to extract movie title from page
        soup = BeautifulSoup(html_content, 'html.parser')
        title_elem = soup.find('h1') or soup.find('title')
        movie_title = title_elem.get_text(strip=True) if title_elem else "Unknown Movie"
        
        print(f"Movie: {movie_title}\n")
        
        self.parse_comments(html_content, movie_title)
        
        if self.comments_data:
            self.save_to_csv(csv_filename)
            print("\n✓ Process completed successfully!")
        else:
            print("\n⚠️  No comments were found or parsed.")
            print("\nTips:")
            print("  • Make sure you're using a specific movie page URL (e.g., https://bechdeltest.com/view/1234)")
            print("  • The main page doesn't have comments - you need individual movie pages")
            print("  • You can save an HTML file from a movie page and run: python script.py file.html")


def main():
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        # Default to a sample movie page (you'll need to change this)
        url = "https://bechdeltest.com"
        print("⚠️  No URL provided. Using default URL.")
        print("Usage: python bechdel_scraper.py <movie_page_url>")
        print("Example: python bechdel_scraper.py https://bechdeltest.com/view/1234\n")
    
    scraper = BechdelCommentScraper(url)
    scraper.run()


if __name__ == "__main__":
    main()