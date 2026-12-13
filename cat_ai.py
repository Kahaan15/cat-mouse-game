import pygame, heapq
from collections import deque

class CatAI:
    def __init__(self, game):
        self.game = game
        self.last_cat_move_time = 0

    def should_cat_move(self):
        now = pygame.time.get_ticks()
        delay = {'easy': 450, 'medium': 350, 'hard': 250}[self.game.cat_difficulty]
        if now - self.last_cat_move_time >= delay:
            self.last_cat_move_time = now
            return True
        return False

    def find_path(self, start, goal, mode="bfs"):
        if start == goal:
            return []

        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        valid = lambda p: (0 <= p[0] < self.game.board_size and 0 <= p[1] < self.game.board_size
                           and self.game.board[p[1]][p[0]] != 1)

        came_from = {}

        if mode == "bfs":
            queue = deque([start])
            came_from[start] = None
            while queue:
                cur = queue.popleft()
                if cur == goal:
                    break
                for dx, dy in dirs:
                    nxt = (cur[0]+dx, cur[1]+dy)
                    if valid(nxt) and nxt not in came_from:
                        came_from[nxt] = cur
                        queue.append(nxt)

        else:  # gbfs or a_star
            open_set = []
            g_score = {start: 0}
            heapq.heappush(open_set, (0, start))
            came_from[start] = None
            
            while open_set:
                _, cur = heapq.heappop(open_set)
                if cur == goal:
                    break
                for dx, dy in dirs:
                    nxt = (cur[0]+dx, cur[1]+dy)
                    if not valid(nxt):
                        continue

                    h = abs(nxt[0]-goal[0]) + abs(nxt[1]-goal[1])
                    new_g = g_score[cur] + 1

                    if mode == "gbfs":
                        f = h
                    else:  # a_star
                        f = new_g + h

                    if nxt not in g_score or new_g < g_score[nxt]:
                        g_score[nxt] = new_g
                        came_from[nxt] = cur
                        heapq.heappush(open_set, (f, nxt))

        # Build path
        if goal not in came_from:
            return []
        
        path = []
        cur = goal
        while cur is not None:
            path.append(cur)
            cur = came_from[cur]
        path.reverse()
        return path

    def get_flee_move(self, from_pos, away_from):
        """Move away from the mouse when it's King Mouse"""
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        valid = [(from_pos[0]+dx, from_pos[1]+dy) for dx, dy in dirs
                 if 0 <= from_pos[0]+dx < self.game.board_size 
                 and 0 <= from_pos[1]+dy < self.game.board_size
                 and self.game.board[from_pos[1]+dy][from_pos[0]+dx] != 1]
        
        if not valid:
            return from_pos
        
        # Choose the move that maximizes distance from mouse
        return max(valid, key=lambda p: abs(p[0]-away_from[0]) + abs(p[1]-away_from[1]))

    def cat_ai_move(self):
        if self.game.game_state != "PLAYING":
            return

        cat_pos = (self.game.cat_pos['x'], self.game.cat_pos['y'])
        mouse_pos = (self.game.mouse_pos['x'], self.game.mouse_pos['y'])

        # If mouse is King Mouse, run away!
        if self.game.is_king_mouse:
            new_pos = self.get_flee_move(cat_pos, mouse_pos)
            dx = new_pos[0] - cat_pos[0]
            dy = new_pos[1] - cat_pos[1]
            self.game.move_character(self.game.cat_pos, dx, dy)
            self.game.check_collisions_and_state()
            return

        # Normal chase behavior
        difficulty = self.game.cat_difficulty.lower()

        if difficulty == "easy":
            path = self.find_path(cat_pos, mouse_pos, "bfs")
        elif difficulty == "medium":
            path = self.find_path(cat_pos, mouse_pos, "gbfs")
        else:  # hard
            path = self.find_path(cat_pos, mouse_pos, "a_star")

        if path and len(path) > 1:
            new_pos = path[1]
            dx = new_pos[0] - cat_pos[0]
            dy = new_pos[1] - cat_pos[1]
            self.game.move_character(self.game.cat_pos, dx, dy)
            self.game.check_collisions_and_state()