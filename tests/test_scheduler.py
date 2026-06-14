from event_scheduler import can_attend_all, min_rooms_required

def run_tests():
    events1 = [(9, 10), (10, 11), (11, 12)]

    assert can_attend_all(events1) is True
    assert min_rooms_required(events1) == 1

    events2 = [(9, 11), (10, 12), (11, 13)]

    assert can_attend_all(events2) is False
    assert min_rooms_required(events2) == 2

    print("Scheduler tests passed.")

if __name__ == "__main__":
    run_tests()