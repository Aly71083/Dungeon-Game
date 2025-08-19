# dungeon.py
from collections import deque
import random

# ---------- Week 1: Map & Inventory ----------
dungeon_map = [
    ["S", ".", ".", ".", "E"],
    [".", "#", ".", "#", "."],
    [".", "#", ".", "#", "."],
    [".", ".", ".", "#", "."],
    [".", "#", ".", ".", "."]
]
# S = Start, E = Exit, # = Wall, . = Empty

player_pos = [0, 0]  # starting position
inventory = []

def print_map():
    for i, row in enumerate(dungeon_map):
        for j, cell in enumerate(row):
            if [i, j] == player_pos:
                print("P", end=" ")
            elif cell == "#":
                print("$", end=" ")
            else:
                print(cell, end=" ")
        print()
    print()

# ---------- Week 4: Linked List for Event History ----------
class EventNode:
    def __init__(self, event):
        self.event = event
        self.next = None

class EventHistory:
    def __init__(self):
        self.head = None

    def add_event(self, event):
        node = EventNode(event)
        if not self.head:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node

    def show_history(self):
        current = self.head
        print("\n=== Event History ===")
        while current:
            print(current.event)
            current = current.next
        print()

history = EventHistory()
history.add_event("Game started")

# ---------- Week 3: Player Movement ----------
def move_player(direction):
    x, y = player_pos
    if direction == "up":
        new_pos = [x-1, y]
    elif direction == "down":
        new_pos = [x+1, y]
    elif direction == "right":
        new_pos = [x, y+1]
    elif direction == "left":
        new_pos = [x, y-1]
    else:
        print("Invalid direction")
        return False

    nx, ny = new_pos
    if 0 <= nx < len(dungeon_map) and 0 <= ny < len(dungeon_map[0]) and dungeon_map[nx][ny] != "#":
        player_pos[0], player_pos[1] = nx, ny
        return True
    else:
        print("Cannot move there!")
        return False

# ---------- Week 5: Stacks & Queues ----------
undo_stack = []
monster_queue = deque(["Goblin", "Orc", "Dragon"])

def player_move(direction):
    undo_stack.append(player_pos.copy())
    moved = move_player(direction)
    if moved:
        history.add_event(f"Player moved {direction}")
        check_for_item_or_exit()

def undo_move():
    if undo_stack:
        prev_pos = undo_stack.pop()
        player_pos[0], player_pos[1] = prev_pos
        print("Undo successful: returned to previous position")
        history.add_event("Undo move")
    else:
        print("Nothing to undo")

def process_monster_turn():
    if monster_queue:
        monster = monster_queue.popleft()
        print(f"{monster} takes its turn!")
        history.add_event(f"{monster} took its turn")
        monster_queue.append(monster)  # loop turns

# ---------- Helper Functions ----------
def check_for_item_or_exit():
    x, y = player_pos
    cell = dungeon_map[x][y]
    if cell == "E":
        print("🎉 Congratulations! You reached the exit and won!")
        history.add_event("Player reached exit")
        exit()
    elif cell == ".":
        # Random chance to pick up item
        if random.random() < 0.3:  # 30% chance
            item = random.choice(["Potion", "Gold", "Sword"])
            inventory.append(item)
            print(f"✨ You found a {item}!")
            history.add_event(f"Player found {item}")

# ---------- Main Game Loop ----------
def main_game_loop():
    while True:
        print_map()
        print(f"Inventory: {inventory}")
        command = input("Enter command (up/down/left/right/undo/history/monster/quit): ").lower()
        
        if command in ["up", "down", "left", "right"]:
            player_move(command)
        elif command == "undo":
            undo_move()
        elif command == "history":
            history.show_history()
        elif command == "monster":
            process_monster_turn()
        elif command == "quit":
            print("Exiting game...")
            break
        else:
            print("Invalid command!")

if __name__ == "__main__":
    main_game_loop()




