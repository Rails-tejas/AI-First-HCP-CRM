from app.graph.workflow import graph

result = graph.invoke(
    {
        "user_message": "Show all interactions with Dr Raj",
        "intent": "",
        "response": ""
    }
)

print(result)