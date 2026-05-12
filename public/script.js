let conversationHistory = [];
const API_BASE_URL = "/api";

const messageInput = document.getElementById("message-input");
const chatForm = document.getElementById("chat-form");
const messagesContainer = document.getElementById("messages");
const loadingIndicator = document.getElementById("loading");
const statusDiv = document.getElementById("status");
const modelSelect = document.getElementById("model-select");
const tempSlider = document.getElementById("temp-slider");
const tempValue = document.getElementById("temp-value");
const clearBtn = document.getElementById("clear-btn");
const errorModal = document.getElementById("error-modal");
const errorMessage = document.getElementById("error-message");
const submitButton = chatForm.querySelector("button[type='submit']");

chatForm.addEventListener("submit", handleSendMessage);
clearBtn.addEventListener("click", clearChat);
tempSlider.addEventListener("input", updateTempDisplay);
messageInput.addEventListener("input", resizeMessageInput);
window.addEventListener("load", checkAPIHealth);

async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL.replace("/api", "")}/health`);
        if (!response.ok) {
            throw new Error("API health check failed");
        }

        const data = await response.json();
        if (!data.groq_api_configured) {
            showError(
                "Groq API Key Not Configured",
                "Please set GROQ_API_KEY in your .env file and restart the server."
            );
        }
    } catch (error) {
        showError("Server Not Running", "Please make sure the server is running: python main.py");
        console.error("Health check failed:", error);
    }
}

async function handleSendMessage(e) {
    e.preventDefault();

    const message = messageInput.value.trim();
    if (!message || submitButton.disabled) return;

    addMessageToUI("user", message);
    conversationHistory.push({
        role: "user",
        content: message
    });

    messageInput.value = "";
    resizeMessageInput();
    messageInput.focus();

    loadingIndicator.classList.remove("hidden");
    statusDiv.textContent = "Sending...";
    submitButton.disabled = true;
    submitButton.textContent = "Sending";

    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                messages: conversationHistory,
                model: modelSelect.value,
                max_tokens: 1024,
                temperature: parseFloat(tempSlider.value)
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || "Failed to get response");
        }

        const data = await response.json();

        addMessageToUI("assistant", data.response);
        conversationHistory.push({
            role: "assistant",
            content: data.response
        });

        statusDiv.textContent = `Used ${data.tokens_used} tokens`;
        statusDiv.classList.add("success");
        setTimeout(() => statusDiv.classList.remove("success"), 3000);
    } catch (error) {
        console.error("Error:", error);
        showError("Error", error.message || "Failed to get response from server");
        conversationHistory.pop();
    } finally {
        loadingIndicator.classList.add("hidden");
        submitButton.disabled = false;
        submitButton.textContent = "Send";
    }
}

function addMessageToUI(role, content) {
    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role}`;

    if (role === "assistant") {
        const avatarDiv = document.createElement("div");
        avatarDiv.className = "avatar";
        avatarDiv.textContent = "G";
        messageDiv.appendChild(avatarDiv);
    }

    const contentDiv = document.createElement("div");
    contentDiv.className = "message-content";

    const p = document.createElement("p");
    p.textContent = content;

    contentDiv.appendChild(p);
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function clearChat() {
    if (confirm("Are you sure you want to clear the chat?")) {
        conversationHistory = [];
        messagesContainer.innerHTML = `
            <div class="message assistant">
                <div class="avatar">G</div>
                <div class="message-content">
                    <p>Chat cleared. Start a fresh conversation whenever you are ready.</p>
                </div>
            </div>
        `;
        statusDiv.textContent = "";
        messageInput.focus();
    }
}

function updateTempDisplay() {
    tempValue.textContent = tempSlider.value;
}

function resizeMessageInput() {
    messageInput.style.height = "auto";
    messageInput.style.height = `${Math.min(messageInput.scrollHeight, 132)}px`;
}

function showError(title, message) {
    errorModal.querySelector("h2").textContent = title;
    errorMessage.textContent = message;
    errorModal.classList.remove("hidden");
}

function closeErrorModal() {
    errorModal.classList.add("hidden");
}

errorModal.addEventListener("click", (e) => {
    if (e.target === errorModal) {
        closeErrorModal();
    }
});

messageInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event("submit"));
    }
});
