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
from .queryNeo4j import queryDB

class queryBuilder():

    def buildQuery(self,text):     

        with open('chatApp/config.json', 'r') as file:
                  json_data = json.load(file)       
        
        os.environ['OPENAI_API_KEY'] = json_data["apikey1"]

        chat = ChatOpenAI(model_name = 'gpt-3.5-turbo',temperature=0)

        conversation = ConversationChain(
            llm=chat,
            memory=ConversationBufferMemory(),
            verbose=False
        )
        

        sample_cypher = """MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                WITH c, judgment, collect(property) AS relatedProperties
                MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""
        
        datefilter_cypher = """MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                WHERE property.name = 'Replace with filter property name' AND date({{year: toInteger(split(property.value, '/')[2]), month: toInteger(split(property.value, '/')[1]), day: toInteger(split(property.value, '/')[0])}}) < date('Replace with input date')
                WITH c, judgment, collect(property) AS relatedProperties
                MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""

        entities = ['PETITIONER','RESPONDENT','DATE OF JUDGMENT','BENCH','CITATION','ACT','HEADNOTE','JUDGMENT']

        queryPrompt = '''Neo4J graph database is loaded with following list of properties.Based on the use query identify the corresponding property.
        ---
        {entities}
        ---
        Following is the user query.
            ---
            {text} 
            ---
            Below is the sample Neo4J cypher query with required properties.
            ---
            {sample_cypher}
            ---
            Use below query format if filter is on judement date.
            ---
            {datefilter_cypher}
            ---

            Help to extract the property names and their values for cypher filter based on user text
            '''
        
        prompt = ChatPromptTemplate.from_template(queryPrompt)
        response = chat(prompt.format_messages(text=text,sample_cypher=sample_cypher,entities=entities,datefilter_cypher=datefilter_cypher))
        print(response.content)
        query = re.search(r'```([\s\S]*)```', response.content).group(1).strip()
        return query

# Example usage
if __name__ == "__main__":

    text = 'What are the judgements older than the judgment year 2000?'
    # Connect to Neo4j
    ent = queryBuilder()
    query = ent.buildQuery(text)

    qrymdl = queryDB()

    with qrymdl.driver.session() as session:
        qrymdl.read_graph_data(session,query)

    qrymdl.driver.close()



