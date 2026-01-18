function goToDashboard() {
    document.getElementById('landing-page').classList.add('hidden');
    
    document.getElementById('dashboard-page').classList.remove('hidden');
    window.scrollTo(0, 0);
}

function goHome() {
    
    location.reload(); 
}

function switchTab(type) {
    const buttons = document.querySelectorAll('.toggle-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    
    event.currentTarget.classList.add('active');

    const lostSection = document.getElementById('lost-section');
    const foundSection = document.getElementById('found-section');

    if (type === 'lost') {
        lostSection.classList.remove('hidden');
        foundSection.classList.add('hidden');
    } else {
        foundSection.classList.remove('hidden');
        lostSection.classList.add('hidden');
    }
}



async function handleFormSubmit(event, formId) {
    event.preventDefault();
    
    const form = document.getElementById(formId);
    const formData = new FormData(form);
    const resultBox = document.getElementById('result-box');
    const matchDataDiv = document.getElementById('match-data');
    
    // UI: Show Loading State
    resultBox.classList.remove('hidden');
    document.getElementById('result-title').innerText = "Analyzing Database...";
    document.getElementById('result-msg').innerText = "Our AI is converting your input into vector embeddings.";
    matchDataDiv.classList.add('hidden');

    try {
        const response = await fetch('http://127.0.0.1:8000/submit', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();

        
        if (data.status === 'match_found') {
            document.getElementById('result-title').innerText = "🎉 Match Found!";
            document.getElementById('result-msg').innerText = "We found an item with high semantic similarity.";
            
           
            matchDataDiv.classList.remove('hidden');
            document.getElementById('score').innerText = data.score;
            document.getElementById('match-desc').innerText = data.match_details.description;
            
           
            const contactLink = document.getElementById('match-contact');
            contactLink.innerText = "Contact: " + data.match_details.contact;
            contactLink.href = "mailto:" + data.match_details.contact; 
            
        } else {
            
            document.getElementById('result-title').innerText = "Request Saved";
            document.getElementById('result-msg').innerText = data.message;
        }
    } catch (error) {
        alert("Server Error: Ensure backend is running on port 8000");
        console.error(error);
        resultBox.classList.add('hidden'); 
    }
}

// Attach Event Listeners
document.getElementById('lost-form').addEventListener('submit', (e) => handleFormSubmit(e, 'lost-form'));
document.getElementById('found-form').addEventListener('submit', (e) => handleFormSubmit(e, 'found-form'));