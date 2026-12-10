"""Read-only, local MCP entry point for travel chats."""

from typing import Literal
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from lookup import flight_chart, ryanair_lookup


server = FastMCP("Free window and aisle lookup", instructions=(
    "Use the traveller's operating airline, flight date and aircraft. For a flight number, "
    "use the public chart link and check the date and configuration before identifying seats. "
    "If the dated aircraft cannot be verified, ask for the aircraft or a cropped seat map. "
    "Report positions only. Availability and seat selection fees come from the traveller's booking."
))
read_only = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)
server.tool(name="flight_chart", annotations=read_only)(flight_chart)


@server.tool(annotations=read_only)
def ryanair_seats(aircraft: Literal["738", "7M8", "320"], position: str = "") -> str:
    """Locate window, aisle and middle seats on a confirmed Ryanair layout.

    Use 738 for the 189-seat 737-800, 7M8 for the 197-seat MAX 8-200,
    or 320 for the 180-seat Lauda A320. Position can be a row (18), seat (18C)
    or empty for an aircraft overview. The lookup works offline.
    """
    return ryanair_lookup(aircraft, position)


if __name__ == "__main__":
    server.run(transport="stdio")
