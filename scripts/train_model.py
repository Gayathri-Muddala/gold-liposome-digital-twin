from bioformulation.model import train_model

if __name__ == "__main__":
    metrics = train_model("data/synthetic/synthetic_formulation_data.csv")
    for target, values in metrics.items():
        print(target, values)
