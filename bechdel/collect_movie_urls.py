#!/usr/bin/env python3
"""
SCHRITT 1: Sammle alle Film-URLs nach Jahr (2022-2025)
"""

import requests
from bs4 import BeautifulSoup
import json
import time
import re

BASE_URL = "https://bechdeltest.com"
YEARS = [2022, 2023, 2024, 2025]

def fetch_page(url):
    """Lädt eine Webseite"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"  ❌ Fehler: {e}")
        return None

def get_movies_for_year(year):
    """Holt alle Film-IDs für ein Jahr"""
    print(f"\n📅 Jahr {year}:")
    print("-" * 50)
    
    url = f"{BASE_URL}/browse/?year={year}"
    html = fetch_page(url)
    
    if not html:
        return []
    
    soup = BeautifulSoup(html, 'html.parser')
    movies = []
    
    # Finde alle Film-Links
    links = soup.find_all('a', href=re.compile(r'/view/\d+'))
    
    seen_ids = set()
    for link in links:
        match = re.search(r'/view/(\d+)', link['href'])
        if match:
            movie_id = match.group(1)
            if movie_id not in seen_ids:
                seen_ids.add(movie_id)
                
                # Versuche Film-Titel zu extrahieren
                title = link.get_text(strip=True)
                
                movies.append({
                    'id': movie_id,
                    'title': title if title else f"Film {movie_id}",
                    'url': f"{BASE_URL}/view/{movie_id}",
                    'year': year
                })
    
    print(f"  ✓ {len(movies)} Filme gefunden")
    
    # Zeige erste 3 als Beispiel
    if movies:
        print(f"\n  Beispiele:")
        for movie in movies[:3]:
            print(f"    • {movie['title']} (ID: {movie['id']})")
    
    return movies

def main():
    print("=" * 70)
    print("FILM-URL SAMMLER - Nach Jahren organisiert")
    print("=" * 70)
    print(f"\nSammle Filme für Jahre: {', '.join(map(str, YEARS))}")
    
    all_movies = {}
    total_count = 0
    
    for year in YEARS:
        movies = get_movies_for_year(year)
        all_movies[year] = movies
        total_count += len(movies)
        time.sleep(2)  # Pause zwischen Jahren
    
    # Speichere als JSON
    output_file = "movie_urls_by_year.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_movies, f, indent=2, ensure_ascii=False)
    
    print("\n" + "=" * 70)
    print("✅ FERTIG!")
    print("=" * 70)
    print(f"\nGesamt: {total_count} Filme")
    print(f"\nBreakdown:")
    for year in YEARS:
        print(f"  {year}: {len(all_movies[year])} Filme")
    
    print(f"\n💾 Gespeichert in: {output_file}")
    print("\nNächster Schritt:")
    print("  python scrape_movies.py")

if __name__ == "__main__":
    main()
