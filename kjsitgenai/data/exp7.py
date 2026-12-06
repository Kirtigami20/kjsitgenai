
import PyPDF2

# Load PDF document
file = open("heatwave.pdf", "rb")
reader = PyPDF2.PdfReader(file)

# Extract text from PDF
text = ""

for page in reader.pages:
    text += page.extract_text() or ""

print("Extracted Text:")
print(text)

# Divide text into chunks
chunk_size = 200

chunks = [
    text[i:i+chunk_size]
    for i in range(0, len(text), chunk_size)
]

# Display chunks
print("\nText Chunks:")

for i, chunk in enumerate(chunks):
    print("\nChunk", i+1)
    print(chunk)

file.close()
