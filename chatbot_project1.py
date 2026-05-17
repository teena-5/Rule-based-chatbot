
# ── KNOWLEDGE BASE ─────────────────────────────────────────────────────────────
# Dictionary (Hash Map) — O(1) lookup vs. if-elif ladder O(n)
# Professional approach: responses.get(key, fallback)

KNOWLEDGE_BASE = {
    "hello":                  "Hey there! I'm Bot-01, a rule-based chatbot. How can I assist you?",
    "hi":                     "Hey there! I'm Bot-01, a rule-based chatbot. How can I assist you?",
    "hey":                    "Hey there! I'm Bot-01, a rule-based chatbot. How can I assist you?",
    "how are you":            "I'm running at full capacity. All logic gates nominal.",
    "what is ai":             "AI is the simulation of human intelligence by machines using explicit rules or learned patterns.",
    "what is machine learning": "ML is a subset of AI where systems learn from data — unlike me, I run on hard-coded rules!",
    "what is a chatbot":      "A chatbot simulates conversation. I'm rule-based: my replies come from a dictionary, not a neural network.",
    "help":                   "I can answer: greetings, questions about AI/ML, chatbots, my name, and my purpose.",
    "what is your name":      "I am Bot-01, a rule-based AI chatbot built for DecodeLabs Project 1.",
    "what can you do":        "I respond to a fixed set of inputs using dictionary lookup. Type 'help' to see what I know.",
    "bye":                    "Session terminated. Goodbye!",
    "goodbye":                "Session terminated. Goodbye!",
    "tell me a joke":         "Why do programmers prefer dark mode? Because light attracts bugs!",
    "who made you":           "Built by a DecodeLabs AI engineer intern as part of the Project 1 milestone.",
    "what is decodelabs":     "DecodeLabs trains the next generation of AI engineers through hands-on projects.",
    "thanks":                 "Logged. You're welcome!",
    "thank you":              "Logged. You're welcome!",
}

FALLBACK = "I do not understand. My knowledge base has no rule for that input. Type 'help' to see what I know."
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}


# ── PHASE 1: INPUT & SANITIZATION ──────────────────────────────────────────────
def sanitize(raw_input: str) -> str:
    """Normalize input — handle case & whitespace (lower + strip)."""
    return raw_input.lower().strip()


# ── PHASE 2: PROCESS — INTENT MATCHING ─────────────────────────────────────────
def get_response(clean_input: str) -> str:
    """
    Dictionary .get() method — atomic lookup + fallback in one operation.
    O(1) time complexity regardless of knowledge base size.
    """
    return KNOWLEDGE_BASE.get(clean_input, FALLBACK)


# ── PHASE 3: OUTPUT — RESPONSE GENERATION ──────────────────────────────────────
def run_chatbot():
    """
    The Heartbeat: Infinite while loop — organism stays alive until kill command.
    Implements the full IPO model per DecodeLabs Project 1 specification.
    """
    print("=" * 55)
    print("  Bot-01 | DecodeLabs Rule-Based AI Chatbot")
    print("  Project 1 | Batch 2026")
    print("  Type 'exit' or 'quit' to terminate the session.")
    print("=" * 55)

    # ── THE INFINITE LOOP (The Heartbeat) ──────────────────────────────────────
    while True:

        # PHASE 1 — Input & Sanitization
        raw_input = input("\nYou: ")
        clean_input = sanitize(raw_input)

        # EXIT STRATEGY — Clean break command (Kill Command)
        if clean_input in EXIT_COMMANDS:
            print("Bot-01: Goodbye! Session terminated.")
            break

        # PHASE 2 → 3 — Process & Output
        reply = get_response(clean_input)
        print(f"Bot-01: {reply}")


# ── ENTRY POINT ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()