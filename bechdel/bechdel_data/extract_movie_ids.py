#!/usr/bin/env python3
"""
EXTRACT MOVIE IDS - Liest Jahres-HTML und extrahiert alle Film-IDs
"""

from bs4 import BeautifulSoup
import re
from pathlib import Path

def extract_movie_ids(html_file):
    """Extrahiert alle Film-IDs aus einer Jahres-Übersichtsseite"""
    
    print("="*70)
    print("MOVIE ID EXTRACTOR")
    print("="*70)
    print(f"\nLese: {html_file}")
    
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()
    except:
        # Versuche andere Encodings
        try:
            with open(html_file, 'r', encoding='iso-8859-1') as f:
                html = f.read()
        except Exception as e:
            print(f"❌ Fehler beim Lesen: {e}")
            return []
    
    soup = BeautifulSoup(html, 'html.parser')
    
    # Finde alle Film-IDs
    movie_ids = []
    
    # Methode 1: id="movie-XXXX"
    for elem in soup.find_all(id=re.compile(r'movie-\d+')):
        match = re.search(r'movie-(\d+)', elem.get('id', ''))
        if match:
            movie_id = match.group(1)
            if movie_id not in movie_ids:
                movie_ids.append(movie_id)
    
    # Methode 2: href="/view/XXXX/"
    if not movie_ids:
        for link in soup.find_all('a', href=re.compile(r'/view/\d+')):
            match = re.search(r'/view/(\d+)', link.get('href', ''))
            if match:
                movie_id = match.group(1)
                if movie_id not in movie_ids:
                    movie_ids.append(movie_id)
    
    print(f"✓ {len(movie_ids)} Film-IDs gefunden")
    
    # Zeige erste 10
    if movie_ids:
        print("\nErste 10 IDs:")
        for i, mid in enumerate(movie_ids[:10], 1):
            print(f"  {i}. {mid}")
    
    return movie_ids


def save_ids_to_file(movie_ids, output_file='film_ids.txt'):
    """Speichert IDs in Datei"""
    with open(output_file, 'w') as f:
        for mid in movie_ids:
            f.write(f"{mid}\n")
    
    print(f"\n💾 IDs gespeichert in: {output_file}")
    print(f"\n📝 NÄCHSTE SCHRITTE:")
    print("="*70)
    print("Jetzt musst du die einzelnen Film-Seiten laden!")
    print("")
    print("Option 1 - AUTOMATISCH (wenn Internet funktioniert):")
    print("  python manual_scraper.py")
    print("")
    print("Option 2 - MANUELL (empfohlen):")
    print("  1. Öffne im Browser:")
    print(f"     https://bechdeltest.com/view/{movie_ids[0]}/")
    print("  2. Rechtsklick → 'Sichern unter'")
    print(f"  3. Speichere als: film_{movie_ids[0]}.html")
    print("  4. Lege in html_files/ Ordner")
    print("  5. Wiederhole für alle IDs")
    print("  6. Dann: python parse_html_files.py")
    print("")
    print("💡 TIPP: Du musst nicht alle laden!")
    print("   Lade nur die Filme die dich interessieren!")


def main():
    # Suche HTML-Dateien
    html_files = list(Path('.').glob('*.html'))
    
    if not html_files:
        print("❌ Keine HTML-Dateien gefunden!")
        print("\n💡 Speichere die Jahres-Übersichtsseite:")
        print("   1. Gehe auf https://bechdeltest.com/year/2022")
        print("   2. Rechtsklick → 'Sichern unter'")
        print("   3. Speichere als: 2022.html")
        print("   4. Script nochmal starten")
        return
    
    print("Gefundene HTML-Dateien:")
    for i, f in enumerate(html_files, 1):
        print(f"  {i}. {f.name}")
    
    # Nutze erste Datei oder lasse User wählen
    if len(html_files) == 1:
        html_file = html_files[0]
    else:
        print("\nWelche Datei nutzen? [1]: ", end="")
        choice = input().strip() or "1"
        try:
            html_file = html_files[int(choice) - 1]
        except:
            html_file = html_files[0]
    
    print()
    
    # Extrahiere IDs
    movie_ids = extract_movie_ids(html_file)
    
    if movie_ids:
        # Speichere
        save_ids_to_file(movie_ids)
    else:
        print("\n❌ Keine Film-IDs gefunden!")


if __name__ == "__main__":
    main()
