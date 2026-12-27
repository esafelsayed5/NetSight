import pandas as pd
import numpy as np
import tensorflow as tf
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

base = Path(__file__).resolve().parent

tf.keras.utils.set_random_seed(42)

train = pd.read_parquet(base / "train_data")
test = pd.read_parquet(base / "test_data")

features = [
    "cell_id",
    "latency_ms",
    "packet_loss",
    "dropped_calls"
]

X_train = train[features].to_numpy(dtype=np.float32)
y_train = train["label"].to_numpy(dtype=np.float32)

X_test = test[features].to_numpy(dtype=np.float32)
y_test = test["label"].to_numpy(dtype=np.float32)

print("Training Records:", len(train))
print("Testing Records:", len(test))

normalizer = tf.keras.layers.Normalization()
normalizer.adapt(X_train)

model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    normalizer,
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(16, activation="relu"),
    tf.keras.layers.Dense(1)
])

model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

model.summary()

history = model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=1024,
    validation_split=0.1,
    verbose=1
)

predictions = model.predict(
    X_test, batch_size=1024
).flatten()

rmse = np.sqrt(np.mean((y_test - predictions)**2))
mae = np.mean(np.abs(y_test - predictions))

r2 = 1 - (
    np.sum((y_test - predictions)**2) /
    np.sum((y_test - np.mean(y_test))**2)
)

print("\nDeep Learning Results:")
print("RMSE:", rmse)
print("MAE:", mae)
print("R2:", r2)

results = {
    "Model": "Deep Neural Network",
    "RMSE": rmse,
    "MAE": mae,
    "R2": r2
}

pd.DataFrame([results]).to_csv(
    base / "dnn_results.csv", index=False
)

model.save(base / "dnn_model.keras")

plt.figure(figsize=(10, 6))
plt.plot(history.history["loss"], label="Training Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("MSE")
plt.title("DNN Training and Validation Loss")
plt.legend()
plt.tight_layout()
plt.savefig(base / "dnn_training_loss.png", dpi=200)
plt.close()

print("\nDeep Learning completed successfully")
