import os
from google import genai
from pypdf import PdfReader

GOOGLE_API_KEY = "paste your api key"

MODEL_NAME = "gemini-3-pro-preview" 

def extract_text_from_pdf(pdf_path: str) -> str:
    text_content = ""
    try:
        reader = PdfReader(pdf_path)
        print(f"📄 Processing {len(reader.pages)} pages...")
        for page in reader.pages:
            extract = page.extract_text()
            if extract:
                text_content += extract + "\n"
        return text_content
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return ""

def chat_with_gemini_3():
    print(f"--- Gemini 3 Pro Answer Generator (Python 3.14 Ready) ---")
    
    try:
        client = genai.Client(api_key=GOOGLE_API_KEY)
    except Exception as e:
        print(f"Error initializing Client: {e}")
        return

    pdf_path = input("Enter path to PDF: ").strip().replace('"', '')
    
    if not os.path.exists(pdf_path):
        print("❌ File not found.")
        return

    context_text = extract_text_from_pdf(pdf_path)
    
    if not context_text:
        print("❌ PDF was empty or unreadable.")
        return

    print("✅ Context loaded into Gemini 3 Memory!")

    conversation_history = []
    
    while True:
        print("\n" + "="*40)
        user_question = input("Your Question (or 'exit'): ")
        
        if user_question.lower() in ['exit', 'quit']:
            print("👋 Bye!")
            break
            
        print("🧠 Gemini 3 Pro is Thinking...")

        full_prompt = f"""
        Use the following document content to answer the question detailed below.
        
        DOCUMENT CONTENT:
        {context_text}
        
        QUESTION:
        {user_question}
        """

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=full_prompt
            )
            
            if response.text:
                print(f"\n✨ Answer:\n{response.text}")
            else:
                print("\n⚠️ No text returned. (Safety filter might have triggered)")
                
        except Exception as e:
            print(f"\n❌ API Error: {e}")
            print("Tip: Check if your API key is enabled for 'Gemini 3 Pro' in Google AI Studio.")

if __name__ == "__main__":
    chat_with_gemini_3()