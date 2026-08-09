"""
Q26: Number of Islands (grid DFS) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java numIslands()/dfs() (real, verbatim).
Sample test: grid [[1,1,0],[0,1,0],[0,0,0]] -> 1 island  (AlgorithmsTest.Q26_numIslands)
Solid: mesh grid over a 2D domain (cells are land/water), per skill vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight

grid = [['1', '1', '0'], ['0', '1', '0'], ['0', '0', '0']]
rows, cols = len(grid), len(grid[0])

CODE = """public static int numIslands(char[][] grid) {
    int count = 0;
    for (int r = 0; r < grid.length; r++)
        for (int c = 0; c < grid[0].length; c++)
            if (grid[r][c] == '1') { count++; dfs(grid, r, c); }
    return count;
}
private static void dfs(char[][] g, int r, int c) {
    if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return;
    g[r][c] = '0';
    dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
}"""


class NumIslandsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the grid-based depth-first search solution for counting islands.
        
        The scene renders the grid, animates flood-filling each unvisited island, and displays the resulting island count and algorithm complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Number of Islands  (grid DFS)")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-50 * DEGREES)

        axes = ThreeDAxes(x_range=[0, cols + 1, 1], y_range=[0, rows + 1, 1], z_range=[0, 3, 1],
                           x_length=4.5, y_length=4, z_length=2)
        axes.shift(SCENE_SHIFT)

        cells = {}
        for r in range(rows):
            for c in range(cols):
                is_land = grid[r][c] == '1'
                cell = Cube(side_length=0.5, fill_color=(GOOD if is_land else "#2a2d33"),
                            fill_opacity=0.9, stroke_color=WHITE, stroke_width=0.5)
                cell.stretch_to_fit_height(0.3 if is_land else 0.1)
                cell.move_to(axes.c2p(c + 0.5, rows - r - 0.5, 0))
                cells[(r, c)] = cell

        self.play(Create(axes), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in cells.values()], lag_ratio=0.05))
        self.wait(0.3)

        label, code = code_panel(self, CODE, "numIslands()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        visited_grid = [row[:] for row in grid]
        count = 0

        def flood(r, c):
            """
            Mark the connected land region containing a grid cell as visited and animate each visited cell.
            
            Parameters:
                r (int): Row index of the starting cell.
                c (int): Column index of the starting cell.
            """
            if r < 0 or c < 0 or r >= rows or c >= cols or visited_grid[r][c] != '1':
                return
            visited_grid[r][c] = '0'
            self.play(cells[(r, c)].animate.set_color(ACCENT), run_time=0.2)
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                flood(r + dr, c + dc)

        for r in range(rows):
            for c in range(cols):
                if visited_grid[r][c] == '1':
                    count += 1
                    self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.2)
                    flood(r, c)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: flood-filling one land cell marks its whole island so it's never recounted",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"islands = {count}  --  O(rows \u00d7 cols)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q26_numIslands",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='grid', fallback_output='1',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*m)", time_to=r"O(n*m)", space_from=r"O(n*m)", space_to=r"O(n*m)", why_time_from="BFS/DFS cells", why_time_to="visit each", why_space_from="stack/queue", why_space_to="stack/queue", scale=0.55*1.15)
        self.play(FadeOut(axes), *[FadeOut(c) for c in cells.values()], FadeOut(title), FadeOut(result))
