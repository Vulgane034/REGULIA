from app.llm import get_llm


def main():

    print("Initialisation de REGULIA...")

    llm = get_llm()

    response = llm.invoke(
        "Explique en deux phrases le rôle "
        "d'un système multi-agentique RAG "
        "dans le contrôle documentaire bancaire."
    )

    print("\nRéponse de Qwen :")
    print(response.content)


if __name__ == "__main__":
    main()