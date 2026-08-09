"""
A22: Insertion Sort -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java insertionSort() (real, verbatim).
Sample test: [5,2,8,1,9] -> [1,2,5,8,9]  (AlgorithmsTest.A22_insertionSort)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

arr = [5, 2, 8, 1, 9]

CODE = """public static void insertionSort(int[] a) {
    for (int i = 1; i < a.length; i++) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }
        a[j + 1] = key;
    }
}"""


class A22InsertionsortWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds an animated 3D walkthrough of insertion sort, including its execution, sorted-prefix invariant, test verification, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Insertion Sort")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.4)

        # Act 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "insertionSort()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        a = arr[:]
        order = list(range(len(a)))  # order[pos] = cube index currently at that position

        def slot(pos, idx):
            """
            Compute the position for an array element's visual representation.
            
            Parameters:
                pos: The array position.
                idx: The index of the element whose height determines the vertical offset.
            
            Returns:
                The 3D point at which to place the element.
            """
            h = max(abs(arr[idx]) * 0.4, 0.4)
            return axes.c2p(pos + 0.5, 0, 0) + UP * h / 2

        def lbl_slot(pos, idx):
            """
            Calculate the position for an array element's label.
            
            Parameters:
                pos (int): The element's horizontal slot position.
                idx (int): The element's index in the array.
            
            Returns:
                The label position beneath the element's visual representation.
            """
            h = max(abs(arr[idx]) * 0.4, 0.4)
            return axes.c2p(pos + 0.5, 0, 0) + UP * h / 2 + DOWN * (h / 2 + 0.24)

        n = len(a)
        cubes[order[0]].set_fill(GOOD, opacity=0.95)
        for i in range(1, n):
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
            key = a[i]
            key_cube = order[i]
            self.play(cubes[key_cube].animate.set_fill(ACCENT, opacity=0.95).shift(UP * 0.8),
                      run_time=0.4)
            j = i - 1
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.25)
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                moved = order[j]
                order[j + 1] = moved
                self.play(cubes[moved].animate.move_to(slot(j + 1, moved)),
                          labels[moved].animate.move_to(lbl_slot(j + 1, moved)),
                          run_time=0.35)
                j -= 1
            a[j + 1] = key
            order[j + 1] = key_cube
            self.play(hl.animate.move_to(code.code_lines[4]),
                      cubes[key_cube].animate.move_to(slot(j + 1, key_cube)).set_fill(GOOD, opacity=0.95),
                      labels[key_cube].animate.move_to(lbl_slot(j + 1, key_cube)),
                      run_time=0.5)

        self.play(hl.animate.move_to(code.code_lines[0]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: the left prefix is always sorted -- each new key slides "
                       "back only as far as it must", color=WHITE).scale(0.33)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1,2,5,8,9]  --  O(n^2) worst, O(n) on nearly sorted", color=ACCENT).scale(0.44)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A22_insertionSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[5,2,8,1,9]', fallback_output='[1,2,5,8,9]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n^2)", time_to=r"O(n^2)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="shift + insert", why_time_to="still n passes", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
