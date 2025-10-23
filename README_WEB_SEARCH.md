# 🌐 AgriBrain Web Search - Quick Start

## What Changed?

Your chat interface now searches **web sources** alongside your documents and displays **clickable citation links**!

## 🚀 How to Use

### 1. Start the Backend
```bash
cd /Users/providencemtendereki/zim_ai_factory/backend
python api_server.py
```

Should see:
```
🚀 Initializing AgriBrain Evidence Engine...
✅ Loaded 100+ trusted Zimbabwe agriculture domains
```

### 2. Start the Frontend
```bash
cd /Users/providencemtendereki/zim_ai_factory/frontend
npm run dev
```

Open: http://localhost:3000

### 3. Ask a Question

Try these:
- "What are the best maize varieties for Zimbabwe?"
- "Latest tobacco farming techniques"
- "Rainfall patterns in Mashonaland"

### 4. See the Results!

You'll get:
- ✅ Evidence-backed answer with [1][2][3] citations
- ✅ **Clickable web source cards** (🌐 Globe icon)
- ✅ Document sources (📄 File icon)

## 🧪 Test It

Run the test script:
```bash
cd /Users/providencemtendereki/zim_ai_factory
python test_web_integration.py
```

Should output:
```
✅ SUCCESS! Web sources are being fetched and structured correctly!
🎉 Your chat interface will now show clickable web links!
```

## 📚 What Was Added

1. **100+ Trusted Domains** - From FAO, World Bank, universities, Zimbabwe gov sites
2. **Web Search Integration** - DuckDuckGo searches trusted sites only
3. **Clickable Links** - Beautiful cards with titles, domains, and external link icons
4. **Structured Sources** - Backend returns type (web/document), title, URL

## 🎨 What Users See

### Web Sources (Clickable):
```
🌐  FAO Zimbabwe Agricultural Guide    📤
    fao.org
```

### Document Sources:
```
📄  zimbabwe_maize_natural_regions.json
```

## 📖 Full Documentation

- **Complete Guide:** [WEB_SEARCH_INTEGRATION.md](WEB_SEARCH_INTEGRATION.md)
- **Visual Guide:** [VISUAL_GUIDE.md](VISUAL_GUIDE.md)
- **Test Script:** [test_web_integration.py](test_web_integration.py)

## 🔧 Configuration

### Add more trusted domains:
Edit `backend/config/trusted_domains.json`

### Change number of web results:
Edit `backend/rag_engine.py` line 134:
```python
max_results=3  # Change this number
```

## ⚡ Performance

- Local docs: < 1 second
- Web search: 2-5 seconds (parallel, non-blocking)
- Total: 3-6 seconds

## 🎯 Key Features

- ✅ Only searches **trusted domains** (no spam)
- ✅ Web search runs **in parallel** (doesn't slow down doc search)
- ✅ **Clickable links** open in new tab
- ✅ **Dark mode** support
- ✅ **Mobile responsive**
- ✅ **Hover effects** on web sources

## 📊 What You'll Notice

1. **More comprehensive answers** - Web supplements your documents
2. **Better citations** - Users can verify information
3. **Professional look** - Clickable sources feel more credible
4. **International sources** - FAO, World Bank, USAID, etc.

## 🆘 Troubleshooting

### No web sources appearing?
```bash
# Test web search directly
cd backend
python tools/web_search.py
```

### Backend error?
- Make sure Ollama is running: `ollama serve`
- Check ChromaDB vector store exists
- Verify `duckduckgo-search` is installed: `pip install duckduckgo-search`

### Frontend not showing links?
- Check browser console for errors
- Verify API response structure in Network tab
- Make sure backend is running on port 8000

## 🎉 That's It!

Your AgriBrain now provides **evidence-backed answers with clickable citations from trusted international sources**!

---

**Questions?** Check the full guides in `WEB_SEARCH_INTEGRATION.md` and `VISUAL_GUIDE.md`
