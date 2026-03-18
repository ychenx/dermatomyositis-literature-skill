# 4-Phase Literature Analysis Workflow

## Phase 1: Configuration & Initialization

### 1.1 Parameter Setup

```json
{
  "project_name": "dermatomyositis_literature_[date]",
  "time_range": {
    "start_date": "2024-09-01",
    "end_date": "2025-03-01",
    "description": "近6个月"
  },
  "sources": {
    "pubmed": {
      "enabled": true,
      "max_results": 100
    },
    "arxiv": {
      "enabled": true,
      "max_results": 50,
      "categories": ["q-bio.QM", "cs.LG", "cs.AI"]
    }
  },
  "focus_areas": [
    "all",
    // OR specific:
    // "pathogenesis",
    // "autoantibodies",
    // "treatment",
    // "ILD",
    // "juvenile_DM",
    // "cancer-associated"
  ],
  "output_format": "markdown"
}
```

### 1.2 Create Project Structure

```
project_root/
├── config.json                    # Configuration
├── raw_data/
│   ├── pubmed_results.json        # Raw PubMed results
│   └── arxiv_results.json         # Raw arXiv results
├── papers_database.md             # Extracted paper info
├── literature_report_[date].md    # Final analysis report
└── figures/                       # Charts/visualizations (optional)
```

### 1.3 Confirm with User

Before proceeding, confirm:
- Time range
- Specific focus areas (or all topics)
- Any specific antibodies of interest
- Any exclusion criteria

---

## Phase 2: Literature Fetching (Parallel)

### 2.1 PubMed Search Strategy

#### Core Query Templates

```yaml
# Basic dermatomyositis
query_1: "dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract]

# With time filter
query_with_time: >
  ("dermatomyositis"[MeSH Terms] OR "dermatomyositis"[Title/Abstract])
  AND ("2024/09/01"[Date - Publication] : "2025/03/01"[Date - Publication])

# Antibody-specific
query_antibody: >
  ("anti-MDA5" OR "anti-Mi-2" OR "anti-TIF1" OR "anti-NXP2" OR "anti-SAE")
  AND ("dermatomyositis" OR "myositis")
  AND [time filter]

# Treatment-focused
query_treatment: >
  ("dermatomyositis"[MeSH] AND ("drug therapy"[MeSH] OR "therapeutics"[MeSH]))
  AND [time filter]
```

#### PubMed Search Workflow

```markdown
1. Execute primary query (broad dermatomyositis search)
2. Execute secondary queries (antibody-specific, treatment-specific)
3. Filter by:
   - Publication types: exclude editorials, comments (unless needed)
   - Languages: user preference (default: all with English abstract)
   - Species: human studies preferred
4. Deduplicate results
5. Save to raw_data/pubmed_results.json
```

### 2.2 arXiv Search Strategy

```yaml
# arXiv queries (limited relevance for dermatomyositis, but check AI/ML applications)
query_arxiv: >
  dermatomyositis OR myositis OR autoimmune muscle

# AI in rheumatology/imaging
query_ai: >
  (deep learning OR machine learning OR artificial intelligence)
  AND (myositis OR muscle imaging OR autoimmune)
```

#### arXiv Search Workflow

```markdown
1. Execute query via arxiv-mcp-server
2. Filter by relevance (manual review of titles/abstracts)
3. Note: arXiv may have limited DM papers; focus on computational methods
4. Save to raw_data/arxiv_results.json
```

### 2.3 Parallel Execution

```
┌─────────────────────────────────────────────────────────┐
│                    PHASE 2: FETCH                       │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────────────┐    │
│  │  PubMed Query 1 │    │  PubMed Query 2         │    │
│  │  (broad DM)     │    │  (antibodies)           │    │
│  └────────┬────────┘    └────────────┬────────────┘    │
│           │                          │                  │
│           └──────────┬───────────────┘                  │
│                      ▼                                  │
│           ┌─────────────────┐                           │
│           │  arXiv Query    │                           │
│           └────────┬────────┘                           │
│                    ▼                                    │
│           ┌─────────────────┐                           │
│           │  Merge &        │                           │
│           │  Deduplicate    │                           │
│           └─────────────────┘                           │
└─────────────────────────────────────────────────────────┘
```

---

## Phase 3: Information Extraction

### 3.1 Extraction Template

For each paper, extract:

```yaml
paper_id: PMID or arXiv ID
title: Full title
authors: First author et al.
source: PubMed/arXiv
publication_date: YYYY-MM-DD
journal: Journal name
doi: DOI link

# Structured extraction
study_type:
  - clinical trial
  - cohort study
  - case report/series
  - review/meta-analysis
  - basic science/animal
  - computational/AI

population:
  adult_dm: true/false
  juvenile_dm: true/false
  amyopathic_dm: true/false
  sample_size: N

autoantibodies:
  - anti-MDA5
  - anti-Mi-2
  - anti-TIF1γ
  - anti-NXP2
  - anti-SAE
  - anti-Jo-1/ARS
  - anti-HMGCR
  - anti-SRP
  - other: [specify]

key_findings:
  summary: "1-2 sentence main finding"
  details:
    - point 1
    - point 2

clinical_relevance:
  diagnosis: true/false
  treatment: true/false
  prognosis: true/false
  biomarker: true/false

complications:
  ILD: true/false
  cancer: true/false
  calcinosis: true/false
  other: [specify]

treatment_mentions:
  - drug name

novelty_score: high/medium/low  # Based on new findings
relevance_score: high/medium/low  # Based on user focus areas
```

### 3.2 Extraction Workflow

```markdown
For each paper in merged list:

1. Get full article details (if available via MCP)
2. Parse abstract for key information
3. Extract structured fields
4. Calculate relevance score
5. Tag with categories
6. Add to papers_database.md

Priority order:
- High: New treatments, biomarkers, clinical trials
- Medium: Case series, reviews, imaging studies
- Low: Case reports (unless novel presentation)
```

### 3.3 Output: papers_database.md

```markdown
# 皮肌炎文献数据库

## 文献统计
- PubMed: XX 篇
- arXiv: X 篇
- 总计: XX 篇
- 时间范围: YYYY-MM-DD 至 YYYY-MM-DD

---

## Paper 1
**ID:** PMID: 12345678
**标题:** [Title]
**作者:** [First Author] et al.
**期刊:** [Journal], [Date]
**DOI:** [Link]

**研究类型:** 临床队列研究
**人群:** 成人皮肌炎 (N=50)
**自身抗体:** anti-MDA5 (60%), anti-Mi-2 (20%)

**主要发现:**
- 发现1
- 发现2

**临床意义:** 诊断/治疗/预后
**新颖性:** 高 | 相关性: 高

**标签:** #MDA5 #ILD #治疗

---
[Continue for all papers...]
```

---

## Phase 4: Analysis & Summary

### 4.1 Categorization Framework

```yaml
categories:
  pathogenesis:
    keywords: ["pathogenesis", "mechanism", "inflammation", "autoimmunity", 
               "type I interferon", "complement", "cytotoxic"]
    
  autoantibodies:
    keywords: ["antibody", "autoantibody", "MDA5", "Mi-2", "TIF1", 
               "NXP2", "SAE", "Jo-1", "ARS", "biomarker"]
    
  diagnosis_imaging:
    keywords: ["diagnosis", "MRI", "ultrasound", "PET", "biopsy",
               "histopathology", "dermoscopy", "criteria"]
    
  treatment:
    keywords: ["treatment", "therapy", "glucocorticoid", "immunosuppress",
               "biologic", "JAK inhibitor", "rituximab", "IVIG", "clinical trial"]
    
  prognosis_complications:
    keywords: ["prognosis", "outcome", "mortality", "ILD", 
               "interstitial lung", "cancer", "malignancy", "calcinosis"]
    
  juvenile_dm:
    keywords: ["juvenile", "pediatric", "childhood", "JDM"]
    
  cancer_associated:
    keywords: ["paraneoplastic", "malignancy", "cancer-associated", 
               "tumor", "neoplasm", "screening"]
    
  amyopathic:
    keywords: ["amyopathic", "clinically amyopathic", "CADM", "hypomyopathic"]
```

### 4.2 Trend Analysis

```markdown
For each category:

1. Count papers
2. Identify common themes
3. Note new developments:
   - New treatment approaches
   - Novel biomarkers
   - Updated guidelines
   - Emerging complications

4. Compare with previous period (if data available)
```

### 4.3 Output: literature_report_[date].md

```markdown
# 皮肌炎文献分析报告

**生成日期:** YYYY-MM-DD
**时间范围:** YYYY-MM-DD 至 YYYY-MM-DD (近6个月)

---

## 📊 概览

| 来源 | 文献数量 |
|------|----------|
| PubMed | XX |
| arXiv | X |
| **总计** | **XX** |

### 研究类型分布
- 临床研究: XX篇
- 基础研究: XX篇
- 综述: XX篇
- 病例报告: XX篇

---

## 🔥 研究热点 Top 5

1. **抗MDA5抗体与间质性肺病** (XX篇)
   - 主要发现摘要...
   
2. **JAK抑制剂治疗** (XX篇)
   - 主要发现摘要...

3. **皮肌炎相关肿瘤筛查** (XX篇)
   - 主要发现摘要...

4. **幼年型皮肌炎钙质沉着** (XX篇)
   - 主要发现摘要...

5. **新型生物标志物** (XX篇)
   - 主要发现摘要...

---

## 📚 分类汇总

### 1. 发病机制研究 (XX篇)

**主要进展:**
- [进展1]
- [进展2]

**代表性文献:**
1. [Title] - [First Author] et al. - [Journal]
   - 关键发现: ...

---

### 2. 自身抗体与生物标志物 (XX篇)

**抗体分布:**
| 抗体类型 | 文献数 | 主要关联 |
|----------|--------|----------|
| anti-MDA5 | XX | ILD, RP |
| anti-TIF1γ | XX | 恶性肿瘤 |
| anti-Mi-2 | XX | 良好预后 |
| anti-NXP2 | XX | 钙质沉着 |

---

### 3. 治疗进展 (XX篇)

**新药/新方案:**
- [药物1]: [简述]
- [药物2]: [简述]

**临床试验:**
- [Trial name]: [Status, Key results]

---

### 4. 间质性肺病 (XX篇)

**关键发现:**
- [发现1]
- [发现2]

---

### 5. 肿瘤相关性 (XX篇)

**筛查建议更新:**
- [建议1]

---

### 6. 幼年型皮肌炎 (XX篇)

**主要进展:**
- [进展1]

---

## 🆕 重要发现 Highlights

### 突破性发现
1. **[发现标题]**
   - 来源: [Paper]
   - 意义: [Why important]

### 新兴研究方向
1. [方向1]
2. [方向2]

---

## 📋 完整文献清单

### 高相关性文献 (推荐阅读)
1. [PMID] [Title] - [Author] - [Journal]
2. ...

### 其他相关文献
1. [PMID] [Title] - [Author] - [Journal]
2. ...

---

## 📈 趋势分析

### 研究趋势
- [趋势1]
- [趋势2]

### 待解决问题
- [问题1]
- [问题2]

---

## 📌 下次检索建议

- 时间范围: [建议]
- 关注重点: [基于本次发现的建议]
```

---

## Execution Commands

### Start New Analysis
```
User: "帮我抓取近半年的皮肌炎文献"
User: "分析最近3个月MDA5抗体的研究进展"
```

### Update Existing Analysis
```
User: "更新皮肌炎文献分析，增加最近1个月的新文献"
User: "补充anti-TIF1γ相关的研究"
```

### Focus on Specific Area
```
User: "重点关注皮肌炎治疗进展"
User: "只要间质性肺病相关的文献"
```
