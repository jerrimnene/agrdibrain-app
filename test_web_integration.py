#!/usr/bin/env python3
"""
🧪 Quick Test for AgriBrain Web Search Integration
Tests that web sources are being fetched and structured correctly
"""

import sys
from pathlib import Path

# Add backend to path
sys.path.append(str(Path(__file__).parent))

from backend.agents.coordinator_evidence import get_evidence_answer

def test_web_integration():
    """Test the complete pipeline with web sources"""
    
    print("🧪 Testing AgriBrain Web Search Integration\n")
    print("="*60)
    
    # Test query
    test_query = "What are the best maize planting dates in Zimbabwe?"
    
    print(f"\n📝 Query: {test_query}\n")
    print("⏳ Searching documents and web sources...\n")
    
    # Get answer
    result = get_evidence_answer(test_query)
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return False
    
    # Display results
    print("✅ Answer received!\n")
    print("="*60)
    print("🧩 ANSWER:")
    print("="*60)
    print(result['answer'])
    print("\n" + "="*60)
    print(f"📚 SOURCES ({len(result['sources'])} total):")
    print("="*60)
    
    doc_count = 0
    web_count = 0
    
    for source in result['sources']:
        if source.get('type') == 'web':
            web_count += 1
            print(f"\n🌐 [{source['number']}] WEB SOURCE:")
            print(f"   Title:  {source.get('title', 'N/A')}")
            print(f"   URL:    {source.get('url', 'N/A')}")
            print(f"   Domain: {source.get('domain', 'N/A')}")
        else:
            doc_count += 1
            print(f"\n📄 [{source['number']}] DOCUMENT:")
            print(f"   {source.get('document', 'N/A')}")
    
    print("\n" + "="*60)
    print(f"📊 SUMMARY:")
    print("="*60)
    print(f"   Document sources: {doc_count}")
    print(f"   Web sources:      {web_count}")
    print(f"   Total sources:    {len(result['sources'])}")
    
    if web_count > 0:
        print("\n✅ SUCCESS! Web sources are being fetched and structured correctly!")
        print("🎉 Your chat interface will now show clickable web links!")
    else:
        print("\n⚠️  Warning: No web sources found. This could be normal if:")
        print("   - Query is very specific to local documents")
        print("   - Web search timed out")
        print("   - No trusted domains matched the query")
    
    return web_count > 0

if __name__ == "__main__":
    print("🇿🇼 AgriBrain Evidence Engine - Web Integration Test\n")
    
    try:
        success = test_web_integration()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
