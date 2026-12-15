import ollama

result = ollama.embed(
    model="qwen3-embedding:0.6b",
    input="What is retrieval augmented generation?"
)

vector = result["embeddings"][0]

print("Vector dimensions:", len(vector))
print("First five values:", vector[:5])