import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import mlflow
import mlflow.sklearn
from mlflow.models.signature import infer_signature

# Load dataset
df = pd.read_csv("students.csv")

# Convert categorical column to numerical
df = pd.get_dummies(df, columns=['gender'], drop_first=True)
print(df)
# Feature and target split
x = df.drop("score", axis=1)
y = df["score"]

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# Start MLflow experiment and run
mlflow.set_experiment("score_predictor")
mlflow.start_run(run_name="first_run")

# Model training
rf = RandomForestRegressor(n_estimators=100)
rf.fit(x_train, y_train)

# Predictions
y_pred = rf.predict(x_test)

# Evaluate metrics
mse = mean_squared_error(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# Log parameters and metrics
mlflow.log_param("n_estimators", 100)
mlflow.log_metric("mse", mse)
mlflow.log_metric("mae", mae)
mlflow.log_metric("r2", r2)

# Prepare input example and signature
input_example = x_test.iloc[:1]
signature = infer_signature(x_train, rf.predict(x_train))

# Log the model (name instead of artifact_path to avoid deprecation warning)
mlflow.sklearn.log_model(
    sk_model=rf,
    name="score_predictor",
    input_example=input_example,
    signature=signature
)

# Save model locally
joblib.dump(rf, "score_train_model.pkl")

# End MLflow run
mlflow.end_run()

# import pandas as pd
# import numpy as np
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.model_selection import train_test_split
# import joblib
# import mlflow
# import mlflow.sklearn

# df=pd.read_csv("students.csv")

# print(df.head())

# df=pd.get_dummies(df,columns=['gender'],drop_first=True)
# x=df.drop("score",axis=1)
# y=df['score']

# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,)

# mlflow.set_experiment("score_predictor")
# mlflow.start_run(run_name="first run")

# rf=RandomForestRegressor(n_estimators=100)

# rf.fit(x_train, y_train)
# mlflow.sklearn.log_model(rf, name= "score_predictor")
# from mlflow.models.signature import infer_signature

# input_example = x_test.iloc[:1]
# signature = infer_signature(x_train, rf.predict(x_train))

# mlflow.sklearn.log_model(
#     sk_model=rf,
#     name="score_predictor",
#     input_example=input_example,
#     signature=signature
# )


# joblib.dump(rf,"score_train_model.pkl")

