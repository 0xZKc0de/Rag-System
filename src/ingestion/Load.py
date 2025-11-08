from langchain_community.document_loaders import (
    PyPDFLoader, TextLoader, 
    UnstructuredWordDocumentLoader, 
    UnstructuredPowerPointLoader,
    CSVLoader, JSONLoader
    )
import os
from .src.core.config import DATA_DIR_PATH

class Load:

    def get_data_source(DATA_DIR_PATH):
        try:
            print(os.walk("../..", topdown=True))
        except e:
            print(e)

    @staticmethod
    def load_file():
        print("Just print to test the annotation how he is working")

Load.load_file()
Load.get_data_source()