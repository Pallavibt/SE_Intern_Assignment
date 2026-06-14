from lru_cache import LRUCache
from event_scheduler import can_attend_all, min_rooms_required

def test_lru():
    print("===== LRU Cache Test =====")

    cache = LRUCache(2)

    cache.put(1, 10)
    cache.put(2, 20)

    print(cache.get(1))

    cache.put(3, 30)

    print(cache.get(2))
    print(cache.get(3))

def test_scheduler():
    print("\n===== Event Scheduler Test =====")

    events = [
        (9, 10),
        (9.5, 11),
        (10, 12)
    ]

    print("Can attend all:", can_attend_all(events))
    print("Minimum rooms required:", min_rooms_required(events))

if __name__ == "__main__":
    test_lru()
    test_scheduler()