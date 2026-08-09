"""
Q19: MaxStack -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java MaxStack (real, verbatim).
Sample test: push(1); push(3); push(2); getMax()==3; pop(); top()==3; getMax()==3
(AlgorithmsTest.Q19_maxStack)
Additive shape: cylinder -- the stack container.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_cylinder_queue, make_cone_pointer

# REAL test sample values (AlgorithmsTest.java)
pushes = [1, 3, 2]
maxes_after_push = [1, 3, 3]

CODE = """static class MaxStack {
    private final Deque<int[]> d = new ArrayDeque<>();
    public void push(int v) { int mx = d.isEmpty() ? v : Math.max(v, d.peek()[1]); d.push(new int[]{v, mx}); }
    public void pop() { d.pop(); }
    public int top() { return d.peek()[0]; }
    public int getMax() { return d.peek()[1]; }
}"""


class Q19MaxstackWalkthrough(ThreeDScene):
    def construct(self):
        """Create a 3D walkthrough animation of the Java MaxStack implementation, including its operations, tracked maxima, test result, and complexity."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Max Stack")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open
        cyls, labels = make_cylinder_queue(axes, pushes, spacing=1.0, height_scale=0.35)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cyls], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "MaxStack", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        pointer = make_cone_pointer(cyls[0].get_top() + UP * 0.5)
        self.play(FadeIn(pointer))

        max_tags = VGroup()
        for i, (v, m) in enumerate(zip(pushes, maxes_after_push)):
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.2)
            tag = Text("max=" + str(m), color=GOOD).scale(0.28)
            tag.rotate(90 * DEGREES, axis=RIGHT)
            tag.next_to(cyls[i], UP, buff=0.25)
            max_tags.add(tag)
            self.play(pointer.animate.move_to(cyls[i].get_top() + UP * 0.5),
                      cyls[i].animate.set_fill(GOOD, opacity=0.95),
                      FadeIn(tag), run_time=0.5)
            self.wait(0.15)

        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        got = Text("getMax() = 3", color=GOOD).scale(0.45)
        self.add_fixed_in_frame_mobjects(got)
        got.to_edge(DOWN)
        self.play(Write(got))
        self.wait(0.6)

        # pop() -> top()==3, getMax()==3
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
        self.play(FadeOut(cyls[2]), FadeOut(labels[2]), FadeOut(max_tags[2]),
                  pointer.animate.move_to(cyls[1].get_top() + UP * 0.5), run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        after = Text("after pop(): top() = 3, getMax() = 3", color=GOOD).scale(0.45)
        self.add_fixed_in_frame_mobjects(after)
        after.to_edge(DOWN)
        self.play(Transform(got, after), run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        self.wait(0.6)

        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(got))

        # Act 3 -- key property
        insight = Text("Pairing each value with the max below it makes getMax() a single peek",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("push / pop / top / getMax  --  all O(1)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q19_maxStack",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='push/getMax', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(1)", time_to=r"O(1)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="amortized", why_time_to="amortized", why_space_from="stack+max", why_space_to="stack+max", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cyls), FadeOut(labels), FadeOut(max_tags),
                  FadeOut(pointer), FadeOut(title), FadeOut(result))
