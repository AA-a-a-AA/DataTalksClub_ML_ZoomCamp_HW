import pickle
from pathlib import Path
from sklearn.pipeline import Pipeline

model_path = Path("pipeline.bin")
model: Pipeline 
with open(model_path, "rb") as f:
    model = pickle.load(f)

