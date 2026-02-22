# Scopus Indexing Check Script

This script checks whether journals in your dataset are indexed in Scopus.

## Installation

### Basic Installation (Manual Verification Only)

The script will work without additional dependencies, but will only generate Scopus search URLs for manual verification.

### Full Installation (API Access)

For automated checking via Scopus API, install the required package:

```bash
pip install pybliometrics
```

## Getting a Scopus API Key

1. Go to [Scopus API Developer Portal](https://dev.elsevier.com/)
2. Register for a free account
3. Create an API key
4. Set it as an environment variable:
   ```bash
   # Windows PowerShell
   $env:SCOPUS_API_KEY="your_api_key_here"
   
   # Windows CMD
   set SCOPUS_API_KEY=your_api_key_here
   
   # Linux/Mac
   export SCOPUS_API_KEY=your_api_key_here
   ```

## Usage

### Option 1: Manual Verification (No API Key Required)

This generates a CSV file with Scopus search URLs for each journal:

```bash
python check_scopus_indexing.py
```

This will:
- Extract all unique journals from your dataset
- Generate Scopus search URLs for each journal
- Save results to `scopus_indexing_status.csv`

You can then manually verify each journal by clicking the URLs.

### Option 2: Automated Checking (Requires API Key)

```bash
python check_scopus_indexing.py --use-api --api-key YOUR_API_KEY
```

Or use environment variable:

```bash
# Set environment variable first
$env:SCOPUS_API_KEY="your_api_key_here"
python check_scopus_indexing.py --use-api
```

### Command Line Options

```
--data-dir DIR          Directory containing CSV files (default: data)
--output FILE           Output CSV file (default: scopus_indexing_status.csv)
--use-api               Use Scopus API for automated checking
--api-key KEY           Scopus API key (or set SCOPUS_API_KEY env var)
--delay SECONDS         Delay between API calls (default: 0.5)
```

## Output

The script generates two files:

1. **scopus_indexing_status.csv**: Contains:
   - `journal`: Journal name
   - `periods`: Which periods the journal appears in (P1, P2, etc.)
   - `num_periods`: Number of periods
   - `scopus_indexed`: True/False/Unknown
   - `scopus_id`: Scopus source ID (if found)
   - `verification_method`: How it was checked
   - `scopus_search_url`: URL for manual verification

2. **scopus_indexing_status_journals.json**: JSON file with journal names and their periods

## Example Output

```csv
journal,periods,num_periods,scopus_indexed,scopus_id,verification_method,scopus_search_url
Journal of Information Science,"P1, P2, P3, P4, P5",5,True,21100379901,API,https://www.scopus.com/sourceid/sourceInfo.url?sourceId=...
Scientometrics,"P1, P2, P3, P4, P5",5,True,21100379902,API,https://www.scopus.com/sourceid/sourceInfo.url?sourceId=...
```

## Rate Limiting

The Scopus API has rate limits. The script includes a default delay of 0.5 seconds between requests. You can adjust this with the `--delay` parameter.

For 544 journals, with 0.5 second delay:
- Total time: ~4.5 minutes
- API calls: 544 requests

## Notes

- **API Limits**: Free Scopus API keys have rate limits. Check your quota at the developer portal.
- **Accuracy**: API-based checking is more accurate than manual verification.
- **Manual Verification**: If you don't have an API key, use the generated URLs to verify manually.
- **Journal Name Matching**: Some journals may have slight name variations. The script searches for exact matches.

## Troubleshooting

### "pybliometrics not installed"
Install it: `pip install pybliometrics`

### "No API key provided"
Either:
- Set `SCOPUS_API_KEY` environment variable, or
- Use `--api-key YOUR_KEY` parameter, or
- Run without `--use-api` for manual verification

### API Errors
- Check your API key is valid
- Verify you haven't exceeded rate limits
- Check your API quota at the developer portal

