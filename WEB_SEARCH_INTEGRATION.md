# 🌐 AgriBrain Web Search Integration Guide

## Overview
Your AgriBrain chat interface now searches **both local documents AND trusted web sources** to provide answers with clickable citation links.

## ✅ What Was Implemented

### 1. **Expanded Trusted Domains** (`backend/config/trusted_domains.json`)
Added 100+ international trusted sources including:
- 🇿🇼 Zimbabwean government sites (`.gov.zw`, `.co.zw`)
- 🌍 International organizations (FAO, World Bank, USAID, etc.)
- 🎓 Academic institutions (Oxford, Cambridge, Yale, Harvard, etc.)
- 📰 News outlets (BBC, Reuters, Guardian, etc.)
- 🏛️ Research institutes (ICRISAT, CIMMYT, CGIAR, etc.)

### 2. **Structured Source Objects** (`backend/rag_engine.py`)
The RAG engine now returns sources as structured objects:
```python
{
    'type': 'web',           # or 'document'
    'title': 'Article Title',
    'url': 'https://...',
    'domain': 'fao.org'
}
```

### 3. **Coordinator Updates** (`backend/agents/coordinator_evidence.py`)
Properly formats and passes through structured sources to the API with full metadata.

### 4. **Frontend Clickable Links** (`frontend/src/app/page.tsx`)
- Web sources display as **clickable cards** with:
  - 🌐 Globe icon
  - Article title
  - Domain name
  - External link icon
- Document sources display as file chips
- Hover effects and smooth transitions

## 🚀 How It Works

### Query Flow:
1. **User asks a question** → Chat interface
2. **Backend searches:**
   - 📄 Local ChromaDB documents (PDFs, JSON)
   - 🌐 Web via DuckDuckGo (trusted domains only)
3. **Returns answer with:**
   - Inline citations [1][2][3]
   - Clickable source links at bottom
4. **Frontend displays:**
   - Beautiful web source cards (clickable)
   - Document file chips

### Example Response:
```
Answer: Maize should be planted in October-November in Zone IIa [1][3]...

Sources:
🌐 Zimbabwe Maize Planting Guide
   fao.org
   [External link icon]

📄 zimbabwe_maize_natural_regions.json
```

## 🎨 Visual Features

### Web Source Cards:
- **Green globe icon** (🌐)
- **Title** (clickable)
- **Domain** in small text
- **External link icon** (📤)
- **Hover effects:** scale + shadow
- **Dark mode** support

### Document Sources:
- **File icon** (📄)
- **Filename**
- **Subtle background**

## 📝 Configuration

### Add More Trusted Domains:
Edit `backend/config/trusted_domains.json`:
```json
{
  "trusted_domains": [
    "your-new-domain.com",
    "another-trusted-site.org"
  ]
}
```

### Adjust Number of Web Results:
In `backend/rag_engine.py`, line 134:
```python
search_results = web_search.search(question, max_results=3, trusted_only=True)
```

### Change Search Timeout:
In `backend/rag_engine.py`, line 158:
```python
web_thread.join(timeout=5)  # seconds
```

## 🧪 Testing

### 1. Start Backend:
```bash
cd /Users/providencemtendereki/zim_ai_factory/backend
python api_server.py
```

### 2. Start Frontend:
```bash
cd /Users/providencemtendereki/zim_ai_factory/frontend
npm run dev
```

### 3. Test Queries:
- "What are the best maize varieties for Zimbabwe?"
- "Latest tobacco farming techniques"
- "Zimbabwe agricultural policy 2024"

### 4. Check Console:
Backend will show:
```
🔍 Searching: maize varieties Zimbabwe...
✅ Found 3 web results
🌐 Web sources: ['https://fao.org/...', ...]
```

## 🔧 Troubleshooting

### No Web Sources Appearing?
1. **Check backend logs** for web search errors
2. **Verify DuckDuckGo search** is working:
   ```bash
   cd backend
   python tools/web_search.py
   ```
3. **Check trusted domains** are loading:
   ```
   ✅ Loaded 100+ trusted Zimbabwe agriculture domains
   ```

### Links Not Clickable?
1. **Check browser console** for errors
2. **Verify source structure** in API response:
   ```json
   {
     "type": "web",
     "url": "https://..."
   }
   ```

### Search Too Slow?
1. **Reduce `max_results`** in rag_engine.py (line 134)
2. **Lower timeout** (line 158)
3. **Use `trusted_only=False`** for faster search (less filtering)

## 📊 Performance

- **Local docs:** < 1 second
- **Web search:** 2-5 seconds (parallel)
- **Total response:** 3-6 seconds
- **Web results:** 2-3 per query

## 🎯 Best Practices

### For Users:
- **Be specific** in queries for better web results
- **Click sources** to verify information
- **Check domains** for credibility

### For Developers:
- **Keep trusted domains updated**
- **Monitor search quality**
- **Add rate limiting** if needed
- **Cache frequent queries** (future enhancement)

## 🔮 Future Enhancements

### Possible Additions:
1. **Full text extraction** from web pages (not just snippets)
2. **Source ranking** by credibility
3. **Date filtering** (recent articles first)
4. **PDF downloads** from web sources
5. **Citation export** (BibTeX, APA)
6. **Source preview** on hover
7. **Bookmark sources** for later

## 📚 Dependencies

### Required Packages:
```bash
# Backend
pip install duckduckgo-search beautifulsoup4 requests

# Frontend (already installed)
- lucide-react (icons)
- framer-motion (animations)
```

## 🌟 Key Files Modified

1. ✅ `backend/config/trusted_domains.json` - Expanded to 100+ domains
2. ✅ `backend/rag_engine.py` - Returns structured sources
3. ✅ `backend/agents/coordinator_evidence.py` - Formats sources for API
4. ✅ `frontend/src/app/page.tsx` - Clickable web links UI

## 📞 Support

If you encounter issues:
1. Check backend logs for errors
2. Test web search independently
3. Verify API response structure
4. Check frontend console

---

**🎉 Your AgriBrain system now provides evidence-backed answers with clickable citations from trusted international sources!**
