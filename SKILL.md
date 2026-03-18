---
name: dermatomyositis-literature-analyzer
description: >
  Fetch, extract, and analyze recent literature on dermatomyositis (DM) from 
  arXiv and PubMed. Use when user requests "皮肌炎文献", "dermatomyositis papers",
  "DM research update", "肌炎文献汇总", or needs systematic collection and 
  analysis of dermatomyositis-related publications. Covers adult DM, juvenile DM,
  amyopathic DM, anti-synthetase syndrome, and related autoantibodies.
metadata:
  author: user
  version: "1.0.0"
  category: literature-analysis
  domain: rheumatology/dermatology
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - WebSearch
  - WebFetch
  - mcp__arxiv-mcp-server__search_papers
  - mcp__arxiv-mcp-server__download_paper
  - mcp__arxiv-mcp-server__read_paper
  - mcp__pubmed-mcp-server__pubmed_search_articles
  - mcp__pubmed-mcp-server__pubmed_get_article_details
---

# Dermatomyositis Literature Analyzer

Systematically fetch, extract key information, and analyze recent dermatomyositis 
literature from arXiv and PubMed.

## Quick Start

```
User: "帮我抓取近半年的皮肌炎文献并分析"
User: "分析最近3个月皮肌炎的研究进展"
User: "收集皮肌炎MDA5抗体的最新研究"
```

**Default output:** `literature_report_[date].md` with categorized findings.

---

## Core Capabilities

### 1. Multi-Source Literature Fetching
- **PubMed**: Clinical studies, case reports, reviews, guidelines
- **arXiv**: AI/ML applications, computational methods (if applicable)

### 2. Intelligent Information Extraction
- Study type & design
- Key findings & conclusions
- Population characteristics
- Autoantibody profiles
- Treatment outcomes
- Novel biomarkers

### 3. Categorized Analysis
- Group by research theme
- Identify emerging trends
- Highlight breakthrough findings
- Track antibody-specific research

---

## Workflow Overview

| Phase | Task | Output |
|-------|------|--------|
| **1. Config** | Set time range, keywords, focus areas | `config.json` |
| **2. Fetch** | Query arXiv + PubMed in parallel | Raw papers list |
| **3. Extract** | Extract structured info per paper | `papers_database.md` |
| **4. Analyze** | Categorize, summarize, identify trends | `literature_report_[date].md` |

See [references/WORKFLOW.md](references/WORKFLOW.md) for detailed procedures.

---

## Search Keywords

### Core Terms
```
Primary: "dermatomyositis", "dermatomyositis OR DM AND myositis"
Related: "polymyositis", "inclusion body myositis", "antisynthetase syndrome",
         "immune-mediated necrotizing myopathy", "overlap myositis"
```

### Autoantibodies
```
"anti-MDA5", "anti-Mi-2", "anti-TIF1γ", "anti-NXP2", "anti-SAE",
"anti-Jo-1", "anti-ARS", "anti-HMGCR", "anti-SRP", "anti-PL-7", "anti-PL-12"
```

### Clinical Topics
```
"interstitial lung disease AND dermatomyositis", "cancer-associated dermatomyositis",
"juvenile dermatomyositis", "amyopathic dermatomyositis", "clinically amyopathic DM",
"mechanic's hands", "Gottron papules", "heliotrope rash"
```

### Treatments
```
"rituximab dermatomyositis", "JAK inhibitor dermatomyositis", 
"IVIG dermatomyositis", "tocilizumab myositis", "abatacept myositis"
```

See [references/QUERY_STRATEGIES.md](references/QUERY_STRATEGIES.md) for full strategies.

---

## Output Structure

```markdown
# 皮肌炎文献分析报告 [日期范围]

## 📊 概览
- 检索时间范围: [start] - [end]
- 检索来源: PubMed (N篇), arXiv (N篇)
- 总计: N 篇文献

## 🔥 研究热点
- [热点1]: N篇文献
- [热点2]: N篇文献
- ...

## 📚 分类汇总

### 1. 发病机制研究
### 2. 生物标志物与自身抗体
### 3. 诊断与影像学
### 4. 治疗进展
### 5. 预后与并发症
### 6. 幼年型皮肌炎
### 7. 肿瘤相关性皮肌炎

## 🆕 重要发现
- [发现1]
- [发现2]

## 📋 文献清单
[详细列表]

## 📈 趋势分析
- 研究趋势
- 新兴方向
```

---

## Configuration Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `time_range` | 6 months | Lookback period (1/3/6/12 months) |
| `max_papers` | 100 | Maximum papers per source |
| `focus_areas` | all | Specific topics to prioritize |
| `include_preprints` | true | Include arXiv preprints |
| `min_relevance` | medium | Relevance filter (high/medium/low) |

---

## Execution Logging

所有执行步骤自动记录到 `log/[date].log` 文件中。

### 日志内容

| 阶段 | 记录内容 |
|------|----------|
| **Phase 1** | 配置参数、时间范围、数据源设置 |
| **Phase 2** | 搜索词、结果数量、PMID/arXiv ID列表、耗时 |
| **Phase 3** | 文献标题、提取内容、关键发现、相关性评分 |
| **Phase 4** | 分类聚合、趋势分析、报告生成 |

### 日志示例

```
log/2026-03-18.log

[PHASE 2] 文献检索
#### 搜索 #1: 广泛皮肌炎
- 搜索词: "dermatomyositis"[MeSH Terms]
- 结果数量: 749篇
- PMID列表: 39884766, 40244108, ...
- 耗时: 2.3秒
```

详见 [references/LOGGING.md](references/LOGGING.md)

---

## Reference Files

| File | Purpose |
|------|---------|
| [references/WORKFLOW.md](references/WORKFLOW.md) | 4-phase workflow details |
| [references/QUERY_STRATEGIES.md](references/QUERY_STRATEGIES.md) | Search query patterns |
| [references/TEMPLATES.md](references/TEMPLATES.md) | Extraction templates |
| [references/ANALYSIS_FRAMEWORK.md](references/ANALYSIS_FRAMEWORK.md) | Categorization framework |
| [references/MCP_SETUP.md](references/MCP_SETUP.md) | MCP server configuration |
| [references/LOGGING.md](references/LOGGING.md) | Execution logging specification |
