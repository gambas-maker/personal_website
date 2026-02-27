from typing import TypeDict
from LangGraph import Graph, Node
from mistral

class ScrumAgents(TypeDict):
    """A collection of agents for managing a Scrum project."""
    instructions: str
    prd: str
    design_mockups: str
    frontend_code: str
    backend_code: str



def product_owner_agent(state: ScrumAgents):    
    """An agent responsible for defining the product requirements and vision."""
    print("🧑‍💼 I am the Product Owner, responsible for defining the product vision and requirements.")
    prompt = f"Tu es un Product Owner expérimenté dans la gestion de projets Scrum. 
    Tu utilises LangGraph pour orchestrer des agents IA afin de mener à bien le projet. 
    Ta mission est de définir clairement les exigences du produit et de communiquer efficacement avec l'équipe de développement.
    Voici les détails du projet :
    - PRD : {state['instructions']}"
    print(prompt)
    # call the model to generate the PRD based on the instructions
    print("I prepare the PRDs.")
    prd = mistral.invoke(prompt)
    return prd

def frontend_agent(state: ScrumAgents):    
    """An agent responsible for managing the frontend development of the project."""
    print("🖼️ I am in charge of frontend development.")
    prompt = f"Tu es un développeur frontend senior spécialisé en React/TypeScript. 
    Tu fais partie d’une équipe Scrum qui utilise LangGraph pour orchestrer des agents IA. 
    Ta mission est de créer un composant React moderne, performant et accessible, en suivant les bonnes pratiques du projet.
    Voici les détails du projet :
    - PRD : {state['prd']}"
    print("I prepare the front end.")
    frontend_code = mistral.invoke(prompt)
    return frontend_code

def backend_agent(state: ScrumAgents):    
    """An agent responsible for managing the backend development of the project."""
    print("⚙️ I am in charge of backend development.")
    prompt = f"Tu es un développeur backend senior spécialisé en Python Django. 
    Tu fais partie d’une équipe Scrum qui utilise LangGraph pour orchestrer des agents IA. 
    Ta mission est de créer une API RESTful robuste, sécurisée et performante, en suivant les bonnes pratiques du projet.
    Voici les détails du projet :
    - PRD : {state['instructions']}, 
    - Frontend Code : {state['frontend_code']}"
    print("I prepare the back end.")
    backend_code = mistral.invoke(prompt)
    return backend_code


# The flow has to ask if design frontend and business analysts are required