# 🌾 AgriBrain - Zimbabwe Agricultural Intelligence System

AgriBrain is an evidence-based AI agricultural assistant designed specifically for Zimbabwean farmers, agronomists, and agricultural stakeholders. It combines AI-powered chat with practical farming tools to provide actionable insights based on local agricultural data.

![AgriBrain Screenshot](https://via.placeholder.com/800x400?text=AgriBrain+Dashboard)

## ✨ Features

### 🤖 AI Chat Assistant
- Evidence-based responses using RAG (Retrieval Augmented Generation)
- Answers queries about Zimbabwean farming practices, crops, and policies
- Sources cited from agricultural documents and research
- Chat history with conversation management
- Dark mode support

### 🧮 Gross Profit Calculator
- Calculate farming profitability for different crops
- Input costs: seeds, fertilizer, labor, equipment, transport
- Revenue projections based on yield and prices
- Instant profit/loss analysis

### 📊 Market Price Check
- Real-time agricultural market prices across Zimbabwe
- Coverage of major markets: Mbare Musika, Mutare Sakubva, Gweru Kudzanai, Masvingo Central
- Currency conversion (USD/ZWL)
- Price trends and comparisons
- 20+ crop types tracked

### 👥 Marketplace
- Connect buyers and sellers of agricultural products
- Filter by "Who's Buying" or "Who's Selling"
- Search by crop, location, or user
- Direct contact via phone, email, or messaging
- Post your own listings

## 🚀 Tech Stack

**Frontend:**
- Next.js 15
- React 18
- TypeScript
- Tailwind CSS
- Framer Motion (animations)
- Lucide React (icons)

**Backend:**
- Python 3.11+
- FastAPI
- LangChain
- Ollama (local LLM - Mistral)
- ChromaDB (vector database)
- Sentence Transformers

## 📋 Prerequisites

- Node.js 18+ and npm
- Python 3.11+
- Ollama installed locally
- Git

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/zim_ai_factory.git
cd zim_ai_factory
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Ollama and pull Mistral model
# Visit https://ollama.ai to install Ollama
ollama pull mistral
```

### 3. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# or using yarn
yarn install
```

### 4. Add Agricultural Documents (Optional)

Place PDF documents in `backend/data/` directory for the RAG system to index:
- Agricultural policies
- Crop guides
- Research papers
- Extension materials

## 🎯 Running the Application

### Start Backend (Terminal 1)

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

Backend will be available at: `http://localhost:8000`

### Start Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## 📚 API Endpoints

### Backend API
- `GET /query?q={question}` - Ask agricultural questions
- `GET /markets` - Get list of all markets
- `GET /market/{market_id}?currency={usd|zwl}` - Get prices for specific market

### Market IDs
- `mbare_musika` - Harare
- `mutare_sakubva` - Mutare
- `gweru_kudzanai` - Gweru
- `masvingo_central` - Masvingo

## 🗂️ Project Structure

```
zim_ai_factory/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI application
│   │   ├── rag_engine.py    # RAG implementation
│   │   └── market_data.py   # Market prices data
│   ├── data/                # Agricultural documents
│   ├── requirements.txt
│   └── venv/
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   └── page.tsx     # Main application
│   │   └── components/
│   │       ├── ProfitCalculator.tsx
│   │       ├── MarketPrices.tsx
│   │       └── Marketplace.tsx
│   ├── package.json
│   └── node_modules/
└── README.md
```

## 🌍 Data Sources

Market prices are based on data from:
- Zimbabwe Agricultural Marketing Authority
- Local market surveys
- Farmer reports

*Note: Sample data is included for demonstration. Replace with real-time API integration for production use.*

## 🔒 Environment Variables

Create `.env.local` in the frontend directory if needed:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Providence Mtendereki**
- GitHub: [@providencemtendereki](https://github.com/providencemtendereki)

## 🙏 Acknowledgments

- Zimbabwe Ministry of Agriculture
- Local farmers and agricultural extension officers
- Open source community

## 📞 Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the maintainers.

---

**Made with ❤️ for Zimbabwean Agriculture**
