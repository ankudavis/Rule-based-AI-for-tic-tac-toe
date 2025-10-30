def play(board):
    """
    Rule-based AI for tic-tac-toe
    Receives: board array of 9 strings ('x', 'o', or '')
    Returns: integer 0-8 representing the square to play
    """

    # Convert board to simpler format for easier processing
    # We'll use 'x', 'o', and None for empty squares
    game_board = [cell if cell != '' else None for cell in board]

    # Determine whose turn it is by counting moves
    x_count = sum(1 for cell in game_board if cell == 'x')
    o_count = sum(1 for cell in game_board if cell == 'o')

    # Since X goes first, if counts are equal, it's X's turn, else O's turn
    my_symbol = 'x' if x_count == o_count else 'o'
    opponent_symbol = 'o' if my_symbol == 'x' else 'x'

    # STRATEGY: Try moves in order of priority

    # 1. WIN: If I can win immediately, take the winning move
    winning_move = find_winning_move(game_board, my_symbol)
    if winning_move is not None:
        return winning_move

    # 2. BLOCK: If opponent can win next move, block them
    blocking_move = find_winning_move(game_board, opponent_symbol)
    if blocking_move is not None:
        return blocking_move

    # 3. CENTER: Take center if available (best strategic position)
    if game_board[4] is None:  # Center is index 4
        return 4

    # 4. CORNERS: Take available corners (strong positions)
    corners = [0, 2, 6, 8]
    available_corners = [corner for corner in corners if game_board[corner] is None]
    if available_corners:
        return available_corners[0]

    # 5. EDGES: Take available edges (weaker positions)
    edges = [1, 3, 5, 7]
    available_edges = [edge for edge in edges if game_board[edge] is None]
    if available_edges:
        return available_edges[0]

    # Fallback: return first available move (shouldn't reach here in valid game)
    for i in range(9):
        if game_board[i] is None:
            return i

    return 0  # Should never reach here

def find_winning_move(board, symbol):
    """
    Check if there's a winning move for the given symbol
    Returns the winning move index, or None if no winning move
    """
    # All possible winning lines (rows, columns, diagonals)
    winning_lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    for line in winning_lines:
        # Count how many positions in this line have the symbol and how many are empty
        symbol_count = 0
        empty_count = 0
        empty_position = None

        for position in line:
            if board[position] == symbol:
                symbol_count += 1
            elif board[position] is None:
                empty_count += 1
                empty_position = position

        # If we have 2 of our symbol and 1 empty, we can win!
        if symbol_count == 2 and empty_count == 1:
            return empty_position

    return None