from fastapi import APIRouter

router = APIRouter()

@router.get("/calculate")
def calculate(expression: str):
    # VULNERABILITY: Arbitrary Code Execution
    # Using eval() on user-provided input is extremely dangerous.
    try:
        result = eval(expression)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}
