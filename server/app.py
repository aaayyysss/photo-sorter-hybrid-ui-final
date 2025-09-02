from flask import Flask
from flask_socketio import SocketIO, emit
import time

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

def build_reference_embeddings(ref_path):
    time.sleep(1)
    emit('log', f"📂 Scanning reference folder: {ref_path}")
    time.sleep(1)
    emit('log', "🧠 Extracting face embeddings from reference images...")
    time.sleep(1)
    emit('log', "✅ Reference embeddings built successfully.")
    return "reference_embeddings_mock"

def sort_photos_with_embeddings(ref_embeddings, inbox_path, output_path):
    time.sleep(1)
    emit('log', f"📂 Scanning inbox folder: {inbox_path}")
    time.sleep(1)
    emit('log', "📸 Comparing inbox images with reference embeddings...")
    time.sleep(1)
    emit('log', f"📁 Moving matched photos to output: {output_path}")
    time.sleep(1)
    emit('log', "✅ Sorting completed successfully.")

@socketio.on('build_reference')
def handle_build_reference(data):
    ref_path = data.get('refPath')
    unsorted_path = data.get('unsortedPath')
    output_path = data.get('outputPath')
    try:
        emit('log', f"⚙️ Starting reference build process...")
        ref_embeddings = build_reference_embeddings(ref_path)
        emit('build_reference_done', f"Reference built from: {ref_path}")
    except Exception as e:
        emit('build_reference_error', str(e))

@socketio.on('start_sorting')
def handle_start_sorting(data):
    ref_path = data.get('refPath')
    unsorted_path = data.get('unsortedPath')
    output_path = data.get('outputPath')
    try:
        emit('log', "⚙️ Starting sorting process...")
        ref_embeddings = "reference_embeddings_mock"
        sort_photos_with_embeddings(ref_embeddings, unsorted_path, output_path)
        emit('log', "🎉 All steps finished!")
        emit('sorting_done', "Sorting complete.")
    except Exception as e:
        emit('log', f"❌ Sorting error: {str(e)}")
        emit('sorting_error', str(e))

if __name__ == '__main__':
    socketio.run(app, port=5000)
