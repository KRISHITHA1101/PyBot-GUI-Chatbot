
import tkinter as tk
from tkinter import scrolledtext
import random
import re
import difflib
from datetime import datetime


# 1. KNOWLEDGE BASE

INTENTS = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "good morning"],
        "responses": [
            "Hello! How can I help you?",
            "Hi there! Welcome to PyBot!"
        ]
    },

    "how_are_you": {
        "patterns": ["how are you", "whats up"],
        "responses": [
            "I'm doing great! How about you?",
            "I'm fine. How can I help?"
        ]
    },

    "joke": {
        "patterns": ["joke", "tell me a joke"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why was the computer cold? Because it left its Windows open!"
        ]
    },

    "thanks": {
        "patterns": ["thanks", "thank you"],
        "responses": ["You're welcome!", "Happy to help!"]
    },

    "goodbye": {
        "patterns": ["bye", "goodbye", "exit"],
        "responses": ["Goodbye! Have a nice day!"]
    }
}


# 2. HELPER FUNCTIONS

def clean(text):
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


def safe_calculate(expression):
    if not re.fullmatch(r"[0-9+\-*/().\s%]+", expression):
        return "Please enter a valid calculation."

    try:
        return f"The answer is {eval(expression, {'__builtins__': {}}, {})}"
    except ZeroDivisionError:
        return "You cannot divide by zero!"
    except Exception:
        return "Invalid calculation."


def match_intent(user_text):
    text = clean(user_text)

    best_intent = None
    best_score = 0

    for intent, data in INTENTS.items():
        for pattern in data["patterns"]:

            if re.search(rf"\b{re.escape(pattern)}\b", text):
                score = 1.0
            else:
                score = difflib.SequenceMatcher(
                    None, text, pattern
                ).ratio()

            if score > best_score:
                best_score = score
                best_intent = intent

    return best_intent if best_score >= 0.7 else None


# 3. CHATBOT CLASS

class ChatBot:

    def __init__(self):
        self.user_name = None

    def respond(self, user_text):

        text = clean(user_text)

        if not text:
            return "Please type something!"

        # Remember name
        name_match = re.search(r"my name is (\w+)", text)

        if name_match:
            self.user_name = name_match.group(1).capitalize()
            return f"Nice to meet you, {self.user_name}!"

        # Recall name
        if "what is my name" in text or "whats my name" in text:
            if self.user_name:
                return f"Your name is {self.user_name}."
            return "I don't know your name yet."

        # Time
        if "time" in text:
            return datetime.now().strftime("Current time: %I:%M %p")

        # Date
        if "date" in text or "today" in text:
            return datetime.now().strftime("%A, %d %B %Y")

        # Calculator
        calc = re.match(
            r"(?:calculate|calc|what is|whats|solve)\s+(.+)",
            user_text.lower()
        )

        if calc and re.search(r"\d", calc.group(1)):
            return safe_calculate(calc.group(1))

        # Intent matching
        intent = match_intent(user_text)

        if intent:
            if intent == "greeting" and self.user_name:
                return f"Hello again, {self.user_name}!"

            return random.choice(INTENTS[intent]["responses"])

        return "Sorry, I don't understand. Try saying 'help'!"


# 4. GUI APPLICATION

class PyBotGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("PyBot - Chatbot")
        self.root.geometry("600x650")
        self.root.configure(bg="#eaf2f8")

        self.bot = ChatBot()

        # Title
        title = tk.Label(
            root,
            text="PyBot Chatbot",
            font=("Arial", 22, "bold"),
            bg="#263b5e",
            fg="white",
            pady=15
        )
        title.pack(fill=tk.X)

        # Chat display
        self.chat_area = scrolledtext.ScrolledText(
            root,
            font=("Arial", 12),
            wrap=tk.WORD,
            state=tk.DISABLED,
            bg="white",
            fg="black"
        )
        self.chat_area.pack(
            padx=15,
            pady=15,
            fill=tk.BOTH,
            expand=True
        )

        # Input frame
        input_frame = tk.Frame(root, bg="#eaf2f8")
        input_frame.pack(fill=tk.X, padx=15, pady=10)

        self.message_entry = tk.Entry(
            input_frame,
            font=("Arial", 12)
        )
        self.message_entry.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=5
        )

        self.message_entry.bind(
            "<Return>", self.send_message
        )

        send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            bg="#2874a6",
            fg="white",
            font=("Arial", 11, "bold")
        )
        send_button.pack(side=tk.RIGHT)

        # Buttons
        button_frame = tk.Frame(root, bg="#eaf2f8")
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Clear Chat",
            command=self.clear_chat
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            button_frame,
            text="Exit",
            command=root.destroy
        ).pack(side=tk.LEFT, padx=10)

        self.display_message(
            "PyBot",
            "Hello! Welcome to PyBot. Type 'hi' to start!"
        )

    # Display messages
    def display_message(self, sender, message):

        self.chat_area.config(state=tk.NORMAL)

        self.chat_area.insert(
            tk.END,
            f"{sender}: {message}\n\n"
        )

        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)

    # Send messages
    def send_message(self, event=None):

        user_text = self.message_entry.get().strip()

        if not user_text:
            return

        self.display_message("You", user_text)

        self.message_entry.delete(0, tk.END)

        reply = self.bot.respond(user_text

        self.display_message("PyBot", reply)

    # Clear chat
    def clear_chat(self):

        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.delete("1.0", tk.END)
        self.chat_area.config(state=tk.DISABLED)

        self.display_message(
            "PyBot",
            "Chat cleared! How can I help you?"
        )


# 5. MAIN PROGRAM

if __name__ == "__main__":

    root = tk.Tk()

    app = PyBotGUI(root)

    root.mainloop()
 