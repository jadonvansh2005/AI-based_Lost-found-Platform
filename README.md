 FindIt - AI-Powered Lost & Found System
FindIt is an autonomous, AI-driven web application designed to replace traditional "Lost & Found" noticeboards. Instead of manual searching, it uses OpenAI CLIP (Contrastive Language-Image Pre-training) to match lost items with found items based on semantic meaning and visual similarity.

"Lost something? Find it faster with AI."

 Key Features
 Multimodal AI Agent: Matches items using both Text-to-Text and Image-to-Image similarity. It understands that a photo of a "Blue Flask" matches the text description "Cyan Water Bottle."

 Asynchronous Matching: Requests are saved to a MongoDB database. If a match isn't found immediately, the data persists, allowing the system to connect users days or weeks later.

 Visual Recognition: Users can upload images of lost or found items. The system converts these images into vector embeddings for precise matching.

 Modern UI: A clean, professional interface built with HTML/CSS that mimics modern SaaS applications (HealthBro style).

 Privacy First: Contact details are only shared when a high-confidence match is detected.

 Tech Stack
Frontend: HTML, CSS (Modern SaaS Design), JavaScript

Backend: Python, FastAPI, middleware cors

AI Engine: sentence-transformers (CLIP ViT-B-32 Model)

Database: MongoDB

Image Processing: Pillow (PIL)

 Installation & Setup
Follow these steps to run the project locally.

1. Clone the Repository
Bash
git clone https://github.com/your-username/findit-ai.git
cd findit-ai

3. Set Up Virtual Environment (Recommended)
Bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
Bash
pip install -r requirements.txt
fastapi
uvicorn
pymongo
sentence-transformers
pillow
python-multipart
requests

5. Start the Application
You can run the full system with a single command on Windows:

Bash
run_project.bat
Or start Manually:

Backend (Terminal 1):

Bash
cd backend
uvicorn server:app --reload
Frontend (Terminal 2): Open frontend/index.html in your browser.

📂 Project Structure
Plaintext
findit-ai/
│
├── 📂 backend/              # Logic Center
│   ├── server.py            # FastAPI Application & AI Logic
│   └── database.py          # MongoDB Connection
│
├── 📂 frontend/             # User Interface
│   ├── index.html           # Single Page Application (SPA)
│   ├── style.css            # Modern CSS Styling
│   └── script.js            # API Handling & Navigation
│
├── requirements.txt         # Python Dependencies
├── run_project.bat          # One-click start script
└── README.md                # Documentation
🤖 How the AI Works
Vectorization: When a user submits a description or image, the CLIP model converts it into a 512-dimensional vector.

Storage: This vector is stored in MongoDB alongside the contact details.

Semantic Search:

If you report a Lost Item, the system scans all Found Items vectors.

It calculates the Cosine Similarity between your request and every item in the database.

Thresholding: If the similarity score exceeds 60%, it declares a match and exchanges contact information.

🤝 Contributing
Contributions are welcome! Please fork this repository and submit a pull request.
