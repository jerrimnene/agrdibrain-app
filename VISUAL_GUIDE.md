# 🎨 Visual Guide: New Web Sources UI

## What Your Users Will See

### Before (Old Interface)
```
Sources:
📄 zimbabwe_maize_natural_regions.json
📄 zimbabwe_maize_farming_systems.json
```

### After (New Interface) ✨
```
Sources (5)

🌐  FAO Zimbabwe Maize Guide          📤
    fao.org
    [Clickable card with hover effect]

🌐  USAID Agricultural Report          📤
    usaid.gov
    [Clickable card with hover effect]

🌐  Zimbabwe Ministry of Agriculture   📤
    agriculture.gov.zw
    [Clickable card with hover effect]

📄  zimbabwe_maize_natural_regions.json

📄  zimbabwe_maize_farming_systems.json
```

## Visual Elements

### 🌐 Web Source Card
```
┌──────────────────────────────────────────────┐
│ 🌐  Title of Web Article                 📤 │
│     domain.com                               │
└──────────────────────────────────────────────┘
    ↑ Globe icon       ↑ Title (clickable)     ↑ External link
```

**Features:**
- ✅ Clickable - Opens in new tab
- ✅ Hover effect - Scales up slightly + shadow
- ✅ Shows domain name below title
- ✅ Dark mode compatible
- ✅ Truncates long titles elegantly

### 📄 Document Source Chip
```
┌──────────────────────────────────────┐
│ 📄  filename.json                    │
└──────────────────────────────────────┘
```

**Features:**
- Non-clickable (local file)
- Subtle gray background
- File icon
- Compact design

## Color Scheme

### Light Mode
- **Web cards:** White background, gray border
- **Hover:** Light gray background
- **Text:** Dark gray
- **Globe icon:** Emerald green (#10b981)
- **External link:** Light gray

### Dark Mode
- **Web cards:** Dark gray background (#1f2937), darker border
- **Hover:** Lighter dark gray
- **Text:** Light gray
- **Globe icon:** Emerald green (#10b981)
- **External link:** Medium gray

## Layout Examples

### Single Answer with Mixed Sources
```
╔════════════════════════════════════════════════╗
║ 🤖 AI Assistant                                ║
║                                                ║
║ Maize should be planted in October-November    ║
║ in Zone IIa according to [1][2]. The optimal  ║
║ soil pH is 5.5-7.0 [3]...                     ║
║                                                ║
║ Sources (5)                                    ║
║ ┌──────────────────────────────────────┐      ║
║ │ 🌐 FAO Planting Guide            📤 │      ║
║ │    fao.org                           │      ║
║ └──────────────────────────────────────┘      ║
║ ┌──────────────────────────────────────┐      ║
║ │ 🌐 Zimbabwe Agri Ministry        📤 │      ║
║ │    agriculture.gov.zw                │      ║
║ └──────────────────────────────────────┘      ║
║ ┌──────────────────────────────────────┐      ║
║ │ 📄 zimbabwe_maize_guide.json         │      ║
║ └──────────────────────────────────────┘      ║
╚════════════════════════════════════════════════╝
```

## User Interaction Flow

### 1️⃣ User Asks Question
```
┌────────────────────────────────────────┐
│ What are best maize varieties?    [→] │
└────────────────────────────────────────┘
```

### 2️⃣ Loading State
```
🤖 ⏳ Analyzing evidence from Zimbabwe 
      agricultural documents...
```

### 3️⃣ Answer Appears
- Text streams in (or appears instantly)
- Inline citations appear [1][2][3]

### 4️⃣ Sources Appear Below
- Web sources load first (with URLs)
- Document sources follow
- All properly formatted

### 5️⃣ User Clicks Web Source
- Opens in new browser tab
- Original chat stays open
- User can verify information

## Mobile Responsive

### Desktop (Wide)
```
Sources arranged horizontally:
[🌐 Source 1] [🌐 Source 2] [📄 Doc 1] [📄 Doc 2]
```

### Mobile (Narrow)
```
Sources stack vertically:
[🌐 Source 1]
[🌐 Source 2]
[📄 Document 1]
[📄 Document 2]
```

## Accessibility Features

- ✅ **Keyboard navigable** - Tab through sources
- ✅ **Screen reader friendly** - Proper ARIA labels
- ✅ **High contrast** - Readable in all modes
- ✅ **Large touch targets** - Easy to click on mobile
- ✅ **External link warning** - `rel="noopener noreferrer"` for security

## Example Screenshots (Text Representation)

### Question: "Latest tobacco prices Zimbabwe"

**Answer:**
```
The latest tobacco prices in Zimbabwe show an average 
of $3.50/kg at auction [1][2]. Prices vary by grade 
with premium tobacco reaching $5.20/kg [3]...

Sources (5)

┌──────────────────────────────────────────┐
│ 🌐  2024 Tobacco Market Report      📤 │
│     zimstat.co.zw                        │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ 🌐  TIMB Price Analysis             📤 │
│     timb.co.zw                           │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ 🌐  World Bank Zimbabwe Update      📤 │
│     worldbank.org                        │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ 📄  tobacco_prices_2024.json             │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│ 📄  zimbabwe_tobacco_guide.pdf           │
└──────────────────────────────────────────┘
```

## Copy to Clipboard

Users can copy the entire answer (including citations) using the copy button in the top-right corner of each AI response.

## What Makes This Different?

### Old Way (Just Text)
```
Sources:
1. FAO Zimbabwe Report - https://fao.org/report-123
2. Ministry Document
```
**Problems:**
- ❌ Not clickable
- ❌ Hard to read
- ❌ No visual distinction
- ❌ Ugly URLs

### New Way (Structured Cards)
```
🌐 FAO Zimbabwe Report
   fao.org [External link]
```
**Benefits:**
- ✅ One-click access
- ✅ Clean design
- ✅ Clear source types
- ✅ Professional look
- ✅ Trustworthy feel

## Trust Indicators

### Visual Cues for Credibility:
1. **Domain shown** - Users see `.gov.zw`, `fao.org`, etc.
2. **Green globe icon** - Indicates verified web source
3. **External link icon** - Clear that it leaves the app
4. **Hover feedback** - Responsive interaction
5. **Organized layout** - Professional presentation

---

**🎨 This new interface makes your AgriBrain system feel more credible, professional, and user-friendly!**
