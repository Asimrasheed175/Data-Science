# ============================================================
# PROJECT 2: Data Science Pipeline – EDA to Deployment
# Author  : Asim Rasheed
# Email   : asimrasheed8782@gmail.com
# Description: Full ML lifecycle — data cleaning, EDA,
#              model training, evaluation, and Flask deployment.
# ============================================================
# Run:  python project2_ds_pipeline.py         (train & evaluate)
#       python project2_ds_pipeline.py --serve  (start Flask API)
# ============================================================

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix
)
import pickle
import os

# ── Step 1: Generate / Load Dataset ──────────────────────────
def load_data():
    """Create a synthetic student performance dataset."""
    np.random.seed(42)
    n = 300
    df = pd.DataFrame({
        "study_hours":   np.round(np.random.uniform(1, 10, n), 1),
        "attendance_pct":np.round(np.random.uniform(50, 100, n), 1),
        "prev_score":    np.round(np.random.uniform(40, 100, n), 1),
        "sleep_hours":   np.round(np.random.uniform(4, 9, n), 1),
        "gender":        np.random.choice(["Male", "Female"], n),
        # introduce some missing values
        "extra_classes": np.where(
            np.random.rand(n) < 0.05, np.nan,
            np.random.choice([0, 1], n).astype(float)
        ),
    })
    # Target: pass (1) or fail (0)
    score = (
        0.4 * df["study_hours"]
        + 0.003 * df["attendance_pct"]
        + 0.01  * df["prev_score"]
        + np.random.normal(0, 0.3, n)
    )
    df["passed"] = (score > 3.2).astype(int)
    return df

# ── Step 2: Data Cleaning ─────────────────────────────────────
def clean_data(df):
    print("\n[1] DATA CLEANING")
    print(f"    Shape before : {df.shape}")
    print(f"    Missing values:\n{df.isnull().sum()[df.isnull().sum()>0]}")

    # Fill missing with median
    df = df.copy()
    df["extra_classes"] = df["extra_classes"].fillna(df["extra_classes"].median())

    # Encode categorical
    df["gender"] = df["gender"].map({"Male": 0, "Female": 1})

    print(f"    Shape after  : {df.shape}")
    print(f"    Missing after: {df.isnull().sum().sum()}")
    return df

# ── Step 3: EDA ───────────────────────────────────────────────
def run_eda(df):
    print("\n[2] EXPLORATORY DATA ANALYSIS")
    print(df.describe().round(2))

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    fig.suptitle("Student Performance – EDA Dashboard", fontsize=14, fontweight="bold")

    # Distribution of study hours
    axes[0, 0].hist(df["study_hours"], bins=15, color="#2E86C1", edgecolor="white")
    axes[0, 0].set_title("Study Hours Distribution")
    axes[0, 0].set_xlabel("Hours"); axes[0, 0].set_ylabel("Count")

    # Pass/Fail counts
    counts = df["passed"].value_counts()
    axes[0, 1].bar(["Fail", "Pass"], counts.values, color=["#E74C3C", "#27AE60"])
    axes[0, 1].set_title("Pass vs Fail")
    axes[0, 1].set_ylabel("Count")

    # Scatter: study hours vs prev_score
    colors = df["passed"].map({0: "#E74C3C", 1: "#27AE60"})
    axes[1, 0].scatter(df["study_hours"], df["prev_score"],
                       c=colors, alpha=0.6, edgecolors="white", linewidths=0.4)
    axes[1, 0].set_title("Study Hours vs Previous Score")
    axes[1, 0].set_xlabel("Study Hours"); axes[1, 0].set_ylabel("Prev Score")

    # Correlation heatmap
    corr = df.corr()
    sns.heatmap(corr, ax=axes[1, 1], annot=True, fmt=".2f",
                cmap="Blues", linewidths=0.5)
    axes[1, 1].set_title("Correlation Heatmap")

    plt.tight_layout()
    plt.savefig("eda_dashboard.png", dpi=120)
    plt.close()
    print("    EDA chart saved → eda_dashboard.png")

# ── Step 4: Model Training ────────────────────────────────────
def train_model(df):
    print("\n[3] MODEL TRAINING")
    features = ["study_hours", "attendance_pct", "prev_score",
                "sleep_hours", "gender", "extra_classes"]
    X = df[features]
    y = df["passed"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s  = scaler.transform(X_test)

    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X_train_s, y_train)

    y_pred = model.predict(X_test_s)
    acc = accuracy_score(y_test, y_pred)
    print(f"    Accuracy : {acc*100:.2f}%")
    print(f"\n    Classification Report:\n{classification_report(y_test, y_pred)}")

    # Confusion matrix plot
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(5, 4))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=["Fail","Pass"], yticklabels=["Fail","Pass"])
    plt.title("Confusion Matrix"); plt.ylabel("Actual"); plt.xlabel("Predicted")
    plt.tight_layout()
    plt.savefig("confusion_matrix.png", dpi=120)
    plt.close()
    print("    Confusion matrix saved → confusion_matrix.png")

    # Save model & scaler
    pickle.dump(model,  open("model.pkl",  "wb"))
    pickle.dump(scaler, open("scaler.pkl", "wb"))
    print("    Model saved  → model.pkl")
    print("    Scaler saved → scaler.pkl")
    return model, scaler

# ── Step 5: Flask API ─────────────────────────────────────────
def start_flask_api():
    try:
        from flask import Flask, request, jsonify, render_template_string
    except ImportError:
        print("Flask not installed. Run: pip install flask")
        return

    app = Flask(__name__)

    HTML = """
    <!DOCTYPE html>
    <html>
    <head>
      <title>Student Pass Predictor</title>
      <style>
        body{font-family:Arial,sans-serif;max-width:500px;margin:60px auto;background:#f4f6f9;}
        h2{color:#1A3C5E;} input,button{width:100%;padding:10px;margin:6px 0;border-radius:6px;
        border:1px solid #ccc;box-sizing:border-box;}
        button{background:#2E86C1;color:#fff;border:none;cursor:pointer;font-size:15px;}
        .result{padding:14px;border-radius:8px;margin-top:16px;font-weight:bold;font-size:16px;}
        .pass{background:#d4efdf;color:#1e8449;}  .fail{background:#fadbd8;color:#c0392b;}
      </style>
    </head>
    <body>
      <h2>🎓 Student Pass Predictor</h2>
      <form method="POST" action="/predict">
        <input name="study_hours"    placeholder="Study Hours (1-10)"      required>
        <input name="attendance_pct" placeholder="Attendance % (50-100)"   required>
        <input name="prev_score"     placeholder="Previous Score (40-100)" required>
        <input name="sleep_hours"    placeholder="Sleep Hours (4-9)"       required>
        <input name="gender"         placeholder="Gender (0=Male,1=Female)" required>
        <input name="extra_classes"  placeholder="Extra Classes (0 or 1)"  required>
        <button type="submit">Predict</button>
      </form>
      {% if result %}
        <div class="result {{ 'pass' if result=='PASS' else 'fail' }}">
          Prediction: {{ result }} (Confidence: {{ confidence }}%)
        </div>
      {% endif %}
    </body>
    </html>
    """

    model  = pickle.load(open("model.pkl",  "rb"))
    scaler = pickle.load(open("scaler.pkl", "rb"))

    @app.route("/", methods=["GET"])
    def home():
        return render_template_string(HTML)

    @app.route("/predict", methods=["POST"])
    def predict():
        try:
            data = [
                float(request.form["study_hours"]),
                float(request.form["attendance_pct"]),
                float(request.form["prev_score"]),
                float(request.form["sleep_hours"]),
                float(request.form["gender"]),
                float(request.form["extra_classes"]),
            ]
            scaled = scaler.transform([data])
            pred   = model.predict(scaled)[0]
            prob   = model.predict_proba(scaled)[0][pred]
            result = "PASS" if pred == 1 else "FAIL"
            conf   = round(prob * 100, 1)
            return render_template_string(HTML, result=result, confidence=conf)
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @app.route("/api/predict", methods=["POST"])
    def api_predict():
        """REST API endpoint — accepts JSON."""
        body   = request.get_json()
        data   = [[body["study_hours"], body["attendance_pct"],
                   body["prev_score"],  body["sleep_hours"],
                   body["gender"],      body["extra_classes"]]]
        scaled = scaler.transform(data)
        pred   = model.predict(scaled)[0]
        prob   = model.predict_proba(scaled)[0][pred]
        return jsonify({
            "prediction": "PASS" if pred == 1 else "FAIL",
            "confidence": round(float(prob) * 100, 1)
        })

    print("\n[4] FLASK SERVER STARTING")
    print("    Open → http://127.0.0.1:5000")
    print("    API  → POST http://127.0.0.1:5000/api/predict")
    app.run(debug=True)

# ── Entry Point ───────────────────────────────────────────────
if __name__ == "__main__":
    df      = load_data()
    df      = clean_data(df)
    run_eda(df)
    model, scaler = train_model(df)

    if "--serve" in sys.argv:
        start_flask_api()
    else:
        print("\n✅ Pipeline complete!")
        print("   Run with --serve flag to start the Flask web app.")
