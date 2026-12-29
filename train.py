from pa.dsw import DswClient
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder
import pandas as pd

client = DswClient()

data = client.get_data()
target = data.target_column
train_X = data.train_data.drop(columns=[target])
train_Y = data.train_data[target]
test_X = data.test_data.drop(columns=[target])
test_Y = data.test_data[target]

model = Pipeline([
    ('enc', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1)),
    ('clf', RandomForestClassifier())
])

model.fit(train_X, train_Y)

predicted = model.predict(test_X)

predictions = pd.Series(predicted, index=test_X.index)

client.evaluate_predictions(
    predictions=predictions, 
    submit_metrics=True
)

print("Hello")
