from datetime import datetime

from mcp.server.fastmcp import FastMCP
from typing_extensions import TypedDict

server = FastMCP("Transit Wait")
TIMETABLE = {
    "M1": ("06:10", "06:40", "07:10", "07:40", "08:10", "08:40"),
    "M2": ("06:25", "07:00", "07:35", "08:10", "08:45"),
}


class Departure(TypedDict):
    route: str
    departure: str | None
    wait_minutes: int | None


@server.tool()
def next_departure(route: str, at: str) -> Departure:
    """Find the next departure at or after HH:MM for route M1 or M2."""
    route = route.strip().upper()
    if route not in TIMETABLE:
        raise ValueError("Unknown route. Choose M1 or M2.")
    try:
        time = datetime.strptime(at, "%H:%M")
        if time.strftime("%H:%M") != at:
            raise ValueError
    except ValueError:
        raise ValueError("Use 24-hour time in HH:MM format.") from None

    requested_minutes = time.hour * 60 + time.minute
    for departure in TIMETABLE[route]:
        if departure >= at:
            hours, minutes = map(int, departure.split(":"))
            return {
                "route": route,
                "departure": departure,
                "wait_minutes": hours * 60 + minutes - requested_minutes,
            }
    return {"route": route, "departure": None, "wait_minutes": None}


if __name__ == "__main__":
    server.run(transport="stdio")
