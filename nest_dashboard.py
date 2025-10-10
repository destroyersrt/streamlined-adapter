import streamlit as st
import requests
import json

st.set_page_config(page_title="NEST Dashboard (Local)", layout="wide")

st.title("🧠 NEST Local Dashboard")
st.caption("Monitor and interact with your deployed AWS agents (Research Assistant & Research Analyst)")

# Define your agents
agents = [
    {
        "name": "Research Assistant Agent",
        "id": "research-assistant-001",
        "domain": "Academic Research",
        "specialization": "Information synthesis and literature analysis",
        "endpoint": "http://13.220.84.160:6000/a2a"
    },
    {
        "name": "Research Analyst Agent",
        "id": "research-analyst-001",
        "domain": "Data Science",
        "specialization": "Quantitative and statistical analysis",
        "endpoint": "http://174.129.47.71:6001/a2a"
    }
]

# Layout
cols = st.columns(len(agents))

for i, agent in enumerate(agents):
    with cols[i]:
        st.subheader(agent["name"])
        st.markdown(f"**Domain:** {agent['domain']}")
        st.markdown(f"**Specialization:** {agent['specialization']}")
        st.markdown(f"**Endpoint:** `{agent['endpoint']}`")

        # Check agent status
        try:
            resp = requests.get(agent["endpoint"], timeout=3)
            if resp.status_code == 200:
                st.success("🟢 Agent Online")
            else:
                st.warning(f"⚠️ Agent reachable but returned {resp.status_code}")
        except Exception as e:
            st.error(f"🔴 Agent Offline: {e}")

        st.divider()

        # Task input
        st.markdown("### 💬 Send a Task")
        user_input = st.text_area(f"Message to {agent['name']}", "", key=f"input_{i}")
        if st.button(f"Send to {agent['id']}", key=f"button_{i}"):
            if user_input.strip():
                try:
                    payload = {
                        "content": {"text": user_input, "type": "text"},
                        "role": "user",
                        "conversation_id": "local-dashboard"
                    }
                    res = requests.post(agent["endpoint"], headers={"Content-Type": "application/json"}, data=json.dumps(payload))
                    if res.status_code == 200:
                        data = res.json()
                        st.success("✅ Response:")
                        st.write(data["parts"][0]["text"])
                    else:
                        st.warning(f"⚠️ Response Code: {res.status_code}")
                        st.text(res.text)
                except Exception as e:
                    st.error(f"Error sending task: {e}")
            else:
                st.warning("Enter a message first!")

st.divider()
st.caption("Powered by NANDA A2A Protocol | Built by Tanvi Kadam")





