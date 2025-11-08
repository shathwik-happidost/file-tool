from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from FileManagerTool import FileManagerTool

from dotenv import load_dotenv

load_dotenv()


def main():
    model = ChatOpenAI(
        model="gpt-4o-mini", temperature=0.1, max_tokens=1000, timeout=30
    )

    tools = [FileManagerTool()]

    agent = create_agent(model, tools=tools)

    print(
        agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": "Create a directory named demo_data"}
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": "Write a file demo_data/info.txt with content 'LangChain is awesome!'",
                    }
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": "Read the content of demo_data/info.txt",
                    }
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {"messages": [{"role": "user", "content": "List all files in demo_data"}]}
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": "Rename demo_data/info.txt to demo_data/details.txt",
                    }
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": "Find all .txt files in demo_data"}
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    print(
        agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": "delete the folder called demo_data"}
                ]
            }
        )["messages"][-1].content,
        end="\n\n",
    )

    res = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "get all the items inside my downloads folder",
                }
            ]
        }
    )


if __name__ == "__main__":
    main()
