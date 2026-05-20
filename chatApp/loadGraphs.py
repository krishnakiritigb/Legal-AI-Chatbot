from py2neo import Graph, Node, Relationship
import json
import os

class LegalCaseGraphModel:

    def __init__(self):
        with open('chatApp/config.json', 'r') as file:
                    json_data = json.load(file)            
        uri = json_data['uri']
        username = json_data['username']
        password = json_data['password']
        self.graph = Graph(uri, auth=(username, password))

    def create_case_node(self, case_id):
        return Node("Case", case_id=case_id)

    def create_judgment_node(self):
        return Node("Judgment")

    def create_property_node(self, property_name, property_value):
        return Node("Property", name=property_name, value=property_value)

    def create_relationship(self, start_node, end_node, relation_type):
        return Relationship(start_node, relation_type, end_node)

    def create_graph_model(self, case_id, judgment_data):
        # Create Case node
        case_node = self.create_case_node(case_id)
        self.graph.create(case_node)

        # Create Judgment node
        judgment_node = self.create_judgment_node()
        self.graph.create(judgment_node)

        # Connect Case node to Judgment node
        case_judgment_relation = self.create_relationship(case_node, judgment_node, "HAS_JUDGMENT")
        self.graph.create(case_judgment_relation)

        # Create Property nodes and connect them to the Judgment node
        for property_name, property_value in judgment_data.items():
            property_node = self.create_property_node(property_name, property_value)
            self.graph.create(property_node)
            judgment_property_relation = self.create_relationship(judgment_node, property_node, "HAS_PROPERTY")
            self.graph.create(judgment_property_relation)
    
    def loadEntites(self,directory,filename):
        case_id = os.path.splitext(filename)[0]
        if filename.endswith(".json"):
                with open(os.path.join(directory, filename)) as file:
                    judgment_data = json.load(file)            
        
        # Create the graph model
        self.create_graph_model(case_id, judgment_data)

# Example usage
if __name__ == "__main__":
    # Connect to Neo4j

    directory = r'../uploadedFiles/jsonFiles'
    #filename = '-0___jonew__judis__134.json'
    for filename in os.listdir(directory):
        mdl = LegalCaseGraphModel()
        print(filename)
        mdl.loadEntites(directory,filename)