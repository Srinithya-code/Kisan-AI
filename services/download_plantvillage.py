from datasets import load_dataset

print("Downloading PlantVillage dataset...")

dataset = load_dataset("beans")

print(dataset)