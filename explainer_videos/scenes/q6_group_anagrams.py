"""
Q6: Group Anagrams -- single-path walkthrough (sorted-letters signature key).
Source: dsa-java-gradleqa/Algorithms.java groupAnagrams() (real, verbatim).
Sample test: ["eat","tea","tan","ate","nat","bat"] -> 3 groups
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
idx = list(range(len(words)))

CODE = """public static List<List<String>> groupAnagrams(String[] words) {
    return new ArrayList<>(Arrays.stream(words)
            .collect(Collectors.groupingBy(w -> w.chars().sorted()
                    .collect(StringBuilder::new, (sb, c) -> sb.append((char) c),
                             StringBuilder::append).toString()))
            .values());
}"""


class Q6GroupanagramsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a walkthrough of grouping anagrams by sorted-letter keys.
        
        The scene visualizes key generation, bucket assignment, grouped results,
        complexity, and verification with the corresponding JUnit test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Group Anagrams")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open
        axes = ThreeDAxes(x_range=[0, len(words), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, idx, height_scale=0.0,
                                       min_height=0.5, label_fn=lambda i: words[i])

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- walkthrough: build the sorted-letters key for each word
        label, code = code_panel(self, CODE, "groupAnagrams()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(cubes[0].get_top())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                            stroke_width=2, stroke_opacity=0.7)
        self.add(trail, marker)

        group_colors = [GOOD, ACCENT, "#7aa2f7"]
        buckets = {}
        for i, w in enumerate(words):
            key = "".join(sorted(w))
            if key not in buckets:
                buckets[key] = []
            buckets[key].append(i)
            color = group_colors[list(buckets.keys()).index(key) % len(group_colors)]

            key_txt = Text('key("' + w + '") = ' + key, color=color).scale(0.36)
            self.add_fixed_in_frame_mobjects(key_txt)
            key_txt.to_edge(DOWN)
            self.play(marker.animate.move_to(cubes[i].get_top()),
                       hl.animate.move_to(code.code_lines[2]),
                       FadeIn(key_txt), run_time=0.35)
            self.play(cubes[i].animate.set_color(color), FadeOut(key_txt), run_time=0.2)

        self.play(hl.animate.move_to(code.code_lines[5]).set_color(ACCENT), run_time=0.2)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(trail), FadeOut(marker))

        # group the cubes visually by bucket
        anims = []
        for gi, (key, members) in enumerate(buckets.items()):
            for pos, i in enumerate(members):
                anims.append(cubes[i].animate.move_to(
                    axes.c2p(pos + 0.5, 0, 0) + UP * 0.25 + OUT * (gi * 1.0 - 1.0)))
                anims.append(labels[i].animate.move_to(
                    axes.c2p(pos + 0.5, 0, 0) + DOWN * 0.15 + OUT * (gi * 1.0 - 1.0)))
        self.play(*anims, run_time=1.2)
        self.wait(0.3)

        # ACT 3 -- key property
        insight = Text("Key property: anagrams share one canonical form -- their sorted letters",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(str(len(buckets)) + " groups  --  O(n \u00b7 k log k)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q6_groupAnagrams",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='["eat","tea","tan","ate","nat","bat"]', fallback_output='3 groups',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*k)", time_to=r"O(n*k)", space_from=r"O(n*k)", space_to=r"O(n*k)", why_time_from="sort each word", why_time_to="hash by key", why_space_from="hash map", why_space_to="stores groups", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
