# AI Skin Analyzer 🌿✨

A premium web application built with Streamlit, Python, and TensorFlow for personalized skin analysis and skincare recommendations.

## Features
- **Dashboard 1 (Login):** Easy access via email.
- **Dashboard 2 (Survey):** Collects user skin history and stores it in **MongoDB Compass**.
- **Dashboard 3 (Analysis):** 
    - AI-powered skin type and problem detection from uploaded images.
    - Budget-based product recommendations with **Flipkart links**.
    - Fully personalized **Morning, Evening, and Night routines**.

## Project Structure
```
AI_Skin_Analyzer/
├── app.py                  # Main entry point & Navigation
├── config/
│   └── db_connection.py    # MongoDB connection logic
├── pages/
│   ├── login.py            # Welcome & Authentication
│   ├── survey.py           # User data collection
│   └── analysis.py         # AI analysis & Recommendations
├── model/
│   ├── train_model.py      # AI Training Blueprint
│   ├── predict.py          # AI Inference logic
│   └── skin_model.h5       # (Saved model file)
├── utils/
│   ├── routine_generator.py# Skincare routine logic
│   └── product_recommender.py # Flipkart product mapper
├── dataset/                # Data for training
├── assets/                 # Sample images
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Requirements
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 2. MongoDB Compass
- Ensure MongoDB is running locally on `mongodb://localhost:27017/`.
- The application will automatically create the `skin_analyzer` database and `users` collection.

### 3. Running the App
```bash
streamlit run app.py
```

### 4. Training (Advanced)
Populate the `dataset/` subfolders with curated images and run:
```bash
python model/train_model.py
```

## UI Themes
- Clean, modern design with gradient buttons.
- Responsive layout for desktop and mobile.
- Card-based results for readability.

---
Built with ❤️ for better skin health.
