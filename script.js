
async function sendMessage() {

    let input = document.getElementById("user-input");

    let message = input.value.trim();

    if (message === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // Display user message
    let userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;
    chatBox.appendChild(userDiv);

    input.value = "";

    try {

        // Send question to Flask backend
        let response = await fetch("/get", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });

        let data = await response.json();

        // Display bot answer
        let botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = data.answer;

        chatBox.appendChild(botDiv);

    } catch (error) {

        let errorDiv = document.createElement("div");
        errorDiv.className = "bot-message";
        errorDiv.textContent = "Something went wrong. Please try again.";

        chatBox.appendChild(errorDiv);
    }

    // Scroll to latest message
    chatBox.scrollTop = chatBox.scrollHeight;
}


// Send message when Enter is pressed
document.getElementById("user-input").addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});
