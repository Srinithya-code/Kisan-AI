# Kisan AI Assistant — Quick Run Commands

Copy and paste these commands into your terminal to start the application:

```powershell
# 1. Navigate to the project directory
cd C:\Users\hp\.gemini\antigravity\scratch\kisan_ai_assistant

# 2. Start the application
streamlit run app.py
```

---
*(Note: If you are setting this up on a new machine for the first time, you must run the data setup scripts first:)*
```powershell
python services/download_plantvillage.py
python services/preprocess_data.py
python services/generate_embeddings.py
python vector_store/build_faiss.py
```
