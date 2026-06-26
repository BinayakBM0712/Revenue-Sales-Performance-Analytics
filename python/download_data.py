import os
import urllib.request

def download_superstore_data():
    raw_url = "https://raw.githubusercontent.com/eyowhite/Data-Analysis/main/Sample%20-%20Superstore.csv"
    raw_dir = os.path.join("data", "raw")
    output_path = os.path.join(raw_dir, "Sample_Superstore.csv")
    
    print(f"Creating directory: {raw_dir}")
    os.makedirs(raw_dir, exist_ok=True)
    
    print(f"Downloading dataset from: {raw_url}")
    try:
        # User-agent header to avoid potential blocks
        req = urllib.request.Request(
            raw_url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req) as response, open(output_path, 'wb') as out_file:
            data = response.read()
            out_file.write(data)
        print(f"Download complete! Saved to {output_path}")
        print(f"File size: {os.path.getsize(output_path) / 1024 / 1024:.2f} MB")
    except Exception as e:
        print(f"Error downloading the dataset: {e}")

if __name__ == "__main__":
    download_superstore_data()
