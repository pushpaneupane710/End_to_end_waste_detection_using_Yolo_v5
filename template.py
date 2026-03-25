import os
from pathlib import Path
import logging

# I want to see log file whenever I run the code, so I set up logging configuration here.
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(message)s')

project_name="WasteDetection"

list_of_files=[
    ".github/workflows/.gitkeep", 
    "data/.gitkeep",
    f"{project_name}/__init__.py", #__init__ is constructor file to import the local package
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/model_trainer.py",
    f"{project_name}/constant/__init__.py",
    f"{project_name}/constant/training_pipeline/__init__.py",
    f"{project_name}/constant/application.py",
    f"{project_name}/entity/config_entity.py",
    f"{project_name}/entity/artifacts_entity.py",
    f"{project_name}/exception/__init__.py",
    f"{project_name}/logger/__init__.py",
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/training_pipeline.py",
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/main_utils.py",
    "research/trials.ipynb",
    "templates/index.html",
    "app.py",
    "Dockerfile",
    "requirements.txt",
    "setup.py"
    # if you want to add more files, just add here in the list and run the code, it will create those files for you.
]

for filepath in list_of_files:
    filepath=Path(filepath)
    filedir,filename=os.path.split(filepath)
    if filedir!="":
        os.makedirs(filedir,exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")
    
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0): # if file does not exist or file is empty, then create the file # if file already exists and is not empty, then do nothing # if file is not empty, and we want to add more files in the list, then add new file without erasing current files data.
        with open(filepath,'w') as f:
            pass
            logging.info(f"Creating empty file: {filename}")
    else:
        logging.info(f"{filename} already exists")
