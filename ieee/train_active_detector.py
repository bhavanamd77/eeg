# train_active_detector.py
"""
High-accuracy binary classifier for "student active or not".
Works with:
 - Training_Data_30July2019_v0.2.xlsx  (Label -> binarized by default)
Outputs: CV results, holdout metrics, confusion matrices, and saved models.
"""

import os
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import (
    RandomForestClassifier,
    ExtraTreesClassifier,
    GradientBoostingClassifier,
    StackingClassifier,
)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# ========== CONFIG ==========
EXCEL_XLSX = "Training_Data_30July2019_v0.2.xlsx"

# Label binarization: 1–2 -> inactive (0), 3–4 -> active (1)
EXCEL_LABEL_BINARIZE_RULE = lambda lab: 1 if lab > 2 else 0

DATA_TO_RUN = "excel"

# Model hyperparams
RF_N_ESTIMATORS = 200
ET_N_ESTIMATORS = 150
GB_N_ESTIMATORS = 150
RANDOM_STATE = 42
N_FOLDS = 5
HOLDOUT_TEST_SIZE = 0.20
# ============================


def build_stack_pipeline(random_state=RANDOM_STATE):
    estimators = [
        (
            "rf",
            RandomForestClassifier(
                n_estimators=RF_N_ESTIMATORS, n_jobs=-1, random_state=random_state
            ),
        ),
        (
            "et",
            ExtraTreesClassifier(
                n_estimators=ET_N_ESTIMATORS, n_jobs=-1, random_state=random_state
            ),
        ),
        (
            "gb",
            GradientBoostingClassifier(
                n_estimators=GB_N_ESTIMATORS, random_state=random_state
            ),
        ),
    ]
    stack = StackingClassifier(
        estimators=estimators,
        final_estimator=LogisticRegression(max_iter=2000),
        cv=3,
        n_jobs=-1,
        passthrough=False,
    )
    pipeline = Pipeline([("scaler", StandardScaler()), ("stack", stack)])
    return pipeline


def evaluate_and_save(X, y, name="dataset", out_model_path="./model.pkl"):
    X = pd.DataFrame(X).fillna(0)
    y = pd.Series(y).astype(int).values
    print(
        f"\n>>> {name}: samples={len(y)} class balance= {dict(zip(*np.unique(y, return_counts=True)))}"
    )

    pipe = build_stack_pipeline()
    cv = StratifiedKFold(
        n_splits=N_FOLDS, shuffle=True, random_state=RANDOM_STATE
    )

    print(f"{name} — running {N_FOLDS}-fold CV (accuracy)...")
    cv_scores = cross_val_score(pipe, X, y, cv=cv, scoring="accuracy", n_jobs=-1)
    print(f"{name} CV accuracy: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    # Holdout test for a final report
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=HOLDOUT_TEST_SIZE, stratify=y, random_state=RANDOM_STATE
    )
    pipe.fit(Xtr, ytr)
    ypred = pipe.predict(Xte)
    acc = accuracy_score(yte, ypred)
    print(f"{name} Holdout accuracy: {acc:.4f}")
    print("Classification report:\n", classification_report(yte, ypred, digits=4))
    cm = confusion_matrix(yte, ypred)
    print("Confusion matrix:\n", cm)

    # Save confusion matrix plot (instead of showing)
    plt.figure(figsize=(4, 3))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.title(f"{name} Confusion (holdout)")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{name}_confusion_matrix.png")
    plt.close()

    # Save model
    joblib.dump(pipe, out_model_path)
    print(f"Saved model to: {out_model_path}")

    return pipe, cv_scores, acc


def run_excel(path=EXCEL_XLSX):
    if not os.path.exists(path):
        print("Excel file not found:", path)
        return
    xls = pd.ExcelFile(path)
    sheet = xls.sheet_names[0]
    df = xls.parse(sheet)
    print("Excel sheet loaded:", sheet, "shape:", df.shape)
    if "Label" not in df.columns:
        raise RuntimeError("Excel dataset must contain 'Label' column")

    # Binarize Label
    df = df.copy()
    df["ActiveBinary"] = df["Label"].apply(EXCEL_LABEL_BINARIZE_RULE)

    # Select numeric feature columns
    feature_cols = [
        c
        for c in df.columns
        if c not in ("Label", "ActiveBinary")
        and pd.api.types.is_numeric_dtype(df[c])
    ]
    X = df[feature_cols].values
    y = df["ActiveBinary"].values
    print("Excel: using features:", feature_cols)

    model_path = "./model_excel_active.pkl"
    return evaluate_and_save(X, y, name="Excel_Training_Data", out_model_path=model_path)


if __name__ == "__main__":
    if DATA_TO_RUN == "excel":
        # Run training
        pipe, cv_scores, acc = run_excel()

        # Save final model for API
        os.makedirs("models", exist_ok=True)
        joblib.dump(pipe, "models/model_eeg_active.pkl")
        print("✅ Final model saved at models/model_eeg_active.pkl")
