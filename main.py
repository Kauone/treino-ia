# Segmentação de clientes

clients = [
    {"name": "Ana", "age": 25, "last_month_purchases": 10},
    {"name": "Beto", "age": 45, "last_month_purchases": 50},
    {"name": "Carla", "age": 18, "last_month_purchases": 40},
    {"name": "Daniel", "age": 35, "last_month_purchases": 15},
]

def send_email(clients):
    for client in clients:
        name = client["name"]
    
        print(f"Enviando e-mail para {name}...")

        if client["age"] < 25:
            print(f"Olá {name}! Que tal conferir nossa campanha para jovens: descontos em diversos produtos digitais!\n")
            
        elif client["last_month_purchases"] > 30:
            print(f"Olá {name}! Que tal conferir nossa campanha para clientes VIP: frete grátis em diversos produtos!\n")
        else:
            print(f"Olá {name}! Que tal conferir nossa campanha de reativação: cupom de 10% de desconto para ser aplicado na próxima compra!\n")

send_email(clients)

print("\n#################################\n")

# Automação de E-mails

pages_visited = ["/tenis-de-corrida", "/shorts-jeans", "/ofertas"]

def send_automated_email(pages):
    for page in pages:

        print(f"Visitou a página: {page}")
        print("Enviando e-mail automático...")

        if "tenis" in page:
            print("Não se esqueça do seu tênis!\n")
        elif "shorts" in page:
            print("Os shorts mais estilosos estão aqui!\n")
        else:
            print("Confira nossas novidades!\n")

send_automated_email(pages_visited)


print("\n#################################\n")

# Análise de Feedbacks 

feedbacks = {
    "cliente 1": "O produto é ótimo, chegou no prazo e a qualidade é excelente.",
    "cliente 2": "A entrega demorou muito e o suporte não ajudou. Serviço péssimo.",
    "cliente 3": "Produto de cor neutra, bom custo-benefício."
}

def analyze_feedbacks(feedbacks):
    for feedback in feedbacks.values():

        print(f"Feedback recebido: {feedback}")

        if "ótimo" in feedback.lower() or "excelente" in feedback.lower():
            print("Classificação: Positivo\n") 
        elif "péssimo" in feedback.lower() or "demorou" in feedback.lower():
            print("Classificação: Negativo\n")
        else:
            print("Classificação: Neutro\n")

analyze_feedbacks(feedbacks)