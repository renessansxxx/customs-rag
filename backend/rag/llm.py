from transformers import pipeline

# Локальная LLM (Phi-3, Mistral и т.п.)
# Для примера — используем pipeline
# generator = pipeline("text-generation", model="microsoft/Phi-3-mini-4k-instruct", device_map="auto")

    # Заглушка — пока без реального LLM
    return f"На основе: {context}^n^
nОтвет на вопрос: {query}"
