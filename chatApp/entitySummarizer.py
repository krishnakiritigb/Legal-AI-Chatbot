import json
import os
import pandas as pd
from  langchain.llms import OpenAI
import re
import textwrap
from langchain.schema import (AIMessage,HumanMessage,SystemMessage)
from langchain.prompts import ChatPromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain.chains import LLMChain, SimpleSequentialChain, ConversationChain
from langchain.memory import (ConversationBufferMemory, ConversationBufferWindowMemory)
from langchain.text_splitter import CharacterTextSplitter
from langchain.text_splitter import TextSplitter


class judgementEntityExtractor():


    def entityExtractor(self,directory,filename, spacy_entities):
        with open('chatApp/config.json', 'r') as file:
                  json_data = json.load(file)       
        
        os.environ['OPENAI_API_KEY'] = json_data["apikey1"]

        chat = ChatOpenAI(model_name = 'gpt-3.5-turbo',temperature=0)

        conversation = ConversationChain(
            llm=chat,
            memory=ConversationBufferMemory(),
            verbose=False
        )

        #Should be replaced with  entities from Spacy Customized model
        entities = ['PETITIONER','RESPONDENT','DATE OF JUDGMENT','BENCH','CITATION','ACT','HEADNOTE','JUDGMENT']

        #Schemas or should be list of schema objects
        schemas = []

        for item in entities:
            schema = {"name": item, "description": f"{item.capitalize()} Name or Summary"}
            schemas.append(schema)

        schema_summary = {"name": "summary", "description": "Summary of the given text"}

        schemas.append(schema_summary)


        output_parser = StructuredOutputParser.from_response_schemas(schemas)
        format_instructions = output_parser.get_format_instructions()

        output_parser_summ = StructuredOutputParser.from_response_schemas([schema_summary])
        format_instructions_summ = output_parser_summ.get_format_instructions()


        file_path = os.path.join(directory, filename)    
        if True:
            print('true')
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()
            
            chunk_results = []  # To store the results of chunks of data

            text_splitter = CharacterTextSplitter(
                        separator="\n",
                        chunk_size=500,
                        chunk_overlap=0,
                        length_function=len,
                        is_separator_regex=False,
                    )

                    # Use the TextSplitter to split the text into chunks
            chunk_results = text_splitter.split_text(text)

            entityprompt = ''''Following is the list of entities identified in the content.
            {spacy_entities}
            Below is the list of possible entities in the content
            ---
            {labels} 
            ---
            Help to summarize the document using below content and provide key entities response as JSON and summary in 
            paragraph
            ---
            {content}
            ---
            Follow below format instructions
            ---
            {format_instructions}
            ---
            Strictly provide output in parsable JSON  format without any additional content.
            '''

            summaryprompt = '''Help to summarize the document using below content and provide response as JSON and summary in 
            paragraph
            ---
            {content}
            ---
            Follow below format instructions
            ---
            {format_instructions_summ}
            ---
            '''
            prompt = ChatPromptTemplate.from_template(entityprompt)

            prompt_summ = ChatPromptTemplate.from_template(summaryprompt)
            #for i in range(0,len(chunk_results)):
            response_output = {}
            for i in range(0,2):
                print("Inside chunking Logic")
                
                if i==0:
                 response = chat(prompt.format_messages(content=str(chunk_results[i]),labels=entities,format_instructions=format_instructions,spacy_entities=spacy_entities))
                else:
                 response = chat(prompt_summ.format_messages(content=str(chunk_results[i]),format_instructions_summ=format_instructions_summ))

                print(response.content)

                data = response.content
                    
                pattern = r'{.*?}'  # Pattern to match JSON content
                matches = re.findall(pattern, data, re.DOTALL)

                # Convert the matched strings to a list of dictionaries
                json_output = [json.loads(match) for match in matches][0]

                # Display the resulting JSON output
                print(json_output)
                
                key_data = {key: value for key, value in json_output.items() if value is not None and value != "" and value != []}
                #print(filtered_data)
                # Loop through the filtered_data and update entities
                for key, value in key_data.items():
                    if key not in response_output:
                        response_output[key] = value
                    else:
                        response_output[key] += value

            filename = filename.split('.')[0]+ ".json"

            parent_directory = os.path.dirname(directory)
            json_folder_path = os.path.join(parent_directory,'jsonFiles')
            json_file_path = os.path.join(json_folder_path, filename)

            # If you want to save the JSON data to a file
            with open(json_file_path, "w") as file:
                json.dump(response_output, file, indent=4)
                
            return filename

# Example usage
if __name__ == "__main__":
    # Connect to Neo4j

    directory = r'../uploadedFiles/pdf_text/'
    filename = '-0___jonew__judis__286.txt'
    ent = judgementEntityExtractor()
    print(ent)
    jsonfile = ent.entityExtractor(directory,filename) 
    print(jsonfile)