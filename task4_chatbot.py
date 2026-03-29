# ============================================================
#  TASK 4: Basic Chatbot (Rule-Based)
#  CodeAlpha Python Internship
# ============================================================

import random
import re
from datetime import datetime

# ── Response bank ────────────────────────────────────────────
# Each entry: (list_of_trigger_keywords_or_patterns, list_of_possible_replies)
RULES: list[tuple[list[str], list[str]]] = [
    # ── Greetings ────────────────────────────────────────────
    (
        ["hello", "hi", "hey", "howdy", "hiya", "good morning",
         "good afternoon", "good evening", "greetings", "sup", "what's up"],
        ["Hey there! 👋 How can I help you today?",
         "Hi! Great to see you! What's on your mind?",
         "Hello! I'm CODY, your CodeAlpha assistant. Ask me anything!"],
    ),

    # ── How are you ──────────────────────────────────────────
    (
        ["how are you", "how do you do", "how's it going",
         "are you okay", "you good", "how are things"],
        ["I'm doing great, thanks for asking! 😊 How about you?",
         "Feeling fantastic! Ready to chat. What would you like to know?",
         "All systems running perfectly! How can I assist you?"],
    ),

    # ── Name ─────────────────────────────────────────────────
    (
        ["what is your name", "who are you", "your name",
         "what should i call you", "introduce yourself"],
        ["I'm CODY — CodeAlpha's friendly chatbot! 🤖",
         "My name is CODY, built with Python for the CodeAlpha internship.",
         "Call me CODY! I'm a rule-based chatbot powered by Python."],
    ),

    # ── What can you do ──────────────────────────────────────
    (
        ["what can you do", "help", "capabilities",
         "what do you know", "features", "commands"],
        ["I can chat, tell the time & date, answer FAQs about CodeAlpha, "
         "and keep you company! Try asking: 'tell me a joke' 😄",
         "I'm great at small talk! Ask me about CodeAlpha, the time, "
         "a joke, or just say hi!"],
    ),

    # ── CodeAlpha info ───────────────────────────────────────
    (
        ["codealpha", "company", "internship", "about"],
        ["CodeAlpha is a leading software development company offering "
         "internships in Python, Web Dev, AI, and more! 🚀",
         "CodeAlpha provides hands-on internship programs with real-world "
         "projects and mentorship. Visit www.codealpha.tech for details!"],
    ),

    # ── Time & date ──────────────────────────────────────────
    (
        ["time", "what time", "current time", "date", "today", "what day"],
        [],   # handled dynamically — see get_reply()
    ),

    # ── Jokes ────────────────────────────────────────────────
    (
        ["joke", "funny", "make me laugh", "tell me a joke", "humour"],
        ["Why do Python programmers wear glasses? Because they can't C! 😂",
         "I told a joke about UDP once… I'm not sure if you got it. 😄",
         "Why was the JavaScript developer sad? Because he didn't know how to 'null' his feelings! 🤣",
         "A SQL query walks into a bar, walks up to two tables and asks… 'Can I join you?' 😆"],
    ),

    # ── Compliments ──────────────────────────────────────────
    (
        ["you're great", "awesome", "you're amazing",
         "love you", "you are great", "good bot"],
        ["Aw, thank you! You're pretty awesome yourself! 🌟",
         "That means a lot! 😊 Keep being amazing!",
         "💙 You just made my circuits happy!"],
    ),

    # ── Goodbye ──────────────────────────────────────────────
    (
        ["bye", "goodbye", "see you", "later", "exit",
         "quit", "cya", "take care", "farewell"],
        ["Goodbye! Have a wonderful day! 👋",
         "See you later! Keep coding! 🐍",
         "Bye-bye! Come back anytime. 😊"],
    ),

    # ── Thank you ────────────────────────────────────────────
    (
        ["thank you", "thanks", "thx", "appreciate", "ty"],
        ["You're very welcome! 😊",
         "Anytime! Happy to help.",
         "No problem at all! 🙌"],
    ),

    # ── Python ───────────────────────────────────────────────
    (
        ["python", "programming", "coding", "code", "language"],
        ["Python is my favourite language — clean syntax, powerful libraries, "
         "and endless possibilities! 🐍",
         "Python is great for automation, data science, web dev, AI, and more!"],
    ),
]

# ── Fallback replies when nothing matches ────────────────────
FALLBACKS = [
    "Hmm, I'm not sure I understand. Could you rephrase that? 🤔",
    "I'm still learning! Try asking me something else.",
    "That's interesting! But I don't have an answer for that yet. 😅",
    "I didn't quite catch that. Ask me about CodeAlpha, time, or a joke!",
]


def normalise(text: str) -> str:
    """Lowercase and strip punctuation for comparison."""
    return re.sub(r"[^\w\s]", "", text.lower()).strip()


def get_reply(user_input: str) -> tuple[str, bool]:
    """
    Match user input against RULES and return (reply, is_goodbye).
    Returns (fallback, False) if no rule matches.
    """
    cleaned = normalise(user_input)

    for keywords, replies in RULES:
        for kw in keywords:
            if kw in cleaned:
                # ── Dynamic time/date response ───────────────
                if kw in ("time", "what time", "current time",
                          "date", "today", "what day"):
                    now = datetime.now()
                    return (f"🕐 Right now it's {now.strftime('%I:%M %p')} "
                            f"on {now.strftime('%A, %d %B %Y')}."), False

                # ── Detect goodbye intent ────────────────────
                is_bye = any(g in cleaned for g in
                             ["bye", "goodbye", "see you", "later",
                              "exit", "quit", "farewell"])
                return random.choice(replies), is_bye

    return random.choice(FALLBACKS), False


def print_banner() -> None:
    print("\n" + "=" * 52)
    print("   🤖  CODY — CodeAlpha Rule-Based Chatbot")
    print("=" * 52)
    print("   Type a message and press Enter to chat.")
    print("   Type 'bye' or 'exit' to quit.\n")


def main() -> None:
    print_banner()
    # Opening greeting from the bot
    print(f"  CODY ▶  Hello! I'm CODY. How can I help you today? 😊\n")

    while True:
        try:
            user_input = input("  You  ▶  ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  CODY ▶  Caught an interrupt — goodbye! 👋\n")
            break

        if not user_input:
            print("  CODY ▶  Please type something! I'm all ears. 👂\n")
            continue

        reply, is_goodbye = get_reply(user_input)
        print(f"\n  CODY ▶  {reply}\n")

        if is_goodbye:
            break

    print("=" * 52)
    print("   Session ended. Thanks for chatting with CODY! 💙")
    print("=" * 52 + "\n")


if __name__ == "__main__":
    main()
