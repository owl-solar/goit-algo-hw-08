import heapq
from typing import List, Union, Any

def heapsort(iterable: List[Any]) -> List[Any]:
    h = list(iterable)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]

def min_cost_to_connect_cables(cables_input: Union[List[int], List[List[int]]]) -> int:
    # 1. Flatten the list if it contains nested lists
    flattened_cables = []
    for item in cables_input:
        if isinstance(item, list):
            flattened_cables.extend(item)
        else:
            flattened_cables.append(item)

    # 2. Edge case: if there's 0 or 1 cable, no connections are possible
    if len(flattened_cables) < 2:
        return 0

    # 3. Initialize Min-Heap (O(n))
    heap = list(flattened_cables)
    heapq.heapify(heap)
    
    total_cost = 0
    
    # 4. Greedy approach: always merge the two smallest elements
    while len(heap) > 1:
        # Extract the two shortest cables (O(log n))
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        # Calculate connection cost
        connection_cost = first + second
        total_cost += connection_cost
        
        # Push the resulting new cable back into the heap (O(log n))
        heapq.heappush(heap, connection_cost)
    
    return total_cost

if __name__ == "__main__":

    # Task 1: Heapsort Demonstration
    data = [12, 11, 13, 5, 6, 7]
    print(f"Original: {data}")
    print(f"Sorted:   {heapsort(data)}")
    print("-" * 40)

    # Task 2: Minimum Connection Cost 
    cables_data = [[12, 11, 13, 5, 6, 7], [3, 0, 2, 5], [-1, 4, 1]]
    
    result = min_cost_to_connect_cables(cables_data)
    
    print(f"Input Cables: {cables_data}")
    print(f"Minimum total connection cost: {result}")