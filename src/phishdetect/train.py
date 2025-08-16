
from pathlib import Path
from phishdetect.data_prep import read_csv, to_dataset
from phishdetect.models import train_and_eval, save_model

DATA = Path(__file__).resolve().parents[2] / "data" / "raw" / "sample_emails.csv"
ART = Path(__file__).resolve().parents[2] / "artifacts"
ART.mkdir(exist_ok=True, parents=True)
MODEL_PATH = ART / "phish_rf.joblib"

def main():
    rows = read_csv(str(DATA))
    X, y = to_dataset(rows)
    pipe, report = train_and_eval(X, y)
    print("Training report (on small demo set):\n")
    print(report)
    save_model(pipe, str(MODEL_PATH))
    print(f"Saved model to {MODEL_PATH}")

if __name__ == "__main__":
    main()
