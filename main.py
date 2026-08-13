
from langgraph.graph import START, END, StateGraph
from app.state import HospitalState 

def intake_node(state: HospitalState) -> dict:
    return {
        "message": f"Patient intake started for {state["patient_name"]}"
    }

builder = StateGraph(HospitalState)

builder.add_node('intake', intake_node)

builder.add_edge(START, 'intake')
builder.add_edge('intake', END)

graph = builder.compile()

result = graph.invoke({
    "patient_name": "John Doe",
    "message": ""})

print(result)

