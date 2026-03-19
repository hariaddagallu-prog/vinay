from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

result = generator("AI will change the world because", max_length=30)

print(result)


