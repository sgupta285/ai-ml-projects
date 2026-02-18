import heapq

def manhattan_distance(pos1, pos2):
 return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def heuristic(state):
 goal_positions = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2), 7: (2, 0)}
 distance_sum = 0
 for index, tile in enumerate(state):
 if tile != 0:
 current_position = (index // 3, index % 3)
 goal_position = goal_positions[tile]
 distance_sum += manhattan_distance(current_position, goal_position)
 return distance_sum

def get_succ(state):
 successors = []
 empty_indices = [i for i, x in enumerate(state) if x == 0]
 state_set = set()

 moves = {'left': -1, 'right': 1, 'up': -3, 'down': 3}

 for empty_index in empty_indices:
 empty_row, empty_col = divmod(empty_index, 3)
 for move, index_change in moves.items():
 new_index = empty_index + index_change
 new_row, new_col = divmod(new_index, 3)
 if 0 <= new_row < 3 and 0 <= new_col < 3 and abs(empty_row - new_row) + abs(empty_col - new_col) == 1:
 new_state = state.copy()
 new_state[empty_index], new_state[new_index] = new_state[new_index], new_state[empty_index]
 new_state_tuple = tuple(new_state)
 if new_state_tuple not in state_set:
 successors.append(new_state)
 state_set.add(new_state_tuple)

 return successors

def print_succ(state):
 successors = get_succ(state)
 sorted_successors = sorted(successors)
 for succ in sorted_successors:
 print(f"{succ} h={heuristic(succ)}")

def solve(state):
 goal_state = [1, 2, 3, 4, 5, 6, 7, 0, 0]
 pq = []
 visited = set()
 parents = {}
 g_scores = {tuple(state): 0}
 heapq.heappush(pq, (heuristic(state), state, -1))

 while pq:
 _, current_state, parent_index = heapq.heappop(pq)
 visited.add(tuple(current_state))
 if current_state == goal_state:
 path = []
 moves = 0
 while current_state != state:
 path.append((current_state, g_scores[tuple(current_state)]))
 current_state = parents[tuple(current_state)]
 moves += 1
 path.append((state, 0))
 path.reverse()
 for state, g in path:
 print(f"{state} h={heuristic(state)} moves: {g}")
 print(f"Max queue length: {len(pq)}")
 return

 for succ in get_succ(current_state):
 succ_tup = tuple(succ)
 if succ_tup not in visited:
 g_score = g_scores[tuple(current_state)] + 1
 h_score = heuristic(succ)
 f_score = g_score + h_score
 if succ_tup not in g_scores or g_score < g_scores[succ_tup]:
 g_scores[succ_tup] = g_score
 parents[succ_tup] = current_state
 heapq.heappush(pq, (f_score, succ, parent_index + 1))

