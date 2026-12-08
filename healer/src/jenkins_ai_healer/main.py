from jenkins_ai_healer.agent import agent


def main():
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What is 25 + 75? Use the available tool."
                }
            ]
        }
    )

    print(response["messages"][-1].content)


if __name__ == "__main__":
    main()