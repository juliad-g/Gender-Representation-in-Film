# Bechtel Comment Scraper & Semantic Analyzer

This Python script scrapes comments from bechteltest.com, extracts information from `<div class="element-information">` elements, and performs semantic analysis on the text.

## Features

✓ **Web Scraping**: Extracts all comments from element-information divs
✓ **Data Extraction**: Captures name, date, and comment text
✓ **Semantic Analysis**: 
  - Sentiment polarity (-1 to 1: negative to positive)
  - Sentiment subjectivity (0 to 1: objective to subjective)
  - Sentiment categorization (Positive/Neutral/Negative)
  - Word count
✓ **CSV Export**: Saves all data to a structured CSV file
✓ **Summary Report**: Generates a statistical summary

## Installation

1. Make sure you have Python 3.7+ installed

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. For TextBlob (first-time setup):
```bash
python -m textblob.download_corpora
```

## Usage

Simply run the script:
```bash
python bechtel_scraper.py
```

The script will:
1. Connect to https://www.bechteltest.com
2. Find all `<div class="element-information">` elements
3. Extract name, date, and comment text from each
4. Perform sentiment analysis on each comment
5. Save results to `bechtel_comments_analysis.csv`
6. Generate a summary report in `bechtel_comments_analysis_summary.txt`

## Output Files

### bechtel_comments_analysis.csv
Contains the following columns:
- **index**: Sequential number
- **name**: Commenter's name
- **date**: Comment date/timestamp
- **comment_text**: Full comment text
- **word_count**: Number of words in comment
- **sentiment_polarity**: Sentiment score (-1 to 1)
- **sentiment_subjectivity**: Subjectivity score (0 to 1)
- **sentiment_category**: Positive/Neutral/Negative
- **raw_html**: First 200 chars of raw HTML (for debugging)

### bechtel_comments_analysis_summary.txt
Contains:
- Total number of comments
- Sentiment distribution (counts and percentages)
- Average statistics (polarity, subjectivity, word count)

## Customization

You can modify the script to:

1. **Change the URL**: Edit the `url` variable in the `main()` function
2. **Change output filename**: Pass a different filename to `scraper.run('your_filename.csv')`
3. **Adjust parsing logic**: Modify the `_extract_name()`, `_extract_date()`, or `_extract_comment()` methods

## Troubleshooting

**Issue**: "No comments found to process"
- **Solution**: The website structure might be different than expected. Check the raw HTML structure and adjust the parsing methods accordingly.

**Issue**: Connection errors
- **Solution**: Check your internet connection and verify the website URL is correct.

**Issue**: TextBlob errors
- **Solution**: Run `python -m textblob.download_corpora` to download required language data.

## Understanding Sentiment Scores

- **Polarity**: 
  - -1.0 to -0.1: Negative sentiment
  - -0.1 to 0.1: Neutral sentiment
  - 0.1 to 1.0: Positive sentiment

- **Subjectivity**:
  - 0.0: Very objective (factual)
  - 1.0: Very subjective (opinion-based)

## Requirements

- Python 3.7+
- requests
- beautifulsoup4
- textblob
- pandas
- lxml

## License

This script is provided as-is for data analysis purposes.
