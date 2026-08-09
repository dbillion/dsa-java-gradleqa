"""
A1: Bubble Sort -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java bubbleSort() (real, verbatim).
Sample test: [5,2,8,1,9] -> [1,2,5,8,9]  (AlgorithmsTest.A1_bubbleSort)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff, test_panel,
                        complexity_v2, test_replay, run_test_and_capture)
arr = [5, 2, 8, 1, 9]

CODE = """public static void bubbleSort(int[] a) {
    for (int i = 0; i < a.length; i++)
        for (int j = 0; j < a.length - 1 - i; j++)
            if (a[j] > a[j + 1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
}"""


class A1BubblesortWalkthrough(ThreeDScene):
    def construct(self):
        """
        Create a 3D Bubble Sort walkthrough for the sample array, including comparisons, swaps, test replay, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Bubble Sort")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open
        cubes, labels = make_cube_row(axes, arr, height_scale=0.4)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- walkthrough: adjacent compare-and-swap passes
        label, code = code_panel(self, CODE, "bubbleSort()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        work = list(arr)
        order = list(range(len(arr)))   # order[pos] = index of the cube sitting at pos

        def slot(pos, idx):
            """
            Calculate the position for an array element's visual slot.
            
            Parameters:
            	pos (float): Horizontal position of the slot.
            	idx (int): Index of the array element used to determine its height.
            
            Returns:
            	Manim point positioned at the slot's horizontal center and vertically centered according to the element's magnitude.
            """
            h = max(abs(arr[idx]) * 0.4, 0.25)
            return axes.c2p(pos + 0.5, 0, 0) + UP * h / 2

        n = len(work)
        for i in range(n):
            self.play(hl.animate.move_to(code.code_lines[1]), run_time=0.12)
            for j in range(n - 1 - i):
                self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.1)
                a_cube = cubes[order[j]]
                b_cube = cubes[order[j + 1]]
                self.play(hl.animate.move_to(code.code_lines[3]),
                          a_cube.animate.set_fill(ACCENT, opacity=0.95),
                          b_cube.animate.set_fill(ACCENT, opacity=0.95), run_time=0.22)
                if work[j] > work[j + 1]:
                    work[j], work[j + 1] = work[j + 1], work[j]
                    order[j], order[j + 1] = order[j + 1], order[j]
                    ia, ib = order[j], order[j + 1]
                    pa, pb = slot(j, ia), slot(j + 1, ib)
                    dxa = pa - cubes[ia].get_center()
                    dxb = pb - cubes[ib].get_center()
                    self.play(cubes[ia].animate.move_to(pa),
                              cubes[ib].animate.move_to(pb),
                              labels[ia].animate.shift(dxa),
                              labels[ib].animate.shift(dxb),
                              run_time=0.3)
                self.play(a_cube.animate.set_fill(GOOD, opacity=0.9),
                          b_cube.animate.set_fill(GOOD, opacity=0.9), run_time=0.12)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: after pass i the largest i elements are already parked at the end",
                       color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1,2,5,8,9]  --  O(n^2)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A1_bubbleSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
        )
        test_replay(self, _cap, test_code="""@Test void A1_bubbleSort() {
    int[] a = {5, 2, 8, 1, 9};
    Algorithms.bubbleSort(a);
    Logger.getLogger("dsa.replay").info(
        "REPLAY: method=bubbleSort input=" + java.util.Arrays.toString(a)
        + " target=0 output=" + java.util.Arrays.toString(a));
    assertArrayEquals(new int[]{1,2,5,8,9}, a);
}""")
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels),
                  FadeOut(title), FadeOut(result))
        complexity_v2(
            self,
            time_from=r"O(n^2)", time_to=r"O(n^2)",
            space_from=r"O(1)", space_to=r"O(1)",
            why_time_from="adjacent swaps, n passes",
            why_time_to="always n passes over n items",
            why_space_from="sorts in place",
            why_space_to="no extra storage",
            scale=0.55 * 1.15,
        )
