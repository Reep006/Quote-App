const quote = document.getElementById("quote");
const author = document.getElementById("author");
const btn = document.getElementById("btn");
const historyDiv = document.getElementById("history");

async function fetchQuote(){
    try{
        btn.innerText = "Loading...";
        const response = await fetch("/api/quote");
        const data = await response.json();
        quote.innerText = `"${data.content}"`;
        author.innerText = `— ${data.author}`;
        loadHistory();
        btn.innerText = "Generate Quote";
    }
    catch(error){
        quote.innerText = "Failed to fetch quote.";
        author.innerText = "";
        btn.innerText = "Generate Quote";
    }
}

async function loadHistory(){
    try{
        const response = await fetch("/api/history");
        const data = await response.json();
        historyDiv.innerHTML = "";
        data.forEach(item => {
            historyDiv.innerHTML += `
            <div class="history-card">
                <p>"${item.content}"</p>
                <h4>— ${item.author}</h4>
            </div>
            `;
        });
    }
    catch(error){
        historyDiv.innerHTML = "<p>Failed to load history.</p>";
    }
}

btn.addEventListener("click", fetchQuote);
loadHistory();