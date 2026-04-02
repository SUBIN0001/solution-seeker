import os
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

assistant = pc.assistant.Assistant(
    assistant_name="sol-seekers",
)

response = assistant.upload_file(
    file_path="student_discipline_guidelines.pdf",
    timeout=None
)

print("Upload response:", response)