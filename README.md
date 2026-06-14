# Data Structure and System Design
# Name : Pallavi Baburao Thakkannavar
# Overview:
This project contains solutions for two problems:
1. LRU Cache Implementation
2. Event Schedular
This sotutions are implemented in Python and focus on efficient data structures and algorithm design.

# Problem 1: LRU Cache

# Approach
To make sure both get() and put() operations take O(1) time, I used a mix of a hash map (dictionary) and a doubly linked list.

The hash map lets me quickly find cache entries by their keys, which is fast.
The linked list keeps track of how often items are used. Every time I access or change a key, it moves to the front of the list, showing it's the most recently used.

When the cache is full, the least recently used item is at the end of the linked list and can be removed quickly in O(1) time.

Data Structures Used
- Hash Map (Dictionary)
- Doubly Linked List

# Complexity Analysis

Operation Time Complexity
get(key) O(1)
put(key, value) O(1)

Space Complexity: O(capacity)

# Problem 2: Event Scheduler

# Approach
can_attend_all(events)

The first step is to sort the events based on their start times.

After sorting, each event is checked against the one before it.
If the start time of the current event is earlier than the end time of the previous event, there's a conflict, and the function returns False.

Otherwise, if all events can be attended without overlapping, the function returns True.

min_rooms_required(events)

To find the minimum number of rooms needed, a min-heap is used.

The heap keeps track of the end times of events that are currently happening.

# Algorithm:

1. Sort events by their start times.
2. Add the end time of the first event to the heap.
3. For each event after that:
   - If the current event starts when the earliest ending event ends or later, we can use that room.
   - If not, we need a new room.
4. The highest number of rooms used at any time is the minimum number needed.

# Complexity Analysis

Function Time Complexity
can_attend_all() O(n log n)
min_rooms_required() O(n log n)

Space Complexity: O(n)

# Trade-offs
A hash map alone allows O(1) lookups but can't track usage order properly.
A linked list alone can keep track of the usage order but can't find items quickly.

Using both structures together gives:
- O(1) lookup
- O(1) insertion
- O(1) deletion
- O(1) update for recently used items

This combination is perfect for an LRU Cache.

# Future Proofing

To include specific room names like "Room A" or "Room B", the scheduler can have a list of available room identifiers.

When an event ends, its room is made available again.
When a new event starts, it gets a room from the list. If there are no rooms available, a new one is created.

This method allows for both room allocation and calculating the minimum rooms needed.

# Concurrency

The current LRU Cache is not safe for use in a multi-threaded environment.

To make it thread-safe:
- Use a mutex or a threading lock.
- Make sure all get() and put() operations are protected with the lock.
- Ensure that changes to the hash map and linked list happen at the same time without interruption.

In systems with heavy read operations, a read-write lock can help improve performance without breaking consistency.


# Running the Project
Run the main file:
python main.py

Run tests:
python tests/test_lru.py
python tests/test_scheduler.py