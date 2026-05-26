 ❤️ Health Risk Prediction System (Streamlit)

This project predicts whether a person has High Health Risk** or Low Health Risk** based on medical parameters using Machine Learning. The application is deployed using **Streamlit**.

---

 📂 Project Structure


health_project/
│
├── data/
│   └── health_data.csv
│
├── model/
│   └── model.pkl        # created automatically after training
│
├── train_model.py       # trains and saves the ML model
├── app.py               # Streamlit application
└── README.md

---

📊 Dataset Information

File: `health_data.csv`

| Column | Description |
|------|-------------|
| Age | Age of the person |
| BMI | Body Mass Index |
| Glucose | Glucose level |
| BloodPressure | Blood pressure |
| Outcome | 1 = High Risk, 0 = Low Risk |

---

🛠 Requirements

- Python 3.8+
- pandas
- numpy
- scikit-learn
- streamlit

 Install dependencies
```bash
pip install pandas numpy scikit-learn streamlit
```

If `pip` is not recognized:
```bash
python -m pip install pandas numpy scikit-learn streamlit
```

---

🚀 How to Run the Project

Step 1: Train the Model

```bash
python train_model.py
```

✔ Reads `health_data.csv`
✔ Trains the Health Risk model
✔ Automatically creates `model/model.pkl`

---

 Step 2: Run Streamlit App

```bash
streamlit run app.py
```

Open browser:
```
http://localhost:8501
```

---

 🧠 How It Works

1. User enters health parameters
2. Model processes numerical features
3. Classifier predicts health risk
4. Output shown as **High Risk** or **Low Risk**

---

 🗣 Interview Explanation

> “I developed a Health Risk Prediction system using Machine Learning. The model is trained on medical data and deployed through Streamlit for real-time risk assessment.”

---

 ✅ Key Points

- Model saved using `.pkl`
- `.pkl` created during training
- Streamlit loads the trained model for prediction

---

 📌 Author

Developed for academic and portfolio use.

