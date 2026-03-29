import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

def train_model():
    print("Loading data...")
    df = pd.read_csv("c:/Users/sayxp/pavana/insurance_data.csv")
    
    # Drop irrelevant columns
    if 'index' in df.columns:
        df = df.drop(columns=['index'])
    if 'PatientID' in df.columns:
        df = df.drop(columns=['PatientID'])
        
    X = df.drop(columns=['claim'])
    y = df['claim']

    categorical_cols = ['gender', 'diabetic', 'smoker', 'region']
    numerical_cols = ['age', 'bmi', 'bloodpressure', 'children']
    
    # Preprocessing for numerical data
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    # Preprocessing for categorical data
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Bundle preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])

    # Define model
    model = GradientBoostingRegressor(n_estimators=200, learning_rate=0.05, max_depth=4, random_state=42)

    # Create and evaluate the pipeline
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('model', model)])
                          
    print("Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Training model...")
    clf.fit(X_train, y_train)

    print("Evaluating model...")
    preds = clf.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    
    print(f"Mean Absolute Error: {mae:.2f}")
    print(f"R2 Score: {r2:.4f}")

    # Save the pipeline
    joblib.dump(clf, "c:/Users/sayxp/pavana/model.pkl")
    print("Model saved to c:/Users/sayxp/pavana/model.pkl")

if __name__ == '__main__':
    train_model()
