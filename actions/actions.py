from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Cette action vérifie le statut d'une commande en appelant une API externe (simulée ici)
class ActionCheckOrderStatus(Action):

    def name(self) -> Text:
        return "action_check_order_status"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        order_id = tracker.get_slot("order_id")

        if not order_id:
            # Si l'ID n'a pas été extrait, demander à l'utilisateur
            dispatcher.utter_message(text="Je n'ai pas trouvé de numéro de commande. Quel est votre numéro de commande ?")
            return []

        # --- SIMULATION D'APPEL D'API DE LIVRAISON ---
        # Dans un cas réel, vous feriez ici un appel HTTP à l'API de votre application
        # Exemple: requests.get(f"https://api.myapp.com/orders/{order_id}")
        
        # Logique de simulation
        if order_id == "123456":
            status = "En cours de livraison"
            eta = "dans 2 heures"
            message = f"Votre commande {order_id} est actuellement '{status}'. Elle devrait arriver {eta}."
        elif order_id == "789012":
            status = "Livrée"
            message = f"Votre commande {order_id} a été '{status}' hier à 14h30."
        else:
            status = "Non trouvée"
            message = f"Désolé, la commande {order_id} n'a pas été trouvée dans notre système."

        dispatcher.utter_message(text=message)

        return []

# Cette action simule le signalement d'un problème
class ActionReportIssue(Action):

    def name(self) -> Text:
        return "action_report_issue"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # Ici, vous pourriez enregistrer le problème dans une base de données
        # ou créer un ticket de support via une API.
        
        dispatcher.utter_message(text="J'ai bien noté votre problème. Un agent de support va examiner votre dossier et vous recontacter dans les plus brefs délais. Merci de votre patience.")

        return []