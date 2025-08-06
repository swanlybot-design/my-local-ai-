const form = document.getElementById("chat-form");
const input = document.getElementById("user-input");
const messages = document.getElementById("messages");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const userInput = input.value.trim();
  if (!userInput) return;

  addMessage("Ty", userInput, "user");
  input.value = "";

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: userInput }),
    });

    const data = await res.json();
    addMessage("AI", data.reply, "bot");
  } catch (err) {
    addMessage("AI", "❌ Błąd połączenia z serwerem.", "bot");
  }
});

function addMessage(sender, text, className) {
  const div = document.createElement("div");
  div.classList.add("message", className);
  div.textContent = `${sender}: ${text}`;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}