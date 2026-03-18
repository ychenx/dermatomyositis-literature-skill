# Templates & Extraction Patterns

## 1. Paper Extraction Template

### 1.1 Minimal Extract (Quick Scan)

```yaml
paper:
  id: PMID/arXiv ID
  title: string
  first_author: string
  date: YYYY-MM-DD
  journal: string
  doi: string
  keywords: [list]
  one_sentence_summary: string
  relevance: high/medium/low
```

### 1.2 Standard Extract (Default)

```yaml
paper:
  # Basic Info
  id: PMID or arXiv ID
  title: Full title
  authors: [First author, et al.]
  publication_date: YYYY-MM-DD
  journal: Journal name
  doi: DOI link
  pmcid: PMC ID (if available)
  
  # Classification
  study_type:
    type: clinical_trial | cohort | case_series | case_report | review | meta_analysis | basic_science | computational
    evidence_level: I | II | III | IV | V
  
  # Population
  population:
    type: adult_dm | juvenile_dm | amyopathic_dm | mixed
    sample_size: number
    country: [countries]
    age_range: [min-max]
    sex_distribution: M:F ratio
  
  # Autoantibodies
  autoantibodies:
    tested: [list]
    positive:
      - antibody: anti-MDA5
        prevalence: X%
      - antibody: anti-TIF1γ
        prevalence: X%
  
  # Clinical Features
  clinical_features:
    skin: [Gottron papules, heliotrope rash, V-sign, Shawl sign, mechanic's hands]
    muscle: [proximal weakness, CK elevation, myalgia]
    systemic: [ILD, arthritis, fever, Raynaud]
  
  # Key Findings
  key_findings:
    main: 1-2 sentence summary
    details:
      - point 1
      - point 2
      - point 3
    limitations: [list if mentioned]
  
  # Treatment (if applicable)
  treatment:
    interventions: [list]
    outcomes: response rate, adverse events
    follow_up: duration
  
  # Tags
  tags: [MDA5, ILD, treatment, prognosis, etc.]
  relevance_score: 1-5
  novelty: high | medium | low
```

### 1.3 Deep Extract (High-Priority Papers)

```yaml
paper:
  # All fields from Standard Extract, plus:
  
  # Detailed Methods
  methods:
    study_design: description
    inclusion_criteria: [list]
    exclusion_criteria: [list]
    data_collection: method
    statistical_analysis: methods used
    ethics: IRB approval
  
  # Detailed Results
  results:
    primary_outcome: measure and result
    secondary_outcomes: [list]
    subgroup_analyses: [list]
    adverse_events: [list]
  
  # Clinical Implications
  implications:
    diagnosis: impact on diagnostic approach
    treatment: impact on treatment decisions
    prognosis: impact on prognostication
    research: future research directions
  
  # Quality Assessment
  quality:
    strengths: [list]
    limitations: [list]
    bias_risk: low | moderate | high
    generalizability: assessment
```

---

## 2. Query Templates

### 2.1 PubMed Query Templates

```yaml
# Template 1: Broad dermatomyositis search
broad_dm:
  query: >
    ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract] 
     OR "DM"[Title/Abstract] AND "myositis"[Title/Abstract])
    AND {date_filter}
  filters:
    - Humans[Species]
    - English[Language] (optional)
    
# Template 2: Antibody-specific
antibody_specific:
  base: >
    ("anti-MDA5" OR "MDA5 antibody" OR "anti-Mi-2" OR "Mi-2 antibody" 
     OR "anti-TIF1" OR "TIF1γ" OR "anti-NXP2" OR "NXP2" OR "anti-SAE"
     OR "anti-Jo-1" OR "anti-ARS" OR "anti-HMGCR" OR "anti-SRP")
    AND ("dermatomyositis" OR "myositis")
    AND {date_filter}
  variants:
    mda5_only: "anti-MDA5" AND ("dermatomyositis" OR "myositis")
    tif1_only: "anti-TIF1" AND ("dermatomyositis" OR "myositis")
    
# Template 3: Treatment-focused
treatment:
  query: >
    ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
    AND ("drug therapy"[MeSH Terms] OR "therapeutics"[MeSH Terms]
         OR "treatment"[Title/Abstract] OR "therapy"[Title/Abstract])
    AND {date_filter}
  specific_drugs:
    rituximab: "rituximab" AND "dermatomyositis"
    jak_inhibitor: ("JAK inhibitor" OR "tofacitinib" OR "baricitinib" OR "ruxolitinib") AND "dermatomyositis"
    ivig: "IVIG" OR "intravenous immunoglobulin" AND "dermatomyositis"
    
# Template 4: ILD-focused
ild:
  query: >
    ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
    AND ("interstitial lung disease"[MeSH Terms] OR "ILD"[Title/Abstract]
         OR "pulmonary fibrosis"[Title/Abstract])
    AND {date_filter}
    
# Template 5: Cancer-associated
cancer:
  query: >
    ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
    AND ("neoplasms"[MeSH Terms] OR "malignancy"[Title/Abstract]
         OR "cancer"[Title/Abstract] OR "paraneoplastic"[Title/Abstract])
    AND {date_filter}
    
# Template 6: Juvenile DM
juvenile:
  query: >
    ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
    AND ("child"[MeSH Terms] OR "pediatric"[Title/Abstract]
         OR "juvenile"[Title/Abstract] OR "childhood"[Title/Abstract])
    AND {date_filter}
```

### 2.2 Date Filter Generator

```python
def generate_date_filter(months_back=6):
    """
    Generate PubMed date filter for recent N months
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=months_back * 30)
    
    return f'("{start_date.strftime("%Y/%m/%d")}"[Date - Publication] : "{end_date.strftime("%Y/%m/%d")}"[Date - Publication])'

# Examples:
# 3 months: ("2024/12/01"[Date - Publication] : "2025/03/01"[Date - Publication])
# 6 months: ("2024/09/01"[Date - Publication] : "2025/03/01"[Date - Publication])
# 12 months: ("2024/03/01"[Date - Publication] : "2025/03/01"[Date - Publication])
```

### 2.3 arXiv Query Templates

```yaml
# arXiv has limited dermatomyositis content, focus on AI/ML applications
arxiv_queries:
  dm_broad:
    query: "dermatomyositis OR myositis autoimmune"
    categories: ["q-bio.QM", "q-bio.TO"]
    
  ai_rheumatology:
    query: "(deep learning OR machine learning) AND (rheumatology OR autoimmune OR muscle)"
    categories: ["cs.LG", "cs.AI", "q-bio.QM"]
    
  medical_imaging:
    query: "(MRI OR imaging) AND (muscle OR myositis)"
    categories: ["eess.IV", "cs.CV"]
```

---

## 3. Category Classification Rules

### 3.1 Primary Category Assignment

```yaml
classification_rules:
  pathogenesis:
    triggers:
      - "pathogenesis" in title/abstract
      - "mechanism" in title/abstract
      - "inflammation" AND "pathway"
      - "type I interferon"
      - "complement" AND "activation"
    priority: 1
    
  autoantibodies:
    triggers:
      - any antibody name in abstract
      - "biomarker" AND ("diagnosis" OR "prognosis")
      - "serological"
    priority: 2
    
  diagnosis_imaging:
    triggers:
      - "MRI" OR "ultrasound" OR "PET" OR "CT"
      - "diagnostic criteria"
      - "histopathology"
      - "dermoscopy"
    priority: 3
    
  treatment:
    triggers:
      - any drug name
      - "treatment" OR "therapy" OR "management"
      - "clinical trial"
      - "randomized"
    priority: 4
    
  prognosis_complications:
    triggers:
      - "prognosis" OR "outcome" OR "survival"
      - "ILD" OR "interstitial lung"
      - "cancer" OR "malignancy"
      - "calcinosis"
    priority: 5
    
  juvenile_dm:
    triggers:
      - "juvenile" OR "pediatric" OR "childhood"
      - "JDM"
      - age range includes < 18
    priority: 6  # Can overlap with others
```

### 3.2 Relevance Scoring

```yaml
relevance_scoring:
  high:
    criteria:
      - Primary focus on dermatomyositis
      - Novel findings or clinical trial
      - Large sample size (>50 patients)
      - Directly addresses user's focus area
    score: 5
    
  medium:
    criteria:
      - Dermatomyositis mentioned but not primary focus
      - Review article
      - Case series (5-50 patients)
    score: 3
    
  low:
    criteria:
      - Dermatomyositis mentioned in passing
      - Single case report (unless novel)
      - Indirectly related
    score: 1
```

---

## 4. Output Templates

### 4.1 Single Paper Summary

```markdown
### [Title]
**[First Author]** et al. | *[Journal]* | [Date]
**PMID:** [ID] | **DOI:** [Link]

**类型:** [临床研究/基础研究/综述/病例]
**人群:** [成人DM/JDM/CADM] (N=XX)
**抗体:** [阳性抗体列表]

**主要发现:**
- [Finding 1]
- [Finding 2]

**临床意义:** [1 sentence]
**标签:** #标签1 #标签2
```

### 4.2 Category Summary

```markdown
## [Category Name] (XX篇)

### 主要进展
1. [进展1]
2. [进展2]

### 代表性文献
| 标题 | 作者 | 期刊 | 主要发现 |
|------|------|------|----------|
| [Title] | [Author] | [Journal] | [Finding] |

### 临床启示
- [启示1]
- [启示2]
```

---

## 5. Autoantibody Quick Reference

| 抗体 | 靶点 | 临床特征 | 肿瘤风险 | 预后 |
|------|------|----------|----------|------|
| anti-MDA5 | MDA5 (IFIH1) | CADM, RP, rapidly progressive ILD | 低 | 差(RP-ILD) |
| anti-Mi-2 | HELICASE | 典型皮疹, 肌无力 | 低 | 好 |
| anti-TIF1γ | TIF1γ | 广泛皮疹, 异色症 | **高** | 中 |
| anti-NXP2 | NXP2 | 水肿, 钙质沉着 | 中 | 中 |
| anti-SAE | SAE | 吞咽困难, 肺部受累 | 中 | 中 |
| anti-Jo-1 | Jo-1 (ARS) | PM/DM重叠, mechanic's hands, ILD | 低 | 中 |
| anti-ARS | 其他ARS | 抗合成酶综合征, ILD, mechanic's hands | 低 | 中 |
| anti-HMGCR | HMGCR | 他汀相关IMNM | 低 | 中 |
| anti-SRP | SRP | IMNM, 严重肌无力 | 低 | 差 |
