from lru_cache import LRUCache

def run_tests():
    cache = LRUCache(2)

    cache.put(1, 100)
    cache.put(2, 200)

    assert cache.get(1) == 100

    cache.put(3, 300)

    assert cache.get(2) == -1
    assert cache.get(3) == 300

    print("LRU Cache tests passed.")

if __name__ == "__main__":
    run_tests()