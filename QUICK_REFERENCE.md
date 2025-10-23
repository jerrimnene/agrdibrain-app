# 🚀 Quick Reference Card - Web Search Integration

## Start Everything

```bash
# Terminal 1: Backend
cd /Users/providencemtendereki/zim_ai_factory/backend
python api_server.py

# Terminal 2: Frontend  
cd /Users/providencemtendereki/zim_ai_factory/frontend
npm run dev
```

## Test It Works

```bash
cd /Users/providencemtendereki/zim_ai_factory
python test_web_integration.py
```

## Key Files

| File | Purpose |
|------|---------|
| `backend/config/trusted_domains.json` | List of 100+ trusted domains |
| `backend/rag_engine.py` | Fetches web sources |
| `backend/agents/coordinator_evidence.py` | Formats sources for API |
| `frontend/src/app/page.tsx` | Displays clickable links |

## Configuration

### Add Trusted Domain
Edit `backend/config/trusted_domains.json`:
```json
"your-domain.com"
```

### Change Web Result Count
Edit `backend/rag_engine.py` line 134:
```python
max_results=3  # Change this
```

### Change Timeout
Edit `backend/rag_engine.py` line 158:
```python
web_thread.join(timeout=5)  # Change seconds
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No web sources | Run `python backend/tools/web_search.py` |
| Backend error | Check Ollama running: `ollama serve` |
| Frontend error | Check console, verify API on port 8000 |
| Links not clickable | Check source.type === "web" in response |

## What Users See

### Web Source (Clickable)
```
🌐  FAO Zimbabwe Agricultural Guide    📤
    fao.org
```

### Document Source
```
📄  zimbabwe_maize_natural_regions.json
```

## Performance

- Local docs: **< 1 second**
- Web search: **2-5 seconds** (parallel)
- Total: **3-6 seconds**

## Documentation

- **Quick Start:** `README_WEB_SEARCH.md`
- **Full Guide:** `WEB_SEARCH_INTEGRATION.md`
- **Visual Guide:** `VISUAL_GUIDE.md`
- **Changes:** `CHANGES_SUMMARY.md`

## Common Commands

```bash
# Test web search alone
python backend/tools/web_search.py

# Check trusted domains loaded
grep "Loaded" backend/logs.txt

# Build frontend for production
cd frontend && npm run build

# Check dependencies
pip list | grep duckduckgo
```

## Architecture

```
Question → Frontend → API → Coordinator → RAG Engine
                                              ├→ ChromaDB (docs)
                                              └→ DuckDuckGo (web)
                                              ↓
                                         Structured Sources
                                              ↓
                                         Frontend Display
```

## Quick Tips

✅ **DO:**
- Keep trusted domains updated
- Test with specific Zimbabwe queries
- Monitor backend logs for issues
- Check web search timeout if slow

❌ **DON'T:**
- Add untrusted domains
- Set max_results too high (slow)
- Remove security attributes from links
- Ignore backend errors

## Support

1. Check backend logs
2. Test web search: `python backend/tools/web_search.py`
3. Verify API response structure
4. Check browser DevTools console

---

**🎉 Everything you need on one page!**
