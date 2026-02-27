from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient
from pprint import pprint
from databricks.sdk.service.catalog import ConnectionType
# Replace with your deployed app URL
# Example: https://custom-mcp-server-6051921418418893.staging.aws.databricksapps.com/mcp

mcp_server_url = 'https://custom-mcp-server-1853051426659347.7.azure.databricksapps.com/mcp'


databricks_cli_profile = "c.piccinin"
workspace_client = WorkspaceClient(profile=databricks_cli_profile)


mcp_client = DatabricksMCPClient(server_url=mcp_server_url, workspace_client=workspace_client)
bearer_token = '1234567890'


connection_name = "custom_mcp_server"


connection = workspace_client.connections.create(
    name=connection_name,
    connection_type=ConnectionType.HTTP,
    options={
        "host": "https://custom-mcp-server-1853051426659347.7.azure.databricksapps.com",
        "port": "443",
        "base_path": "/mcp",
        "is_mcp_connection": "true",
        "bearer_token": bearer_token
    }
)

print(f"✅ Connection creata con successo!")
print(f"Nome: {connection.name}")
print(f"Full name: {connection.full_name}")
print(f"URL MCP proxy: https://<workspace-url>/api/2.0/mcp/external/{connection_name}")

# List available tools
tools = mcp_client.list_tools()
pprint(f"Available tools: {tools}")