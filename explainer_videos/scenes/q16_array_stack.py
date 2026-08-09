"""
Q16: ArrayStack -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java ArrayStack (real, verbatim).
Sample test: new ArrayStack(3); push(1); push(2); top()==2; pop()==2; pop()==1
             (AlgorithmsTest.Q16_arrayStack)
Additive shape: make_cylinder_queue -- the backing slots read as containers you
push into and pop from.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_cylinder_queue, make_cone_pointer, CYL_COLOR

CAP = 3
pushes = [1, 2]

CODE = """public static class ArrayStack {
    private final int[] a; private int top = 0;
    public ArrayStack(int cap) { a = new int[cap]; }
    public void push(int v) { a[top++] = v; }
    public int pop() { return a[--top]; }
    public int top() { return a[top - 1]; }
    public boolean isEmpty() { return top == 0; }
}"""


class Q16ArraystackWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a 3D walkthrough of a fixed-capacity array-backed stack, including its core operations, complexity, and test result.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "ArrayStack: push / pop / top")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, CAP, 1], y_range=[0, 4, 1],
                          z_range=[-3, 3, 1], x_length=5, y_length=3.5, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Three empty capacity slots, drawn as cylinders (containers).
        slots, slot_labels = make_cylinder_queue(axes, [0, 0, 0], spacing=1.0,
                                                 radius=0.32, min_height=0.5)
        for s in slots:
            s.set_fill(CYL_COLOR, opacity=0.28)
        slot_labels.set_opacity(0.0)

        top_ptr = make_cone_pointer(slots[0].get_top() + UP * 0.55, size=0.2, direction=DOWN)

        # Act 1 -- cold open: an empty stack of capacity 3
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in slots], lag_ratio=0.15))
        self.play(FadeIn(top_ptr))
        cap_tag = Text("new ArrayStack(3)   top = 0", color=WHITE).scale(0.42)
        self.add_fixed_in_frame_mobjects(cap_tag)
        cap_tag.to_edge(DOWN)
        self.play(Write(cap_tag))
        self.wait(0.5)
        self.play(FadeOut(cap_tag))

        # Act 2 -- walkthrough: push 1, push 2, top(), pop(), pop()
        label, code = code_panel(self, CODE, "ArrayStack", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        readout = Text("top = 0", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        def say(text, color=GOOD):
            """Display a status message at the bottom of the scene."""
            new_read = Text(text, color=color).scale(0.42)
            self.add_fixed_in_frame_mobjects(new_read)
            new_read.to_edge(DOWN)
            self.play(Transform(readout, new_read), run_time=0.3)

        value_labels = {}
        top = 0
        for v in pushes:
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
            vl = Text(str(v), color=WHITE).scale(0.34)
            vl.rotate(90 * DEGREES, axis=RIGHT)
            vl.next_to(slots[top], DOWN, buff=0.14)
            value_labels[top] = vl
            self.play(slots[top].animate.set_fill(GOOD, opacity=0.9), FadeIn(vl), run_time=0.45)
            top += 1
            if top < CAP:
                self.play(top_ptr.animate.move_to(slots[top].get_top() + UP * 0.55), run_time=0.3)
            say("push(%d)   top = %d" % (v, top))

        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        self.play(Indicate(slots[top - 1], color=ACCENT, scale_factor=1.2))
        say("top() = 2  (peek, top unchanged)", ACCENT)

        for _ in range(2):
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
            top -= 1
            popped = pushes[top]
            self.play(slots[top].animate.set_fill(CYL_COLOR, opacity=0.28),
                      FadeOut(value_labels[top]),
                      top_ptr.animate.move_to(slots[top].get_top() + UP * 0.55), run_time=0.45)
            say("pop() = %d   top = %d" % (popped, top))

        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.3)
        say("isEmpty() = true", ACCENT)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout))

        # Act 3 -- key property
        insight = Text("Key property: a single 'top' index turns a plain array into a stack -- "
                       "push and pop only ever touch one slot", color=WHITE).scale(0.33)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("push / pop / top / isEmpty  --  all O(1)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q16_arrayStack",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='push/pop', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(1)", time_to=r"O(1)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="amortized", why_time_to="amortized", why_space_from="array", why_space_to="dynamic array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(slots), FadeOut(slot_labels), FadeOut(top_ptr),
                  FadeOut(title), FadeOut(result))
