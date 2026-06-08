# Data Science Pipeline – EDA to Model Deployment
**Author:** Asim Rasheed  
**GitHub:** [Asimrasheed175](https://github.com/Asimrasheed175)  
**Email:** asimrasheed8782@gmail.com  

---

## 📌 About
A complete end-to-end Data Science project covering the full ML lifecycle — from raw data to a deployed Flask web application with a REST API.

---

## 🚀 Features
- ✅ Synthetic dataset generation (300 records)
- ✅ Data cleaning (null handling, encoding)
- ✅ 4-panel EDA dashboard (Matplotlib + Seaborn)
- ✅ Logistic Regression model (91.67% accuracy)
- ✅ Confusion matrix visualization
- ✅ Flask web app with prediction UI
- ✅ REST API endpoint (`/api/predict`)

---

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| Pandas | Data cleaning & transformation |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | Data visualization |
| Scikit-learn | ML model training & evaluation |
| Flask | Web app & REST API deployment |
| Pickle | Model serialization |

---

## ▶️ How to Run

### Install dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn flask
```

### Train the model & generate EDA charts
```bash
python project2_ds_pipeline.py
```

### Start the Flask web app
```bash
python project2_ds_pipeline.py --serve
```
Then open → **http://127.0.0.1:5000**

### REST API usage
```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"study_hours":7,"attendance_pct":85,"prev_score":75,"sleep_hours":7,"gender":0,"extra_classes":1}'
```

---

## 📁 Project Structure
```
ds-pipeline/
│
├── project2_ds_pipeline.py   # Main pipeline + Flask app
├── model.pkl                 # Saved trained model
├── scaler.pkl                # Saved StandardScaler
├── eda_dashboard.png         # EDA visualization
├── confusion_matrix.png      # Model evaluation chart
└── README.md                 # Project documentation
```

---

## 📊 Model Performance
| Metric | Score |
|--------|-------|
| Accuracy | **91.67%** |
| Test Set Size | 20% (60 records) |
| Algorithm | Logistic Regression |

---

## 🧠 Concepts Used
- Exploratory Data Analysis (EDA)
- Feature engineering & StandardScaler
- Train/test split with stratification
- Logistic Regression classification
- Flask REST API deployment

---

## 📜 License
MIT License — free to use and modify.
