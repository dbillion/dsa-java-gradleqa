"""
Flood Fill -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java floodFill() (real, verbatim).
Sample test: img {{1,1,1},{1,1,0},{1,0,1}}, sr=1, sc=1, color=2
             -> out[0][0]==2, out[1][2]==0   (AlgorithmsTest.floodFill)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       fixed_title, code_panel, make_highlight)

IMAGE = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
SR, SC = 1, 1
NEW_COLOR = 2

CODE = """public static int[][] floodFill(int[][] image, int sr, int sc, int color) {
    int target = image[sr][sc];
    if (target == color) return image;
    var q = new ArrayDeque<int[]>(); q.add(new int[]{sr, sc});
    while (!q.isEmpty()) {
        var p = q.poll();
        if (image[p[0]][p[1]] != target) continue;
        image[p[0]][p[1]] = color;
        for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
            int nr = p[0] + d[0], nc = p[1] + d[1];
            if (nr >= 0 && nc >= 0 && nr < image.length && nc < image[0].length && image[nr][nc] == target)
                q.add(new int[]{nr, nc});
        }
    }
    return image;
}"""


class FloodfillWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualizes the breadth-first flood-fill algorithm on a 3D grid and presents its result, test output, and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Flood Fill")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 4, 1],
                          z_range=[-2, 2, 1], x_length=5, y_length=5, z_length=2)
        axes.shift(SCENE_SHIFT)

        image = [row[:] for row in IMAGE]
        m, n = len(image), len(image[0])

        cells = {}
        cell_labels = {}
        for r in range(m):
            for c in range(n):
                cube = Cube(side_length=0.55, fill_color=CUBE_COLOR,
                            fill_opacity=0.9, stroke_color=WHITE)
                cube.stretch_to_fit_height(0.14 + image[r][c] * 0.14)
                cube.move_to(axes.c2p(c + 0.5, (m - 1 - r) + 0.5, 0))
                cells[(r, c)] = cube
                lbl = Text(str(image[r][c]), color=WHITE).scale(0.26)
                lbl.rotate(90 * DEGREES, axis=RIGHT)
                lbl.next_to(cube, DOWN, buff=0.08)
                cell_labels[(r, c)] = lbl

        grid_group = VGroup(*[cells[k] for k in cells])
        label_group = VGroup(*[cell_labels[k] for k in cell_labels])

        # Act 1 -- cold open: the image as a heightfield
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(cells[k], shift=UP * 0.2) for k in cells], lag_ratio=0.05))
        self.play(FadeIn(label_group), run_time=0.5)
        self.play(Indicate(cells[(SR, SC)], color=ACCENT, scale_factor=1.2), run_time=0.5)
        self.wait(0.3)

        # Act 2 -- the walkthrough (real BFS queue order)
        label, code = code_panel(self, CODE, "floodFill()", GOOD, scale=0.36)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        target = image[SR][SC]
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)

        from collections import deque
        q = deque()
        q.append((SR, SC))
        while q:
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.2)
            r, c = q.popleft()
            if image[r][c] != target:
                self.play(hl.animate.move_to(code.code_lines[6]), run_time=0.15)
                continue
            image[r][c] = NEW_COLOR
            new_lbl = Text(str(NEW_COLOR), color=WHITE).scale(0.26)
            new_lbl.rotate(90 * DEGREES, axis=RIGHT)
            new_lbl.move_to(cell_labels[(r, c)].get_center())
            self.play(hl.animate.move_to(code.code_lines[7]),
                      cells[(r, c)].animate.set_fill(GOOD, opacity=0.95),
                      Transform(cell_labels[(r, c)], new_lbl), run_time=0.35)
            self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and image[nr][nc] == target:
                    q.append((nr, nc))
                    self.play(cells[(nr, nc)].animate.set_fill(ACCENT, opacity=0.55), run_time=0.1)

        self.play(hl.animate.move_to(code.code_lines[14]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: only cells still equal to the target colour enter the queue, "
                       "so the 0s wall the fill in", color=WHITE).scale(0.31)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("out[0][0] = 2, out[1][2] = 0  --  O(m*n)", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A_floodFill",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='grid', fallback_output='filled',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*m)", time_to=r"O(n*m)", space_from=r"O(n*m)", space_to=r"O(n*m)", why_time_from="BFS/DFS cells", why_time_to="visit each", why_space_from="stack/queue", why_space_to="stack/queue", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(grid_group), FadeOut(label_group),
                  FadeOut(title), FadeOut(result))
