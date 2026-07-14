# asyncio is Python's standard library for writing 
# concurrent code using async/await.
import asyncio
# from mcp_client_test import get_all_tools, tavily_mcp_search
from mcp_client_test import get_all_tools, tavily_mcp_search


# asynchrnous use this event loop ()

# async def functions ("coroutines") can await other coroutines,
#  yielding control back to the event loop so other tasks can run 
# while waiting on I/O.
if __name__ == "__main__":
    query = "latest news about ai"
    asyncio.run(tavily_mcp_search(query))