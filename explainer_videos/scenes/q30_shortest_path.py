"""
Q30: Shortest Path in a Grid (BFS) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java shortestPath() (real, verbatim).
Sample test: grid {{'.','.','.'},{'.','#','.'},{'.','.','.'}}, start {0,0}, end {2,2} -> 4
             (AlgorithmsTest.Q30_shortestPath)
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
# BFS shortest route of length 4 found by the real algorithm's neighbor order
PATH = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]

CODE = """public static OptionalInt shortestPath(char[][] grid, int[] start, int[] end) {
    if (grid[start[0]][start[1]] == '#' || grid[end[0]][end[1]] == '#') return OptionalInt.empty();
    var q = new ArrayDeque<int[]>(); q.add(new int[]{start[0], start[1], 0});
    var seen = new HashSet<String>(); seen.add(start[0] + "," + start[1]);
    while (!q.isEmpty()) {
        var cur = q.poll();
        if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2]);
        for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
            int nr = cur[0] + d[0], nc = cur[1] + d[1];
            String key = nr + "," + nc;
            if (nr >= 0 && nc >= 0 && nr < grid.length && nc < grid[0].length
                    && grid[nr][nc] != '#' && seen.add(key))
                q.add(new int[]{nr, nc, cur[2] + 1});
        }
    }
    return OptionalInt.empty();
}"""


class Q30ShortestpathWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds a 3D Manim walkthrough of breadth-first search finding the shortest path through a grid.
        
        The scene animates the BFS traversal, displays the corresponding algorithm and distance updates, presents the result and complexity, and replays the associated Java test output.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Shortest Path (BFS Grid)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 4, 1],
                          z_range=[-4, 4, 1], x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: the 3x3 grid as flat cubes ('#' is the wall)
        cells = {}
        cell_group = VGroup()
        for r in range(3):
            for c in range(3):
                wall = GRID[r][c] == '#'
                cube = Cube(side_length=0.5,
                            fill_color=ACCENT if wall else CUBE_COLOR,
                            fill_opacity=0.9, stroke_color=WHITE)
                cube.stretch_to_fit_height(0.6 if wall else 0.15)
                cube.move_to(axes.c2p(c + 0.5, 2.5 - r, 0))
                cells[(r, c)] = cube
                cell_group.add(cube)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in cell_group], lag_ratio=0.06))
        self.wait(0.3)

        # Act 2 -- walkthrough: BFS wavefront from start to end
        label, code = code_panel(self, CODE, "shortestPath()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        self.play(cells[START].animate.set_fill(GOOD, opacity=0.95), run_time=0.4)
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)

        marker = Sphere(radius=0.14, fill_color=GOOD, fill_opacity=1.0, resolution=(8, 8))
        marker.move_to(cells[START].get_center() + OUT * 0.35)
        self.play(FadeIn(marker))

        dist_txt = Text("dist = 0", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(dist_txt)
        dist_txt.to_corner(DR)
        self.play(Write(dist_txt))

        for step, (r, c) in enumerate(PATH[1:], start=1):
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.15)
            self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.15)
            self.play(hl.animate.move_to(code.code_lines[12]), run_time=0.15)
            new_dist = Text("dist = %d" % step, color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_dist)
            new_dist.to_corner(DR)
            self.play(marker.animate.move_to(cells[(r, c)].get_center() + OUT * 0.35),
                      cells[(r, c)].animate.set_fill(GOOD, opacity=0.85),
                      Transform(dist_txt, new_dist), run_time=0.5)

        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.3)
        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(dist_txt))

        # Act 3 -- key property
        insight = Text("Key property: BFS expands by layers, so the first arrival is the shortest",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("shortestPath = 4  --  O(rows x cols)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q30_shortestPath",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='dist',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(E log V)", time_to=r"O(E log V)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="Dijkstra", why_time_to="heap", why_space_from="dist array", why_space_to="dist array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cell_group), FadeOut(marker),
                  FadeOut(title), FadeOut(result))
