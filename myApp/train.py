from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import make_pipeline
from sklearn.compose import make_column_transformer
from sklearn.preprocessing import StandardScaler, OrdinalEncoder
from sklearn.impute import SimpleImputer
import joblib
import pandas as pd

data = [
    ("yes", 4, "yes", "yes", 1),
    ("yes", 4, "yes", "yes", 1),
    ("yes", 4, "no", "yes", 1),
    ("yes", 3, "yes", "yes", 1),
    ("yes", 4, "no", "yes", 0),
    ("yes", 4, "no", "yes", 0),
    ("no", 2, "no", "no", 0),
    ("yes", 6, "no", "yes", 0),
    ("no", 8, "no", "yes", 0),
    ("no", 0, "no", "no", 0),
]

df = pd.DataFrame(
    data, columns=["furry", "n_legs", "can_meowing", "has_claws", "is_cat"]
)

X = df[["furry", "n_legs", "can_meowing", "has_claws"]]
y = df["is_cat"]

cat_cols = ["furry", "can_meowing", "has_claws"]
num_cols = ["n_legs"]

cat_pipe = make_pipeline(
    SimpleImputer(strategy='most_frequent'),
    OrdinalEncoder()
)

num_pipe = make_pipeline(
    SimpleImputer(strategy='median'),
    StandardScaler()
)

preprocessor = make_column_transformer(
    (cat_pipe, cat_cols),
    (num_pipe, num_cols), 
    remainder="drop"
)

pipe = make_pipeline(
    preprocessor,
    LogisticRegression()
)

cccv = CalibratedClassifierCV(pipe)

cccv.fit(X, y)

joblib.dump(cccv, "myApp/artifacts/cat_estimator.joblib")