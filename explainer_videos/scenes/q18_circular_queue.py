"""
Q18: Circular Queue -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java CircularQueue (real, verbatim).
Sample test: cap=3; enqueue(1); enqueue(2); dequeue()==1; dequeue()==2; isEmpty()
(AlgorithmsTest.Q18_circularQueue)
Additive shape: torus (make_ring) -- the circular buffer.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_ring, make_cone_pointer

# REAL test sample values (AlgorithmsTest.java)
CAP = 3
slots = ["_", "_", "_"]
enqueues = [1, 2]

CODE = """static class CircularQueue {
    private final int[] buf; private int head = 0, tail = 0, size = 0;
    public CircularQueue(int cap) { buf = new int[cap]; }
    public boolean enqueue(int v) {
        if (size == buf.length) return false;
        buf[tail] = v; tail = (tail + 1) % buf.length; size++; return true;
    }
    public Integer dequeue() {
        if (size == 0) return null;
        int v = buf[head]; head = (head + 1) % buf.length; size--; return v;
    }
    public boolean isEmpty() { return size == 0; }
}"""


class Q18CircularqueueWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize circular queue operations, pointer wraparound, and their complexity.
        
        The scene demonstrates enqueue and dequeue behavior on a fixed-capacity circular
        buffer, including the empty state and constant-time operations. It also displays
        the corresponding Java implementation and replays the associated JUnit test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Circular Queue")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the buffer is a ring, not a line
        ring, nodes, labels = make_ring(axes, slots, ring_radius=1.6)
        self.play(Create(ring), run_time=1)
        self.play(LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.2))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.2))
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "CircularQueue", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        head_p = make_cone_pointer(nodes[0].get_center() + OUT * 0.6, color=ACCENT)
        tail_p = make_cone_pointer(nodes[0].get_center() + OUT * 1.0, color=GOOD)
        head_lbl = Text("head", color=ACCENT).scale(0.3)
        tail_lbl = Text("tail", color=GOOD).scale(0.3)
        self.add_fixed_in_frame_mobjects(head_lbl, tail_lbl)
        head_lbl.to_corner(DR).shift(UP * 0.5)
        tail_lbl.to_corner(DR)
        self.play(FadeIn(head_p), FadeIn(tail_p), FadeIn(head_lbl), FadeIn(tail_lbl))

        # enqueue(1), enqueue(2)
        tail_idx = 0
        stored = VGroup()
        for v in enqueues:
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.25)
            val = Text(str(v), color=GOOD).scale(0.34)
            val.rotate(90 * DEGREES, axis=RIGHT)
            val.move_to(nodes[tail_idx].get_center() + OUT * 0.3)
            stored.add(val)
            self.play(FadeOut(labels[tail_idx]), FadeIn(val),
                      nodes[tail_idx].animate.set_fill(GOOD, opacity=0.95), run_time=0.45)
            tail_idx = (tail_idx + 1) % CAP
            self.play(tail_p.animate.move_to(nodes[tail_idx].get_center() + OUT * 1.0), run_time=0.4)

        # dequeue() -> 1, dequeue() -> 2
        head_idx = 0
        out_text = Text("dequeue -> ", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(out_text)
        out_text.to_edge(DOWN)
        self.play(Write(out_text))
        for v in enqueues:
            self.play(hl.animate.move_to(code.code_lines[9]), run_time=0.25)
            self.play(FadeOut(stored[head_idx]),
                      nodes[head_idx].animate.set_fill(ACCENT, opacity=0.6), run_time=0.4)
            new_out = Text("dequeue -> " + str(v), color=ACCENT).scale(0.45)
            self.add_fixed_in_frame_mobjects(new_out)
            new_out.to_edge(DOWN)
            self.play(Transform(out_text, new_out), run_time=0.4)
            head_idx = (head_idx + 1) % CAP
            self.play(head_p.animate.move_to(nodes[head_idx].get_center() + OUT * 0.6), run_time=0.4)

        self.play(hl.animate.move_to(code.code_lines[11]), run_time=0.3)
        self.wait(0.5)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(out_text),
                  FadeOut(head_lbl), FadeOut(tail_lbl))

        # Act 3 -- key property
        insight = Text("head and tail wrap with % capacity -- no shifting, no reallocation",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("isEmpty() = true  --  enqueue/dequeue O(1)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q18_circularQueue",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='enq/deq', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(1)", time_to=r"O(1)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="amortized", why_time_to="amortized", why_space_from="ring buffer", why_space_to="ring buffer", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(ring), FadeOut(nodes), FadeOut(labels),
                  FadeOut(head_p), FadeOut(tail_p), FadeOut(title), FadeOut(result))
