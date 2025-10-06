# api_handler.py
import requests

# Backend API URLs
FETCH_URL = "http://localhost/ebook_api/fetch.php"
UPLOAD_URL = "http://localhost/ebook_api/upload.php"

def fetch_pdfs_from_server():
    try:
        response = requests.get(FETCH_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching PDFs: {e}")
        return []

def upload_pdf_to_server(file_path):
    files = {'file': open(file_path, 'rb')}
    data = {'title': 'Sample Ebook', 'author': 'Author Name'}
    try:
        response = requests.post(UPLOAD_URL, files=files, data=data)
        return response
    except Exception as e:
        print(f"Error uploading file: {e}")
