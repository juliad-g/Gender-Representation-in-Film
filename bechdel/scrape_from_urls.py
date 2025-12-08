#!/usr/bin/env python3
"""
SCHRITT 2: Scrape alle Filme aus film_urls.txt
Basiert auf bechdel_scraper_old.py, aber für mehrere Filme
Speichert in bechdel/ Ordner
"""

import requests
from bs4 import BeautifulSoup
import csv
import re
import time
from pathlib import Path
from collections import defaultdict
from datetime import datetime
from textblob import TextBlob

class BechdelBatchScraper:
    def __init__(self):
        # Output in bechdel/ Ordner
        self.output_dir = Path(".")  # Wir sind schon in bechdel/
        
        self.all_comments = []
        self.user_counts = defaultdict(int)
        self.movies_processed = 0
        self.movies_failed = 0
    
    def fetch_page(self, url, timeout=30):
        """Lädt eine Webseite mit Retry-Logik"""
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
                response = requests.get(url, headers=headers, timeout=timeout)
                response.raise_for_status()
                time.sleep(2)  # Höflich zum Server
                return response.text
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    print(f" ⏱️  Timeout, Versuch {attempt + 2}...", end="")
                    time.sleep(5)
                else:
                    return None
            except Exception as e:
                if attempt < max_retries - 1:
                    time.sleep(3)
                else:
                    return None
        return None
    
    def clean_username(self, name_raw):
        """
        Bereinigt Username
        'Sarahdisagreed with the rating and said:' -> 'Sarah'
        """
        # Entferne Suffixe
        patterns = [
            r'^(.+?)(agreed with the rating and said:?|disagreed with the rating and said:?|said:?|added:?).*$',
        ]
        
        for pattern in patterns:
            match = re.match(pattern, name_raw, re.I)
            if match:
                return match.group(1).strip()
        
        return name_raw.strip()
    
    def extract_pass_fail(self, soup):
        """Erkennt Pass/Fail Status"""
        for elem in soup.find_all(['div', 'span', 'p']):
            text = elem.get_text().lower()
            if '3 of 3' in text or 'rating: 3' in text:
                return "Pass"
            elif 'rating: 2' in text:
                return "Fail (2/3)"
            elif 'rating: 1' in text:
                return "Fail (1/3)"
            elif 'rating: 0' in text:
                return "Fail (0/3)"
        return "Unknown"
    
    def extract_year_from_title(self, title):
        """Extrahiert Jahr aus Filmtitel"""
        match = re.search(r'\((\d{4})\)', title)
        if match:
            return match.group(1)
        return "Unknown"
    
    def extract_year_from_date(self, date_string):
        """Extrahiert Jahr aus Datum"""
        if not date_string or date_string == "Date not found":
            return "Unknown"
        
        match = re.search(r'\b(20\d{2})\b', date_string)
        if match:
            return match.group(0)
        return "Unknown"
    
    def semantic_analysis(self, text):
        """Sentiment-Analyse wie im alten Script"""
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
        except:
            return {
                'sentiment_polarity': None,
                'sentiment_subjectivity': None,
                'sentiment_category': None,
                'word_count': len(text.split())
            }
    
    def scrape_movie(self, url):
        """Scraped einen Film"""
        html = self.fetch_page(url)
        if not html:
            print(" ❌ Fehler beim Laden")
            self.movies_failed += 1
            return 0
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Film-ID aus URL
        match = re.search(r'/view/(\d+)', url)
        movie_id = match.group(1) if match else "unknown"
        
        # Titel
        title_elem = soup.find('h1') or soup.find('title')
        movie_title = title_elem.get_text(strip=True) if title_elem else f"Film {movie_id}"
        
        # Pass/Fail
        pass_fail = self.extract_pass_fail(soup)
        
        # Jahr aus Titel
        movie_year = self.extract_year_from_title(movie_title)
        
        # Kommentare suchen (wie im alten Script)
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
                break
        
        comment_count = 0
        
        for comment_elem in comments:
            try:
                # Name (wie im alten Script)
                name_elem = (
                    comment_elem.find(class_=re.compile(r'(author|user|name|by)', re.I)) or
                    comment_elem.find('cite') or
                    comment_elem.find(class_='comment-author') or
                    comment_elem.find('strong')
                )
                name_raw = name_elem.get_text(strip=True) if name_elem else "Anonymous"
                
                # Datum (wie im alten Script)
                date_elem = (
                    comment_elem.find(class_=re.compile(r'(date|time|posted)', re.I)) or
                    comment_elem.find('time')
                )
                
                if date_elem:
                    if date_elem.has_attr('datetime'):
                        date_string = date_elem['datetime']
                    else:
                        date_string = date_elem.get_text(strip=True)
                else:
                    date_string = "Date not found"
                
                # Kommentar-Text (wie im alten Script)
                content_elem = (
                    comment_elem.find(class_=re.compile(r'(content|text|body|comment-text)', re.I)) or
                    comment_elem.find('p')
                )
                
                if content_elem:
                    comment_text = content_elem.get_text(strip=True)
                else:
                    comment_text = comment_elem.get_text(strip=True)
                
                if not comment_text or len(comment_text) < 5:
                    continue
                
                # Username bereinigen
                username = self.clean_username(name_raw)
                
                # Jahr aus Datum
                comment_year = self.extract_year_from_date(date_string)
                
                # User count
                self.user_counts[username] += 1
                
                # Sentiment-Analyse
                analysis = self.semantic_analysis(comment_text)
                
                # Speichere (wie im alten Script + neue Felder)
                self.all_comments.append({
                    'movie': movie_title,
                    'movie_id': movie_id,
                    'movie_year': movie_year,
                    'pass_fail': pass_fail,
                    'index': comment_count + 1,
                    'name': username,
                    'user_total_comments': self.user_counts[username],
                    'date': date_string,
                    'comment_year': comment_year,
                    'comment_text': comment_text,
                    'word_count': analysis['word_count'],
                    'sentiment_polarity': analysis['sentiment_polarity'],
                    'sentiment_subjectivity': analysis['sentiment_subjectivity'],
                    'sentiment_category': analysis['sentiment_category']
                })
                
                comment_count += 1
                
            except Exception as e:
                continue
        
        self.movies_processed += 1
        print(f" ✓ {comment_count} Kommentare")
        return comment_count
    
    def save_data(self):
        """Speichert alle Daten in bechdel/"""
        if not self.all_comments:
            print("\n❌ Keine Daten zum Speichern!")
            return
        
        print(f"\n{'='*70}")
        print("💾 SPEICHERE DATEN")
        print(f"{'='*70}")
        
        # 1. Haupt-CSV (wie altes Script, aber mit neuen Feldern)
        main_file = self.output_dir / "bechdel_comments_analysis.csv"
        
        fieldnames = [
            'movie',
            'movie_id',
            'movie_year',
            'pass_fail',
            'index',
            'name',
            'user_total_comments',
            'date',
            'comment_year',
            'comment_text',
            'word_count',
            'sentiment_polarity',
            'sentiment_subjectivity',
            'sentiment_category'
        ]
        
        with open(main_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.all_comments)
        
        print(f"✓ Haupt-CSV: {main_file}")
        
        # 2. Nach Jahren gruppiert
        years = sorted(set(c['movie_year'] for c in self.all_comments if c['movie_year'] != 'Unknown'))
        for year in years:
            year_data = [c for c in self.all_comments if c['movie_year'] == year]
            if year_data:
                year_file = self.output_dir / f"comments_{year}.csv"
                with open(year_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(year_data)
                print(f"✓ Jahr {year}: {year_file} ({len(year_data)} Kommentare)")
        
        # 3. User-Statistik
        stats_file = self.output_dir / "user_statistics.csv"
        sorted_users = sorted(self.user_counts.items(), key=lambda x: x[1], reverse=True)
        
        with open(stats_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Username', 'Total_Comments'])
            writer.writerows(sorted_users)
        
        print(f"✓ User-Statistik: {stats_file}")
        
        # 4. Summary (wie altes Script)
        summary_file = self.output_dir / "bechdel_comments_analysis_summary.txt"
        
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("BECHDEL TEST COMMENTS - SEMANTIC ANALYSIS SUMMARY\n")
            f.write("="*60 + "\n\n")
            
            f.write(f"Total Comments Analyzed: {len(self.all_comments)}\n")
            f.write(f"Date of Analysis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Movies Processed: {self.movies_processed}\n")
            f.write(f"Movies Failed: {self.movies_failed}\n")
            f.write(f"Unique Users: {len(self.user_counts)}\n\n")
            
            # Nach Jahren
            f.write("COMMENTS BY YEAR:\n")
            f.write("-"*40 + "\n")
            year_counts = defaultdict(int)
            for c in self.all_comments:
                year_counts[c['movie_year']] += 1
            for year in sorted(year_counts.keys()):
                f.write(f"  {year}: {year_counts[year]}\n")
            
            # Pass/Fail
            f.write("\nPASS/FAIL DISTRIBUTION:\n")
            f.write("-"*40 + "\n")
            pf_counts = defaultdict(int)
            for c in self.all_comments:
                pf_counts[c['pass_fail']] += 1
            for pf in sorted(pf_counts.keys()):
                f.write(f"  {pf}: {pf_counts[pf]}\n")
            
            # Sentiment
            f.write("\nSENTIMENT DISTRIBUTION:\n")
            f.write("-"*40 + "\n")
            sentiment_counts = defaultdict(int)
            for c in self.all_comments:
                if c['sentiment_category']:
                    sentiment_counts[c['sentiment_category']] += 1
            for sent in ['Positive', 'Neutral', 'Negative']:
                count = sentiment_counts.get(sent, 0)
                percentage = (count / len(self.all_comments)) * 100 if self.all_comments else 0
                f.write(f"  {sent}: {count} ({percentage:.1f}%)\n")
            
            # Avg Stats
            polarities = [c['sentiment_polarity'] for c in self.all_comments if c['sentiment_polarity'] is not None]
            subjectivities = [c['sentiment_subjectivity'] for c in self.all_comments if c['sentiment_subjectivity'] is not None]
            word_counts = [c['word_count'] for c in self.all_comments]
            
            if polarities:
                f.write("\nAVERAGE STATISTICS:\n")
                f.write("-"*40 + "\n")
                f.write(f"  Average Polarity: {sum(polarities)/len(polarities):.3f}\n")
                f.write(f"  Average Subjectivity: {sum(subjectivities)/len(subjectivities):.3f}\n")
                f.write(f"  Average Word Count: {sum(word_counts)/len(word_counts):.1f}\n")
            
            # Top Users
            f.write("\nTOP 20 USERS:\n")
            f.write("-"*40 + "\n")
            for rank, (user, count) in enumerate(sorted_users[:20], 1):
                f.write(f"  {rank:2d}. {user:25s} {count:4d}\n")
            
            f.write("\n" + "="*60 + "\n")
        
        print(f"✓ Summary: {summary_file}")
    
    def run(self):
        """Hauptprogramm"""
        print("="*70)
        print("SCHRITT 2: Scrape Filme aus film_urls.txt")
        print("="*70)
        
        # Prüfe film_urls.txt
        urls_file = Path("film_urls.txt")
        
        if not urls_file.exists():
            print("\n❌ film_urls.txt nicht gefunden!")
            print("\n💡 Führe zuerst aus:")
            print("  python extract_movie_urls.py")
            return
        
        # Lese URLs
        with open(urls_file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        if not urls:
            print("\n❌ Keine URLs in film_urls.txt!")
            return
        
        print(f"\n📋 Gefunden: {len(urls)} Film-URLs")
        print(f"⏱️  Geschätzte Dauer: {len(urls) * 3 / 60:.0f} Minuten")
        
        input("\n👉 Enter drücken zum Starten (oder Ctrl+C zum Abbrechen)...")
        
        # Scrape alle Filme
        print(f"\n{'='*70}")
        print("🚀 STARTE SCRAPING")
        print(f"{'='*70}\n")
        
        for idx, url in enumerate(urls, 1):
            print(f"[{idx}/{len(urls)}] {url[:60]:60s}", end="")
            self.scrape_movie(url)
        
        # Speichere
        self.save_data()
        
        # Fertig
        print(f"\n{'='*70}")
        print("🎉 FERTIG!")
        print(f"{'='*70}")
        print(f"\n✓ Filme verarbeitet: {self.movies_processed}")
        print(f"✓ Filme fehlgeschlagen: {self.movies_failed}")
        print(f"✓ Kommentare gesammelt: {len(self.all_comments)}")
        print(f"✓ Unique Users: {len(self.user_counts)}")
        
        print(f"\n📁 Alle Dateien in: {self.output_dir.absolute()}/")
        print(f"\n📄 Generierte Dateien:")
        print(f"  • bechdel_comments_analysis.csv")
        print(f"  • comments_2022.csv, comments_2023.csv, etc.")
        print(f"  • user_statistics.csv")
        print(f"  • bechdel_comments_analysis_summary.txt")


def main():
    scraper = BechdelBatchScraper()
    scraper.run()


if __name__ == "__main__":
    main()
