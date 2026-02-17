# Agentic Game Builder AI

An agent-based AI system that generates small playable HTML/CSS/JavaScript browser games from natural language descriptions.

This project follows a structured multi-phase agent architecture:

1. Requirements Clarification
2. Game Planning
3. Code Generation
4. File Output & Execution

The generated game runs locally in a browser.

---

# Architecture Overview

The system is built using:

- FastAPI (API Orchestration)
- OpenAI LLM (Planning & Code Generation)
- Docker (Containerization)
- Vanilla JavaScript + HTML Canvas (Game Runtime)

---  

---

# 📂 how to run with docker
docker build -t agentic-game-builder .

# mandatory openai key 
docker run -p 8000:8000 -e OPENAI_API_KEY= YOUR_API_KEY agentic-game-builder

# open in  browser
http://localhost:8000/docs

# give an idea in request body to generate game example below
{
  "idea": "Create a top-down arena game where the player moves with WASD, zombies move toward the player, player automatically shoots bullets, loses if touched by zombies, and wins after defeating 30 zombies."
}

# open in browser
http://localhost:8000/game/index.html

