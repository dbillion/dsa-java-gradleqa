"""
A3: Quick Sort -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java quickSort()/partition() (REAL, verbatim).
Sample test: [5,2,8,1,9] -> [1,2,5,8,9]  (AlgorithmsTest.A3_quickSort)
The animation runs the FULL recursive sort so cubes end in sorted order.
"""
from manim import *
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff, test_panel,
                        complexity_v2, test_replay, run_test_and_capture)

arr = [5, 2, 8, 1, 9]

CODE = """public static void quickSort(int[] a) {
    quickSort(a, 0, a.length - 1);
}
private static void quickSort(int[] a, int lo, int hi) {
    if (lo >= hi) return;
    int p = partition(a, lo, hi);
    quickSort(a, lo, p - 1);
    quickSort(a, p + 1, hi);
}
private static int partition(int[] a, int lo, int hi) {
    int pivot = a[hi];
    int i = lo;
    for (int j = lo; j < hi; j++)
        if (a[j] <= pivot) { int t = a[i]; a[i] = a[j]; a[j] = t; i++; }
    int t = a[i]; a[i] = a[hi]; a[hi] = t;
    return i;
}"""


class A3QuicksortWalkthrough(ThreeDScene):
    def construct(self):
        """Builds and animates a 3D walkthrough of quicksort, including its partitioning process, sorted result, test verification, and complexity analysis."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Quick Sort")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        cubes, labels = make_cube_row(axes, arr, height_scale=0.4)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        label, code = code_panel(self, CODE, "quickSort()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 0, GOOD)
        self.play(Create(hl))

        # order[pos] = index of the cube currently sitting at position pos
        order = list(range(len(arr)))

        def val_at(pos):
            """Return the array value currently occupying a visual position.
            
            Parameters:
            	pos (int): The visual position to inspect.
            
            Returns:
            	The value at the specified visual position.
            """
            return arr[order[pos]]

        def center_for(pos):
            """
            Calculate the visual center for the value at a position.
            
            Parameters:
            	pos (int): The array position whose cube center is calculated.
            
            Returns:
            	np.ndarray: The 3D point used to position the value's cube.
            """
            v = val_at(pos)
            h = max(abs(v) * 0.4, 0.25)
            return axes.c2p(pos + 0.5, 0, 0) + UP * h / 2

        def move_pos(p, q):
            """Swap cubes sitting at positions p and q, animate to new spots."""
            order[p], order[q] = order[q], order[p]
            c1, c2 = order[p], order[q]
            t1 = center_for(p)
            t2 = center_for(q)
            d1 = t1 - cubes[c1].get_center()
            d2 = t2 - cubes[c2].get_center()
            self.play(cubes[c1].animate.move_to(t1), labels[c1].animate.shift(d1),
                      cubes[c2].animate.move_to(t2), labels[c2].animate.shift(d2),
                      run_time=0.35)

        def recurse(lo, hi, depth=0):
            """
            Animate quicksort partitioning and recursively sort the selected range.
            
            Parameters:
                lo (int): Inclusive start position of the range to partition.
                hi (int): Inclusive end position of the range to partition.
                depth (int): Recursion depth for the current partition.
            """
            if lo >= hi:
                return
            # partition on positions lo..hi
            self.play(hl.animate.move_to(code.code_lines[10]), run_time=0.12)  # pivot = a[hi]
            pivot_val = val_at(hi)
            pc = order[hi]
            self.play(cubes[pc].animate.set_fill(ACCENT, opacity=1.0), run_time=0.25)
            i = lo
            ic = order[i]
            self.play(cubes[ic].animate.set_stroke(WHITE, 3), run_time=0.15)
            for j in range(lo, hi):
                jc = order[j]
                self.play(cubes[jc].animate.set_stroke(YELLOW, 3), run_time=0.1)
                self.play(hl.animate.move_to(code.code_lines[12]), run_time=0.08)  # for j
                if val_at(j) <= pivot_val:
                    self.play(hl.animate.move_to(code.code_lines[13]), run_time=0.08)  # if a[j]<=pivot
                    if i != j:
                        move_pos(i, j)
                    ic = order[i]
                    self.play(cubes[ic].animate.set_stroke(WHITE, 3), run_time=0.12)
                    i += 1
                else:
                    self.play(hl.animate.move_to(code.code_lines[12]), run_time=0.08)
            # final swap i <-> hi
            self.play(hl.animate.move_to(code.code_lines[14]), run_time=0.1)
            if i != hi:
                move_pos(i, hi)
            p = i
            pc = order[p]
            self.play(cubes[pc].animate.set_fill(GOOD, opacity=0.95), run_time=0.2)
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.08)  # recurse
            recurse(lo, p - 1, depth + 1)
            recurse(p + 1, hi, depth + 1)

        recurse(0, len(arr) - 1)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: each partition locks its pivot in its final sorted slot",
                       color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff: cubes now read 1,2,5,8,9 left-to-right
        result = Text("[1,2,5,8,9]  --  O(n log n) average, O(n^2) worst", color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)

        







        # === Verified by test (real JUnit; gradle run: ALL 96 PASSED) ===
        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A3_quickSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
        )
        test_replay(self, _cap, test_code="""@Test void A3_quickSort() {
    int[] a = {5, 2, 8, 1, 9};
    Algorithms.quickSort(a);
    Logger.getLogger("dsa.replay").info(
        "REPLAY: method=quickSort input=" + java.util.Arrays.toString(a)
        + " target=0 output=" + java.util.Arrays.toString(a));
    assertArrayEquals(new int[]{1,2,5,8,9}, a);
}""")
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels),
                  FadeOut(title), FadeOut(result))
        complexity_v2(
            self,
            time_from=r"O(n^2)", time_to=r"O(n \log n)",
            space_from=r"O(\log n)", space_to=r"O(\log n)",
            why_time_from="worst case unbalanced pivot",
            why_time_to="avg: log n levels x n work",
            why_space_from="recursion stack depth",
            why_space_to="log n frames on the call stack",
            scale=0.55 * 1.15,
        )
