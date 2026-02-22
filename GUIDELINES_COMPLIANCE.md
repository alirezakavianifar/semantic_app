# Guidelines Compliance Report

## Current Status

The download script has been **updated to match your guidelines**, but there are a few important notes:

### ✅ **Fully Compliant:**

1. **Source: OpenAlex** ✅
   - Using OpenAlex REST API

2. **Document type: Journal articles** ✅
   - Filter: `type:article` (excludes books, chapters, etc.)

3. **Language: English** ✅
   - Filter: `language:en`

4. **Field: Information Science** ✅
   - Using concept ID: `C95831776` (Information Science)
   - Note: The guideline mentioned `C121332964`, but that's actually "Physics". The correct Information Science concept ID is `C95831776`.

5. **Time periods** ✅
   - Script supports period-based downloads (1995-1999, 2000-2004, 2005-2009, 2010-2014)

### ⚠️ **Important Notes:**

1. **Abstract Format:**
   - OpenAlex stores abstracts as `abstract_inverted_index` (not plain text `abstract`)
   - The `has_abstract:true` filter works, but you'll need to reconstruct the text from the inverted index
   - For semantic analysis, you may want to:
     - Use a library to convert `abstract_inverted_index` to plain text
     - Or filter works that have `abstract_inverted_index` present

2. **Concept ID:**
   - Your guideline specified `C121332964`, but that's "Physics"
   - The correct Information Science concept ID is `C95831776`
   - The script automatically finds the correct ID when you provide the concept name

## How to Download According to Guidelines

### Option 1: Download All 4 Periods (Recommended)

```bash
python download_openalex.py --download-periods --concept "Information Science" --max-per-period 500 --require-abstract
```

This will create:
- `openalex_period_p1.jsonl` (1995-1999)
- `openalex_period_p2.jsonl` (2000-2004)
- `openalex_period_p3.jsonl` (2005-2009)
- `openalex_period_p4.jsonl` (2010-2014)

### Option 2: Download Single Period

```bash
python download_openalex.py --concept "Information Science" --start-year 2010 --end-year 2014 --max-results 500 --require-abstract
```

## Data Structure

Each work in the JSONL file includes:
- `id`: OpenAlex work ID
- `title`: Work title
- `abstract_inverted_index`: Abstract in inverted index format (needs conversion to text)
- `publication_year`: Publication year
- `type`: Document type (filtered to "article")
- `language`: Language code (filtered to "en")
- `concepts`: Associated concepts
- `authorships`: Author information
- `primary_location`: Publication venue information
- And more fields...

## Next Steps

1. **Abstract Conversion:** You may want to add a utility to convert `abstract_inverted_index` to plain text
2. **CSV Export:** Convert JSONL to CSV format as specified in guidelines
3. **Data Validation:** Verify ~500 articles per period

