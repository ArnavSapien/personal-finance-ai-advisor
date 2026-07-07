from backend.model_utils import train_model


if __name__ == "__main__":
    bundle = train_model()
    print("Model trained successfully.")
    print(f"Validation accuracy: {bundle['accuracy']:.2f}")
