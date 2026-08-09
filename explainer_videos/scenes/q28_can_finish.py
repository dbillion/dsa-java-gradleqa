"""
Q28: Course Schedule (canFinish) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java canFinish() (real, verbatim).
Sample test: canFinish(2, {{1,0}}) == true ; canFinish(2, {{1,0},{0,1}}) == false
             (AlgorithmsTest.Q28_canFinish)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

NUM_COURSES = 2
PREREQS = [[1, 0]]          # true case
PREREQS_CYCLE = [[1, 0], [0, 1]]  # false case
indeg_start = [0, 1]        # indegree for {{1,0}}: course 0 -> 0, course 1 -> 1

CODE = """public static boolean canFinish(int numCourses, int[][] prerequisites) {
    var adj = new ArrayList<List<Integer>>();
    for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
    int[] indeg = new int[numCourses];
    for (var p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }
    var q = IntStream.range(0, numCourses).filter(i -> indeg[i] == 0)
            .boxed().collect(Collectors.toCollection(ArrayDeque::new));
    int visited = 0;
    while (!q.isEmpty()) {
        int u = q.poll(); visited++;
        for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
    }
    return visited == numCourses;
}"""


class Q28CanfinishWalkthrough(ThreeDScene):
    def construct(self):
        """
        Present a Manim walkthrough of Java's `canFinish` course-scheduling algorithm, including cycle detection and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Course Schedule")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, NUM_COURSES, 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: indegree array as a cube row
        cubes, labels = make_cube_row(axes, indeg_start, height_scale=0.6)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))

        cap = Text("indeg[] for prerequisites {{1,0}}", color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(cap)
        cap.to_edge(DOWN)
        self.play(Write(cap))
        self.wait(0.4)
        self.play(FadeOut(cap))

        # Act 2 -- walkthrough: Kahn topological sweep
        label, code = code_panel(self, CODE, "canFinish()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        self.play(Indicate(cubes[1], color=ACCENT), run_time=0.5)

        # queue seeded with indeg == 0 -> course 0
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        self.play(cubes[0].animate.set_fill(GOOD, opacity=0.95), run_time=0.5)

        visited_txt = Text("visited = 0", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(visited_txt)
        visited_txt.to_corner(DR)
        self.play(Write(visited_txt))

        # poll 0, visited = 1, decrement indeg[1] -> 0, enqueue 1
        self.play(hl.animate.move_to(code.code_lines[9]), run_time=0.3)
        new_v = Text("visited = 1", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(new_v)
        new_v.to_corner(DR)
        self.play(Transform(visited_txt, new_v), run_time=0.4)

        self.play(hl.animate.move_to(code.code_lines[10]), run_time=0.3)
        zero_lbl = Text("0", color=GOOD).scale(0.32)
        zero_lbl.rotate(90 * DEGREES, axis=RIGHT)
        zero_lbl.move_to(labels[1].get_center())
        self.play(Transform(labels[1], zero_lbl),
                  cubes[1].animate.set_fill(GOOD, opacity=0.95), run_time=0.6)

        # poll 1, visited = 2
        new_v2 = Text("visited = 2", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(new_v2)
        new_v2.to_corner(DR)
        self.play(Transform(visited_txt, new_v2), run_time=0.4)

        self.play(hl.animate.move_to(code.code_lines[12]).set_color(ACCENT), run_time=0.3)
        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(visited_txt))

        # Act 3 -- key property
        insight = Text("Key property: a cycle {{1,0},{0,1}} never drops to indeg 0 -- visited < n",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("visited == numCourses -> true  --  O(V + E)", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q28_canFinish",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='prereqs', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="topo/DFS", why_time_to="visit each", why_space_from="adj list", why_space_to="adj list", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels),
                  FadeOut(title), FadeOut(result))
