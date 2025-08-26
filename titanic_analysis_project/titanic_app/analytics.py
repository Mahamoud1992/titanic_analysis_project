import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import numpy as np

class TitanicAnalyzer:
    def __init__(self, data):
        self.data = data
        self.model = RandomForestClassifier(n_estimators=50, random_state=42)
        self.label_encoders = {}
    
    def preprocess_data(self):
        if self.data.empty:
            return pd.DataFrame()
            
        df = self.data.copy()
        
        # Gestion des valeurs manquantes
        df['age'].fillna(df['age'].median(), inplace=True)
        df['fare'].fillna(df['fare'].median(), inplace=True)
        df['embarked'].fillna('S', inplace=True)
        
        # Encodage des variables catégorielles
        le = LabelEncoder()
        df['sex'] = le.fit_transform(df['sex'])
        self.label_encoders['sex'] = le
        
        # One-hot encoding pour embarked
        embarked_dummies = pd.get_dummies(df['embarked'], prefix='embarked')
        df = pd.concat([df, embarked_dummies], axis=1)
        
        # Features à utiliser
        features = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare', 
                   'embarked_C', 'embarked_Q', 'embarked_S']
        
        # Garder seulement les colonnes disponibles
        available_features = [f for f in features if f in df.columns]
        
        return df[available_features]
    
    def train_model(self):
        if self.data.empty or len(self.data) < 10:
            return 0.0
            
        df = self.preprocess_data()
        
        if df.empty or len(df) < 10:
            return 0.0
            
        X = df
        y = self.data['survived']
        
        # Vérifier qu'on a assez de données pour chaque classe
        if len(y.unique()) < 2:
            return 0.0
            
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        try:
            self.model.fit(X_train, y_train)
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            return accuracy
        except:
            return 0.0
    
    def feature_importance(self):
        if self.data.empty:
            return pd.DataFrame({'feature': [], 'importance': []})
            
        df = self.preprocess_data()
        
        if df.empty:
            return pd.DataFrame({'feature': [], 'importance': []})
            
        try:
            importance = pd.DataFrame({
                'feature': df.columns,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            return importance
        except:
            return pd.DataFrame({'feature': df.columns, 'importance': [0] * len(df.columns)})