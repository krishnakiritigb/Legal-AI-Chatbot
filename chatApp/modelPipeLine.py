from documentReader import *
import warnings
import os
import json
from ChatBotBackend.chatApp.entitySummarizer import judgementEntityExtractor
from loadGraphs import LegalCaseGraphModel
# Ignore all warnings
warnings.filterwarnings('ignore')

class modelPipeline():

    def __int__(self):
        pass

    def loadEntities(self,directory_path,filename):

        ##PDF to Text Converter
        txtconverter = Reader()
        entityExt = judgementEntityExtractor()
        loadEnt = LegalCaseGraphModel()
        txtdirectory_path = os.path.join(directory_path, "txtFiles")
        jsondirectory_path = os.path.join(directory_path, "jsonFiles")

        if filename == '': #All files
            # Save text files
            for filename in os.listdir(directory_path):
               try:
                txt_filename = txtconverter.pdf_to_text_files(directory_path,filename)
                json_filename = entityExt.entityExtractor(txtdirectory_path,txt_filename)  
                print('Entities extracted for', filename)  
                loadEnt.loadEntites(jsondirectory_path,json_filename)     
                print('Entities Loaded to DB for', filename)   
               except:
                print("text conversion failed")   
                continue
        else:
            txt_filename = txtconverter.pdf_to_text_files(directory_path,filename)
            print(directory_path)
            print(filename)
            print(txt_filename)
            try:
                json_filename = entityExt.entityExtractor(txtdirectory_path,txt_filename) 
                print('Entities extracted for', filename)    
                loadEnt.loadEntites(jsondirectory_path,json_filename)  
                print('Entities Loaded to DB for', filename)  
            except:
                print("text conversion failed")
 
if __name__ == "__main__":
        mdl = modelPipeline()  
        directory_path = 'C:\ProjectFiles'
        #filename = '-0___jonew__judis__123.pdf'   
        for filename in os.listdir(directory_path):
            mdl.loadEntities(directory_path,filename)

