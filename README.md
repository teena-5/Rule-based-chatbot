# 🤖 Bot-01: Rule-Based AI Chatbot

## Overview

Bot-01 is a Python-based rule chatbot that responds using predefined
rules stored in a dictionary (knowledge base). It demonstrates core
Artificial Intelligence fundamentals such as decision-making, control
flow, input processing, and continuous interaction loops.

This chatbot does **not** learn from data. Responses are generated
through fixed rules and keyword matching.

## Features

-   Greeting handling (`hello`, `hi`, `hey`)
-   AI and Machine Learning questions
-   Help command support
-   Joke responses
-   Exit commands (`exit`, `quit`, `bye`)
-   Continuous chat loop
-   Input sanitization using `lower()` and `strip()`
-   Dictionary-based response lookup
-   Fallback response for unknown inputs

## Technologies Used

-   Python 3
-   Dictionaries (Hash Maps)
-   Functions
-   Loops
-   Conditional logic

## Project Structure

``` bash
project/
│
├── chatbot_project1.py   # Main chatbot code
└── README.md             # Documentation
```

## How It Works

1.  User enters a message\
2.  Input is cleaned and standardized\
3.  Chatbot searches the knowledge base\
4.  Matching response is returned\
5.  Unknown input → fallback response\
6.  Exit command → chatbot stops

## Run the Project

### Install Python

Download Python from: https://www.python.org/downloads/

### Execute

``` bash
python chatbot_project1.py
```

## Example Output

``` text
You: hello
Bot-01: Hey there! I'm Bot-01...

You: what is ai
Bot-01: AI is the simulation of human intelligence...

You: exit
Bot-01: Goodbye! Session terminated.
```

## Learning Outcomes

This project demonstrates: - Rule-based AI systems - Control flow -
Dictionaries - Input processing - Functions - Infinite loops - Basic
chatbot architecture

## Author

Developed as an Artificial Intelligence learning project using Python.
