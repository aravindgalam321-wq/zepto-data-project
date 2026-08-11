# Module 2 — Analytics Pipeline

## Overview

This module performs exploratory data analysis, preprocessing, classification, model evaluation, class-imbalance handling, hyperparameter tuning, regression analysis, and model persistence using the Titanic dataset.

## Files

```text
analytics/
├── eda_01.ipynb
├── modeling_02.ipynb
├── titanic.csv
├── titanic_cleaned.csv
├── best_pipeline.joblib
└── README.md
```

## Dataset

The Titanic dataset is initially loaded using:

```python
sns.load_dataset("titanic")
```

A local copy is stored as:

```text
titanic.csv
```

This allows the project to work with the committed dataset after the initial download.

## Exploratory Data Analysis

The EDA notebook includes:

- Dataset structure and data types
- Missing-value analysis
- Missing-value handling
- Duplicate checking
- Statistical summaries
- Univariate analysis
- Bivariate analysis
- Correlation heatmap
- Feature engineering

## Classification

The target variable is:

```text
survived
```

The following models are trained:

- Logistic Regression
- Decision Tree
- Random Forest

The dataset is split using a stratified train/test split before preprocessing.

Preprocessing includes:

- Median imputation for numerical variables
- Most-frequent imputation for categorical variables
- StandardScaler
- OneHotEncoder

## Classification Evaluation

Models are evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- ROC Curve
- AUC

Random Forest produced the strongest F1 score in the initial comparison, while Logistic Regression produced the highest AUC.

## Class Imbalance

The following methods are compared:

- Baseline Logistic Regression
- `class_weight="balanced"`
- SMOTE

SMOTE is applied only to training data through an imbalanced-learn pipeline.

## Hyperparameter Tuning

Random Forest is tuned using GridSearchCV with:

- `n_estimators`
- `max_depth`
- `max_features`

OOB scoring is enabled and reported.

## Regression Task

Linear Regression is used to predict:

```text
fare
```

Evaluation metrics include:

- MAE
- RMSE
- R²
- Adjusted R²

A residual plot is used to inspect regression errors and possible heteroscedasticity.

## Saved Pipeline

The best complete trained classification pipeline is saved as:

```text
best_pipeline.joblib
```

The pipeline includes both preprocessing and the trained model.

It is reloaded and tested successfully on sample observations.

## Technologies Used

- Python
- Pandas
- NumPy
- Seaborn
- Matplotlib
- Scikit-learn
- imbalanced-learn
- Joblib