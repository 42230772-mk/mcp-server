\# MCP Server



A Python-based Model Context Protocol (MCP) server built using the official MCP SDK. Exposes multiple tools that can be dynamically discovered and invoked by any MCP-compatible client.



\## Tools



\- \*\*Calculator\*\* — evaluates math expressions (e.g. "2 + 2" → "4")

\- \*\*Echo\*\* — returns the input text as-is (validation tool)

\- \*\*Weather\*\* — returns weather data for a given city (stub, extensible to real API)



\## How It Works



1\. Client connects to the MCP server

2\. Server exposes available tools dynamically

3\. Client selects a tool and sends input

4\. Server executes the corresponding Python function

5\. Server returns structured result to client



\## Tech Stack



\- Python

\- MCP SDK (official)

\- stdio transport

\- Tested with MCP Inspector



\## Setup



1\. Install dependencies:

```bash

&#x20;  pip install mcp

```

2\. Run the server:

```bash

&#x20;  python server.py

```

3\. Connect using MCP Inspector to discover and invoke tools.



\## Example



\*\*Calculator tool:\*\*

```

Input: "2 + 2"

Output: "4"

```



\*\*Weather tool:\*\*

```

Input: "Beirut"

Output: "Weather for Beirut: sunny, 25C"

```



\## Author



Mohamad Khalife — \[GitHub](https://github.com/42230772-mk)

