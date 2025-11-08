from langchain_community.document_loaders import (
    PyPDFLoader, TextLoader, 
    UnstructuredWordDocumentLoader, 
    UnstructuredPowerPointLoader,
    CSVLoader, JSONLoader
    )
import os
from src.core.config import DATA_DIR_PATH



class Load:
    directory_path = DATA_DIR_PATH
    loader_mapping = {
        "PDF": [],
        "TEXT": [],
        "DOCX": [],
        "PPTX": [],
        "JSON": [],
        "CSV": []
    }

    def get_data_source(directory_path, loader_mapping):
        try:
            for (root, dirs, files) in os.walk(directory_path, topdown=True):
                
                for file in files:

                    full_path = os.path.join(root, file)
                    

                    extension = os.path.splitext(file)[1].lower()
                    
                    
                    if extension == '.pdf':
                        loader_mapping["PDF"].append(full_path)
                    elif extension == '.txt':
                        loader_mapping["TEXT"].append(full_path)
                    elif extension in ['.doc', '.docx']:
                        loader_mapping["DOCX"].append(full_path)
                    elif extension in ['.ppt', '.pptx']:
                        loader_mapping["PPTX"].append(full_path)
                    elif extension == '.json':
                        loader_mapping["JSON"].append(full_path)
                    elif extension == '.csv':
                        loader_mapping["CSV"].append(full_path)
                    else:
    
                        print(f"[Ignore] Unsupported file: {full_path}")

            return loader_mapping

        except Exception as e:
            print(f"Error: {e}")
            raise

    @staticmethod
    def load_file():

        print("Just print to test the annotation how he is working")

Load.load_file()
Load.get_data_source()