import requests
import os

def download_file(url, path):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(path, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
    else:
        raise Exception(f"Failed to download {url}")

if __name__ == "__main__":
    url = "https://zenodo.org/records/5807719/files/hERG_Dataset.csv"
    output_path = "download/hERG_Dataset.csv"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    download_file(url, output_path)
