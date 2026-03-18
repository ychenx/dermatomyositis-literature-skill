# 4-Phase Literature Analysis Workflow

> **日志记录**: 每个阶段的执行过程都会自动记录到 `log/[date].log` 文件中。

---

## Phase 1: Configuration & Initialization

### 1.0 初始化日志

```markdown
在开始执行前，创建当日日志文件:

log/2026-03-18.log

记录内容:
- 执行开始时间
- 配置参数
- 项目结构
```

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
├── log/                           # 执行日志目录
│   └── YYYY-MM-DD.log             # 当日执行日志
├── raw_data/
│   ├── pubmed_results.json        # Raw PubMed results
│   └── arxiv_results.json         # Raw arXiv results
├── papers_database.md             # Extracted paper info
├── literature_report_[date].md    # Final analysis report
└── figures/                       # Charts/visualizations (optional)
```

### 1.3 初始化执行日志

**日志记录内容:**
```markdown
================================================================================
执行日志: 皮肌炎文献分析
日期: YYYY-MM-DD HH:MM:SS
================================================================================

[PHASE 1] 配置与初始化
----------------------------------------
## 配置参数
- 时间范围: [start] 至 [end] (近X个月)
- 最大文献数: N篇/来源
- 关注领域: [areas]
- 输出目录: reports/
```

### 1.3 Confirm with User

Before proceeding, confirm:
- Time range
- Specific focus areas (or all topics)
- Any specific antibodies of interest
- Any exclusion criteria

### 1.4 记录配置日志

```markdown
📝 LOG: Phase 1 配置
记录到: log/[date].log

内容:
- 执行开始时间
- 时间范围: [start] 至 [end]
- 数据源配置: PubMed (max=N), arXiv (max=N)
- 关注领域: [areas]
- 输出目录: reports/
```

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

### 2.4 记录检索日志

**每次搜索后立即记录到日志:**

```markdown
📝 LOG: Phase 2 检索
记录到: log/[date].log

#### 搜索 #N: [搜索主题]
- 数据源: PubMed/arXiv
- 搜索词: [完整查询语句]
- 时间过滤: [start] 至 [end]
- 结果数量: N篇
- PMID/ID列表: [前10个ID], ...
- 耗时: X.X秒

#### 检索汇总
- 总搜索次数: N
- 总结果数: N篇 (含重复)
- 去重后: N篇
- 总耗时: X.X秒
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
7. 📝 LOG: 记录提取结果

Priority order:
- High: New treatments, biomarkers, clinical trials
- Medium: Case series, reviews, imaging studies
- Low: Case reports (unless novel presentation)
```

### 3.3 记录提取日志

**每批文献提取后记录到日志:**

```markdown
📝 LOG: Phase 3 提取
记录到: log/[date].log

#### 批次 #N (X篇)
- PMID列表: [PMID1, PMID2, ...]
- 获取成功: X篇
- 获取失败: X篇
- 耗时: X.X秒

#### 提取详情 - PMID: [PMID]
- 标题: [Title]
- 作者: [First Author] et al.
- 期刊: [Journal]
- 研究类型: [Type]
- 人群: [Population]
- 自身抗体: [Antibodies]
- 主要发现:
  - [Finding 1]
  - [Finding 2]
- 临床意义: [Diagnosis/Treatment/Prognosis]
- 新颖性: High/Medium/Low | 相关性: High/Medium/Low
- 标签: #[tag1] #[tag2]

#### 提取汇总
- 总提取: X篇
- 高相关性: X篇
- 中相关性: X篇
- 低相关性: X篇
- 总耗时: X分钟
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

### 4.3 Trend Analysis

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

### 4.4 记录分析日志

**每个分类聚合后记录到日志:**

```markdown
📝 LOG: Phase 4 分析与汇总
记录到: log/[date].log

#### 分类聚合: [类别名称]
- 文献数: N篇
- 高相关文献: N篇
- 主要发现:
  1. [Finding 1] (PMID: XXX)
  2. [Finding 2] (PMID: XXX)
  ...

#### 趋势分析
- 热点领域: [List]
- 新兴方向: [List]
- 与前期对比: [Comparison]

#### 报告生成
- 主报告: reports/literature_report_[date].md
- HTML版本: reports/literature_report_[date].html
- DOCX版本: reports/literature_report_[date].docx
- 格式转换状态: [Success/Failed]
```

---

### 4.5 Output: literature_report_[date].md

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

### 4.5 记录分析日志

**在完成分析后记录到日志:**

```markdown
📝 LOG: Phase 4 分析与汇总
记录到: log/[date].log

#### 分类聚合
| 类别 | 文献数 | 高相关 | 主要发现 |
|------|--------|--------|----------|
| 抗MDA5+ILD | 151 | 8 | Tofacitinib新标准, HRCT风险分层 |
| JAK抑制剂 | 49 | 6 | Baricitinib治疗JDM长期疗效 |
| ... | ... | ... | ... |

#### 趋势分析
- 研究热点: [热点列表]
- 新兴方向: [方向列表]
- 与前期对比: [对比内容]

#### 报告生成
- Markdown: [文件路径] (X KB)
- HTML: [文件路径] (x kb)
- DOCX: [文件路径] (x kb)
- 生成耗时: X秒

================================================================================
执行完成
时间: [YYYY-MM-DD HH:MM:SS]
总耗时: X分钟
================================================================================

## 执行统计
- Phase 1 (配置): X分钟
- Phase 2 (检索). X分钟 (X次搜索)
- Phase 3 (提取): X分钟 (X篇文献)
- Phase 4 (分析). X分钟

## 输出文件
- reports/literature_report_[date].md (X.X KB)
- reports/literature_report_[date].html (X.X KB)
- reports/literature_report_[date].docx (X.X KB)
- log/[date].log (本文件)

## 检索统计
- PubMed搜索: X次
- arXiv搜索: X次
- 总检索文献: X篇 (含重复)
- 去重后: ~X篇
- 提取详情: X篇
- 高相关性: X篇

## 下次执行建议
- 时间范围: [建议]
- 关注重点: [基于本次发现的建议]
- 新增检索: [建议新查询]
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
