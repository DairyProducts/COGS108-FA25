"""
Module for downloading and extracting dataset files.

Copyright (C) 2025 Derek Li (DairyProducts), John Collins (johnwcollins),
Andrew Yin (a1yin), and Truman You (TrumanYou)

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import os
import requests
from tqdm import tqdm
import zipfile

def get_raw(file_list, destination_directory):
    """
    Downloads a list of files to a specified destination directory with progress bars.

    Args:
        file_list (list): A list of dictionaries, where each dictionary
                          contains 'url' (the URL of the file) and 'filename'
                          (the desired local filename).
        destination_directory (str): The path to the directory where files
                                     should be saved.
    """
    if not os.path.exists(destination_directory):
        print(f"Error directory {destination_directory} does not exist")
        return

    for file_info in tqdm(file_list, desc="Overall Download Progress"):
        url = file_info['url']
        filename = file_info['filename']
        local_filepath = os.path.join(destination_directory, filename)

        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()  # Raise an exception for bad status codes

            total_size = int(response.headers.get('content-length', 0))
            block_size = 1024  # 1 KB

            with open(local_filepath, 'wb') as f:
                with tqdm(total=total_size, unit='B', unit_scale=True,
                          desc=f"Downloading {filename}", leave=False) as pbar:
                    for chunk in response.iter_content(chunk_size=block_size):
                        if chunk:  # filter out keep-alive new chunks
                            f.write(chunk)
                            pbar.update(len(chunk))
            print(f"Successfully downloaded: {filename}")
        except requests.exceptions.RequestException as e:
            print(f"Error downloading {filename}: {e}")
        except Exception as e:
            print(f"An unexpected error occurred for {filename}: {e}")

def get_csv():
    filepath = "data/00-raw"
    """
    Runs get_raw with our dataset and extracts the downloaded zip file to get the CSV.
    """
    if os.path.exists(filepath + "/adult24.csv"):
        print("CSV file already exists! Delete it to re-download.")
        return
    get_raw([{"url": "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/2024/adult24csv.zip", 
             "filename": "adult24csv.zip"}], filepath)
    with zipfile.ZipFile("data/00-raw/adult24csv.zip", 'r') as zip_ref:
        print("Extracting zip file...")
        zip_ref.extractall(filepath)
        zip_ref.close()
        extensions_to_keep = ('.csv', '.gitignore', '.gitkeep')
        delete = input("Extraction complete. Delete unnecessary files? (y/n): ")
        if delete.lower() == 'y':
            for item in os.listdir(filepath):
                if not item.endswith(extensions_to_keep):
                    os.remove(os.path.join(filepath, item))
            print("Unnecessary files deleted.")
        print("Extraction of zip file complete")

if __name__ == "__main__":
    get_csv()