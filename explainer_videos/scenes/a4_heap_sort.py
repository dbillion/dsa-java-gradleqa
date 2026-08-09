"""
A4: Heap Sort -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java heapSort() (real, verbatim).
Sample test: heapSort(List.of(5,2,8,1,9)) == List.of(1,2,5,8,9)  (AlgorithmsTest.A4_heapSort)
Additive shape: cone min-heap tree (make_min_heap_tree).
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff, test_panel,
                        complexity_v2, test_replay, run_test_and_capture)
from shapes3d import make_min_heap_tree

arr = [5, 2, 8, 1, 9]
# Min-heap array layout a PriorityQueue reaches after addAll([5,2,8,1,9])
heap_layout = [1, 2, 8, 5, 9]
sorted_out = [1, 2, 5, 8, 9]

CODE = """public static <T extends Comparable<? super T>> List<T> heapSort(List<T> input) {
    var heap = new PriorityQueue<T>();
    heap.addAll(input);
    var out = new ArrayList<T>();
    while (!heap.isEmpty()) out.add(heap.poll());
    return out;
}"""


class A4HeapsortWalkthrough(ThreeDScene):
    def construct(self):
        """Create a 3D visualization of heap sort, including heap construction, extraction steps, test verification, and complexity analysis."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Heap Sort")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-4, 4, 1], y_range=[-4, 2, 1],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4.5, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: the input as a cube row
        cubes, labels = make_cube_row(axes, arr, height_scale=0.4)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- walkthrough: heapify into a cone min-heap, then poll repeatedly
        label, code = code_panel(self, CODE, "heapSort()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        cones, cone_labels, edges = make_min_heap_tree(axes, heap_layout)

        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
        self.play(FadeOut(cubes), FadeOut(labels), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cones], lag_ratio=0.12))
        self.play(Create(edges), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(l) for l in cone_labels], lag_ratio=0.1))
        self.wait(0.3)

        # poll() drains the heap smallest-first
        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        out_text = Text("out = []", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(out_text)
        out_text.to_corner(DR)
        self.play(Write(out_text))

        drained = []
        for v in sorted_out:
            i = heap_layout.index(v)
            drained.append(v)
            new_out = Text("out = [" + ", ".join(str(x) for x in drained) + "]",
                           color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_out)
            new_out.to_corner(DR)
            self.play(cones[i].animate.set_fill(ACCENT, opacity=1.0), run_time=0.18)
            self.play(FadeOut(cones[i], shift=UP * 0.5), FadeOut(cone_labels[i]),
                      Transform(out_text, new_out), run_time=0.4)

        self.play(hl.animate.move_to(code.code_lines[5]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(edges), FadeOut(out_text))

        # Act 3 -- key property
        insight = Text("Key property: the heap root is always the minimum -- each poll is O(log n)",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1,2,5,8,9]  --  O(n log n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A4_heapSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
        )
        test_replay(self, _cap, test_code="""@Test void A4_heapSort() {
    var out = Algorithms.heapSort(java.util.List.of(5, 2, 8, 1, 9));
    Logger.getLogger("dsa.replay").info(
        "REPLAY: method=heapSort input=[5, 2, 8, 1, 9]"
        + " target=0 output=" + out.toString());
    assertEquals(java.util.List.of(1, 2, 5, 8, 9), out);
}""")
        self.play(FadeOut(axes), FadeOut(title), FadeOut(result))
        complexity_v2(
            self,
            time_from=r"O(n \log n)", time_to=r"O(n \log n)",
            space_from=r"O(1)", space_to=r"O(1)",
            why_time_from="heapify + n extract-max",
            why_time_to="each op log n over n items",
            why_space_from="in-place heap array",
            why_space_to="no extra storage",
            scale=0.55 * 1.15,
        )
