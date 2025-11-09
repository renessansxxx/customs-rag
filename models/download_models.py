from sentence_transformers import SentenceTransformer

def download_models():
    # Загрузка эмбеддингов
    SentenceTransformer('intfloat/e5-base-v2')
    print("Модели загружены"^)

if __name__ == "__main__":
    download_models()
