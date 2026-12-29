from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from tool_library.loans import LoanRefused, Loans


class Borrow(BaseModel):
    member: str


def create_app() -> FastAPI:
    app = FastAPI(title="Tool library")
    loans = Loans()

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/loans/{tool}", status_code=201)
    def borrow(tool: str, body: Borrow) -> dict[str, str]:
        try:
            loans.borrow(tool, body.member)
        except LoanRefused as error:
            raise HTTPException(409, str(error)) from error
        return {"tool": tool, "member": body.member}

    @app.delete("/loans/{tool}", status_code=204)
    def give_back(tool: str) -> None:
        try:
            loans.give_back(tool)
        except LoanRefused as error:
            raise HTTPException(409, str(error)) from error

    return app


app = create_app()
