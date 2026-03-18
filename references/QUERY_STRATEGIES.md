# Query Strategies for Dermatomyositis Literature

## Search Strategy Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    LITERATURE SEARCH                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    │
│  │   PubMed    │    │   arXiv     │    │  WebSearch  │    │
│  │  (Primary)  │    │ (Secondary) │    │  (Fallback) │    │
│  └──────┬──────┘    └──────┬──────┘    └──────┬──────┘    │
│         │                  │                  │            │
│         └──────────────────┼──────────────────┘            │
│                            ▼                                │
│                   ┌─────────────────┐                      │
│                   │  Merge & Dedup  │                      │
│                   └────────┬────────┘                      │
│                            ▼                                │
│                   ┌─────────────────┐                      │
│                   │  Relevance      │                      │
│                   │  Filter         │                      │
│                   └─────────────────┘                      │
└─────────────────────────────────────────────────────────────┘
```

---

## PubMed Query Library

### Tier 1: Core Queries (Always Run)

```yaml
# Query 1: Broad dermatomyositis
id: core_broad
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 50-200
priority: required

# Query 2: Myositis spectrum (includes DM)
id: core_myositis
query: >
  ("myositis"[MeSH Terms] OR "myositis"[Title/Abstract])
  AND ("dermatomyositis"[Title/Abstract] OR "polymyositis"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 30-100
priority: required
```

### Tier 2: Antibody-Specific Queries

```yaml
# Query 3: MDA5
id: antibody_mda5
query: >
  ("anti-MDA5" OR "MDA5 antibody" OR "MDA-5" OR "melanoma differentiation-associated gene 5")
  AND ("dermatomyositis" OR "myositis" OR "ILD")
  AND {DATE_FILTER}
focus: ILD, rapidly progressive, CADM
expected_results: 10-50

# Query 4: TIF1γ (cancer-associated)
id: antibody_tif1
query: >
  ("anti-TIF1" OR "TIF1-gamma" OR "TIF1γ" OR "p155/140" OR "transcriptional intermediary factor 1")
  AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
focus: cancer-associated DM
expected_results: 5-30

# Query 5: NXP2 (juvenile, calcinosis)
id: antibody_nxp2
query: >
  ("anti-NXP2" OR "NXP2" OR "MJ" OR "p140")
  AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
focus: juvenile DM, calcinosis
expected_results: 5-20

# Query 6: Mi-2 (classic DM)
id: antibody_mi2
query: >
  ("anti-Mi-2" OR "Mi-2" OR "Mi2")
  AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
focus: classic DM features
expected_results: 5-15

# Query 7: SAE
id: antibody_sae
query: >
  ("anti-SAE" OR "SAE" OR "small ubiquitin-like modifier")
  AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
focus: dysphagia, systemic involvement
expected_results: 3-15

# Query 8: Anti-synthetase (Jo-1, PL-7, PL-12, etc.)
id: antibody_ars
query: >
  ("anti-Jo-1" OR "anti-ARS" OR "antisynthetase" OR "anti-synthetase" 
   OR "anti-PL-7" OR "anti-PL-12" OR "anti-EJ" OR "anti-OJ")
  AND ("dermatomyositis" OR "myositis" OR "antisynthetase syndrome")
  AND {DATE_FILTER}
focus: antisynthetase syndrome, ILD
expected_results: 10-40
```

### Tier 3: Topic-Specific Queries

```yaml
# Query 9: ILD/Interstitial Lung Disease
id: topic_ild
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("interstitial lung disease"[MeSH Terms] OR "ILD"[Title/Abstract]
       OR "pulmonary fibrosis"[Title/Abstract] OR "lung involvement"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 15-60

# Query 10: Cancer/Malignancy
id: topic_cancer
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("neoplasms"[MeSH Terms] OR "malignancy"[Title/Abstract]
       OR "cancer"[Title/Abstract] OR "paraneoplastic"[Title/Abstract]
       OR "tumor"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 10-40

# Query 11: Treatment/Clinical Trials
id: topic_treatment
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("drug therapy"[MeSH Terms] OR "therapeutics"[MeSH Terms]
       OR "treatment"[Title/Abstract] OR "clinical trial"[Publication Type])
  AND {DATE_FILTER}
expected_results: 20-80

# Query 12: JAK Inhibitors (emerging treatment)
id: topic_jak
query: >
  ("dermatomyositis" OR "myositis")
  AND ("JAK inhibitor" OR "tofacitinib" OR "baricitinib" OR "ruxolitinib" 
       OR "upadacitinib" OR "Janus kinase")
  AND {DATE_FILTER}
expected_results: 5-25

# Query 13: Rituximab
id: topic_rituximab
query: >
  "rituximab" AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
expected_results: 5-20

# Query 14: Juvenile DM
id: topic_jdm
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("child"[MeSH Terms] OR "pediatric"[Title/Abstract]
       OR "juvenile"[Title/Abstract] OR "childhood"[Title/Abstract] OR "JDM"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 10-50

# Query 15: Calcinosis
id: topic_calcinosis
query: >
  ("dermatomyositis" OR "myositis")
  AND ("calcinosis"[MeSH Terms] OR "calcinosis"[Title/Abstract] OR "calcification"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 5-20

# Query 16: Diagnosis/Imaging
id: topic_imaging
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("magnetic resonance imaging"[MeSH Terms] OR "MRI"[Title/Abstract]
       OR "ultrasonography"[MeSH Terms] OR "ultrasound"[Title/Abstract]
       OR "PET"[Title/Abstract] OR "imaging"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 10-30
```

### Tier 4: Emerging/Specific Topics (Optional)

```yaml
# Query 17: Type I Interferon (pathogenesis)
id: topic_interferon
query: >
  ("dermatomyositis" OR "myositis")
  AND ("type I interferon" OR "interferon signature" OR "IFN-α" OR "IFN-β")
  AND {DATE_FILTER}
expected_results: 5-15

# Query 18: Skin manifestations
id: topic_skin
query: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("skin"[MeSH Terms] OR "cutaneous"[Title/Abstract]
       OR "Gottron" OR "heliotrope" OR "rash"[Title/Abstract])
  AND {DATE_FILTER}
expected_results: 10-30

# Query 19: Mechanic's hands
id: topic_mechanic
query: >
  "mechanic's hands" AND ("dermatomyositis" OR "myositis")
  AND {DATE_FILTER}
expected_results: 2-10

# Query 20: Amyopathic/CADM
id: topic_cadm
query: >
  ("amyopathic"[Title/Abstract] OR "clinically amyopathic"[Title/Abstract] 
   OR "CADM"[Title/Abstract] OR "hypomyopathic"[Title/Abstract])
  AND ("dermatomyositis" OR "DM")
  AND {DATE_FILTER}
expected_results: 5-20
```

---

## Date Filter Templates

### Python Date Filter Generator

```python
from datetime import datetime, timedelta

def get_date_filter(months_back=6):
    """Generate PubMed date filter"""
    end = datetime.now()
    start = end - timedelta(days=months_back * 30)
    
    return f'("{start.strftime("%Y/%m/%d")}"[Date - Publication] : "{end.strftime("%Y/%m/%d")}"[Date - Publication])'

# Presets
DATE_FILTERS = {
    "1_month": get_date_filter(1),
    "3_months": get_date_filter(3),
    "6_months": get_date_filter(6),
    "12_months": get_date_filter(12),
}
```

### Date Filter Presets

```yaml
# Last 1 month
filter_1m: '("2025/02/17"[Date - Publication] : "2025/03/17"[Date - Publication])'

# Last 3 months
filter_3m: '("2024/12/17"[Date - Publication] : "2025/03/17"[Date - Publication])'

# Last 6 months
filter_6m: '("2024/09/17"[Date - Publication] : "2025/03/17"[Date - Publication])'

# Last 12 months
filter_12m: '("2024/03/17"[Date - Publication] : "2025/03/17"[Date - Publication])'

# Year 2024
filter_2024: '("2024/01/01"[Date - Publication] : "2024/12/31"[Date - Publication])'

# Year 2025 YTD
filter_2025: '("2025/01/01"[Date - Publication] : "3000"[Date - Publication])'
```

---

## arXiv Query Strategy

arXiv has limited dermatomyositis content. Use these queries:

```yaml
arxiv_queries:
  # Direct dermatomyositis (may return few results)
  direct:
    query: "dermatomyositis OR myositis"
    categories: ["q-bio.QM", "q-bio.TO"]
    
  # AI in autoimmune disease
  ai_autoimmune:
    query: "(machine learning OR deep learning) AND (autoimmune OR rheumatic)"
    categories: ["cs.LG", "cs.AI"]
    
  # Medical imaging for muscle
  imaging:
    query: "(MRI OR imaging) AND (muscle OR myopathy)"
    categories: ["eess.IV", "cs.CV"]
    
  # Note: arXiv results should be filtered for dermatomyositis relevance
```

---

## Query Execution Order

```yaml
execution_order:
  # Phase 1: Core (always run)
  - core_broad
  - core_myositis
  
  # Phase 2: Antibody-specific (based on user interest)
  - antibody_mda5      # High interest (ILD)
  - antibody_tif1      # High interest (cancer)
  - antibody_ars       # Medium interest
  
  # Phase 3: Topic-specific (based on user interest)
  - topic_ild
  - topic_treatment
  - topic_jak          # Emerging treatment
  
  # Phase 4: Conditional
  - topic_jdm          # If juvenile DM interest
  - topic_cancer       # If cancer screening interest
  
  # Phase 5: arXiv (supplementary)
  - arxiv_direct
  - arxiv_ai_autoimmune
```

---

## Result Merging & Deduplication

```yaml
deduplication:
  primary_key: PMID
  secondary_keys:
    - DOI
    - Title (normalized)
  
  merge_strategy:
    - Keep most complete record
    - Preserve all MeSH terms
    - Combine keyword lists
```

---

## Query Optimization Tips

1. **Use MeSH terms** for PubMed (more precise)
2. **Combine with AND** to narrow, OR to broaden
3. **Use [Title/Abstract]** for focused search
4. **Filter by publication type** for specific study designs:
   - `"clinical trial"[Publication Type]`
   - `"review"[Publication Type]`
   - `"case report"[Publication Type]`
5. **Exclude unwanted types**:
   - `NOT ("editorial"[Publication Type] OR "comment"[Publication Type])`
