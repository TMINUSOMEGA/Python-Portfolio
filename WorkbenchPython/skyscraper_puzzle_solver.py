from itertools import permutations

def solve_puzzle(clues):
    ALL_PERMS = list(permutations(range(1, 8)))
    
    def count_visible(p):
        max_h, count = 0, 0
        for h in p:
            if h > max_h:
                count += 1
                max_h = h
        return count

    PERMS_BY_CLUE = {c: [] for c in range(8)}
    for p in ALL_PERMS:
        vis = count_visible(p)
        PERMS_BY_CLUE[vis].append(p)
        PERMS_BY_CLUE[0].append(p)

    FULL_MASK = 0xFE
    grid = [[FULL_MASK] * 7 for _ in range(7)]

    def get_line_possibilities(c_head, c_tail):
        valid = []
        for p in PERMS_BY_CLUE[c_head]:
            if c_tail == 0 or count_visible(p[::-1]) == c_tail:
                valid.append(p)
        return valid

    row_candidates = [get_line_possibilities(clues[27 - i], clues[7 + i]) for i in range(7)]
    col_candidates = [get_line_possibilities(clues[i], clues[20 - i]) for i in range(7)]

    def propagate():
        nonlocal grid, row_candidates, col_candidates
        changed = True
        while changed:
            changed = False
            
            # Reduce row possibilities
            for r in range(7):
                new_cand = []
                mask_at = [0] * 7
                for p in row_candidates[r]:
                    if all((1 << p[c]) & grid[r][c] for c in range(7)):
                        new_cand.append(p)
                        for c in range(7):
                            mask_at[c] |= (1 << p[c])
                if len(new_cand) < len(row_candidates[r]):
                    row_candidates[r] = new_cand
                    changed = True
                for c in range(7):
                    if grid[r][c] != mask_at[c]:
                        grid[r][c] &= mask_at[c]
                        changed = True

            # Reduce column possibilities
            for c in range(7):
                new_cand = []
                mask_at = [0] * 7
                for p in col_candidates[c]:
                    if all((1 << p[r]) & grid[r][c] for r in range(7)):
                        new_cand.append(p)
                        for r in range(7):
                            mask_at[r] |= (1 << p[r])
                if len(new_cand) < len(col_candidates[c]):
                    col_candidates[c] = new_cand
                    changed = True
                for r in range(7):
                    if grid[r][c] != mask_at[r]:
                        grid[r][c] &= mask_at[r]
                        changed = True

    def backtrack():
        nonlocal grid, row_candidates, col_candidates
        propagate()
        
        min_options = 8
        best_cell = None
        for r in range(7):
            for c in range(7):
                opts = bin(grid[r][c]).count('1')
                if opts == 0:
                    return None
                if 1 < opts < min_options:
                    min_options = opts
                    best_cell = (r, c)

        if best_cell is None:
            # Fixed: convert bitmask to integer value directly using grid[r][c]
            return [[grid[r][c].bit_length() - 1 for c in range(7)] for r in range(7)]

        r, c = best_cell
        saved_grid = [row[:] for row in grid]
        saved_rows = [list(rc) for rc in row_candidates]
        saved_cols = [list(cc) for cc in col_candidates]

        for val in range(1, 8):
            if grid[r][c] & (1 << val):
                grid[r][c] = (1 << val)
                res = backtrack()
                if res:
                    return res
                grid = [row[:] for row in saved_grid]
                row_candidates = [list(rc) for rc in saved_rows]
                col_candidates = [list(cc) for cc in saved_cols]

        return None

    return backtrack()