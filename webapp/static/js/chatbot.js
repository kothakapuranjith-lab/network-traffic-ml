console.log("Chatbot JS Loaded");


const button = document.getElementById("chatbot-button");
const popup = document.getElementById("chatbot-popup");
const messages = document.getElementById("chatbot-messages");
const input = document.getElementById("chatbot-input");

// Toggle chatbot manually
button.addEventListener("click", () => {
    if (popup.style.display === "flex") {
        popup.style.display = "none";
    } else {
        popup.style.display = "flex";
    }
});

// Auto popup after 3 seconds
window.onload = function() {
    setTimeout(() => {
        popup.style.display = "flex";
        addBotMessage("Hey 👋 Want to know how to collect your network dataset?");
    }, 3000);
};

// Add bot message
function addBotMessage(message) {
    const msg = document.createElement("div");
    msg.innerHTML = "<b>Bot:</b> " + message;
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;
}

// Add user message
function addUserMessage(message) {
    const msg = document.createElement("div");
    msg.innerHTML = "<b>You:</b> " + message;
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;
}

// Handle Enter key
input.addEventListener("keypress", function(e) {
    if (e.key === "Enter") {
        const userText = input.value.trim();
        if (userText === "") return;

        addUserMessage(userText);
        input.value = "";

        fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: userText })
        })
        .then(response => response.json())
        .then(data => {
            addBotMessage(data.reply);
        })
        .catch(error => {
            addBotMessage("Server error. Please try again.");
            console.error(error);
        });
    }
});

