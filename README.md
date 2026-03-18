# Dermatomyositis Literature Analyzer Skill

# 皮肌炎文献分析器

A comprehensive skill for fetching, extracting, and analyzing dermatomyositis literature from PubMed and arXiv.

## Structure

```
dermatomyositis-literature-skill/
├── SKILL.md                              # Main skill definition
└── references/
    ├── WORKFLOW.md           # 4-phase workflow
    ├── TEMPLATES.md          # Extraction templates
    ├── QUERY_STRATEGIES.md  # Search strategies
    ├── ANALYSIS_FRAMEWORK.md # Analysis framework
    └── MCP_SETUP.md         # MCP configuration
```

## Quick Start

```bash
# Initialize project
python init_project.py --time-range 6months

# Or specify custom parameters
python init_project.py --time-range 3 --focus MDA5

# Or run analysis
python run_analysis.py
```

## Usage Examples

```
User: "帮我抓取近半年的皮肌炎文献并分析"
User: "分析最近3个月皮肌炎的研究进展"
User: "收集皮肌炎MDA5抗体的最新研究"
User: "重点关注皮肌炎治疗进展"
```

## Configuration

| Parameter | Default | Description |
|-----------|---------|-------------|
| `time_range` | 6 months | Lookback period (1/3/6/12 months) |
| `max_papers` | 100 | Maximum papers per source |
| `focus_areas` | all | Specific topics to prioritize |
| `include_preprints` | true | Include arXiv preprints |

## Dependencies

- **PubMed MCP Server** - For clinical literature
- **arXiv MCP Server** - For AI/ML applications (limited)
- **WebSearch** - Fallback if MCP unavailable

## Features

- Multi-source literature fetching (PubMed, arXiv)
- Intelligent information extraction
- Autoantibody-aware analysis
- Categorized summarization
- Trend identification
- Quality-controlled output

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Main skill definition and workflow |
| `references/WORKFLOW.md` | Detailed 4-phase workflow |
| `references/templates.md` | Paper extraction templates |
| `references/query_strategies.md` | PubMed/arXiv search queries |
| `references/analysis_framework.md` | Categorization and analysis framework |
| `references/mcp_setup.md` | MCP server configuration |

## License

MIT License
