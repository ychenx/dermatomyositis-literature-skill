# MCP Server Configuration

## Required MCP Servers

### 1. PubMed MCP Server

```json
{
  "mcpServers": {
    "pubmed-mcp-server": {
      "command": "uvx",
      "args": ["pubmed-mcp-server"],
      "env": {
        "NCBI_API_KEY": "your_ncbi_api_key_here"
      }
    }
  }
}
```

**Available Tools:**
- `pubmed_search_articles` - Search PubMed database
- `pubmed_get_article_details` - Get detailed article information

**API Key (Recommended):**
1. Register at NCBI: https://www.ncbi.nlm.nih.gov/account/
2. Generate API key in Settings
3. With API key: 10 requests/second (vs 3 without)

### 2. arXiv MCP Server

```json
{
  "mcpServers": {
    "arxiv-mcp-server": {
      "command": "uvx",
      "args": ["arxiv-mcp-server"],
      "env": {
        "ARXIV_STORAGE_PATH": "/path/to/papers"
      }
    }
  }
}
```

**Available Tools:**
- `search_papers` - Search arXiv database
- `download_paper` - Download PDF
- `read_paper` - Extract content from PDF

### 3. Full Configuration Example

```json
{
  "mcpServers": {
    "pubmed-mcp-server": {
      "command": "uvx",
      "args": ["pubmed-mcp-server"],
      "env": {
        "NCBI_API_KEY": "your_key_here"
      }
    },
    "arxiv-mcp-server": {
      "command": "uvx", 
      "args": ["arxiv-mcp-server"],
      "env": {
        "ARXIV_STORAGE_PATH": "./papers"
      }
    }
  }
}
```

---

## Tool Usage Examples

### PubMed Search

```javascript
// Basic search
pubmed_search_articles({
  query: "dermatomyositis AND (2024/09/01[Date - Publication] : 2025/03/01[Date - Publication])",
  max_results: 100
})

// Get article details
pubmed_get_article_details({
  pmid: "12345678"
})
```

### arXiv Search

```javascript
// Search papers
search_papers({
  query: "dermatomyositis OR myositis",
  max_results: 50
})

// Download and read
download_paper({
  paper_id: "2401.12345"
})

read_paper({
  paper_id: "2401.12345"
})
```

---

## Fallback: Web Search

If MCP servers are unavailable, use WebSearch:

```javascript
// PubMed via web
WebSearch({
  query: "site:pubmed.ncbi.nlm.nih.gov dermatomyositis 2024"
})

// Google Scholar
WebSearch({
  query: "dermatomyositis recent advances 2024 site:scholar.google.com"
})
```

---

## Rate Limits & Best Practices

| Source | Rate Limit | Best Practice |
|--------|------------|---------------|
| PubMed (no key) | 3 req/sec | Batch queries, use API key |
| PubMed (with key) | 10 req/sec | Still batch when possible |
| arXiv | 1 req/3 sec | Add delays between requests |
| WebSearch | Varies | Use sparingly, cache results |

---

## Troubleshooting

### PubMed "API rate exceeded"
- Add NCBI_API_KEY to configuration
- Reduce request frequency
- Batch multiple PMIDs in single request

### arXiv timeout
- Reduce max_results
- Add retry logic with exponential backoff
- Check network connectivity

### No results found
- Verify date range is correct
- Check spelling of medical terms
- Try broader search terms
- Use MeSH terms for PubMed
