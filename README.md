# Agentic AI-Based Autonomous Computer Assistant

## About the Project

The Agentic AI-Based Autonomous Computer Assistant is a Python-based application designed to automate computer tasks using artificial intelligence. It aims to understand user instructions, plan tasks and execute them automatically using predefined tools.

The initial development focuses on file management operations, which will later be integrated with an AI model to enable intelligent and autonomous task execution.

## Objectives

- Develop an AI assistant that understands natural language instructions.
- Automate file management operations.
- Integrate a local Large Language Model (LLM) for intelligent task planning.
- Implement a Safety Gate to control file operations.
- Verify task execution and correct errors when possible.

## Technologies Used

- Python
- Ollama
- Qwen2.5
- Pydantic
- Pytest
- Git and GitHub

## Current Progress

**Week 1 – Initial Development**

- Created the project structure.
- Implemented basic file listing functionality.
- Created sample files for testing.
- Started developing file management tools.

## Project Structure


GENAI_PROJECT/
│
├── main.py
├── file_tools.py
├── test_tools.py
├── requirements.txt
└── test_files/
    ├── certificate.txt
    └── resume.txt


## How to Run

1. Clone the repository:

```bash
git clone https://github.com/challaamrutha/GENAI_PROJECT.git
```

2. Navigate to the project folder:

```bash
cd GENAI_PROJECT
```

3. Run the application:

```bash
python3 main.py
```

## Future Enhancements

- Integration with a local AI model using Ollama.
- Intelligent document classification.
- Automated folder creation and file movement.
- Safety validation before executing operations.
- Independent task verification.
- Error correction through an AI-based repair loop.
- Document understanding using Retrieval-Augmented Generation (RAG).
