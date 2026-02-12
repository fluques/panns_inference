import requests
import os

class Utils:
    def download_file(self,url, destination_folder, filename):
        # Create the destination folder if it doesn't exist
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)
            print(f"Created folder: {destination_folder}")

        # Create the full file path
        file_path = os.path.join(destination_folder, filename)

        try:
            # Make the GET request to the URL
            response = requests.get(url, stream=True)
            response.raise_for_status()  # Check if the download was successful

            # Open the file in binary write mode ('wb') and write the content in chunks
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192): # Iterate over the response in chunks
                    if chunk: # Filter out keep-alive new chunks
                        f.write(chunk)
            print(f"File downloaded successfully and saved to: {os.path.abspath(file_path)}")

        except requests.exceptions.RequestException as e:
            print(f"An error occurred: {e}")

