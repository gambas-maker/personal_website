from agents import *
from langgraph.graph import StateGraph, START, END
from decision import get_user_decision

builder = StateGraph(ScrumAgents)

builder.add_edge(START, "product_owner")

builder.add_node("product_owner", product_owner_agent)
builder.add_node("design", design_agent)
builder.add_node("frontend", frontend_agent)
builder.add_node("backend", backend_agent)

builder.add_edge("product_owner", "design")
builder.add_edge("design", "frontend")
builder.add_edge("frontend", "backend") 



# builder.add_conditional_edges("product_owner", get_user_decision())  # Always go to design after product owner
# builder.add_edge("backend", END)

graph = builder.compile()

graph.invoke({"instructions": "Créer un site vitrine pour ma carrière professionelle. Il doit etre moderne et etre en accord avec les bonnes pratiques de design web et les standards de l'industrie."})  
