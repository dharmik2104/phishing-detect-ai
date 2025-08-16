
from typing import List, Dict
from sklearn.feature_extraction import DictVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib

def make_pipeline(n_estimators: int = 200, max_depth=None, random_state: int = 42) -> Pipeline:
    clf = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
        n_jobs=-1
    )
    pipe = Pipeline([
        ("vec", DictVectorizer(sparse=False)),
        ("clf", clf),
    ])
    return pipe

def train_and_eval(X: List[Dict], y: List[int]):
    pipe = make_pipeline()
    pipe.fit(X, y)
    y_pred = pipe.predict(X)
    report = classification_report(y, y_pred, output_dict=False)
    return pipe, report

def save_model(pipe: Pipeline, path: str):
    joblib.dump(pipe, path)

def load_model(path: str) -> Pipeline:
    return joblib.load(path)
