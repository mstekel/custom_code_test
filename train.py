import pandas as pd
import logging
import sys
import time
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder
from pa.dsw import DswClient
#xx

_stdout_handler = logging.StreamHandler(sys.stdout)
_stdout_handler.addFilter(lambda r: r.levelno < logging.WARNING)
_stderr_handler = logging.StreamHandler(sys.stderr)
_stderr_handler.setLevel(logging.WARNING)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        _stdout_handler,
        _stderr_handler,
    ]
)
logger = logging.getLogger(__name__)

dsw_client = DswClient()

data = dsw_client.get_data()

x_train = data.train_data.drop(columns=[data.target_column])
y_train = data.train_data[data.target_column]
x_test  = data.test_data.drop(columns=[data.target_column])
y_test  = data.test_data[data.target_column]

logger.info(f"[TRAIN] Target column: {data.target_column}")
logger.info(f"[TRAIN] Training features ({len(x_train.columns)}): {list(x_train.columns)}")
logger.info(f"[TRAIN] Train size: {x_train.shape[0]}, Test size: {x_test.shape[0]}")

params = dsw_client.get_algorithm_parameters()
# random_state = int(params.get('random_state', 42))
# logger.info(f"[TRAIN] random_state={random_state}")

model = Pipeline([
    ('enc', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1)),
    ('clf', RandomForestClassifier(random_state=42))
])

train_start = time.perf_counter()
model.fit(x_train, y_train)
train_duration = (time.perf_counter() - train_start) * 1000
logger.info(f"[TRAIN] Training done in {train_duration:.1f}ms")

test_start = time.perf_counter()
y_pred = model.predict(x_test)
test_duration = (time.perf_counter() - test_start) * 1000
logger.info(f"[TRAIN] Inference done in {test_duration:.1f}ms")

print(classification_report(y_test, y_pred))

df_pred = pd.Series(y_pred, index=x_test.index)
dsw_client.evaluate_predictions(df_pred, training_duration=train_duration, testing_duration=test_duration)
logger.info(f"[TRAIN] Evaluation submitted")
