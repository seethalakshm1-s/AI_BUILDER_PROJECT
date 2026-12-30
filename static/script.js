
document.addEventListener("DOMContentLoaded", function () {

    const input = document.getElementById("chat-question");
    const sendButton = document.getElementById("send-button");
    const chatbox = document.getElementById("chatbox");
    const welcome = document.getElementById("welcome-screen");

    async function sendMessage() {

        const question = input.value.trim();

        if (question === "") return;

        welcome.style.display = "none";
        chatbox.style.display = "flex";

        addMessage("You", question);

        input.value = "";

        const typing = addMessage("Bot", "Typing...");

        try {
            const response = await fetch("/ask", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ question: question })
            });

            if (!response.ok) {
                throw new Error("Server error: " + response.status);
            }

            const data = await response.json();

            typing.remove();

            addMessage("Bot", data.answer);

        } catch (error) {
            typing.remove();
            console.error(error);
            addMessage("Bot", "Unable to connect. Please check Flask app.py.");
        }
    }

    function addMessage(sender, message) {

        const div = document.createElement("div");

        div.className = sender === "You"
            ? "message user-message"
            : "message bot-message";

        div.textContent = sender + ": " + message;

        chatbox.appendChild(div);
        chatbox.scrollTop = chatbox.scrollHeight;

        return div;
    }

    sendButton.addEventListener("click", sendMessage);

    input.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });

    document.querySelectorAll("[data-question]").forEach(button => {
        button.addEventListener("click", function () {
            input.value = button.dataset.question;
            sendMessage();
        });
    });

    document.querySelectorAll("[data-category]").forEach(button => {
        button.addEventListener("click", function () {

            const questions = {
                admissions: "How can I apply for admission?",
                fees: "What is the fee structure?",
                courses: "What courses are available?",
                placements: "Does the college provide placements?",
                library: "What are the library timings?",
                hostel: "Is hostel accommodation available?"
            };

            input.value = questions[button.dataset.category] || "";
            sendMessage();
        });
    });

    document.getElementById("new-chat").addEventListener("click", function () {
        chatbox.innerHTML = "";
        chatbox.style.display = "none";
        welcome.style.display = "flex";
    });

    document.getElementById("clear-chat").addEventListener("click", function () {
        chatbox.innerHTML = "";
        chatbox.style.display = "none";
        welcome.style.display = "flex";
    });

});
