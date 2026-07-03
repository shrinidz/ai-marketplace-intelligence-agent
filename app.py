from graph.workflow import graph


def main():

    user_input = input("Enter product name: ")

    result = graph.invoke({
        "user_input": user_input,
        "marketplace_data": [],
        "analysis": ""
    })

    print("\nMarketplace Data:\n")
    print(result["marketplace_data"])

    print("\nAI Analysis:\n")
    print(result["analysis"])


if __name__ == "__main__":
    main()