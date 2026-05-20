```markdown
# Django and React App

This Django and React application serves as the foundation for [Cloud-Enabled Chatbot for Document Summarization and Knowledge Retrieval Leveraging LLM powered by GPT], leveraging Django for backend operations and React for the frontend interface. The project encompasses various components, each playing a pivotal role in the functionality of the application.

## Installation

1. Navigate to the ChatBotBackend directory:
   ```bash
   cd ChatBotBackend
   ```

2. Install the required Python packages:
   ```bash
   pip install -r requirement.txt
   ```

3. Proceed to the chatbotapp directory and install the necessary npm packages:
   ```bash
   cd chatbotapp
   npm install
   ```

## Usage

1. Launch the Django development server:
   ```bash
   python3 manage.py runserver
   ```

2. Access the application at [http://127.0.0.1:8000](http://127.0.0.1:8000) in your web browser.

## Key Components

- **Custom NER Model**: Located at `FinalProject/Custom_Ner/trained_models/output/model-last` with associated code in `FinalProject/Custom_Ner/CustomNER.ipynb`.
- **Entity Summarizer**: Implemented in `chatApp/entitySummarizer.py` for extracting OpenAI entities and summaries.
- **Data Ingestion**: Handled by `chatApp/loadGraphs.py` for populating the graph database.
- **Query Builder**: Utilizes `chatApp/buildGraphQueries.py` to generate queries based on natural language input through OpenAI.
- **Query Executor**: Executes the generated queries using `chatApp/queryNeo4j.py`.

Note : Each of these can be tested seperately by changing the relative path of the config file, and if the response in the UI is not clear or out of bounds you can see the logged output in the django backend

## Technologies Used

- Django
- React
- pandas
- openai
- azure-storage-blob
- langchain
- PyPDF2
- spacy
- langchain_openai
- neo4j
- py2neo
- langchain_community
- neo4j-driver
- matplotlib
```
#Download the custom trained NER model from drive using this url https://drive.google.com/drive/folders/127m6AT4RAXLe7mY3HUamQNWOaif1FwWK?usp=sharing