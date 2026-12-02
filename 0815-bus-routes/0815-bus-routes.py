class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        from collections import defaultdict, deque


class Solution:
    def numBusesToDestination(
        self, routes: list[list[int]], source: int, target: int
    ) -> int:
        if source == target:
            return 0

        stop_to_routes: dict[int, list[int]] = defaultdict(list)
        for route_idx, stops in enumerate(routes):
            for stop in stops:
                stop_to_routes[stop].append(route_idx)

        if source not in stop_to_routes or target not in stop_to_routes:
            return -1

        visited_routes = [False] * len(routes)
        visited_stops: set[int] = {source}
        q: deque[int] = deque()

        for route_idx in stop_to_routes[source]:
            visited_routes[route_idx] = True
            q.append(route_idx)

        buses = 1
        while q:
            for _ in range(len(q)):
                route_idx = q.popleft()
                stops = routes[route_idx]
                if target in stops:
                    return buses

                for stop in stops:
                    if stop in visited_stops:
                        continue
                    visited_stops.add(stop)
                    for next_route in stop_to_routes[stop]:
                        if not visited_routes[next_route]:
                            visited_routes[next_route] = True
                            q.append(next_route)
            buses += 1

        return -1