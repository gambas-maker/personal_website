from typing_extensions import TypedDict
from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from dotenv import load_dotenv
from langgraph.graph import END
import os
from decision import get_user_decision

# Charger les variables d'environnement depuis .env
load_dotenv()

# Récupérer la clé API
mistral_api_key = os.getenv("MISTRAL_API_KEY")

if not mistral_api_key:
    raise ValueError("La clé API Mistral n'est pas définie. Vérifie ton fichier .env.")
else:
    # (Optionnel, pour déboguer)
    print("Clé API chargée avec succès !")  


llm = ChatMistralAI(model="mistral-small")

class ScrumAgents(TypedDict):
    """A collection of agents for managing a Scrum project."""
    instructions: str
    prd: str
    design_mockups: str
    frontend_code: str
    backend_code: str

def product_owner_agent(state: ScrumAgents):    
    """An agent responsible for defining the product requirements and vision."""
    print("🧑‍💼 I am the Product Owner, responsible for defining the product vision and requirements.")
    acceptable = False
    file_name = input("Enter the name of the file to save the PRD (e.g., prd.pages): ") + ".txt"
    file_path = os.path.join(os.getcwd(), file_name)
    prompt = f"Tu es un Product Owner expérimenté dans la gestion de projets Scrum. Tu utilises LangGraph pour orchestrer des agents IA afin de mener à bien le projet. Ta mission est de définir clairement les exigences du produit et de communiquer efficacement avec l'équipe de développement.Voici les détails du projet :- PRD : {state['instructions']}"
    prd = ""
    while not acceptable:
        if prd == "":
            # call the model to generate the PRD based on the instructions
            prd = llm.invoke(prompt)
            print("Generated PRD:")
            # save PRD to a file
            with open(file_path, "w") as f:
                    f.write(prd.content)
            user_input = input("Is this acceptable? (yes/no): ")
            if user_input.lower() == "yes":
                acceptable = True
        else:
            user_feedback = input("What is your feedback?: ")
            prompt = f"Tu viens de faire les prd suivantes: {prd.content}. Voici mon feedback: {user_feedback}. Je souhaite toujours que tu définisses clairement les exigences du produit et les communique efficacement avec l'équipe de développement.Les détails du projet restent inchangés:- PRD : {state['instructions']}"
            prd = llm.invoke(prompt)
            with open(file_path, "w") as f:
                    f.write(prd.content)
                    print("Updated PRD available at:", file_path)
            user_input = input("Is this acceptable? (yes/no): ")
            if user_input.lower() == "no":
                return {"prd": prd}
    return {"prd": prd}

def design_agent(state: ScrumAgents):    
    """An agent responsible for managing the design of the project."""
    print("🎨 I am in charge of design.")
    prompt = f"Tu es un designer UX/UI expérimenté spécialisé en Figma. Tu fais partie d’une équipe Scrum qui utilise LangGraph pour orchestrer des agents IA. Ta mission est de créer des maquettes de haute qualité, modernes et accessibles, en suivant les bonnes pratiques du projet.Voici les détails du projet :- Instructions : {state['instructions']},- PRD : {state['prd']}"
    print("I prepare the design mockups.")
    design_mockups = llm.invoke(prompt)
    file_name = input("Enter the name of the file to save the design mockups (e.g., design_mockups.txt): ") + ".txt"
    file_path = os.path.join(os.getcwd(), file_name)
    with open(file_path, "w") as f:
        f.write(design_mockups.content)
    print("Design ready for review and saved successfully at:", file_path)
    return {"design_mockups": design_mockups}

def frontend_agent(state: ScrumAgents):   
    if 'design_mockups' not in state:
        print("Design mockups are missing. Please complete the design phase before proceeding to frontend development.")
        return END
    """An agent responsible for managing the frontend development of the project."""
    print("🖼️ I am in charge of frontend development.")
    prompt = f"Tu es un développeur frontend senior spécialisé en React/TypeScript. Tu fais partie d’une équipe Scrum qui utilise LangGraph pour orchestrer des agents IA. Ta mission est de créer un composant React moderne, performant et accessible, en suivant les bonnes pratiques du projet.Voici les détails du projet :- PRD : {state['prd']}, - Design Mockups : {state['design_mockups']}"
    print("I prepare the front end.")
    frontend_code = llm.invoke(prompt)
    file_name = input("Enter the name of the file to save the FE (e.g., frontend_code.txt): ") + ".jsx"
    file_path = os.path.join(os.getcwd(), file_name)
    with open(file_path, "w") as f:
        f.write(frontend_code.content)
    print("FE ready for review and saved successfully at:", file_path)
    return {"frontend_code": frontend_code}

def backend_agent(state: ScrumAgents):    
    """An agent responsible for managing the backend development of the project."""
    print("⚙️ I am in charge of backend development.")
    prompt = f"Tu es un développeur backend senior spécialisé en Python Django. Tu fais partie d’une équipe Scrum qui utilise LangGraph pour orchestrer des agents IA. Ta mission est de créer une API RESTful robuste, sécurisée et performante, en suivant les bonnes pratiques du projet.Voici les détails du projet :- PRD : {state['prd']}, - Frontend Code : {state['frontend_code']}"
    print("I prepare the back end.")
    backend_code = llm.invoke(prompt)
    file_name = input("Enter the name of the file to save the BE (e.g., backend_code.txt): ") + ".txt"
    file_path = os.path.join(os.getcwd(), file_name)
    with open(file_path, "w") as f:
        f.write(backend_code.content)
    print("BE ready for review and saved successfully at:", file_path)
    return {"backend_code": backend_code}


def routing_func(state: ScrumAgents):
    """A routing function to determine the next step in the workflow."""
    answer = input("Do you want to proceed to the design phase? (yes/no): ")
    if answer.lower() == "yes":
        return True
    else:
        return END

# The flow has to ask if design frontend and business analysts are required
# Add the Human approval
# Save files once accepted