"""A small chess rules engine and forced-mate search, with no dependencies:
it proves the figures of the chess notes (tests/test_chess_notes.py), so a
diagram that says "mate in three" is one.

A board is a dict of square -> piece, squares as (file, rank) from 0, White
in capitals. No castling, en passant or underpromotion: the positions here
don't need them, and legal() refuses a board where they could matter."""

N = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
B = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
R = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIRS = {"B": B, "R": R, "Q": B + R, "N": N, "K": B + R}


def sq(name):
    return ord(name[0]) - 97, int(name[1]) - 1


def name(s):
    return "abcdefgh"[s[0]] + str(s[1] + 1)


def parse(fen):
    """The board of a FEN's first field, and whose move it is."""
    fields = fen.split()
    board = {}
    for r, row in enumerate(fields[0].split("/")):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                board[(f, 7 - r)] = ch
                f += 1
        assert f == 8, fen
    return board, fields[1] == "w"


def attacks(board, s):
    """Squares the piece on s attacks."""
    p = board[s]
    k = p.upper()
    if k == "P":
        d = 1 if p.isupper() else -1
        return [(s[0] + x, s[1] + d) for x in (-1, 1) if 0 <= s[0] + x < 8 and 0 <= s[1] + d < 8]
    out = []
    for dx, dy in DIRS[k]:
        x, y = s[0] + dx, s[1] + dy
        while 0 <= x < 8 and 0 <= y < 8:
            out.append((x, y))
            if (x, y) in board or k in "NK":
                break
            x, y = x + dx, y + dy
    return out


def in_check(board, white):
    king = next(s for s, p in board.items() if p == ("K" if white else "k"))
    return any(king in attacks(board, s) for s, p in board.items() if p.isupper() != white)


def play(board, move):
    a, b = move
    nb = dict(board)
    p = nb.pop(a)
    if p.upper() == "P" and b[1] in (0, 7):
        p = "Q" if p.isupper() else "q"
    nb[b] = p
    return nb


def moves(board, white):
    """Every legal move, as (from, to)."""
    out = []
    for s, p in board.items():
        if p.isupper() != white:
            continue
        if p.upper() == "P":
            d = 1 if white else -1
            to = [t for t in attacks(board, s) if t in board]
            one = (s[0], s[1] + d)
            if one not in board:
                to.append(one)
                two = (s[0], s[1] + 2 * d)
                if s[1] == (1 if white else 6) and two not in board:
                    to.append(two)
        else:
            to = attacks(board, s)
        for t in to:
            if t in board and board[t].isupper() == white:
                continue
            if not in_check(play(board, (s, t)), white):
                out.append((s, t))
    return out


def is_mate(board, white):
    return in_check(board, white) and not moves(board, white)


def mates_in(board, n):
    """White's first moves that force mate in at most n moves, White to play."""
    return [m for m in moves(board, True) if _holds(play(board, m), n)]


def _holds(board, n):
    """White has just moved: is Black mated within n-1 more White moves?"""
    if n == 1 and not in_check(board, False):
        return False
    replies = moves(board, False)
    if not replies:
        return in_check(board, False)
    if n == 1:
        return False
    for r in replies:
        nb = play(board, r)
        if not any(_holds(play(nb, m), n - 1) for m in _ordered(nb)):
            return False
    return True


def _ordered(board):
    """Checks first: they refute fastest."""
    ms = moves(board, True)
    return sorted(ms, key=lambda m: not in_check(play(board, m), False))


def legal(board, white_to_move):
    """One king each, no pawns on the last ranks, the side that just moved
    not in check, no more than eight pawns or two of a piece."""
    ps = list(board.values())
    ok = ps.count("K") == ps.count("k") == 1
    ok &= all(s[1] not in (0, 7) for s, p in board.items() if p.upper() == "P")
    ok &= all(ps.count(p) <= 2 for p in "RrBbNn") and ps.count("Q") <= 1 and ps.count("q") <= 1
    ok &= ps.count("P") <= 8 and ps.count("p") <= 8
    return ok and not in_check(board, not white_to_move)
