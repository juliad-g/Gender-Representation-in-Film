#!/usr/bin/env python3
"""
SCHRITT 1: Film-URLs aus HTML-Dateien extrahieren
Liest alle HTML-Dateien aus bechdel_data/ und sammelt Film-URLs
"""

from bs4 import BeautifulSoup
import re
from pathlib import Path

def extract_movie_urls_from_html(html_file):
    """Extrahiert alle Film-URLs aus einer Jahres-HTML-Datei"""
    
    print(f"📄 {html_file.name}...", end=" ")
    
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()
    except:
        try:
            with open(html_file, 'r', encoding='iso-8859-1') as f:
                html = f.read()
        except Exception as e:
            print(f"❌ Fehler: {e}")
            return []
    
    soup = BeautifulSoup(html, 'html.parser')
    
    movie_urls = []
    
    # Finde alle Links zu Filmen: /view/XXXX/
    for link in soup.find_all('a', href=re.compile(r'/view/\d+')):
        href = link.get('href', '')
        match = re.search(r'/view/(\d+)', href)
        if match:
            movie_id = match.group(1)
            url = f"https://bechdeltest.com/view/{movie_id}/"
            
            # Titel extrahieren (wenn möglich)
            title = link.get_text(strip=True)
            
            if url not in [m['url'] for m in movie_urls]:
                movie_urls.append({
                    'id': movie_id,
                    'url': url,
                    'title': title if title else f"Film {movie_id}"
                })
    
    print(f"✓ {len(movie_urls)} Filme")
    return movie_urls


def main():
    print("="*70)
    print("SCHRITT 1: Film-URLs aus HTML-Dateien extrahieren")
    print("="*70)
    
    # Pfad zu bechdel_data/
    data_dir = Path("bechdel_data")
    
    if not data_dir.exists():
        print(f"\n❌ Ordner '{data_dir}' nicht gefunden!")
        print("\n📁 ERWARTETE STRUKTUR:")
        print("  Gender-Representation-in-Film/")
        print("  └── bechdel/")
        print("      ├── bechdel_data/          ← HTMLs hier!")
        print("      │   ├── 2022_1.html")
        print("      │   ├── 2022_2.html")
        print("      │   ├── 2023.html")
        print("      │   └── ...")
        print("      └── extract_movie_urls.py  ← dieses Script")
        print("\n💡 Erstelle den Ordner:")
        print(f"  mkdir {data_dir}")
        return
    
    # Finde alle HTML-Dateien
    html_files = sorted(list(data_dir.glob("*.html")) + list(data_dir.glob("*.htm")))
    
    if not html_files:
        print(f"\n❌ Keine HTML-Dateien in '{data_dir}' gefunden!")
        print("\n💡 Speichere Jahres-Seiten dort:")
        print("  https://bechdeltest.com/year/2022 → bechdel_data/2022.html")
        print("  https://bechdeltest.com/year/2023 → bechdel_data/2023.html")
        return
    
    print(f"\n📁 Ordner: {data_dir.absolute()}")
    print(f"📄 Gefunden: {len(html_files)} HTML-Dateien\n")
    
    # Extrahiere URLs aus allen Dateien
    all_movies = []
    
    for html_file in html_files:
        movies = extract_movie_urls_from_html(html_file)
        all_movies.extend(movies)
    
    # Entferne Duplikate (basierend auf ID)
    unique_movies = []
    seen_ids = set()
    for movie in all_movies:
        if movie['id'] not in seen_ids:
            seen_ids.add(movie['id'])
            unique_movies.append(movie)
    
    print(f"\n{'='*70}")
    print(f"✓ Gesamt: {len(unique_movies)} einzigartige Filme")
    print(f"{'='*70}")
    
    if not unique_movies:
        print("\n❌ Keine Film-URLs gefunden!")
        return
    
    # Speichere in film_urls.txt
    output_file = Path("film_urls.txt")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# Film URLs für Bechdel Scraper\n")
        f.write(f"# Extrahiert am: {Path().absolute()}\n")
        f.write(f"# Gesamt: {len(unique_movies)} Filme\n\n")
        
        for movie in unique_movies:
            f.write(f"{movie['url']}\n")
    
    print(f"\n💾 URLs gespeichert in: {output_file}")
    print(f"   ({len(unique_movies)} URLs)")
    
    # Zeige Beispiele
    print(f"\n📋 Erste 5 URLs:")
    for i, movie in enumerate(unique_movies[:5], 1):
        print(f"  {i}. {movie['title'][:40]:40s} → {movie['url']}")
    
    print(f"\n{'='*70}")
    print("✅ FERTIG!")
    print(f"{'='*70}")
    print("\n📝 NÄCHSTER SCHRITT:")
    print("  python scrape_from_urls.py")
    print("\n  → Scraped alle URLs und speichert Kommentare!")


if __name__ == "__main__":
    main()
