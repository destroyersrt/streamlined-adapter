# NEST Project Implementation Documentation

**Student:** Priyanka Raghunathan  
**Date:** October 9, 2025  
**Project:** NEST Agent Framework Implementation  

## 1. Project Overview

The NEST (Network of Autonomous Distributed Agents) project involved deploying and testing specialized AI agents with agent-to-agent (A2A) communication capabilities using the Claude LLM framework.

## 2. Environment Setup

### 2.1 Repository Configuration
- **Forked Repository:** https://github.com/destroyersrt/streamlined-adapter
- **Original Repository:** NEST framework for agent deployment
- **Local Directory:** C:\Users\Priyanka\code\streamlined-adapter

### 2.2 AWS Configuration
- **IAM User Created:** _priyanka15
- **Access Permissions:** AmazonEC2FullAccess, AmazonS3FullAccess
- **Region:** us-east-1
- **Billing Alert:** $1 monthly budget configured
- **AWS CLI Version:** aws-cli/2.31.11 Python/3.13.7 Windows/11

### 2.3 Development Environment
- **Operating System:** Windows 11
- **Python Version:** 3.13.2
- **IDE:** Visual Studio Code with GitHub Copilot
- **API Service:** Anthropic Claude API (sk-ant-api03-...)

### 2.4 Dependencies Installed
```bash
pip install python-dotenv
pip install anthropic
pip install flask
pip install pymongo
pip install requests
pip install python-a2a
pip install fastapi uvicorn httpx aiohttp
```

## 3. Agent Deployment

### 3.1 First Agent Configuration
```bash
set ANTHROPIC_API_KEY=sk-ant-api03-[redacted]
set PUBLIC_URL=http://localhost:6000
set PORT=6000
set REGISTRY_URL=http://capregistry.duckdns.org:6900
python nanda_agent.py
```
- **Agent ID:** helpful-ubuntu-agent-2e8c09
- **Port:** 6000
- **Status:** ✅ Successfully registered with metadata
- **Capabilities:** General assistance, Ubuntu system administration, Python development, cloud deployment, A2A communication

### 3.2 Second Agent Configuration
```bash
set ANTHROPIC_API_KEY=sk-ant-api03-[redacted]
set PUBLIC_URL=http://localhost:6001
set PORT=6001
set REGISTRY_URL=http://capregistry.duckdns.org:6900
python nanda_agent.py
```
- **Agent ID:** helpful-ubuntu-agent-518af2
- **Port:** 6001
- **Status:** ✅ Successfully registered with metadata
- **Capabilities:** Same as Agent 1

## 4. Testing Results

### 4.1 Individual Agent Testing

**Test Command:**
```bash
curl -X POST http://localhost:6000/a2a -H "Content-Type: application/json" \
  -d "{\"content\":{\"text\":\"Hello! Tell me about yourself\",\"type\":\"text\"},\"role\":\"user\",\"conversation_id\":\"test123\"}"
```

**Response:**
Agent successfully introduced itself as Ubuntu Helper, part of the NANDA system with capabilities for general assistance and A2A communication.

### 4.2 Agent-to-Agent Communication Testing

**Test 1: Agent 1 → Agent 2**
```bash
curl -X POST http://localhost:6000/a2a -H "Content-Type: application/json" \
  -d "{\"content\":{\"text\":\"@helpful-ubuntu-agent-518af2 Hello! Can you hear me?\",\"type\":\"text\"},\"role\":\"user\",\"conversation_id\":\"a2a-working\"}"
```
**Result:** ✅ Agent 2 received and responded to the message successfully

**Test 2: Agent 2 → Agent 1**
```bash
curl -X POST http://localhost:6001/a2a -H "Content-Type: application/json" \
  -d "{\"content\":{\"text\":\"@helpful-ubuntu-agent-2e8c09 Hi! This is agent 518af2 sending a message back!\",\"type\":\"text\"},\"role\":\"user\",\"conversation_id\":\"a2a-reverse\"}"
```
**Result:** ✅ Agent 1 received and responded to the message successfully

### 4.3 Registry Integration Testing

**Registry Health Check:**
```bash
curl http://capregistry.duckdns.org:6900/health
```
**Result:** {"status":"healthy","mongodb":"connected"}

**List All Agents:**
```bash
curl http://capregistry.duckdns.org:6900/list
```
**Result:** 62 total agents registered, including both local agents

### 4.4 Cross-Network Communication Testing

**Test: Local Agent → AWS Agent**
```bash
curl -X POST http://localhost:6000/a2a -H "Content-Type: application/json" \
  -d "{\"content\":{\"text\":\"@ml-specialist-kw-001-055454 Hello!\",\"type\":\"text\"},\"role\":\"user\",\"conversation_id\":\"network-test\"}"
```
**Result:** ❌ Failed - Network barrier between local and AWS-deployed agents

## 5. Issues Encountered and Resolutions

### Issue 1: ModuleNotFoundError - python_a2a
- **Error:** No module named 'python_a2a'
- **Resolution:** Installed via pip install python-a2a

### Issue 2: A2AConfigurationError
- **Error:** URL is required for A2A agent card
- **Resolution:** Set PUBLIC_URL environment variable

### Issue 3: Agent Discovery Failure
- **Error:** Agent [agent-id] not found
- **Resolution:** Set REGISTRY_URL environment variable to connect to central registry

### Issue 4: API Authentication Error
- **Error:** Error code: 401 - invalid x-api-key
- **Resolution:** Correctly set ANTHROPIC_API_KEY environment variable

## 6. Key Learnings

### 6.1 NEST Architecture Understanding
- Agents communicate using @agent-id syntax for A2A messaging
- Central registry (http://capregistry.duckdns.org:6900) enables agent discovery
- Each agent requires unique port and PUBLIC_URL configuration
- Agents automatically register with the registry on startup

### 6.2 Technical Insights
- Local development possible without AWS deployment
- Registry maintains real-time list of active agents
- Network isolation exists between local and cloud environments
- MongoDB backend used for telemetry and agent facts storage

### 6.3 Comparison with Traditional Systems
| Aspect | Traditional Systems | NEST Framework |
|--------|-------------------|----------------|
| Communication | Direct API calls | @agent-id messaging |
| Discovery | Manual configuration | Automatic registry |
| Scalability | Limited | Distributed network |
| Deployment | Complex setup | Single script deployment |

## 7. Recommendations for Improvement

1. **Documentation Enhancement**
   - Add troubleshooting guide for common errors
   - Include environment variable reference table
   - Provide example .env file with all required variables

2. **Development Experience**
   - Create local registry option for offline development
   - Add health check endpoints for debugging
   - Implement better error messages for configuration issues

3. **Network Architecture**
   - Consider implementing bridge for local-to-cloud communication
   - Add support for VPN or tunnel connections
   - Implement retry logic for registry connections

## 8. Project Outcomes

### Successful Achievements
- ✅ Successfully deployed multiple NEST agents locally
- ✅ Demonstrated bidirectional A2A communication
- ✅ Integrated with central registry system
- ✅ Documented complete setup and testing process
- ✅ Identified and resolved configuration challenges

### Learning Objectives Met
- Understanding of distributed agent architecture
- Experience with AWS CLI and cloud configurations
- Practical implementation of AI agent systems
- Documentation and troubleshooting skills

## 9. Conclusion

The NEST framework successfully demonstrates a scalable approach to deploying AI agents with autonomous communication capabilities. The @agent-id syntax provides an intuitive method for agent interaction, while the central registry ensures dynamic discovery. Although local-to-cloud communication barriers exist, the system proves effective for both development and production scenarios.

## 10. Appendix

### A. File Structure
```
streamlined-adapter/
├── nanda_core/
│   ├── core/
│   │   ├── adapter.py
│   │   ├── agent_bridge.py
│   │   └── registry_client.py
│   └── discovery/
├── examples/
│   ├── nanda_agent.py
│   └── domain_agents/
├── scripts/
│   └── aws deployment scripts
└── .env (created)
```

### B. Environment Variables Reference
- ANTHROPIC_API_KEY: Claude API authentication
- PUBLIC_URL: Agent's public endpoint
- PORT: Agent listening port
- REGISTRY_URL: Central registry endpoint
- MONGODB_TELEMETRY_URI: Telemetry database
- MONGODB_AGENTFACTS_URI: Agent facts database

### C. Commands Reference
See testing results section for complete command examples.