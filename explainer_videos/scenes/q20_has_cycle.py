"""
Q20: Linked List Cycle (Floyd's tortoise & hare) -- single-path walkthrough
(manim-dsa-single-path skill, 4 acts). Torus metaphor: the cycle IS a ring.
Source: dsa-java-gradleqa/Algorithms.java hasCycle() (real, verbatim).
Sample test: a=1 -> 2 -> back to a  => true  (AlgorithmsTest.Q20_hasCycle)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        fixed_title, code_panel, make_highlight)
from shapes3d import make_ring, make_cone_pointer, RING_COLOR

# a.next = 2, a.next.next = a  -> two nodes forming a closed cycle
cycle_values = [1, 2]
STEPS = 3

CODE = """public static boolean hasCycle(ListNode head) {
    var slow = head; var fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next; fast = fast.next.next;
        if (slow == fast) return true;
    }
    return false;
}"""


class Q20HascycleWalkthrough(ThreeDScene):
    def construct(self):
        """Animate a 3D walkthrough of Floyd’s tortoise-and-hare algorithm for detecting a linked-list cycle.
        
        Displays a cyclic list, moves slow and fast pointers around the ring, highlights their meeting point, and presents the verified result with time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Linked List Cycle  (Floyd's tortoise & hare)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                           z_range=[-3, 3, 1], x_length=6, y_length=6, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: the list closes into a ring
        ring, nodes, node_labels = make_ring(axes, cycle_values, ring_radius=1.5)
        self.play(Create(axes), run_time=0.8)
        self.play(FadeIn(ring), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(nd) for nd in nodes], lag_ratio=0.2))
        self.play(*[FadeIn(l) for l in node_labels])
        self.wait(0.3)

        # ACT 2 -- walkthrough: slow and fast pointers travel the ring
        label, code = code_panel(self, CODE, "hasCycle()", GOOD, scale=0.5)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        n = len(cycle_values)
        slow_ptr = make_cone_pointer(nodes[0].get_center() + OUT * 0.5, color=GOOD)
        fast_ptr = make_cone_pointer(nodes[0].get_center() + OUT * 0.9, color=ACCENT)
        self.play(FadeIn(slow_ptr), FadeIn(fast_ptr))

        slow_tag = Text("slow", color=GOOD).scale(0.35)
        fast_tag = Text("fast", color=ACCENT).scale(0.35)
        self.add_fixed_in_frame_mobjects(slow_tag, fast_tag)
        slow_tag.to_corner(DR).shift(UP * 0.5)
        fast_tag.to_corner(DR)
        self.play(FadeIn(slow_tag), FadeIn(fast_tag))

        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
        slow_i, fast_i = 0, 0
        for _ in range(STEPS):
            slow_i = (slow_i + 1) % n
            fast_i = (fast_i + 2) % n
            self.play(hl.animate.move_to(code.code_lines[3]),
                       slow_ptr.animate.move_to(nodes[slow_i].get_center() + OUT * 0.5),
                       fast_ptr.animate.move_to(nodes[fast_i].get_center() + OUT * 0.9),
                       run_time=0.6)
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.25)
            if slow_i == fast_i:
                self.play(nodes[slow_i].animate.set_color(GOOD),
                           hl.animate.set_color(ACCENT), run_time=0.5)
                break

        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(slow_tag), FadeOut(fast_tag))

        # ACT 3 -- key property
        insight = Text("Key property: on a closed loop the fast pointer laps the slow one -- they must meet",
                        color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text("hasCycle = true  --  O(n) time, O(1) space", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q20_hasCycle",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='list with cycle', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="two pointers", why_time_to="Floyd", why_space_from="two refs", why_space_to="two refs", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(ring), FadeOut(nodes), FadeOut(node_labels),
                   FadeOut(slow_ptr), FadeOut(fast_ptr), FadeOut(title), FadeOut(result))
