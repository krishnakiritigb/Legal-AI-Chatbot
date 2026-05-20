from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from threading import Thread
from .file_watcher import start_watching
from pathlib import Path
import os
from django.views.decorators.csrf import csrf_exempt
from .pdfToTextExtractor import extract_text_from_pdfs
import spacy
from .entitySummarizer import judgementEntityExtractor
from .loadGraphs import LegalCaseGraphModel
from .buildGraphQueries import queryBuilder
from .queryNeo4j import queryDB


def index(request):
    return render(request, 'index.html')


@csrf_exempt
def TempFiles(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if file:
            # Save the file to your desired location
            with open(f'tempFiles/{file.name}', 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            runModelPipleine()
            return JsonResponse({'status': 'success', 'message': 'File uploaded successfully'})
        return JsonResponse({'status': 'error', 'message': 'No file provided'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)


def test(request):
    return JsonResponse({'message': 'test'})


def runModelPipleine():
    print("Inside the run model pipeline")
    source_folder = "tempFiles"
    output_folder = "uploadedFiles/pdf_text"
    json_folder = "uploadedFiles/jsonFiles"
    flag = extract_text_from_pdfs(source_folder=source_folder)
    neo4j = LegalCaseGraphModel()
    if flag:
        model = spacy.load(
            'FinalProject/Custom_Ner/trained_models/output/model-last')
        class_init = judgementEntityExtractor()
        for filename in os.listdir(output_folder):
            if filename.endswith('.txt'):
                file_path = os.path.join(output_folder, filename)
                with open(file_path, 'r', encoding='utf-8') as file:
                    text = file.read()
                    doc = model(text)
                    entities = [(ent.text, ent.label_) for ent in doc.ents]
                    print(f"Entities in {filename}: {entities}")
                    class_init.entityExtractor(
                        directory="uploadedFiles/pdf_text", filename=filename, spacy_entities=entities)
        for json_filename in os.listdir(json_folder):
            if json_filename.endswith('.json'):
                neo4j.loadEntites(directory=json_folder,
                                  filename=json_filename)
        return True


@csrf_exempt
def chatWithUser(request):
    if request.method == 'POST':
        print(request.POST.get('message'))
        message = request.POST.get('message')
        queryExtractor = queryBuilder()
        actualRes = queryDB()
        print('User message:', message)
        text = "what are the case details of petitioner ARUN GHOSH"
        response = queryExtractor.buildQuery(text)
        with actualRes.driver.session() as session:
            data = actualRes.read_graph_data(session, response)
            print(data)
            return HttpResponse(data)
        actualRes.driver.close()
    else:
        return JsonResponse({'error': 'Invalid request method.'}, status=400)


@csrf_exempt
def selectedFiles(request):
    if request.method == 'POST':
        global selected_files
        selected_files = request.POST.getlist('files[]')
        request.session['selected_files'] = selected_files
        return JsonResponse({'message': 'Selected files stored successfully.'})
    else:
        return JsonResponse({'error': 'Invalid request method.'}, status=400)
