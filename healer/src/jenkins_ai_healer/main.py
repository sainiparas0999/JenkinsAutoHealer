from jenkins_ai_healer.agent import agent


def main():
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Investigate the latest Jenkins deployment failure "
                        "and identify its root cause."
                    ),
                }
            ]
        }
    )

    report = response["structured_response"]

    print("\n===== JENKINS AI HEALER REPORT =====\n")
    print(report.model_dump_json(indent=2))


if __name__ == "__main__":
    main()