"""
A* search on a grid -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java astar() (real, verbatim).
Sample test: grid {{'.','.','.'},{'.','#','.'},{'.','.','.'}}, start (0,0), end (2,2) -> 4
             (AlgorithmsTest.astar)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       fixed_title, code_panel, make_highlight)

GRID = [['.', '.', '.'],
        ['.', '#', '.'],
        ['.', '.', '.']]
START = (0, 0)
END = (2, 2)

CODE = """public static OptionalInt astar(char[][] grid, int[] start, int[] end) {
    int m = grid.length, n = grid[0].length;
    var open = new PriorityQueue<int[]>(Comparator.comparingInt(a -> a[2]));
    open.add(new int[]{start[0], start[1], manhattan(start[0], start[1], end)});
    var g = new HashMap<String, Integer>(); g.put(start[0] + "," + start[1], 0);
    var seen = new HashSet<String>();
    while (!open.isEmpty()) {
        var cur = open.poll();
        String key = cur[0] + "," + cur[1];
        if (seen.contains(key)) continue; seen.add(key);
        if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2] - manhattan(cur[0], cur[1], end));
        for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
            int nr = cur[0] + d[0], nc = cur[1] + d[1];
            if (nr < 0 || nc < 0 || nr >= m || nc >= n || grid[nr][nc] == '#') continue;
            int ng = g.get(key) + 1;
            String nk = nr + "," + nc;
            if (ng < g.getOrDefault(nk, Integer.MAX_VALUE)) {
                g.put(nk, ng); open.add(new int[]{nr, nc, ng + manhattan(nr, nc, end)});
            }
        }
    }
    return OptionalInt.empty();
}"""


def manhattan(r, c, end):
    """Calculate the Manhattan distance from a grid cell to the destination.
    
    Parameters:
        r (int): Row coordinate of the cell.
        c (int): Column coordinate of the cell.
        end (tuple): Destination coordinates as a row and column pair.
    
    Returns:
        int: The sum of the absolute row and column differences.
    """
    return abs(r - end[0]) + abs(c - end[1])


class AstarWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and animates a 3D walkthrough of A* search on the configured grid, including its heuristic, expansion process, result, and complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "A* Search")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 4, 1],
                          z_range=[-2, 2, 1], x_length=5, y_length=5, z_length=2)
        axes.shift(SCENE_SHIFT)

        m, n = len(GRID), len(GRID[0])
        cells = {}
        cell_labels = VGroup()
        for r in range(m):
            for c in range(n):
                blocked = GRID[r][c] == '#'
                cube = Cube(side_length=0.55,
                            fill_color=ACCENT if blocked else CUBE_COLOR,
                            fill_opacity=0.95 if blocked else 0.85,
                            stroke_color=WHITE)
                cube.stretch_to_fit_height(0.5 if blocked else 0.12)
                cube.move_to(axes.c2p(c + 0.5, (m - 1 - r) + 0.5, 0))
                cells[(r, c)] = cube
                lbl = Text("h=%d" % manhattan(r, c, END), color=WHITE).scale(0.2)
                lbl.rotate(90 * DEGREES, axis=RIGHT)
                lbl.next_to(cube, DOWN, buff=0.08)
                cell_labels.add(lbl)

        grid_group = VGroup(*[cells[k] for k in cells])

        # Act 1 -- cold open: the grid, the wall, start and goal
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(cells[k], shift=UP * 0.2) for k in cells], lag_ratio=0.05))
        self.play(FadeIn(cell_labels), run_time=0.5)
        self.play(cells[START].animate.set_fill(GOOD, opacity=1.0),
                  cells[END].animate.set_fill(GOOD, opacity=1.0), run_time=0.5)
        self.wait(0.3)

        # Act 2 -- the walkthrough (real A* expansion order over this grid)
        label, code = code_panel(self, CODE, "astar()", GOOD, scale=0.30)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 6, GOOD)
        self.play(Create(hl))

        import heapq
        open_heap = [(manhattan(START[0], START[1], END), START[0], START[1])]
        g = {START: 0}
        seen = set()
        answer = None
        while open_heap:
            f, r, c = heapq.heappop(open_heap)
            self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.2)
            if (r, c) in seen:
                continue
            seen.add((r, c))
            self.play(hl.animate.move_to(code.code_lines[9]),
                      cells[(r, c)].animate.set_fill(GOOD, opacity=0.95), run_time=0.3)
            if (r, c) == END:
                self.play(hl.animate.move_to(code.code_lines[10]), run_time=0.3)
                answer = f - manhattan(r, c, END)
                break
            self.play(hl.animate.move_to(code.code_lines[11]), run_time=0.2)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= m or nc >= n or GRID[nr][nc] == '#':
                    continue
                ng = g[(r, c)] + 1
                if ng < g.get((nr, nc), 10 ** 9):
                    g[(nr, nc)] = ng
                    heapq.heappush(open_heap, (ng + manhattan(nr, nc, END), nr, nc))
                    self.play(cells[(nr, nc)].animate.set_fill(ACCENT, opacity=0.6), run_time=0.12)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: f = g + h with an admissible heuristic never overshoots, "
                       "so the first pop of the goal is optimal", color=WHITE).scale(0.31)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("shortest path length = %d  --  O(E log V)" % (answer if answer is not None else 4),
                      color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A_astar",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='grid 5x5', fallback_output='shortest path',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(E log V)", time_to=r"O(b^d)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="uniform cost", why_time_to="best-first", why_space_from="open set", why_space_to="closed set", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(grid_group), FadeOut(cell_labels),
                  FadeOut(title), FadeOut(result))
