from app.graph.router import detect_intent

state = {
    "user_message": "Show all interactions with Dr Raj"
}

print(detect_intent(state))