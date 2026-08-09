"""
Shared style + helpers for the dsa-java-gradleqa brute-vs-optimized explainer
videos, built on the manim-dsa-storytelling skill (5-act structure, real code
panels with synced highlight, particle sweeps, complexity-graph payoff).

Import this from every scene file to keep the ten videos visually consistent
(same palette, same camera language, same code-panel + particle idioms).
"""
from manim import *
import re
import subprocess
import os

DARK_BG = "#0e0f12"
CUBE_COLOR = "#3a3f4b"
ACCENT = "#f2a154"   # brute-force accent
GOOD = "#5ad1a6"     # optimized accent
PANEL_BG = "#17181c"

# v2 additions: pinned sans + larger default sizes (legibility rules)
FONT = "TeXGyreHeros-Bold"
TITLE_SIZE = 0.9
LABEL_SIZE = 0.55
EXPECTED_SIZE = 0.85

SCENE_SHIFT = RIGHT * 3.0


def make_cube_row(axes, values, height_scale=0.25, min_height=0.25, label_fn=str):
    """
    Create a row of vertically scaled cubes representing numeric values.
    
    Parameters:
        axes: Coordinate axes used to position the cubes.
        values: Values represented by the cubes.
        height_scale: Factor applied to each value's absolute magnitude.
        min_height: Minimum height assigned to each cube.
        label_fn: Function that converts each value into its label text.
    
    Returns:
        tuple: A pair containing the cube group and corresponding label group.
    """
    cubes = VGroup()
    labels = VGroup()
    for i, v in enumerate(values):
        h = max(abs(v) * height_scale, min_height)
        c = Cube(side_length=0.5, fill_color=CUBE_COLOR, fill_opacity=0.9, stroke_color=WHITE)
        c.stretch_to_fit_height(h)
        c.move_to(axes.c2p(i + 0.5, 0, 0))
        c.shift(UP * h / 2)
        lbl = Text(label_fn(v), color=WHITE).scale(0.32)
        lbl.rotate(90 * DEGREES, axis=RIGHT)
        lbl.next_to(c, DOWN, buff=0.12)
        cubes.add(c)
        labels.add(lbl)
    return cubes, labels


def fixed_title(scene, text, color=WHITE, scale=0.6, edge=UP):
    """
    Create a camera-fixed title positioned along a selected edge.
    
    Parameters:
        scene: The scene to which the title is added.
        text (str): The title text to display.
        color: The title's text color.
        scale (float): The title's scale factor.
        edge: The edge where the title is positioned.
    
    Returns:
        Text: The configured title object.
    """
    t = Text(text, color=color).scale(scale)
    scene.add_fixed_in_frame_mobjects(t)
    t.to_edge(edge)
    return t


def code_panel(scene, code_str, label_text, label_color, scale=0.65, y_shift=-0.3):
    """
    Create a fixed-in-frame Java code panel with a colored corner label.
    
    Parameters:
        scene: Scene to which the label and code panel are added.
        code_str (str): Java source code to display.
        label_text (str): Text shown in the corner label.
        label_color: Color applied to the corner label.
        scale (float): Scale factor applied to the code panel.
        y_shift (float): Vertical offset applied to the code panel.
    
    Returns:
        tuple: The corner label and code panel.
    """
    label = Text(label_text, color=label_color, font=FONT, weight=BOLD).scale(0.55)
    scene.add_fixed_in_frame_mobjects(label)
    label.to_corner(UL).shift(DOWN * 0.7)

    code = Code(code_string=code_str, language="java", formatter_style="native",
                background="window", add_line_numbers=True,
                paragraph_config={"font_size": 20})
    scene.add_fixed_in_frame_mobjects(code)
    code.scale(scale).to_edge(LEFT, buff=0.3).shift(UP * y_shift)
    return label, code


def make_highlight(scene, code, line_idx, color):
    """
    Highlights a selected line of code with a fixed-in-frame rectangle.
    
    Parameters:
        scene: The scene containing the code panel.
        code: The code object whose line should be highlighted.
        line_idx (int): Zero-based index of the line to highlight.
        color: The rectangle's outline color.
    
    Returns:
        The fixed-in-frame highlight rectangle.
    """
    hl = SurroundingRectangle(code.code_lines[line_idx], color=color, buff=0.05)
    scene.add_fixed_in_frame_mobjects(hl)
    return hl


def test_panel(scene, test_code, expected_text, label="Verified by test (JUnit)"):
    """Display JUnit test code with a prominent expected output label and value.
    
    Parameters:
    	scene: Scene to which the fixed-frame objects are added.
    	test_code: Java test source code to display.
    	expected_text: Expected test output to display prominently.
    	label: Verification label shown with the test panel.
    
    Returns:
    	A tuple containing the verification label, code display, output label, and expected output text.
    """
    label = Text(label, color=GOOD).scale(0.5)
    scene.add_fixed_in_frame_mobjects(label)
    label.to_corner(UL).shift(DOWN * 0.7)
    code = Code(code_string=test_code, language="java", formatter_style="native",
                background="window", add_line_numbers=True,
                paragraph_config={"font_size": 18})
    scene.add_fixed_in_frame_mobjects(code)
    code.scale(0.46).to_edge(LEFT, buff=0.3).shift(UP * 0.2)
    # expected output: BIG and centered so it's clearly visible
    out = Text("✓ Expected output:", color=WHITE).scale(0.6)
    scene.add_fixed_in_frame_mobjects(out)
    out.to_edge(DOWN, buff=1.1)
    val = Text(expected_text, color=GOOD, weight=BOLD).scale(0.95)
    scene.add_fixed_in_frame_mobjects(val)
    val.next_to(out, DOWN, buff=0.2)
    return label, code, out, val


def complexity_payoff(scene, bf_fn, opt_fn, bf_tag_text, opt_tag_text,
                       x_range=(0, 10, 2), y_range=(0, 100, 20)):
    """
                       Display a two-dimensional comparison of brute-force and optimized complexity functions.
                       
                       Parameters:
                       	scene: Manim scene used to render the graph.
                       	bf_fn (callable): Brute-force complexity function plotted in the accent color.
                       	opt_fn (callable): Optimized complexity function plotted in the optimized color.
                       	bf_tag_text (str): Label for the brute-force curve.
                       	opt_tag_text (str): Label for the optimized curve.
                       	x_range (tuple): Graph x-axis range as (minimum, maximum, step).
                       	y_range (tuple): Graph y-axis range as (minimum, maximum, step).
                       """
    graph_axes = Axes(x_range=list(x_range), y_range=list(y_range),
                       x_length=7, y_length=4,
                       axis_config={"color": WHITE}).to_edge(DOWN, buff=0.8)
    x_label = graph_axes.get_x_axis_label("n").scale(0.6)
    y_label = graph_axes.get_y_axis_label("work").scale(0.6)

    bf_curve = graph_axes.plot(bf_fn, x_range=[x_range[0], x_range[1]], color=ACCENT)
    opt_curve = graph_axes.plot(opt_fn, x_range=[x_range[0], x_range[1]], color=GOOD)

    bf_tag = Text(bf_tag_text, color=ACCENT).scale(0.4).next_to(bf_curve, UR, buff=0.1)
    opt_tag = Text(opt_tag_text, color=GOOD).scale(0.4).next_to(opt_curve.get_end(), UP, buff=0.15)

    scene.play(Create(graph_axes), Write(x_label), Write(y_label))
    scene.play(Create(bf_curve), Write(bf_tag), run_time=1.2)
    scene.play(Create(opt_curve), Write(opt_tag), run_time=1.2)
    # held 2-colour legend so BOTH curves stay visible at the end, clearly
    # distinguished by colour (orange = manual/brute, green = optimized)
    legend = VGroup(
        Line(LEFT, RIGHT, color=ACCENT, stroke_width=6),
        Text(bf_tag_text, color=ACCENT, font=FONT).scale(0.4),
        Line(LEFT, RIGHT, color=GOOD, stroke_width=6),
        Text(opt_tag_text, color=GOOD, font=FONT).scale(0.4),
    ).arrange(DOWN, buff=0.15)
    scene.add_fixed_in_frame_mobjects(legend)
    legend.to_corner(UR).shift(DOWN * 0.5 + LEFT * 0.3)
    scene.play(FadeIn(legend), run_time=0.5)
    scene.wait(1.6)


# ============================ v2 additions (merged from dsa-style-v2 prototype) ============================
# ADDITIVE: existing helpers above unchanged, so all 83 scenes keep working.
# Scenes opt into v2 by calling these.

def subtitle(scene, text, color=WHITE, scale=LABEL_SIZE, edge=None):
    """
    Create a fixed-in-frame subtitle with the specified styling and position.
    
    Parameters:
    	scene (Scene): Scene to which the subtitle is added.
    	text (str): Subtitle text to display.
    	color: Text color.
    	scale (float): Subtitle scale.
    	edge: Optional position for the subtitle.
    
    Returns:
    	Text: The created subtitle.
    """
    t = Text(text, color=color, font=FONT, weight=BOLD).scale(scale)
    scene.add_fixed_in_frame_mobjects(t)
    if edge is not None:
        t.move_to(edge)
    return t


def complexity_v2(scene, time_from, time_to, space_from, space_to,
                 why_time_from="", why_time_to="", why_space_from="",
                 why_space_to="", time_color=ACCENT, opt_color=GOOD, scale=None):
    """
                 Display before-and-after time and space complexity comparisons with visual indicators.
                 
                 Parameters:
                 	scene: Manim scene used to display and animate the comparison.
                 	time_from: Initial time-complexity expression.
                 	time_to: Final time-complexity expression.
                 	space_from: Initial space-complexity expression.
                 	space_to: Final space-complexity expression.
                 	why_time_from: Optional explanation for the initial time complexity.
                 	why_time_to: Optional explanation for the final time complexity.
                 	why_space_from: Optional explanation for the initial space complexity.
                 	why_space_to: Optional explanation for the final space complexity.
                 	time_color: Color for the initial complexity expressions and indicators.
                 	opt_color: Color for the final complexity expressions and indicators.
                 	scale: Optional base scale for displayed text.
                 
                 Returns:
                 	tuple: The initial and final time and space expressions, followed by their visual indicators.
                 """
                 scale = scale or LABEL_SIZE
    # force a flat, viewer-facing plane so payoff text never tilts in 3D
    try:
        scene.move_camera(phi=0, theta=-90 * DEGREES, frame_center=ORIGIN, run_time=0.4)
    except Exception:
        pass
    SYM = scale * 1.2
    WHY = scale * 0.85
    LANE_GAP = 2.0
    t_pos = UP * 2.6
    t_from = MathTex(time_from, color=time_color).scale(SYM).move_to(t_pos)
    t_to = MathTex(time_to, color=opt_color).scale(SYM).move_to(t_pos)
    t_label = Text("Time", color=WHITE, font=FONT, weight=BOLD).scale(WHY)
    t_label.next_to(t_from, LEFT, buff=0.4)
    scene.add_fixed_in_frame_mobjects(t_from, t_label)
    scene.play(Write(t_label), Write(t_from), run_time=0.6)
    if why_time_from:
        tw = Text(why_time_from, color=GREY, font=FONT).scale(WHY)
        scene.add_fixed_in_frame_mobjects(tw)
        tw.next_to(t_from, DOWN, buff=0.35)
        scene.add(tw)
    t_vol = Rectangle(width=0.7, height=2.2, color=time_color,
                      fill_opacity=0.22, stroke_color=time_color)
    scene.add_fixed_in_frame_mobjects(t_vol)
    t_vol.next_to(t_from, RIGHT, buff=0.5)
    scene.play(FadeIn(t_vol), run_time=0.4)
    s_pos = UP * 2.6 + DOWN * LANE_GAP
    s_from = MathTex(space_from, color=time_color).scale(SYM).move_to(s_pos)
    s_to = MathTex(space_to, color=opt_color).scale(SYM).move_to(s_pos)
    s_label = Text("Space", color=WHITE, font=FONT, weight=BOLD).scale(WHY)
    s_label.next_to(s_from, LEFT, buff=0.4)
    scene.add_fixed_in_frame_mobjects(s_from, s_label)
    scene.play(Write(s_label), Write(s_from), run_time=0.6)
    if why_space_from:
        sw = Text(why_space_from, color=GREY, font=FONT).scale(WHY)
        scene.add_fixed_in_frame_mobjects(sw)
        sw.next_to(s_from, DOWN, buff=0.35)
        scene.add(sw)
    s_vol = Rectangle(width=0.7, height=0.4, color=time_color,
                      fill_opacity=0.22, stroke_color=time_color)
    scene.add_fixed_in_frame_mobjects(s_vol)
    s_vol.next_to(s_from, RIGHT, buff=0.5)
    scene.play(FadeIn(s_vol), run_time=0.4)
    scene.wait(0.6)
    scene.play(
        TransformMatchingTex(t_from, t_to),
        t_vol.animate.set_height(0.4).set_color(opt_color),
        TransformMatchingTex(s_from, s_to),
        s_vol.animate.set_height(1.4).set_color(opt_color),
        run_time=1.4, rate_func=smooth,
    )
    if why_time_to:
        tw2 = Text(why_time_to, color=GREY, font=FONT).scale(WHY)
        scene.add_fixed_in_frame_mobjects(tw2)
        tw2.next_to(t_to, DOWN, buff=0.35)
        scene.play(FadeIn(tw2), run_time=0.4)
    if why_space_to:
        sw2 = Text(why_space_to, color=GREY, font=FONT).scale(WHY)
        scene.add_fixed_in_frame_mobjects(sw2)
        sw2.next_to(s_to, DOWN, buff=0.35)
        scene.play(FadeIn(sw2), run_time=0.4)
    scene.wait(1.2)
    return (t_from, t_to, s_from, s_to, t_vol, s_vol)


def run_test_and_capture(test_class, test_method, repo_dir, java_home=None,
                         gradle_task="test", fallback_input=None,
                         fallback_output=None, fallback_target="0"):
    """
                         Run a specific Gradle test and capture its replay data or fallback values.
                         
                         Parameters:
                         	test_class (str): Fully qualified JUnit test class name.
                         	test_method (str): Name of the test method to execute.
                         	repo_dir (str): Repository directory in which to run Gradle.
                         	java_home (str, optional): Java installation path to use for the test.
                         	gradle_task (str): Gradle task used to execute the test.
                         	fallback_input: Input value to use when the test output contains no replay data.
                         	fallback_output: Output value to use when the test output contains no replay data.
                         	fallback_target (str): Target value to use with the fallback data.
                         
                         Returns:
                         	dict: Captured method, input, target, output, and a boolean indicating whether the test passed.
                         
                         Raises:
                         	RuntimeError: If no replay data is emitted and fallback input or output is missing.
                         """
    env = dict(os.environ)
    if java_home:
        env["JAVA_HOME"] = java_home
    cmd = ["./gradlew", gradle_task, "--tests",
           f"{test_class}.{test_method}", "--info", "--rerun-tasks"]
    proc = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True,
                          env=env, timeout=600)
    out = proc.stdout + proc.stderr
    passed = ("BUILD SUCCESSFUL" in out) and ("BUILD FAILED" not in out)
    m = re.search(
        r"REPLAY:\s*method=(\w+)\s*input=(\[[^\]]*\])\s*target=(\S+)\s*output=(\[[^\]]*\])",
        out,
    )
    if m:
        return {"method": m.group(1), "input": m.group(2),
                "target": m.group(3), "output": m.group(4), "passed": passed}
    if fallback_input is not None and fallback_output is not None:
        meth = test_method[0].lower() + test_method[1:] if test_method[:1].isupper() else test_method
        return {"method": meth, "input": fallback_input,
                "target": fallback_target, "output": fallback_output, "passed": passed}
    raise RuntimeError(
        f"No REPLAY line and no fallback for {test_class}.{test_method}: {out[-800:]}"
    )
def test_replay(scene, capture, label="Verified by real @Test (JUnit)",
                scale=None, test_code=None):
    """
                Animate a captured test invocation, its output, and pass/fail status, optionally displaying the test source.
                
                Parameters:
                    scene: Manim scene used for the animation.
                    capture (dict): Captured test data containing `method`, `input`, `target`, `output`, and `passed`.
                    label (str): Heading displayed above the test result.
                    scale (float or None): Scale applied to the displayed result.
                    test_code (str or None): Optional Java test source to display.
                
                Returns:
                    tuple: The title, method invocation, output, and status text objects created for the result.
                """
    scale = scale or LABEL_SIZE
    # force a flat, viewer-facing plane so payoff text/code never tilts in 3D
    try:
        scene.move_camera(phi=0, theta=-90 * DEGREES, frame_center=ORIGIN, run_time=0.4)
    except Exception:
        pass
    # --- synthesize a static test-source snippet if none was passed ---
    if test_code is None:
        _m = capture.get("method", "test")
        _inp = capture.get("input", "")
        _tgt = capture.get("target", "0")
        _out = capture.get("output", "")
        test_code = (
            "@Test\n"
            f"void {_m}() {{\n"
            f"    var r = Algorithms.{_m}({_inp});   // target={_tgt}\n"
            f"    assertEquals({_out}, r);           // -> {_out}\n"
            "}"
        )
    created = []
    # --- static test source (if provided) ---
    if test_code:
        tlabel = Text("Source under test", color=GOOD, font=FONT,
                      weight=BOLD).scale(scale * 0.7)
        scene.add_fixed_in_frame_mobjects(tlabel)
        tlabel.to_edge(UP).shift(DOWN * 0.4)
        tcode = Code(code_string=test_code, language="java",
                     formatter_style="native", background="window",
                     add_line_numbers=True,
                     paragraph_config={"font_size": 18})
        scene.add_fixed_in_frame_mobjects(tcode)
        tcode.scale(0.5).to_edge(LEFT, buff=0.3).shift(UP * 0.1)
        scene.play(FadeIn(tlabel), FadeIn(tcode), run_time=0.5)
        created += [tlabel, tcode]
    # --- dynamic captured result ---
    title = Text(label, color=GOOD, font=FONT, weight=BOLD).scale(scale * 0.9)
    scene.add_fixed_in_frame_mobjects(title)
    title.to_edge(UP).shift(DOWN * (1.4 if test_code else 0.6))
    method = Text(f"{capture['method']}({capture['input']}, {capture['target']})",
                  color=WHITE, font=FONT).scale(scale * 0.85)
    scene.add_fixed_in_frame_mobjects(method)
    method.next_to(title, DOWN, buff=0.2)
    result = Text(f"-> {capture['output']}", color=YELLOW, font=FONT,
                  weight=BOLD).scale(scale * 1.1)
    scene.add_fixed_in_frame_mobjects(result)
    result.next_to(method, DOWN, buff=0.2)
    check = Text("✓ PASSED" if capture["passed"] else "✗ FAILED",
                 color=GOOD if capture["passed"] else RED,
                 font=FONT, weight=BOLD).scale(scale * 0.9)
    scene.add_fixed_in_frame_mobjects(check)
    check.next_to(result, DOWN, buff=0.2)
    scene.play(FadeIn(title), FadeIn(method), run_time=0.6)
    scene.play(Write(result), run_time=0.8)
    scene.play(FadeIn(check), run_time=0.4)
    scene.wait(1.0)
    # clean handoff: fade everything this helper created
    scene.play(*[FadeOut(m) for m in [title, method, result, check] + created],
               run_time=0.5)
    return title, method, result, check
