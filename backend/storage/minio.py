from minio import Minio
import os

client = Minio(
    os.getenv("MINIO_ENDPOINT"),
    access_key=os.getenv("MINIO_ACCESS_KEY"),
    secret_key=os.getenv("MINIO_SECRET_KEY"),
    secure=False
)

def upload_file(file_path, bucket_name="documents", object_name=None):
    if object_name is None:
        object_name = os.path.basename(file_path)
    client.fput_object(bucket_name, object_name, file_path)
    return object_name

def get_file(object_name, bucket_name="documents"):
    return client.get_object(bucket_name, object_name)
