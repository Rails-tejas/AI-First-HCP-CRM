from typing import TypedDict

class CRMState(TypedDict):
    user_message: str
    intent: str
    response: str
    form_data: dict