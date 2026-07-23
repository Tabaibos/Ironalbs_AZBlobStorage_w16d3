from azure.storage.blob import BlobServiceClient
import os
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient

load_dotenv()

account_name = "mystorageaccount123quim"
account_key = os.environ["AZURE_STORAGE_ACCOUNT_KEY"]

connection_string = (
    f"DefaultEndpointsProtocol=https;"
    f"AccountName={account_name};"
    f"AccountKey={account_key};"
    f"EndpointSuffix=core.windows.net"
)
# Define the container name you created earlier
container_name = "labcontainer"

def main():
    # Create a BlobServiceClient using the connection string
    blob_service_client = BlobServiceClient.from_connection_string(connection_string)

    # Get a client to interact with the specific container
    container_client = blob_service_client.get_container_client(container_name)

    print(f"Listing blobs in container '{container_name}':")
    # Iterate over the blobs in the container
    for blob in container_client.list_blobs():
        print(f" - {blob.name}")

if __name__ == "__main__":
    main()