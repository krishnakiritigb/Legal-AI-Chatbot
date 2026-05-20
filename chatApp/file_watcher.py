import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path


class NewFileHandler(FileSystemEventHandler):
    # Build paths inside the project like this: BASE_DIR / 'subdir'
    BASE_DIR = Path(__file__).resolve().parent.parent
    def on_created(self, event):
        # This function is called when a new file is created in the watched directory
        if not event.is_directory:
            print(f"New file detected: {event.src_path}")
            # Call your function to process the file
            process_new_file(event.src_path)

def process_new_file(file_path):
    # Define your function to process the file
    print(f"Processing file: {file_path}")
    print("this is the base path", BASE_DIR)
    # Add your code here to consume the data from the file

def start_watching(folder_path):
    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, folder_path, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent.parent
    print(os.path.join(BASE_DIR,"/tempFiles"))
    folder_to_watch = os.path.join(BASE_DIR,"tempFiles")
    start_watching(folder_to_watch)
