# 🌾 Kisan AI Assistant

**Your Professional Farming AI & Database Consultant**  
A comprehensive, AI-powered agricultural platform designed to break down language barriers, provide expert farming advice, detect crop diseases from images, and offer localized information on government schemes. 

---

## 🎯 The Problem Statement
In India and other agricultural nations, profound knowledge exists in government databases (like the Kisan Call Center) and modern research. However, this knowledge is heavily fragmented, mostly available only in English, and difficult for the average rural farmer to access. When a farmer encounters a sudden pest attack, strange soil behavior, or a new government subsidy, they:
1. Cannot quickly find reliable, hyper-specific answers.
2. Suffer from language barriers (e.g., they only speak Hindi or Telugu).
3. Lack immediate access to agricultural scientists or botanists to diagnose plant diseases.
4. Struggle to navigate complex text-heavy government websites to find schemes they are eligible for.

## 💡 Our Solution
The **Kisan AI Assistant** is a one-stop, hyper-localized web application built specifically for farmers. It acts exactly like a human agricultural expert standing right next to the farmer in their field:
- **Instant Voice Q&A:** Farmers can literally click a microphone, speak their problem in their native language (e.g., Telugu), and the AI will immediately speak back the solution in the same language. 
- **AI Plant Doctor:** Farmers can snap a photo of a dying leaf, and the AI will instantly diagnose the disease and provide treatment steps.
- **Scheme Consultant:** Farmers can easily search for financial help, insurance, or subsidies offered by the Central or State Governments, translated into their local language.

---

## 🚀 Key Features

1. **Multilingual Voice-to-Voice AI Chat:** 
   - **Speech-to-Text (STT):** Speak directly into the microphone in English, Hindi, or Telugu.
   - **Text-to-Speech (TTS):** The AI reads out the customized solution so illiterate farmers or those working in the field can simply listen.
2. **Retrieval-Augmented Generation (RAG):** The AI doesn't just guess answers; it actively searches through thousands of real, verified past solutions from the Indian Kisan Call Center database before answering.
3. **Computer Vision Crop Disease Detection:** Upload a photo of a sick plant leaf. The system identifies the disease and outputs expert treatment advice.
4. **Global Language UI:** The entire user interface (every button, text, and option) flawlessly switches between English, Hindi, and Telugu with a single click.
5. **Government Schemes Database:** A searchable, fully translated database of schemes (PM-KISAN, Rythu Bandhu, MGNREGA, etc.) broken down by benefits, eligibility, and application processes for Central, Telangana, and Andhra Pradesh governments.

---

## 🛠️ Technology Stack
- **Frontend / UI:** [Streamlit](https://streamlit.io/) (for rapid interactive Python dashboards).
- **Core AI Inference (LLM & STT):** [Groq API](https://groq.com/) (using `Llama-3-8b-8192` for lightning-fast text generation/translation, and `Whisper-large-v3` for flawless multi-lingual audio transcription).
- **Database & Search:** [FAISS](https://faiss.ai/) (Facebook AI Similarity Search) and `SentenceTransformers` for embedding data.
- **Computer Vision (Disease Detection):** [PyTorch](https://pytorch.org/) & `torchvision` (using a fine-tuned ResNet18 Artificial Neural Network).
- **Audio Output:** `gTTS` (Google Text-to-Speech) for MP3 playback.

---

## 📚 Datasets Used

1. **Kisan Call Center (KCC) Dataset & Sinhala QA Dataset:** 
   - Contains thousands of real-world questions asked by farmers and the expert answers given by scientists. 
   - We preprocessed this data, stripped out the noise, and created a highly concentrated JSON dictionary of Question-Answer pairs.
2. **PlantVillage 'Beans' Dataset (from HuggingFace):** 
   - A dataset of leaf images categorized into healthy leaves and leaves suffering from specific diseases (like Bean Rust or Angular Leaf Spot). We trained our PyTorch model specifically on these images.

---

## 🧠 Detailed Workflow (How it all works)

If you are explaining this project to a teammate or a judge, here is the exact chronological flow of what goes on behind the scenes:

### Phase 1: Data Preparation (The "Brain" Setup)
Before the user even opens the app, we have to prepare the AI's "Brain":
1. **Preprocessing (`preprocess_data.py`):** We take massive, messy CSV files of old farmer questions and use Pandas to clean them into a neat format.
2. **What are Embeddings? (`generate_embeddings.py`):** Computers don't understand text; they understand numbers. We use a Neural Network to convert every single farmer Q&A pair in our dataset into a long string of numbers called a "Vector" (or an embedding). If two questions mean the same thing (e.g., "Bugs are eating my rice" and "Paddy pest control"), their number strings will mathematically be very close to each other.
3. **What is FAISS? (`build_faiss.py`):** FAISS is a highly optimized vector database. We load all those number strings into FAISS. Now, if we want to search 10,000 records, FAISS can find the mathematically closest match in milliseconds.

### Phase 2: User Asks a Question (The "Chat" Flow)
1. **Audio Input:** The user clicks the microphone and speaks in Telugu. The `streamlit-mic-recorder` captures the RAW audio.
2. **Whisper API:** The audio is sent to the **Groq Whisper API**. Whisper is a world-class speech recognition model that instantly translates that spoken Telugu audio into English text.
3. **Vector Search (`query_pipeline.py`):** We take that English text query, convert it into a number string (embedding), and ask our **FAISS** database: *"Find the top 3 most similar old questions we already have the answers to."*
4. **LLM Generation (`groq_service.py`):** We take the user's question, AND the top 3 verified answers we got from FAISS, and send them to the **Groq Llama-3 AI API**. We tell the AI: *"You are an expert. Answer the user's question using ONLY the provided FAISS context, and output your final answer perfectly translated into the user's chosen UI language."*
5. **Text-To-Speech (TTS):** The AI sends back the beautifully formatted text in Telugu. We pass that text into `gTTS` which converts it to an MP3 audio file, which Streamlit plays on the screen.

### Phase 3: The AI Plant Doctor (The "Vision" Flow)
1. **Model Training (`train_disease_model.py`):** Behind the scenes, we initialized a **ResNet18** model (a famous deep learning architecture for image recognition). We showed it thousands of pictures of sick/healthy bean leaves so it could learn the visual patterns of diseases. The learned weights were saved to a `.pth` file.
2. **Inference (`disease_inference.py`):** A farmer uploads a new picture. Streamlit reads the image, resizes it, normalizes its colors, and passes it through the ResNet18 model.
3. **Output:** The model spits out a percentage confidence (e.g., 98% sure it is Bean Rust). Our app then looks up the verified treatment for Bean Rust and displays it clearly on screen.

### Phase 4: Government Schemes (`schemes_data.py`)
1. We built a static, highly detailed dictionary of crucial schemes (PM-KISAN, Rythu Bima, Loan Waivers).
2. For each scheme, we crafted three full copies of the text: English, Hindi, and Telugu.
3. When the user changes the global language dropdown, the `app.py` script instantly hot-swaps which dictionary it reads from, dynamically rendering the entire UI in their native tongue. 

---

## 💻 Running the Project
*(See the `RUNBOOK.md` in this directory for raw terminal commands to execute the project).*
