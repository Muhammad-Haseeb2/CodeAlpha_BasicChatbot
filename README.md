# 🤖 CODY — Rule-Based Chatbot | CodeAlpha Python Internship | Task 4

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Task](https://img.shields.io/badge/Task-4%20of%204-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![CodeAlpha](https://img.shields.io/badge/Internship-CodeAlpha-purple)

**CODY** is a friendly, rule-based chatbot built entirely in Python. It responds to natural language inputs using keyword matching and delivers varied, human-like replies — including real-time clock responses, jokes, and CodeAlpha FAQs.

---

## 📸 Demo

```
====================================================
   🤖  CODY — CodeAlpha Rule-Based Chatbot
====================================================
   Type a message and press Enter to chat.
   Type 'bye' or 'exit' to quit.

  CODY ▶  Hello! I'm CODY. How can I help you today? 😊

  You  ▶  hey there
  CODY ▶  Hi! Great to see you! What's on your mind?

  You  ▶  what time is it
  CODY ▶  🕐 Right now it's 02:45 PM on Wednesday, 15 January 2025.

  You  ▶  tell me a joke
  CODY ▶  Why do Python programmers wear glasses? Because they can't C! 😂

  You  ▶  tell me about codealpha
  CODY ▶  CodeAlpha is a leading software development company offering
           internships in Python, Web Dev, AI, and more! 🚀

  You  ▶  bye
  CODY ▶  See you later! Keep coding! 🐍

====================================================
   Session ended. Thanks for chatting with CODY! 💙
====================================================
```

---

## ✨ Features

- 💬 **10+ intent categories** — greetings, farewells, jokes, compliments, help, Python, CodeAlpha info, and more
- 🕐 **Dynamic time & date** — live responses pulled from the system clock
- 🎲 **Randomised replies** — multiple responses per intent keep conversations feeling natural
- 🧹 **Input normalisation** — strips punctuation and lowercases input before matching
- ⚠️ **Graceful fallback** — polite, varied responses when no intent matches
- 🛡️ **Error handling** — handles empty input and keyboard interrupts cleanly
- 🔁 **Session loop** — chat continues until the user says goodbye

---

## 🧠 Concepts Used

| Concept | Usage |
|---|---|
| `if-elif` statements | Routing logic and input validation |
| Functions | `get_reply()`, `normalise()`, `main()` — modular design |
| `while` loop | Continuous conversation session loop |
| `input() / print()` | User interaction and formatted output |
| `re` module | Punctuation stripping for input normalisation |
| `random` module | Picking varied replies from response lists |
| `datetime` module | Generating live time and date responses |
| Lists & Tuples | Storing rule patterns and reply banks |

---

## 🗂️ Intent Categories

| Intent | Example Inputs |
|--------|----------------|
| 👋 Greeting | "hello", "hey", "hi", "good morning" |
| 😊 How are you | "how are you", "you good?", "how's it going" |
| 🤖 Name / Identity | "who are you", "what's your name" |
| 🛠️ Capabilities | "what can you do", "help", "features" |
| 🏢 CodeAlpha | "tell me about codealpha", "internship" |
| 🕐 Time & Date | "what time is it", "what's today's date" |
| 😂 Jokes | "tell me a joke", "say something funny" |
| ❤️ Compliments | "you're awesome", "good bot" |
| 🙏 Thank you | "thanks", "thank you", "appreciate it" |
| 🐍 Python | "python", "coding", "programming" |
| 👋 Goodbye | "bye", "exit", "see you later" |

---

## 📁 Project Structure

```
CodeAlpha_BasicChatbot/
│
├── task4_chatbot.py   # Main chatbot script
└── README.md          # Project documentation
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher
- No external libraries required — uses only the Python standard library

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/Muhammad-Haseeb2/CodeAlpha_BasicChatbot.git

# 2. Navigate into the project folder
cd CodeAlpha_BasicChatbot

# 3. Start chatting with CODY
python task4_chatbot.py
```

---

## 🔧 How It Works

The chatbot follows a simple but effective pipeline:

```
User Input
    │
    ▼
normalise()  ──►  lowercase + strip punctuation
    │
    ▼
get_reply()  ──►  scan RULES list for keyword match
    │
    ├── Match found  ──►  pick random reply from response list
    │
    └── No match     ──►  pick random fallback reply
    │
    ▼
Print reply to console
```

The `RULES` list stores `(keywords, replies)` tuples. The first keyword that appears anywhere in the normalised input triggers that intent's reply bank.

---

## 🛠️ Extending CODY

Adding a new intent is as simple as appending to the `RULES` list:

```python
(
    ["weather", "forecast", "raining"],
    ["I can't check the weather yet, but I'm learning! ⛅",
     "Try a weather app for now — I'm just a chatbot! 🌤️"],
),
```

---

## 👤 Author

**Muhammad Haseeb** — CodeAlpha Python Programming Intern

- 🌐 GitHub: [github.com/Muhammad-Haseeb2](https://github.com/Muhammad-Haseeb2)
- 💼 LinkedIn: [linkedin.com/in/muhammad-haseeb-hsb](https://linkedin.com/in/muhammad-haseeb-hsb)

---

## 🏢 About CodeAlpha

[CodeAlpha](https://www.codealpha.tech) is a leading software development company offering hands-on internship programs in Python, Web Development, AI, and more.

---

## 📄 License

This project is developed as part of the **CodeAlpha Python Programming Internship**.  
Free to use for educational purposes.
