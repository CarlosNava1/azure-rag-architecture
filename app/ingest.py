"""
Document ingestion module.

Uses Azure Blob Storage SDK.
Prepared for environments with restricted deployment permissions.
"""

import os
from azure.storage.blob import BlobServiceClient

def ingest_documents(connection_string: str, container_name: str, docs_path: str):
    """
    Uploads documents to Azure Blob Storage.

    In restricted environments, this function demonstrates SDK usage
    without executing live uploads.
    """
    print("Initializing BlobServiceClient...")
    client = BlobServiceClient.from_connection_string(connection_string)
    container_client = client.get_container_client(container_name)

    for filename in os.listdir(docs_path):
        file_path = os.path.join(docs_path, filename)
        print(f"[DRY-RUN] Uploading {filename} to container '{container_name}'")

        # Uncomment when deployment is allowed
        # with open(file_path, "rb") as data:
        #     container_client.upload_blob(name=filename, data=data, overwrite=True)

if __name__ == "__main__":
    ingest_documents(
        connection_string="AZURE_STORAGE_CONNECTION_STRING",
        container_name="documents",
        docs_path="../data/sample_docs"
    )
