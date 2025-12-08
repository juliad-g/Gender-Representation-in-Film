#!/usr/bin/env python3
"""
SCHRITT 2: Scrape alle Filme aus movie_urls_by_year.json
"""

import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class MovieScraper:
    def __init__(self):
        self.output_dir = Path("bechdel_data")
        self.output_dir.mkdir(exist_ok=True)
        
        # Statistiken
        self.all_data = []
        self.user_counts = defaultdict(int)
        self.stats_by_year = defaultdict(lambda: {'movies': 0, 'comments': 0})
    
    def fetch_page(self, url):
        """Lädt eine Webseite"""
        try:
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            response = requests.get(url, headers=headers, timeout=20)
            response.raise_for_status()
            time.sleep(1.5)  # Höflich zum Server
            return response.text
        except Exception as e:
            return None
    
    def extract_pass_fail(self, soup):
        """Erkennt Pass/Fail Status"""
        for elem in soup.find_all(['div', 'span', 'p']):
            text = elem.get_text().lower()
            if '3 of 3' in text or 'rating: 3' in text or 'passes all 3' in text:
                return "Pass"
            elif 'rating: 2' in text or 'passes 2' in text:
                return "Fail (2/3)"
            elif 'rating: 1' in text or 'passes 1' in text:
                return "Fail (1/3)"
            elif 'rating: 0' in text or 'passes 0' in text:
                return "Fail (0/3)"
        return "Unknown"
    
    def clean_username(self, comment_text, name_from_html):
        """
        Bereinigt Username
        'John said:' -> 'John'
        'Jane agreed with the rating and said:' -> 'Jane'
        """
        # Entferne häufige Suffixe
        patterns = [
            r'^(.+?)\s+agreed\s+with\s+the\s+rating\s+and\s+said:?',
            r'^(.+?)\s+disagreed\s+with\s+the\s+rating\s+and\s+said:?',
            r'^(.+?)\s+said:?',
            r'^(.+?)\s+added:?',
            r'^(.+?)\s+commented:?',
        ]
        
        for pattern in patterns:
            match = re.match(pattern, name_from_html, re.I)
            if match:
                return match.group(1).strip()
        
        # Bereinige "by Username"
        clean = re.sub(r'^(by|posted by)\s+', '', name_from_html, flags=re.I)
        return clean.strip()
    
    def extract_year_from_date(self, date_string):
        """Extrahiert Jahr aus Datum"""
        if not date_string or date_string == "Date not found":
            return "Unknown"
        
        year_match = re.search(r'\b(20\d{2})\b', date_string)
        if year_match:
            return year_match.group(0)
        return "Unknown"
    
    def scrape_movie(self, movie_info):
        """Scraped einen Film"""
        url = movie_info['url']
        movie_year = movie_info['year']
        
        html = self.fetch_page(url)
        if not html:
            return 0
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Film-Titel
        title_elem = soup.find('h1') or soup.find('title')
        movie_title = title_elem.get_text(strip=True) if title_elem else movie_info['title']
        
        # Pass/Fail
        pass_fail = self.extract_pass_fail(soup)
        
        # Suche Kommentare
        comments = soup.find_all('div', {'class': 'comment'})
        
        if not comments:
            # Alternative Suche
            comments = soup.find_all('div', {'class': 'element-information'})
        
        comment_count = 0
        
        for comment_elem in comments:
            try:
                # Name
                name_elem = (comment_elem.find(class_=re.compile(r'(author|user|name)', re.I)) or
                           comment_elem.find('strong'))
                name_raw = name_elem.get_text(strip=True) if name_elem else "Anonymous"
                
                # Datum
                date_elem = (comment_elem.find(class_=re.compile(r'(date|time)', re.I)) or
                           comment_elem.find('time'))
                date_string = date_elem.get_text(strip=True) if date_elem else "Date not found"
                
                # Kommentar-Text
                content_elem = (comment_elem.find(class_=re.compile(r'(content|text|body)', re.I)) or
                              comment_elem.find('p'))
                comment_text = content_elem.get_text(strip=True) if content_elem else comment_elem.get_text(strip=True)
                
                if not comment_text or len(comment_text) < 5:
                    continue
                
                # Username bereinigen
                username = self.clean_username(comment_text, name_raw)
                
                # Jahr aus Datum
                comment_year = self.extract_year_from_date(date_string)
                
                # User-Count
                self.user_counts[username] += 1
                
                # Speichere Daten
                self.all_data.append({
                    'movie_title': movie_title,
                    'movie_id': movie_info['id'],
                    'movie_year': movie_year,
                    'pass_fail': pass_fail,
                    'username': username,
                    'user_total_comments': self.user_counts[username],
                    'comment_date': date_string,
                    'comment_year': comment_year,
                    'comment_text': comment_text,
                    'word_count': len(comment_text.split())
                })
                
                comment_count += 1
                
            except Exception as e:
                continue
        
        # Update Statistik
        self.stats_by_year[movie_year]['movies'] += 1
        self.stats_by_year[movie_year]['comments'] += comment_count
        
        return comment_count
    
    def save_all_data(self):
        """Speichert alle Daten"""
        if not self.all_data:
            print("❌ Keine Daten zum Speichern!")
            return
        
        # 1. Haupt-CSV (alle Daten)
        main_file = self.output_dir / "all_movies_2022_2025.csv"
        self._save_csv(self.all_data, main_file)
        print(f"\n💾 Hauptdatei: {main_file}")
        
        # 2. Nach Jahren getrennt
        for year in [2022, 2023, 2024, 2025]:
            year_data = [d for d in self.all_data if d['movie_year'] == year]
            if year_data:
                year_file = self.output_dir / f"movies_{year}.csv"
                self._save_csv(year_data, year_file)
                print(f"💾 Jahr {year}: {year_file} ({len(year_data)} Kommentare)")
        
        # 3. User-Statistik
        self._save_user_stats()
        
        # 4. Zusammenfassung
        self._save_summary()
    
    def _save_csv(self, data, filename):
        """Speichert Daten als CSV"""
        fieldnames = [
            'movie_title',
            'movie_id',
            'movie_year',
            'pass_fail',
            'username',
            'user_total_comments',
            'comment_date',
            'comment_year',
            'comment_text',
            'word_count'
        ]
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    def _save_user_stats(self):
        """Speichert User-Statistik"""
        filename = self.output_dir / "user_statistics.csv"
        sorted_users = sorted(self.user_counts.items(), key=lambda x: x[1], reverse=True)
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Username', 'Total_Comments'])
            writer.writerows(sorted_users)
        
        print(f"💾 User-Statistik: {filename}")
    
    def _save_summary(self):
        """Erstellt Text-Zusammenfassung"""
        filename = self.output_dir / "summary_2022_2025.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("BECHDEL TEST SCRAPER - ZUSAMMENFASSUNG 2022-2025\n")
            f.write("=" * 70 + "\n\n")
            
            f.write(f"Generiert: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write(f"GESAMT:\n")
            f.write(f"  Kommentare: {len(self.all_data)}\n")
            f.write(f"  Unique Users: {len(self.user_counts)}\n")
            f.write(f"  Filme: {sum(s['movies'] for s in self.stats_by_year.values())}\n\n")
            
            f.write("NACH JAHREN:\n")
            f.write("-" * 50 + "\n")
            for year in sorted(self.stats_by_year.keys()):
                stats = self.stats_by_year[year]
                f.write(f"  {year}: {stats['movies']} Filme, {stats['comments']} Kommentare\n")
            
            f.write("\nPASS/FAIL VERTEILUNG:\n")
            f.write("-" * 50 + "\n")
            pass_fail_counts = defaultdict(int)
            for item in self.all_data:
                pass_fail_counts[item['pass_fail']] += 1
            for pf, count in sorted(pass_fail_counts.items()):
                f.write(f"  {pf}: {count}\n")
            
            f.write("\nTOP 20 USER:\n")
            f.write("-" * 50 + "\n")
            top_users = sorted(self.user_counts.items(), key=lambda x: x[1], reverse=True)[:20]
            for rank, (user, count) in enumerate(top_users, 1):
                f.write(f"  {rank:2d}. {user:25s} {count:4d} Kommentare\n")
            
            f.write("\n" + "=" * 70 + "\n")
        
        print(f"💾 Zusammenfassung: {filename}")


def main():
    print("=" * 70)
    print("FILM SCRAPER - Scraped alle Filme aus movie_urls_by_year.json")
    print("=" * 70)
    
    # Lade Film-URLs
    try:
        with open('movie_urls_by_year.json', 'r', encoding='utf-8') as f:
            movies_by_year = json.load(f)
    except FileNotFoundError:
        print("\n❌ ERROR: movie_urls_by_year.json nicht gefunden!")
        print("Bitte führe zuerst aus: python collect_movie_urls.py")
        return
    
    # Zähle Filme
    total_movies = sum(len(movies) for movies in movies_by_year.values())
    print(f"\n📊 Zu verarbeiten: {total_movies} Filme")
    
    for year, movies in movies_by_year.items():
        print(f"  {year}: {len(movies)} Filme")
    
    input("\n⚠️  Das kann 30-60 Minuten dauern. Enter drücken zum Starten...")
    
    # Erstelle Scraper
    scraper = MovieScraper()
    
    print("\n" + "=" * 70)
    print("🚀 STARTE SCRAPING...")
    print("=" * 70)
    
    movie_counter = 0
    
    # Scrape jedes Jahr
    for year in sorted(movies_by_year.keys()):
        movies = movies_by_year[year]
        
        print(f"\n📅 Jahr {year} ({len(movies)} Filme)")
        print("-" * 70)
        
        for idx, movie in enumerate(movies, 1):
            movie_counter += 1
            print(f"[{movie_counter}/{total_movies}] {movie['title'][:40]:40s} ", end="")
            
            count = scraper.scrape_movie(movie)
            print(f"✓ {count:3d} Kommentare")
    
    # Speichere alle Daten
    print("\n" + "=" * 70)
    print("💾 SPEICHERE DATEN...")
    print("=" * 70)
    
    scraper.save_all_data()
    
    print("\n" + "=" * 70)
    print("🎉 FERTIG!")
    print("=" * 70)
    print(f"\n📁 Alle Dateien in: bechdel_data/")
    print("\nGenerierte Dateien:")
    print("  • all_movies_2022_2025.csv - ALLE Daten")
    print("  • movies_2022.csv - Nur 2022")
    print("  • movies_2023.csv - Nur 2023")
    print("  • movies_2024.csv - Nur 2024")
    print("  • movies_2025.csv - Nur 2025")
    print("  • user_statistics.csv - User-Häufigkeit")
    print("  • summary_2022_2025.txt - Zusammenfassung")


if __name__ == "__main__":
    main()
