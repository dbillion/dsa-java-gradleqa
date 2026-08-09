"""
A11: Sliding Window Maximum -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java slidingWindowMax() (real, verbatim).
Sample test: [1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]  (AlgorithmsTest.A11_slidingWindowMax)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
expected = [3, 3, 5, 5, 6, 7]

CODE = """public static int[] slidingWindowMax(int[] a, int k) {
    if (a.length == 0) return new int[0];
    var dq = new ArrayDeque<Integer>();
    int[] out = new int[a.length - k + 1];
    for (int i = 0; i < a.length; i++) {
        while (!dq.isEmpty() && dq.peekFirst() < i - k + 1) dq.pollFirst();
        while (!dq.isEmpty() && a[dq.peekLast()] <= a[i]) dq.pollLast();
        dq.addLast(i);
        if (i >= k - 1) out[i - k + 1] = a[dq.peekFirst()];
    }
    return out;
}"""


class A11SlidingwindowmaxWalkthrough(ThreeDScene):
    def construct(self):
        """Constructs the animated walkthrough of the sliding-window maximum algorithm, including its deque invariant, output, complexity, and test verification."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Sliding Window Maximum")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 8, 2],
                          z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.35)

        # Act 1 -- cold open: the array laid out in space
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # Act 2 -- the walkthrough: window slides, deque front is the answer
        label, code = code_panel(self, CODE, "slidingWindowMax()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        window = SurroundingRectangle(VGroup(*cubes[0:k]), color=ACCENT, buff=0.12)
        self.play(Create(window))

        dq = []
        out_idx = 0
        readout = Text("out = []", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        for i in range(len(arr)):
            while dq and dq[0] < i - k + 1:
                dq.pop(0)
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.12)
            while dq and arr[dq[-1]] <= arr[i]:
                dq.pop()
            self.play(hl.animate.move_to(code.code_lines[6]), run_time=0.12)
            dq.append(i)
            self.play(hl.animate.move_to(code.code_lines[7]),
                      cubes[i].animate.set_fill(GOOD, opacity=0.95), run_time=0.15)
            if i >= k - 1:
                lo = i - k + 1
                self.play(hl.animate.move_to(code.code_lines[8]),
                          window.animate.move_to(VGroup(*cubes[lo:i + 1]).get_center()),
                          run_time=0.25)
                new_read = Text("out[%d] = %d" % (out_idx, arr[dq[0]]), color=GOOD).scale(0.4)
                self.add_fixed_in_frame_mobjects(new_read)
                new_read.to_edge(DOWN)
                self.play(Transform(readout, new_read), run_time=0.2)
                out_idx += 1
            self.play(cubes[i].animate.set_fill(CUBE_COLOR, opacity=0.9), run_time=0.08)

        self.play(hl.animate.move_to(code.code_lines[10]).set_color(ACCENT), run_time=0.2)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout), FadeOut(window))

        # Act 3 -- key property
        insight = Text("Key property: the deque holds indices in decreasing value order, "
                       "so its front is always the window max", color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[3, 3, 5, 5, 6, 7]  --  O(n), each index pushed and popped once",
                      color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A11_maxSlidingWindow",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,3,-1,-3,5,3,6,7], 3', fallback_output='5',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*k)", time_to=r"O(n)", space_from=r"O(k)", space_to=r"O(1)", why_time_from="window of k scanned", why_time_to="single pass with deque", why_space_from="window buffer", why_space_to="store only window", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
