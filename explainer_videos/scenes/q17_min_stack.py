"""
Q17: MinStack -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java MinStack (real, verbatim).
Sample test: push(3); push(1); push(2); getMin()==1; pop(); getMin()==1
(AlgorithmsTest.Q17_minStack)
Additive shape: cylinder -- the stack container.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_cylinder_queue, make_cone_pointer

# REAL test sample values (AlgorithmsTest.java)
pushes = [3, 1, 2]
mins_after_push = [3, 1, 1]

CODE = """static class MinStack {
    private final Deque<int[]> d = new ArrayDeque<>();
    public void push(int v) { int min = d.isEmpty() ? v : Math.min(v, d.peek()[1]); d.push(new int[]{v, min}); }
    public void pop() { d.pop(); }
    public int top() { return d.peek()[0]; }
    public int getMin() { return d.peek()[1]; }
}"""


class Q17MinstackWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and animates a 3D walkthrough of the MinStack data structure, including its running minimums, constant-time operations, and test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Min Stack")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the stack as a row of cylinder containers
        cyls, labels = make_cylinder_queue(axes, pushes, spacing=1.0, height_scale=0.35)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cyls], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "MinStack", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        pointer = make_cone_pointer(cyls[0].get_top() + UP * 0.5)
        self.play(FadeIn(pointer))

        min_tags = VGroup()
        for i, (v, m) in enumerate(zip(pushes, mins_after_push)):
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.2)
            tag = Text("min=" + str(m), color=GOOD).scale(0.28)
            tag.rotate(90 * DEGREES, axis=RIGHT)
            tag.next_to(cyls[i], UP, buff=0.25)
            min_tags.add(tag)
            self.play(pointer.animate.move_to(cyls[i].get_top() + UP * 0.5),
                      cyls[i].animate.set_fill(GOOD, opacity=0.95),
                      FadeIn(tag), run_time=0.5)
            self.wait(0.15)

        # getMin() -> 1
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        got = Text("getMin() = 1", color=GOOD).scale(0.45)
        self.add_fixed_in_frame_mobjects(got)
        got.to_edge(DOWN)
        self.play(Write(got))
        self.wait(0.6)

        # pop() -> min still 1 (pair popped with its own min)
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
        self.play(FadeOut(cyls[2]), FadeOut(labels[2]), FadeOut(min_tags[2]),
                  pointer.animate.move_to(cyls[1].get_top() + UP * 0.5), run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        after = Text("after pop(): getMin() = 1", color=GOOD).scale(0.45)
        self.add_fixed_in_frame_mobjects(after)
        after.to_edge(DOWN)
        self.play(Transform(got, after), run_time=0.6)
        self.wait(0.6)

        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(got))

        # Act 3 -- key property
        insight = Text("Each cell carries its own running min, so getMin() never rescans",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("push / pop / top / getMin  --  all O(1)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q17_minStack",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='push/getMin', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(1)", time_to=r"O(1)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="amortized", why_time_to="amortized", why_space_from="two stacks", why_space_to="two stacks", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cyls), FadeOut(labels), FadeOut(min_tags),
                  FadeOut(pointer), FadeOut(title), FadeOut(result))
