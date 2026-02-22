# OpenAlex Dataset Download Summary

## Download Completed Successfully ✅

**Date:** December 22, 2024  
**Total Works Downloaded:** 1,940 articles

## Period Breakdown

| Period | Years | Works Downloaded | File Size | Status |
|--------|-------|------------------|-----------|--------|
| **P1** | 1995-1999 | 440 | 5.36 MB | All available works |
| **P2** | 2000-2004 | 500 | 6.42 MB | Target reached |
| **P3** | 2005-2009 | 500 | 7.01 MB | Target reached |
| **P4** | 2010-2014 | 500 | 7.24 MB | Target reached |

## Data Files

All files are saved in the `data/` directory:

- `openalex_period_p1.jsonl` - Period 1 (1995-1999)
- `openalex_period_p2.jsonl` - Period 2 (2000-2004)
- `openalex_period_p3.jsonl` - Period 3 (2005-2009)
- `openalex_period_p4.jsonl` - Period 4 (2010-2014)

## Filters Applied

All works meet the following criteria:
- ✅ **Source:** OpenAlex
- ✅ **Document Type:** Journal articles only (`type:article`)
- ✅ **Language:** English only (`language:en`)
- ✅ **Field:** Information Science (Concept ID: C95831776)
- ✅ **Has Abstract:** All works include abstracts (`has_abstract:true`)
- ✅ **Time Periods:** Non-overlapping 5-year periods

## Data Format

- **Format:** JSON Lines (`.jsonl`)
- **Structure:** One JSON object per line
- **Fields Include:**
  - `id`: OpenAlex work ID
  - `title`: Article title
  - `abstract_inverted_index`: Abstract (inverted index format - needs conversion to text)
  - `publication_year`: Publication year
  - `type`: Document type (filtered to "article")
  - `language`: Language code (filtered to "en")
  - `concepts`: Associated concepts
  - `authorships`: Author information
  - `primary_location`: Publication venue
  - And more metadata fields

## Next Steps

1. **Abstract Conversion:** Convert `abstract_inverted_index` to plain text for semantic analysis
2. **CSV Export:** Convert JSONL files to CSV format if needed
3. **Data Validation:** Verify data quality and completeness
4. **Semantic Analysis:** Proceed with word embeddings and semantic change analysis

## Notes

- Period 1 (1995-1999) has 440 works (all available matching the criteria)
- Periods 2-4 reached the 500-work target
- All works have abstracts (required by filter)
- Data is ready for semantic evolution analysis

