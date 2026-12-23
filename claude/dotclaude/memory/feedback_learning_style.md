# How Hooman learns: big picture first, reuse known patterns

Hooman's instruction, 2026-12-23. Applies in every repository and project whenever an agent explains
or teaches something, or writes material he will review and learn from.

**Why:** He finds loose facts hard to remember but remembers patterns and connections well. He learns
by association: a mental map first, then new pieces connected to it.

**How to apply:**

1. Give a complete overview with few details first, so he sees how the large pieces fit together.
   Then add details one at a time: first the problem the detail solves or the improvement it makes,
   then how it does that and where it fits in the picture.
2. Reuse what he already knows, written the way he writes it: BFS with `collections.deque` and
   `popleft()`, his `DSU` class, explicit `if key not in d` checks. Name the reused piece ("the BFS
   template"). Prefer a few extra familiar lines over a shorter new idiom (`setdefault`, a growing
   list used as a queue, `iter`/`next`). Introduce new constructs only when needed, as new pieces
   with their own reason.
3. Check his existing code and notes for the version he already knows before writing.

Example that triggered this: in an undirected-cycle solution, a BFS that iterated over a growing list
instead of using a deque confused him, even though it was "just BFS".
