from py2neo import Graph
from neo4j import GraphDatabase
import json
import datetime

with open('chatApp/config.json', 'r') as file:
            json_data = json.load(file)            
uri = json_data['uri']
username = json_data['username']
password = json_data['password']

class queryDB():
    # Establish connection
    driver = GraphDatabase.driver(uri, auth=(username, password))

    #Reads all cases
    def read_data(self,session):
        result = session.run("MATCH (n) RETURN n")
        for record in result:
            print(record)

    #Reads a specific case based on caseid
    def read_eachcase_data(self,session, id):

        query = f"""MATCH (c:Case {{case_id: '{id}'}})-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                RETURN property.name AS Entity, property.value AS EntityValue"""
        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)

    #Reads cases of a specific property
    def read_specificProperty_data(self,session, id,property,value):

        query = f"""MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                    WHERE property.name = '{property}' AND property.value = '{value}'
                    WITH c, judgment, collect(property) AS relatedProperties
                    MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                    RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""
                        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)

    #Reads cases older than a specific judgement date
    def read_specificProperty_data(self,session, id,property,value):

        query = f"""MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                    WHERE property.name = '{property}' AND property.value = '{value}'
                    WITH c, judgment, collect(property) AS relatedProperties
                    MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                    RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""
                        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)

    def read_specificProperty_data(self,session, id,property,value):

        query = f"""MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                    WHERE property.name = '{property}' AND property.value = '{value}'
                    WITH c, judgment, collect(property) AS relatedProperties
                    MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                    RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""
                        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)

    def read_specificProperty_date(self,session, id,property,value):

        query = f"""MATCH (c:Case)-[:HAS_JUDGMENT]->(judgment:Judgment)-[:HAS_PROPERTY]->(property:Property)
                    WHERE property.name = '{property}' AND date({{year: toInteger(split(property.value, '/')[2]), month: toInteger(split(property.value, '/')[1]), day: toInteger(split(property.value, '/')[0])}}) < date('{value}')
                    WITH c, judgment, collect(property) AS relatedProperties
                    MATCH (judgment)-[:HAS_PROPERTY]->(caseProperty:Property)
                    RETURN c.case_id, caseProperty.name AS CaseProperty, caseProperty.value AS CasePropertyValue"""
                        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)

    def read_graph_data(self,session, query):
                        
        print(query)
        
        result = session.run(query)
        for record in result:
            print(record)


# Example usage
if __name__ == "__main__":
    # Connect to Neo4j
    qry = queryDB()
    case_id = "-0___jonew__judis__134" 

    with qry.driver.session() as session:
        qry.read_eachcase_data(session, case_id)

    qry.driver.close()

