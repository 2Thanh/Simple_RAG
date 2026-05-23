from transformers import pipeline

class Generator:
    def __init__(self):
        self.pipe = pipeline(
            "text-generation",
            model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
            max_new_tokens=128
        )

    def generate(self, prompt):
        result = self.pipe(prompt)

        return result[0]["generated_text"]