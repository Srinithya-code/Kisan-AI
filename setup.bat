@echo off
REM ─────────────────────────────────────────────────────────────────────────────
REM  setup.bat — One-command setup for Kisan AI Assistant
REM  Run this from the project root:
REM      setup.bat
REM ─────────────────────────────────────────────────────────────────────────────

echo.
echo ========================================================
echo   Kisan AI Assistant — Setup Script
echo ========================================================
echo.

echo [1/5] Installing Python dependencies...
pip install -r requirements.txt

echo.
echo [2/5] Creating sample KCC dataset (if raw_kcc.csv missing)...
python services/create_sample_dataset.py

echo.
echo [3/5] Preprocessing dataset...
python services/preprocess_data.py

echo.
echo [4/5] Generating embeddings and building FAISS index...
python services/generate_embeddings.py
python vector_store/build_faiss.py

echo.
echo [5/5] Training Crop Disease Detection model (may take a few minutes)...
python services/train_disease_model.py

echo.
echo ========================================================
echo   Setup complete! Now run:
echo       streamlit run app.py
echo ========================================================
