.\.venv\Scripts\activate
$env:NEST_TELEMETRY_MODE="aws"
$env:PORT="6001"
$env:PUBLIC_URL="http://localhost:6001"
$env:A2A_PUBLIC_URL="http://localhost:6001/a2a"
$env:REGISTRY_URL="http://capregistry.duckdns.org:6090"
python examples/enhanced_nanda_agent.py
