"""
Q20: Queue With Two Stacks -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java QueueWithStacks (real, verbatim).
Sample test: enqueue(1); enqueue(2); dequeue()==1; dequeue()==2
(AlgorithmsTest.Q20_queueWithStacks)
Additive shape: cylinder (make_cylinder_queue) -- the two stacks as containers.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_cylinder_queue, make_cone_pointer

# REAL test sample values (AlgorithmsTest.java)
enqueues = [1, 2]
expected_dequeues = [1, 2]

CODE = """static class QueueWithStacks {
    private final Deque<Integer> in = new ArrayDeque<>(), out = new ArrayDeque<>();
    public void enqueue(int v) { in.push(v); }
    public Integer dequeue() {
        if (out.isEmpty()) while (!in.isEmpty()) out.push(in.pop());
        return out.isEmpty() ? null : out.pop();
    }
}"""


class Q20QueuewithstacksWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs a 3D walkthrough of a queue implemented with two stacks, including enqueue and dequeue operations, FIFO ordering, amortized complexity, and test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Queue With Two Stacks")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: 'in' stack fills, 'out' stack empty
        in_cyls, in_labels = make_cylinder_queue(axes, enqueues, spacing=1.0, height_scale=0.4)
        out_cyls, out_labels = make_cylinder_queue(axes, expected_dequeues, spacing=1.0, height_scale=0.4)
        out_cyls.shift(DOWN * 1.6)
        out_labels.shift(DOWN * 1.6)
        out_cyls.set_opacity(0.0)
        out_labels.set_opacity(0.0)

        in_tag = Text("in", color=GOOD).scale(0.4)
        out_tag = Text("out", color=ACCENT).scale(0.4)
        self.add_fixed_in_frame_mobjects(in_tag, out_tag)
        in_tag.to_corner(UR).shift(DOWN * 0.8)
        out_tag.to_corner(UR).shift(DOWN * 1.4)

        self.play(FadeIn(in_tag), FadeIn(out_tag))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in in_cyls], lag_ratio=0.2))
        self.play(LaggedStart(*[FadeIn(l) for l in in_labels], lag_ratio=0.2))
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "QueueWithStacks", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        pointer = make_cone_pointer(in_cyls[1].get_top() + UP * 0.5)
        self.play(FadeIn(pointer))
        self.wait(0.3)

        # first dequeue triggers the transfer: in -> out (order reverses)
        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        self.play(FadeOut(in_cyls), FadeOut(in_labels),
                  out_cyls.animate.set_opacity(0.9),
                  out_labels.animate.set_opacity(1.0),
                  pointer.animate.move_to(out_cyls[0].get_top() + UP * 0.5), run_time=0.9)
        self.wait(0.3)

        out_text = Text("dequeue -> ", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(out_text)
        out_text.to_edge(DOWN)
        self.play(Write(out_text))

        for i, v in enumerate(expected_dequeues):
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.25)
            self.play(pointer.animate.move_to(out_cyls[i].get_top() + UP * 0.5),
                      out_cyls[i].animate.set_fill(ACCENT, opacity=0.95), run_time=0.4)
            new_out = Text("dequeue -> " + str(v), color=ACCENT).scale(0.45)
            self.add_fixed_in_frame_mobjects(new_out)
            new_out.to_edge(DOWN)
            self.play(Transform(out_text, new_out), run_time=0.4)
            self.play(FadeOut(out_cyls[i]), FadeOut(out_labels[i]), run_time=0.3)

        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(out_text),
                  FadeOut(in_tag), FadeOut(out_tag))

        # Act 3 -- key property
        insight = Text("Pouring 'in' into 'out' reverses LIFO into FIFO -- each item moves once",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("amortized O(1) per enqueue / dequeue", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q20_queueWithStacks",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='enq/deq', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(1)*", time_to=r"O(1) amortized", space_from=r"O(n)", space_to=r"O(n)", why_time_from="amortized", why_time_to="amortized", why_space_from="two stacks", why_space_to="two stacks", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(out_cyls), FadeOut(out_labels),
                  FadeOut(pointer), FadeOut(title), FadeOut(result))
