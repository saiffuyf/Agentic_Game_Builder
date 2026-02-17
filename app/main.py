import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from app.schemas import GameRequest
from app.agents.clarifier import clarify_requirements
from app.agents.planner import plan_game
from app.agents.code_generator import generate_files

app = FastAPI()

GENERATED_FOLDER = "generated_game"
os.makedirs(GENERATED_FOLDER, exist_ok=True)

app.mount("/game", StaticFiles(directory=GENERATED_FOLDER), name="game")


@app.post("/generate")
async def generate_game(request: GameRequest):

    # Phase 1: Clarification
    clarification = clarify_requirements(request.idea)

    if clarification["needs_clarification"]:
        return {
            "status": "clarification_needed",
            "questions": clarification["questions"]
        }

    # Phase 2: Planning
    spec = plan_game(request.idea)

    # Phase 3: Code Generation
    files = generate_files(spec)

    # Save files
    for filename, content in files.items():
        with open(os.path.join(GENERATED_FOLDER, filename), "w", encoding="utf-8") as f:
            f.write(content)

    # Redirect to game
    return RedirectResponse(
        url="/game/index.html",
        status_code=303
    )
