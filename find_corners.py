import collections


def find_corners_by_character(grid_map_str, target_char):
    """
    Finds the grid intersections that form "corners" for regions made of the
    target_char. A corner is defined as an intersection where the boundary
    of the target region changes direction.

    Args:
        grid_map_str (str): The string representation of the 2D grid.
        target_char (str): The character defining the region(s) of interest.

    Returns:
        list: A list of (r, c) tuples representing the corner coordinates (intersection indices).
    """
    grid = [list(row) for row in grid_map_str.split('\n') if row]
    if not grid:
        return []

    rows = len(grid)
    cols = len(grid[0])
    corners = []

    def is_target(r, c):
        """Helper to check if a cell is within bounds and contains the target character."""
        if 0 <= r < rows and 0 <= c < cols:
            return grid[r][c] == target_char
        return False

    # Iterate over all intersections (R+1 x C+1 nodes)
    # r and c represent the grid lines, not the cell indices
    for r in range(rows + 1):
        for c in range(cols + 1):

            # Get the state of the four adjacent cells (quadrants) relative to the target character
            # (0, 0) is the top-left cell quadrant
            q_tl = is_target(r - 1, c - 1)  # Top-Left cell
            q_tr = is_target(r - 1, c)  # Top-Right cell
            q_bl = is_target(r, c - 1)  # Bottom-Left cell
            q_br = is_target(r, c)  # Bottom-Right cell

            # A corner is defined by the number of adjacent cells that belong to the target region.
            # The boundary passes through the intersection if the four quadrants are not all the same.

            # The sum of boolean values (True=1, False=0) tells us how many quadrants are 'inside' the region.
            # A pattern of 1 or 3 is always a boundary point.
            # A pattern of 0 or 4 means the intersection is completely inside or completely outside.

            # The XOR sum (q_tl ^ q_tr ^ q_bl ^ q_br) checks if the pattern is a diagonal (2 True, 2 False)
            # or an adjacent pattern (1 True, 3 False or 3 True, 1 False).

            # The simplest and most common definition of a corner in grid geometry is when the
            # count of adjacent 'inside' cells is 1 or 3 (a protrusion or an internal dent).
            # We also include the 'saddle' or 'diagonal connection' case (count 2),
            # only if the cells are diagonally connected.

            inside_count = q_tl + q_tr + q_bl + q_br

            is_corner = False

            if inside_count == 1 or inside_count == 3:
                # Protrusion (3-in, 1-out) or Dent (1-in, 3-out) - typical L-shaped corners
                is_corner = True
            elif inside_count == 2:
                # Two cells in, two cells out. This forms a corner if they are diagonally opposite (a 'saddle' point)
                # and not horizontally/vertically adjacent (a straight line boundary).

                # Check for diagonal pattern (e.g., TL and BR are inside)
                is_diagonal = (q_tl == q_br) and (q_tr == q_bl) and (q_tl != q_tr)

                if is_diagonal:
                    is_corner = True

            if is_corner:
                corners.append((r, c))

    return corners


# --- Example Usage ---

MAP_EXAMPLE = """AAAA
BBCD
BBCC
EEEC"""

# Example 1: Type C region (the large, complex one)
target = 'A'
c_corners = find_corners_by_character(MAP_EXAMPLE, target)
print(f"Corners found for character '{target}': {len(c_corners)}")
print(f"Corner coordinates (line indices): {c_corners}")
