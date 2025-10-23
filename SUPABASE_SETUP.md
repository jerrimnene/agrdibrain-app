# 🗄️ Supabase Integration Guide

Supabase provides a PostgreSQL database, authentication, and real-time subscriptions for AgriBrain.

## 🎯 What We'll Store in Supabase

1. **Users** - Authentication and profiles
2. **Marketplace Listings** - Buy/sell posts
3. **Market Prices** - Real-time agricultural prices
4. **Chat History** - User conversations (optional)
5. **Notifications** - Price alerts, new listings

---

## 📋 Step 1: Create Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Sign up (free)
3. Click **"New Project"**
4. Fill in:
   - **Name**: `agribrain`
   - **Database Password**: (save this!)
   - **Region**: Choose closest to Zimbabwe (e.g., South Africa)
5. Wait 2-3 minutes for setup

---

## 🗂️ Step 2: Create Database Tables

Go to **SQL Editor** in Supabase dashboard and run:

```sql
-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. USERS TABLE (extends Supabase auth.users)
CREATE TABLE public.user_profiles (
  id UUID REFERENCES auth.users PRIMARY KEY,
  full_name TEXT,
  phone TEXT,
  location TEXT,
  user_type TEXT CHECK (user_type IN ('farmer', 'buyer', 'supplier', 'other')),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. MARKETPLACE LISTINGS
CREATE TABLE public.marketplace_listings (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES auth.users NOT NULL,
  listing_type TEXT CHECK (listing_type IN ('buying', 'selling')) NOT NULL,
  crop_name TEXT NOT NULL,
  quantity NUMERIC NOT NULL,
  unit TEXT NOT NULL DEFAULT 'kg',
  price_per_unit NUMERIC NOT NULL,
  currency TEXT DEFAULT 'USD',
  location TEXT NOT NULL,
  description TEXT,
  contact_phone TEXT,
  contact_email TEXT,
  status TEXT CHECK (status IN ('active', 'closed', 'expired')) DEFAULT 'active',
  views INTEGER DEFAULT 0,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  expires_at TIMESTAMP WITH TIME ZONE DEFAULT (NOW() + INTERVAL '30 days')
);

-- 3. MARKET PRICES
CREATE TABLE public.market_prices (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  market_id TEXT NOT NULL,
  market_name TEXT NOT NULL,
  crop_name TEXT NOT NULL,
  price_usd NUMERIC NOT NULL,
  price_zwl NUMERIC,
  unit TEXT DEFAULT 'kg',
  date DATE NOT NULL DEFAULT CURRENT_DATE,
  source TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  UNIQUE(market_id, crop_name, date)
);

-- 4. CHAT HISTORY (Optional)
CREATE TABLE public.chat_sessions (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES auth.users,
  title TEXT NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE public.chat_messages (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  session_id UUID REFERENCES public.chat_sessions ON DELETE CASCADE NOT NULL,
  role TEXT CHECK (role IN ('user', 'assistant')) NOT NULL,
  content TEXT NOT NULL,
  sources JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 5. PRICE ALERTS
CREATE TABLE public.price_alerts (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES auth.users NOT NULL,
  crop_name TEXT NOT NULL,
  market_id TEXT,
  target_price NUMERIC NOT NULL,
  condition TEXT CHECK (condition IN ('above', 'below')) NOT NULL,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- INDEXES for performance
CREATE INDEX idx_marketplace_listings_type ON marketplace_listings(listing_type);
CREATE INDEX idx_marketplace_listings_crop ON marketplace_listings(crop_name);
CREATE INDEX idx_marketplace_listings_status ON marketplace_listings(status);
CREATE INDEX idx_marketplace_listings_user ON marketplace_listings(user_id);
CREATE INDEX idx_market_prices_date ON market_prices(date);
CREATE INDEX idx_market_prices_crop ON market_prices(crop_name);
CREATE INDEX idx_chat_messages_session ON chat_messages(session_id);

-- ROW LEVEL SECURITY (RLS)
ALTER TABLE public.user_profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.marketplace_listings ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.chat_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.chat_messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.price_alerts ENABLE ROW LEVEL SECURITY;

-- RLS POLICIES

-- Users can read their own profile
CREATE POLICY "Users can view own profile"
  ON public.user_profiles FOR SELECT
  USING (auth.uid() = id);

-- Users can update their own profile
CREATE POLICY "Users can update own profile"
  ON public.user_profiles FOR UPDATE
  USING (auth.uid() = id);

-- Anyone can view active marketplace listings
CREATE POLICY "Anyone can view active listings"
  ON public.marketplace_listings FOR SELECT
  USING (status = 'active');

-- Users can insert their own listings
CREATE POLICY "Users can create own listings"
  ON public.marketplace_listings FOR INSERT
  WITH CHECK (auth.uid() = user_id);

-- Users can update their own listings
CREATE POLICY "Users can update own listings"
  ON public.marketplace_listings FOR UPDATE
  USING (auth.uid() = user_id);

-- Anyone can view market prices (public data)
CREATE POLICY "Anyone can view market prices"
  ON public.market_prices FOR SELECT
  USING (true);

-- Users can view their own chat history
CREATE POLICY "Users can view own chats"
  ON public.chat_sessions FOR SELECT
  USING (auth.uid() = user_id);

CREATE POLICY "Users can view own messages"
  ON public.chat_messages FOR SELECT
  USING (
    EXISTS (
      SELECT 1 FROM public.chat_sessions
      WHERE chat_sessions.id = chat_messages.session_id
      AND chat_sessions.user_id = auth.uid()
    )
  );

-- FUNCTIONS

-- Auto-update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply to tables
CREATE TRIGGER update_user_profiles_updated_at BEFORE UPDATE ON public.user_profiles
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_marketplace_listings_updated_at BEFORE UPDATE ON public.marketplace_listings
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_chat_sessions_updated_at BEFORE UPDATE ON public.chat_sessions
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

---

## 🔑 Step 3: Get API Keys

In Supabase Dashboard:
1. Go to **Settings** → **API**
2. Copy these values:

```
Project URL: https://xxxxxxxxxxxxx.supabase.co
anon (public) key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
service_role key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9... (keep secret!)
```

---

## 📦 Step 4: Install Supabase Client

### Backend (Python)
```bash
cd backend
pip install supabase
```

### Frontend (JavaScript)
```bash
cd frontend
npm install @supabase/supabase-js
```

---

## 🔧 Step 5: Configure Environment Variables

### Backend `.env`
Create `backend/.env`:

```env
SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
SUPABASE_KEY=your_service_role_key_here
```

### Frontend `.env.local`
Create `frontend/.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_anon_public_key_here
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 💻 Step 6: Create Supabase Clients

### Backend Client (`backend/supabase_client.py`)

```python
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(url, key)

def get_supabase_client() -> Client:
    return supabase
```

### Frontend Client (`frontend/src/lib/supabase.ts`)

```typescript
import { createClient } from '@supabase/supabase-js'

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL!
const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
```

---

## 🎨 Step 7: Update Components

### Example: Fetch Real Marketplace Listings

**Frontend** (`components/Marketplace.tsx`):

```typescript
import { supabase } from '@/lib/supabase'
import { useEffect, useState } from 'react'

// Replace static data with:
const [listings, setListings] = useState([])

useEffect(() => {
  async function fetchListings() {
    const { data, error } = await supabase
      .from('marketplace_listings')
      .select('*')
      .eq('status', 'active')
      .order('created_at', { ascending: false })
    
    if (data) setListings(data)
  }
  fetchListings()
}, [])
```

### Example: Save Market Prices

**Backend** (`backend/api_market_prices.py`):

```python
from supabase_client import get_supabase_client

def save_market_price(market_id: str, crop: str, price_usd: float):
    supabase = get_supabase_client()
    
    data = {
        "market_id": market_id,
        "market_name": MARKETS[market_id]["name"],
        "crop_name": crop,
        "price_usd": price_usd,
        "price_zwl": price_usd * 25.5,  # Example conversion
        "unit": "kg",
        "source": "AgriBrain API"
    }
    
    result = supabase.table("market_prices").insert(data).execute()
    return result.data
```

---

## 🔐 Step 8: Add Authentication (Optional)

Enable email auth in Supabase Dashboard:
1. **Authentication** → **Providers**
2. Enable **Email**
3. Configure email templates

**Login Component:**

```typescript
import { supabase } from '@/lib/supabase'

async function signIn(email: string, password: string) {
  const { data, error } = await supabase.auth.signInWithPassword({
    email,
    password,
  })
  return { data, error }
}

async function signUp(email: string, password: string) {
  const { data, error } = await supabase.auth.signUp({
    email,
    password,
  })
  return { data, error }
}
```

---

## 📊 Step 9: Seed Sample Data

Run in SQL Editor:

```sql
-- Insert sample market prices
INSERT INTO public.market_prices (market_id, market_name, crop_name, price_usd, price_zwl, unit) VALUES
('mbare_musika', 'Mbare Musika', 'Maize', 0.45, 11.48, 'kg'),
('mbare_musika', 'Mbare Musika', 'Tomatoes', 1.20, 30.60, 'kg'),
('mutare_sakubva', 'Mutare Sakubva', 'Potatoes', 0.80, 20.40, 'kg'),
('gweru_kudzanai', 'Gweru Kudzanai', 'Wheat', 0.55, 14.03, 'kg');

-- Insert sample marketplace listing (requires user ID from auth.users)
-- Run after creating a test user
```

---

## 🚀 Benefits After Integration

✅ **Real-time data** - Live price updates
✅ **User accounts** - Personalized experience
✅ **Persistent storage** - Data saved in cloud
✅ **Scalable** - Handles millions of records
✅ **Free tier** - No cost to start
✅ **Automatic backups** - Data protection
✅ **API auto-generated** - No backend code needed for CRUD

---

## 📱 Next Steps

1. Create Supabase project
2. Run SQL schema
3. Get API keys
4. Install clients
5. Update components to use Supabase
6. Deploy with environment variables

---

**Questions?** Check [supabase.com/docs](https://supabase.com/docs)
