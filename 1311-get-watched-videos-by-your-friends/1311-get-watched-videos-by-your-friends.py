from collections import Counter, deque


class Solution:
    def watchedVideosByFriends(
        self,
        watchedVideos: list[list[str]],
        friends: list[list[int]],
        id: int,
        level: int,
    ) -> list[str]:
        n = len(friends)
        visited = [False] * n
        visited[id] = True
        q: deque[int] = deque([id])
        curr_level = 0

        while q and curr_level < level:
            for _ in range(len(q)):
                person = q.popleft()
                for nxt in friends[person]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        q.append(nxt)
            curr_level += 1

        if curr_level != level:
            return []

        counts: Counter[str] = Counter()
        for person in q:
            counts.update(watchedVideos[person])

        return sorted(counts.keys(), key=lambda vid: (counts[vid], vid))