from pa.dsw import DswClient, ClassificationPrediction, ClassificationPredictionProbability

client = DswClient()
model = client.get_model()

data = client.get_data_stream()

target_column = data.target_column

for batch in data.read():
    values = batch.drop(columns=[target_column], errors='ignore') if target_column else batch
    print('Batch finished')