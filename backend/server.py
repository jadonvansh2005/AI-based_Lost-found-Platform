from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer, util
from PIL import Image
import io
import datetime


from database import items_collection

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("⏳ Loading AI Model (CLIP)...")
model = SentenceTransformer('clip-ViT-B-32')
THRESHOLD = 0.60

@app.post("/submit")
async def submit_item(
    type: str = Form(...),       
    contact: str = Form(...),
    description: str = Form(None),
    file: UploadFile = File(None)
):
    
    vector = None
    desc_for_db = description
    
    
    if file and file.filename:
        try:
            image_data = await file.read()
            if len(image_data) > 0:
                image = Image.open(io.BytesIO(image_data))
                vector = model.encode(image).tolist()
                
                if not desc_for_db: 
                    desc_for_db = "Image Uploaded"
        except Exception as e:
            print(f"⚠️ Image Error: {e}")

    
    if vector is None and description:
        
        vector = model.encode(f"a photo of {description}").tolist()
    
    
    if vector is None:
        return {"status": "error", "message": "Please provide a description OR an image."}

    
    items_collection.insert_one({
        "type": type,
        "contact": contact,
        "description": desc_for_db,
        "vector": vector,
        "timestamp": datetime.datetime.utcnow()
    })

    
    search_type = "found" if type == "lost" else "lost"
    
    
    candidates = list(items_collection.find({"type": search_type}))
    
    best_match = None
    highest_score = 0.0

    if candidates:
        candidate_vectors = [c["vector"] for c in candidates]
        
        
        scores = util.cos_sim(vector, candidate_vectors)[0]
        
        highest_score = float(scores.max())
        best_match_idx = int(scores.argmax())
        best_match = candidates[best_match_idx]

    
    if best_match and highest_score >= THRESHOLD:
        return {
            "status": "match_found",
            "score": f"{round(highest_score * 100, 1)}%",
            "match_details": {
                "description": best_match['description'],
                "contact": best_match['contact']
            }
        }
    else:
        return {
            "status": "pending",
            "message": "We have not found such an object till now. As soon as we get a match, we will remind you."
        }