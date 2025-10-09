import requests
import json

# Define your agents
agents = [
    {
        "agent_id": "research-assistant-001",
        "agent_name": "Research Assistant Agent",
        "domain": "academic research",
        "specialization": "information synthesis and literature analysis",
        "description": "Assists with literature review, summarization, and academic data extraction.",
        "capabilities": [
            "nlp", 
            "research", 
            "information-retrieval", 
            "academic-analysis", 
            "content-summarization"
        ],
        "endpoint": "http://13.220.84.160:6000/a2a"
    },
    {
        "agent_id": "research-analyst-001",
        "agent_name": "Research Analyst Agent",
        "domain": "data science",
        "specialization": "quantitative and statistical analysis",
        "description": "Assists in performing data analysis, building models, and interpreting results.",
        "capabilities": [
            "data-analysis", 
            "modeling", 
            "python", 
            "statistics"
        ],
        "endpoint": "http://174.129.47.71:6001/a2a"
    }
]

# Attempt to register each agent
for agent in agents:
    try:
        response = requests.post(
            "https://index.projectnanda.org/register",   # ✅ Updated endpoint
            headers={"Content-Type": "application/json"},
            data=json.dumps(agent),
            timeout=20
        )

        # Print result
        if response.status_code == 200:
            print(f"✅ Successfully registered {agent['agent_id']}: {response.status_code}")
        else:
            print(f"⚠️ Attempted to register {agent['agent_id']}, but got {response.status_code}")
            print("Response:", response.text)

    except Exception as e:
        print(f"❌ Failed to register {agent['agent_id']}: {e}")


