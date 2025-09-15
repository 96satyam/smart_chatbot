import os

# Define the directory structure
structure = {
    "data": {
        "initial_seeds": {
            "users.json": "",
            "agents.json": "",
            "knowledge_articles.json": "",
            "sample_conversations.json": "",
        },
        "agent_documentation": {
            "agent_1": {
                "overview.md": "# Agent 1 Overview\n",
                "api_docs.md": "# API Documentation\n",
                "examples.md": "# Examples\n",
                "troubleshooting.md": "# Troubleshooting\n",
            },
            "agent_2": {},
            "agent_3": {},
            "agent_4": {},
            "agent_5": {},
            "agent_6": {},
        },
        "knowledge_base": {
            "solar_fundamentals": {},
            "installation_guides": {},
            "troubleshooting": {},
            "best_practices": {},
        },
        "training_data": {
            "conversation_examples.json": "",
            "intent_training_data.json": "",
            "entity_training_data.json": "",
            "emotion_training_data.json": "",
        },
        "exports": {
            "user_data_exports": {},
            "analytics_reports": {},
        },
    }
}


def create_structure(base_path, structure):
    for name, content in structure.items():
        path = os.path.join(base_path, name)
        if isinstance(content, dict):  # folder
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:  # file
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


if __name__ == "__main__":
    create_structure(".", structure)
    print("✅ data/ directory structure created successfully!")
