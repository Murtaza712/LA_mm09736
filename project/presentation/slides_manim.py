from manim import *
import numpy as np

# Limerse-inspired dark palette
BG_COLOR = "#000000"
PANEL_BG = "#0B1120"
PANEL_BORDER = "#1E293B"
CYAN = "#22D3EE"
AMBER = "#FACC15"
CORAL = "#F472B6"
EMERALD = "#22C55E"
SLATE = "#94A3B8"
TEXT_WHITE = "#F8FAFC"

FONT_SANS = "Noto Sans"
FONT_MONO = "DejaVu Sans Mono"


def make_header(title_text: str, subtitle_text: str, tag_text: str = "INTRO", tag_color: str = CYAN):
    tag_bg = RoundedRectangle(
        corner_radius=0.12, width=1.25, height=0.36,
        fill_color=tag_color, fill_opacity=0.15, stroke_color=tag_color, stroke_width=1.4
    )
    tag_lbl = Text(tag_text, font=FONT_MONO, font_size=14, weight=BOLD, color=tag_color).move_to(tag_bg)
    tag = VGroup(tag_bg, tag_lbl)

    title = Text(title_text, font=FONT_SANS, font_size=26, weight=BOLD, color=TEXT_WHITE)
    subtitle = Text(subtitle_text, font=FONT_SANS, font_size=14, color=SLATE)
    title_block = VGroup(title, subtitle).arrange(DOWN, aligned_edge=LEFT, buff=0.06)

    top_row = VGroup(tag, title_block).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    top_row.to_corner(UL, buff=0.32)

    rule = Line(
        LEFT * 6.5, RIGHT * 6.5, stroke_width=1.2, stroke_color=PANEL_BORDER
    ).next_to(top_row, DOWN, buff=0.14).set_x(0)
    return VGroup(top_row, rule)


def make_caption(text: str, color: str = SLATE, size: int = 16):
    return Text(text, font=FONT_SANS, font_size=size, color=color).to_edge(DOWN, buff=0.78)


def make_plane(x_range, y_range, x_length, y_length):
    return NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        background_line_style={"stroke_color": "#1E293B", "stroke_width": 1},
        axis_config={
            "color": SLATE,
            "stroke_width": 1.6,
            "include_tip": True,
            "tip_length": 0.14,
            "tip_width": 0.11,
        },
    )


def animate_row_col_dot(scene, row_mob, col_mob, target_cell, expr_tex, final_mob, run_time=0.9):
    """Limerse-style: box row (Cyan) + col (Amber), fly copies into slot expression, collapse to final."""
    r_box = SurroundingRectangle(row_mob, color=CYAN, buff=0.06, stroke_width=2)
    c_box = SurroundingRectangle(col_mob, color=AMBER, buff=0.06, stroke_width=2)
    expr_tex.move_to(target_cell)

    r_copy = row_mob.copy().set_color(CYAN)
    c_copy = col_mob.copy().set_color(AMBER)

    scene.play(Create(r_box), Create(c_box), run_time=0.3)
    scene.play(
        r_copy.animate.move_to(expr_tex.get_center()).scale(0.6).set_opacity(0),
        c_copy.animate.move_to(expr_tex.get_center()).scale(0.6).set_opacity(0),
        FadeIn(expr_tex),
        run_time=run_time * 0.65,
    )
    scene.play(
        ReplacementTransform(expr_tex, final_mob),
        FadeOut(r_box),
        FadeOut(c_box),
        run_time=run_time * 0.55,
    )


# ==============================================================================
# SLIDE 1: INTRO HOOK (2D Step-by-Step + 3D Depth Loss Teaser)
# ==============================================================================
class Scene01Intro(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES)

        # ── 1.1 Setup ───────────────────────────────────────────────────────
        self.next_section("1.1 Intro: Sprite -> Screen Setup")
        header = make_header(
            "Game Sprite & Camera",
            "How games and AR apps place, undo, and project shapes with matrices",
            tag_text="INTRO",
        )

        sprite_plane = make_plane([-1, 5, 1], [-1, 4, 1], 3.8, 3.2).shift(LEFT * 4.35 + DOWN * 0.15)
        sprite_title = Text("Sprite Space (x, y)", font=FONT_SANS, font_size=17, weight=BOLD, color=CYAN)
        sprite_title.next_to(sprite_plane, UP, buff=0.16)

        screen_plane = make_plane([-7, 7, 1], [-1, 10, 1], 5.2, 4.0).shift(RIGHT * 3.75 + DOWN * 0.25)
        screen_title = Text("Screen Space (x', y')", font=FONT_SANS, font_size=17, weight=BOLD, color=EMERALD)
        screen_title.next_to(screen_plane, UP, buff=0.16)

        p1, p2, p3 = (0, 0), (4, 0), (0, 3)
        sprite_tri = Polygon(
            sprite_plane.c2p(*p1), sprite_plane.c2p(*p2), sprite_plane.c2p(*p3),
            color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=2.6,
        )
        sprite_dots = VGroup(*[Dot(sprite_plane.c2p(*p), color=CYAN, radius=0.055) for p in (p1, p2, p3)])
        sprite_labels = VGroup(
            sprite_dots,
            MathTex("P_1(0,0)", font_size=19, color=TEXT_WHITE).next_to(sprite_plane.c2p(*p1), DL, buff=0.07),
            MathTex("P_2(4,0)", font_size=19, color=TEXT_WHITE).next_to(sprite_plane.c2p(*p2), DOWN, buff=0.09),
            MathTex("P_3(0,3)", font_size=19, color=TEXT_WHITE).next_to(sprite_plane.c2p(*p3), LEFT, buff=0.07),
        )

        q1, q2, q3 = (5, 1), (5, 9), (-1, 1)
        target_tri = DashedVMobject(
            Polygon(screen_plane.c2p(*q1), screen_plane.c2p(*q2), screen_plane.c2p(*q3), color=EMERALD, stroke_width=2.2),
            num_dashes=34,
        )
        target_dots = VGroup(*[Dot(screen_plane.c2p(*q), color=EMERALD, radius=0.055) for q in (q1, q2, q3)])
        target_labels = VGroup(
            target_dots,
            MathTex("P'_1(5,1)", font_size=18, color=EMERALD).next_to(screen_plane.c2p(*q1), DR, buff=0.06),
            MathTex("P'_2(5,9)", font_size=18, color=EMERALD).next_to(screen_plane.c2p(*q2), RIGHT, buff=0.07),
            MathTex("P'_3(-1,1)", font_size=18, color=EMERALD).next_to(screen_plane.c2p(*q3), UL, buff=0.06),
        )

        cx = LEFT * 0.65
        h_box = MathTex(
            r"H = \begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=27, color=AMBER,
        ).move_to(cx + UP * 1.45)
        h_arrow = Arrow(LEFT * 0.72, RIGHT * 0.72, color=AMBER, stroke_width=3, tip_length=0.16).next_to(
            h_box, DOWN, buff=0.16
        )
        step_caption = make_caption("Engine maps sprite points Pi → screen points P'i via matrix H")

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.55)
        self.play(
            Create(sprite_plane), Write(sprite_title),
            Create(screen_plane), Write(screen_title),
            run_time=0.75,
        )
        self.play(
            DrawBorderThenFill(sprite_tri), FadeIn(sprite_labels),
            Create(target_tri), FadeIn(target_labels),
            run_time=0.95,
        )
        self.play(Write(h_box), GrowArrow(h_arrow), FadeIn(step_caption), run_time=0.75)
        self.wait(0.35)

        # ── 1.2 Rotate 90° CCW ──────────────────────────────────────────────
        self.next_section("1.2 Step 1: Rotate 90° CCW")
        anim_tri = Polygon(
            screen_plane.c2p(0, 0), screen_plane.c2p(4, 0), screen_plane.c2p(0, 3),
            color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.8,
        )
        rot_badge = Text("Step 1: Rotate 90° CCW", font=FONT_SANS, font_size=18, weight=BOLD, color=CYAN).next_to(
            h_arrow, DOWN, buff=0.22
        )
        rot_tex = MathTex(r"R(90^\circ) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}", font_size=25, color=CYAN).next_to(
            rot_badge, DOWN, buff=0.16
        )
        h_step1 = MathTex(
            r"H_1 = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=27, color=CYAN,
        ).move_to(h_box)

        rot_tri = Polygon(
            screen_plane.c2p(0, 0), screen_plane.c2p(0, 4), screen_plane.c2p(-3, 0),
            color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.8,
        )
        arc = Arc(radius=0.65, start_angle=0, angle=PI / 2, arc_center=screen_plane.c2p(0, 0), color=AMBER, stroke_width=2.8).add_tip(tip_length=0.13)

        self.play(FadeIn(anim_tri), FadeIn(rot_badge), Write(rot_tex), ReplacementTransform(h_box, h_step1), FadeOut(step_caption), run_time=0.75)
        self.play(Transform(anim_tri, rot_tri), Create(arc), run_time=1.2)
        self.wait(0.35)

        # ── 1.3 Uniform Scale x2 ────────────────────────────────────────────
        self.next_section("1.3 Step 2: Uniform Scale ×2")
        scale_badge = Text("Step 2: Uniform Scale ×2", font=FONT_SANS, font_size=18, weight=BOLD, color=AMBER).move_to(rot_badge)
        scale_tex = MathTex(r"S_2 = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}", font_size=25, color=AMBER).next_to(
            scale_badge, DOWN, buff=0.16
        )
        h_step2 = MathTex(
            r"H_2 = \begin{bmatrix} 0 & -2 & 0 \\ 2 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=27, color=AMBER,
        ).move_to(h_step1)
        scaled_tri = Polygon(
            screen_plane.c2p(0, 0), screen_plane.c2p(0, 8), screen_plane.c2p(-6, 0),
            color=AMBER, fill_color=AMBER, fill_opacity=0.35, stroke_width=2.8,
        )
        s_box = SurroundingRectangle(scale_tex, color=AMBER, buff=0.08, stroke_width=1.8)
        self.play(FadeOut(arc), ReplacementTransform(rot_badge, scale_badge), ReplacementTransform(rot_tex, scale_tex), run_time=0.55)
        self.play(Create(s_box), run_time=0.35)
        self.play(ReplacementTransform(h_step1, h_step2), Transform(anim_tri, scaled_tri), FadeOut(s_box), run_time=1.2)
        self.wait(0.35)

        # ── 1.4 Translate +(5, 1) ───────────────────────────────────────────
        self.next_section("1.4 Step 3: Translate +(5, 1)")
        trans_badge = Text("Step 3: Translate +(5, 1)", font=FONT_SANS, font_size=18, weight=BOLD, color=CORAL).move_to(scale_badge)
        trans_tex = MathTex(r"\mathbf{t} =", r"\begin{bmatrix} 5 \\ 1 \end{bmatrix}", font_size=25, color=CORAL).next_to(
            trans_badge, DOWN, buff=0.16
        )
        h_final = MathTex(
            r"H = \begin{bmatrix} 0 & -2 & 5 \\ 2 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=27, color=EMERALD,
        ).move_to(h_step2)
        final_tri = Polygon(
            screen_plane.c2p(5, 1), screen_plane.c2p(5, 9), screen_plane.c2p(-1, 1),
            color=EMERALD, fill_color=EMERALD, fill_opacity=0.40, stroke_width=2.8,
        )
        shift_vec = Arrow(screen_plane.c2p(0, 0), screen_plane.c2p(5, 1), buff=0, color=CORAL, stroke_width=3.2, tip_length=0.16)
        hook_text = make_caption("Goal: Solve for H from points, undo clicks with H⁻¹, & analyze 3D depth loss", color=TEXT_WHITE)

        self.play(ReplacementTransform(scale_badge, trans_badge), ReplacementTransform(scale_tex, trans_tex), run_time=0.55)
        t_box = SurroundingRectangle(trans_tex[1], color=CORAL, buff=0.07, stroke_width=2)
        t_fly = trans_tex[1].copy().set_color(CORAL)
        self.play(Create(t_box), run_time=0.35)
        self.play(
            t_fly.animate.move_to(h_final.get_right() + LEFT * 0.42 + UP * 0.16).scale(0.85).set_opacity(0.0),
            ReplacementTransform(h_step2, h_final),
            GrowArrow(shift_vec),
            Transform(anim_tri, final_tri),
            run_time=1.25,
        )
        self.play(FadeOut(t_box), FadeIn(hook_text, shift=UP * 0.1), run_time=0.55)
        self.wait(0.35)

        # ── 1.5 3D Depth-Loss Teaser + Roadmap ──────────────────────────────
        self.next_section("1.5 Teaser: What the 3D Camera Loses")
        all_2d = VGroup(
            sprite_plane, sprite_title, sprite_tri, sprite_labels,
            screen_plane, screen_title, target_tri, target_labels,
            anim_tri, shift_vec, h_final, h_arrow, trans_badge, trans_tex, hook_text
        )
        self.play(FadeOut(all_2d), run_time=0.5)
        self.add_fixed_in_frame_mobjects(header)

        roadmap_title = Text("Project Roadmap", font=FONT_SANS, font_size=22, weight=BOLD, color=CYAN)
        roadmap_items = VGroup(
            Text("A · Solve for H & noisy / collinear cases", font=FONT_SANS, font_size=16, color=TEXT_WHITE),
            Text("B · det(H), area scaling & H⁻¹ mouse clicks", font=FONT_SANS, font_size=16, color=TEXT_WHITE),
            Text("C · 4D similarity subspace & linear dependence", font=FONT_SANS, font_size=16, color=TEXT_WHITE),
            Text("D · Linear maps & 3D depth projection", font=FONT_SANS, font_size=16, color=AMBER),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        roadmap = VGroup(roadmap_title, roadmap_items).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        roadmap.to_edge(LEFT, buff=0.6).shift(DOWN * 0.15)

        teaser_lbl = Text(
            "Preview (Part D): P(x, y, z) = (x, y) drops depth z!",
            font=FONT_SANS, font_size=16, weight=BOLD, color=CORAL,
        ).to_edge(DOWN, buff=0.78).shift(RIGHT * 2.5)

        self.add_fixed_in_frame_mobjects(roadmap, teaser_lbl)
        self.play(FadeIn(roadmap, shift=RIGHT * 0.2), FadeIn(teaser_lbl), run_time=0.7)

        axes3d = ThreeDAxes(
            x_range=[-2, 2, 1], y_range=[-2, 2, 1], z_range=[0, 3.5, 1],
            x_length=3.0, y_length=3.0, z_length=2.7,
            axis_config={"color": SLATE, "stroke_width": 1.6, "tip_length": 0.15, "tip_width": 0.12},
        ).shift(RIGHT * 2.75 + DOWN * 0.55)
        screen_sheet = Square(
            side_length=2.7, fill_color=CYAN, fill_opacity=0.14, stroke_color=CYAN, stroke_width=1.5
        ).move_to(axes3d.c2p(0, 0, 0))
        pt_q = Dot3D(axes3d.c2p(0.8, 0.7, 1.1), color=AMBER, radius=0.09)
        pt_qp = Dot3D(axes3d.c2p(0.8, 0.7, 2.7), color=CORAL, radius=0.09)
        pt_proj = Dot3D(axes3d.c2p(0.8, 0.7, 0.0), color=EMERALD, radius=0.10)
        sight_ray = DashedLine(axes3d.c2p(0.8, 0.7, 0.0), axes3d.c2p(0.8, 0.7, 3.0), color=AMBER, stroke_width=2.2)

        self.move_camera(phi=65 * DEGREES, theta=-45 * DEGREES, run_time=0.85)
        self.play(Create(axes3d), FadeIn(screen_sheet), Create(sight_ray), FadeIn(pt_q), FadeIn(pt_qp), FadeIn(pt_proj), run_time=0.85)
        self.play(pt_q.animate.move_to(axes3d.c2p(0.8, 0.7, 0.0)), pt_qp.animate.move_to(axes3d.c2p(0.8, 0.7, 0.0)), run_time=1.25)
        self.wait(0.35)


# ==============================================================================
# SLIDE 2: PART A1 — ONE-PASS GAUSS-JORDAN
# ==============================================================================
class Scene02PartA1(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 2.1 Setup 6 Equations & Split ───────────────────────────────────
        self.next_section("2.1 A1: 6 Equations Split into Two 3×3 Systems")
        header = make_header(
            "Part A1 · Solving for H",
            "6 equations split into two 3×3 systems with the same coefficient matrix A",
            tag_text="PART A", tag_color=CYAN,
        )

        pts_lbl = MathTex(
            r"P_1(0,0)\!\mapsto\!(5,1),\quad P_2(4,0)\!\mapsto\!(5,9),\quad P_3(0,3)\!\mapsto\!(-1,1)",
            font_size=24, color=TEXT_WHITE,
        ).move_to(UP * 1.95)
        rule_lbl = MathTex(
            r"x' = a x + b y + t_x \qquad\qquad y' = c x + d y + t_y",
            font_size=26, color=SLATE,
        ).next_to(pts_lbl, DOWN, buff=0.25)

        eq_x = MathTex(
            r"0a + 0b + 1t_x &= 5 \\ 4a + 0b + 1t_x &= 5 \\ 0a + 3b + 1t_x &= -1",
            font_size=27, color=AMBER,
        ).move_to(LEFT * 3.1 + UP * 0.25)
        eq_y = MathTex(
            r"0c + 0d + 1t_y &= 1 \\ 4c + 0d + 1t_y &= 9 \\ 0c + 3d + 1t_y &= 1",
            font_size=27, color=CORAL,
        ).move_to(RIGHT * 3.1 + UP * 0.25)

        sys_x = MathTex(
            r"\begin{bmatrix} 0 & 0 & 1 \\ 4 & 0 & 1 \\ 0 & 3 & 1 \end{bmatrix}",
            r"\begin{bmatrix} a \\ b \\ t_x \end{bmatrix}",
            r"=",
            r"\begin{bmatrix} 5 \\ 5 \\ -1 \end{bmatrix}",
            font_size=26,
        ).move_to(LEFT * 3.1 + DOWN * 1.45)
        sys_x[0].set_color(CYAN)
        sys_x[1].set_color(AMBER)
        sys_x[3].set_color(AMBER)

        sys_y = MathTex(
            r"\begin{bmatrix} 0 & 0 & 1 \\ 4 & 0 & 1 \\ 0 & 3 & 1 \end{bmatrix}",
            r"\begin{bmatrix} c \\ d \\ t_y \end{bmatrix}",
            r"=",
            r"\begin{bmatrix} 1 \\ 9 \\ 1 \end{bmatrix}",
            font_size=26,
        ).move_to(RIGHT * 3.1 + DOWN * 1.45)
        sys_y[0].set_color(CYAN)
        sys_y[1].set_color(CORAL)
        sys_y[3].set_color(CORAL)

        cap1 = make_caption("Both systems share the exact same coefficient matrix A (in cyan)!")

        self.play(FadeIn(header, shift=DOWN * 0.1), run_time=0.5)
        self.play(Write(pts_lbl), Write(rule_lbl), run_time=0.8)
        self.play(Write(eq_x), Write(eq_y), run_time=1.0)
        self.play(TransformFromCopy(eq_x, sys_x), TransformFromCopy(eq_y, sys_y), FadeIn(cap1), run_time=1.0)
        self.wait(0.35)

        # ── 2.2 Doubly-Augmented Matrix & Row Swaps ─────────────────────────
        self.next_section("2.2 A1: Doubly-Augmented Matrix & Row Swaps")
        box_a = SurroundingRectangle(sys_x[0], color=CYAN, buff=0.07)
        box_bx = SurroundingRectangle(sys_x[3], color=AMBER, buff=0.07)
        box_by = SurroundingRectangle(sys_y[3], color=CORAL, buff=0.07)
        self.play(Create(box_a), Create(box_bx), Create(box_by), run_time=0.5)

        m0 = MathTex(
            r"\left[\begin{array}{ccc|c|c} 0 & 0 & 1 & 5 & 1 \\ 4 & 0 & 1 & 5 & 9 \\ 0 & 3 & 1 & -1 & 1 \end{array}\right]",
            font_size=34,
        ).move_to(UP * 0.6)

        fade_old = VGroup(pts_lbl, rule_lbl, eq_x, eq_y, sys_x, sys_y, box_a, box_bx, box_by, cap1)
        self.play(FadeOut(fade_old), FadeIn(m0), run_time=0.75)

        op1 = Text("R₁ ↔ R₂ ,  R₂ ↔ R₃", font=FONT_MONO, font_size=20, weight=BOLD, color=AMBER).next_to(m0, UP, buff=0.35)
        m1 = MathTex(
            r"\left[\begin{array}{ccc|c|c} 4 & 0 & 1 & 5 & 9 \\ 0 & 3 & 1 & -1 & 1 \\ 0 & 0 & 1 & 5 & 1 \end{array}\right]",
            font_size=34,
        ).move_to(m0)
        cap2 = make_caption("Place non-zero pivots along the diagonal in one combined matrix")

        self.play(Write(op1), FadeIn(cap2), run_time=0.55)
        self.play(ReplacementTransform(m0, m1), run_time=1.0)
        self.wait(0.35)

        # ── 2.3 Eliminate & Scale to RREF ───────────────────────────────────
        self.next_section("2.3 A1: One-Pass Gauss-Jordan to RREF")
        op2 = Text("R₁ ← R₁ − R₃ ,   R₂ ← R₂ − R₃", font=FONT_MONO, font_size=20, weight=BOLD, color=CORAL).move_to(op1)
        m2 = MathTex(
            r"\left[\begin{array}{ccc|c|c} 4 & 0 & 0 & 0 & 8 \\ 0 & 3 & 0 & -6 & 0 \\ 0 & 0 & 1 & 5 & 1 \end{array}\right]",
            font_size=34,
        ).move_to(m1)

        pivot_band = RoundedRectangle(
            corner_radius=0.06, width=4.1, height=0.40, stroke_color=CYAN, stroke_width=2.0, fill_color=CYAN, fill_opacity=0.10
        ).move_to(m1.get_bottom() + UP * 0.28)
        cap3 = make_caption("Eliminate column 3 above R₃ and scale pivots to 1 → RREF!")
        self.play(ReplacementTransform(op1, op2), Create(pivot_band), ReplacementTransform(cap2, cap3), run_time=0.5)
        self.play(ReplacementTransform(m1, m2), FadeOut(pivot_band), run_time=1.0)

        op3 = Text("R₁ ← ¼ R₁ ,   R₂ ← ⅓ R₂", font=FONT_MONO, font_size=20, weight=BOLD, color=EMERALD).move_to(op2)
        m3 = MathTex(
            r"\left[\begin{array}{ccc|c|c} 1 & 0 & 0 & 0 & 2 \\ 0 & 1 & 0 & -2 & 0 \\ 0 & 0 & 1 & 5 & 1 \end{array}\right]",
            font_size=34,
        ).move_to(m2)
        self.play(ReplacementTransform(op2, op3), run_time=0.5)
        self.play(ReplacementTransform(m2, m3), run_time=1.0)
        self.wait(0.35)

        # ── 2.4 Read Solutions & Assemble H ─────────────────────────────────
        self.next_section("2.4 A1: Assemble Matrix H (Unique Solution)")
        ans_x = MathTex(r"(a, b, t_x) = (0, -2, 5)", font_size=28, color=AMBER).move_to(LEFT * 3.4 + DOWN * 1.45)
        ans_y = MathTex(r"(c, d, t_y) = (2, 0, 1)", font_size=28, color=CORAL).move_to(LEFT * 3.4 + DOWN * 2.05)

        h_out = MathTex(
            r"H = \begin{bmatrix} 0 & -2 & 5 \\ 2 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=34, color=EMERALD,
        ).move_to(RIGHT * 3.2 + DOWN * 1.65)
        h_box = SurroundingRectangle(h_out, color=EMERALD, buff=0.14, stroke_width=2)
        badge = Text("Unique Solution (rank = 3)", font=FONT_SANS, font_size=17, weight=BOLD, color=EMERALD).next_to(
            h_box, DOWN, buff=0.18
        )

        self.play(FadeOut(op3), FadeOut(cap3), m3.animate.shift(UP * 0.45), run_time=0.6)
        self.play(TransformFromCopy(m3, ans_x), TransformFromCopy(m3, ans_y), run_time=0.85)
        self.play(
            TransformFromCopy(VGroup(ans_x, ans_y), h_out),
            Create(h_box),
            FadeIn(badge),
            run_time=1.0,
        )
        self.wait(0.35)


# ==============================================================================
# SLIDE 3: PART A2 — 4-POINT INCONSISTENT SYSTEM & NORMAL EQUATIONS
# ==============================================================================
class Scene03PartA2(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 3.1 4th Noisy Point & Contradiction ─────────────────────────────
        self.next_section("3.1 A2: Noisy 4th Point Causes Inconsistency")
        header = make_header(
            "Part A2 · Noisy 4th Point & Least Squares",
            "Overdetermined 8-equation system → Normal Equations best fit",
            tag_text="PART A", tag_color=CYAN,
        )

        note_p4 = MathTex(
            r"P_4(4, 3)\;\text{predicted: } (-1, 9) \quad\text{vs.}\quad \text{measured: } (-1.4, 9.3)",
            font_size=25, color=TEXT_WHITE,
        ).move_to(UP * 1.9)
        noise_txt = Text("Sensor noise = (−0.4, +0.3)", font=FONT_SANS, font_size=17, weight=BOLD, color=CORAL).next_to(
            note_p4, DOWN, buff=0.18
        )

        m4_init = MathTex(
            r"\left[\begin{array}{ccc|c|c} 0 & 0 & 1 & 5 & 1 \\ 4 & 0 & 1 & 5 & 9 \\ 0 & 3 & 1 & -1 & 1 \\ 4 & 3 & 1 & -1.4 & 9.3 \end{array}\right]",
            font_size=30,
        ).move_to(LEFT * 3.1 + DOWN * 0.35)
        arrow_red = MathTex(r"\xrightarrow{\text{RREF}}", font_size=28, color=AMBER).move_to(DOWN * 0.35)
        m4_red = MathTex(
            r"\left[\begin{array}{ccc|c|c} 4 & 0 & 1 & 5 & 9 \\ 0 & 3 & 1 & -1 & 1 \\ 0 & 0 & 1 & 5 & 1 \\ 0 & 0 & 0 & -0.4 & 0.3 \end{array}\right]",
            font_size=30,
        ).move_to(RIGHT * 3.1 + DOWN * 0.35)

        contra_lbl = MathTex(
            r"\text{Row 4: } 0 = -0.4 \text{ and } 0 = 0.3 \implies \textbf{Inconsistent!}",
            font_size=23, color=CORAL,
        ).to_edge(DOWN, buff=0.82)

        self.play(FadeIn(header, shift=DOWN * 0.1), run_time=0.5)
        self.play(Write(note_p4), FadeIn(noise_txt), run_time=0.8)
        self.play(Write(m4_init), run_time=0.8)
        self.play(Write(arrow_red), TransformFromCopy(m4_init, m4_red), run_time=1.1)
        bot_band = RoundedRectangle(
            corner_radius=0.06, width=4.8, height=0.42, stroke_color=CORAL, stroke_width=2.2, fill_color=CORAL, fill_opacity=0.12
        ).move_to(m4_red.get_bottom() + UP * 0.30)
        self.play(Create(bot_band), Write(contra_lbl), run_time=0.8)
        self.wait(0.35)

        # ── 3.2 Normal Equations & Best Fit ─────────────────────────────────
        self.next_section("3.2 A2: Best Fit via Normal Equations")
        self.play(FadeOut(VGroup(note_p4, noise_txt, m4_init, arrow_red, m4_red, bot_band, contra_lbl)), run_time=0.5)

        norm_eq = MathTex(r"A_4^T", r"A_4", r"\mathbf{u}", r"=", r"A_4^T", r"\mathbf{b}", font_size=32).move_to(UP * 1.95)
        norm_eq[0].set_color(CYAN)
        norm_eq[1].set_color(AMBER)
        norm_eq[4].set_color(CYAN)
        norm_eq[5].set_color(CORAL)

        ata = MathTex(
            r"A_4^T A_4 = \begin{bmatrix} 32 & 12 & 8 \\ 12 & 18 & 6 \\ 8 & 6 & 4 \end{bmatrix}",
            font_size=27, color=AMBER,
        ).move_to(LEFT * 3.3 + UP * 0.65)
        atb = MathTex(
            r"A_4^T \mathbf{b}_x = \begin{bmatrix} 14.4 \\ -7.2 \\ 7.6 \end{bmatrix}, \quad A_4^T \mathbf{b}_y = \begin{bmatrix} 73.2 \\ 30.9 \\ 20.3 \end{bmatrix}",
            font_size=26, color=CORAL,
        ).move_to(RIGHT * 2.8 + UP * 0.65)

        sol_box = MathTex(
            r"(a, b, t_x) &= \left(-0.05,\; -\tfrac{31}{15},\; 5.1\right) \approx (-0.05,\; -2.067,\; 5.1) \\"
            r"(c, d, t_y) &= (2.0375,\; 0.05,\; 0.925)",
            font_size=26, color=EMERALD,
        ).move_to(DOWN * 0.95)
        sol_rect = SurroundingRectangle(sol_box, color=EMERALD, buff=0.16, stroke_width=1.8)
        cap_ls = make_caption("Least squares nudges all 6 parameters slightly away from A1 to spread residual error evenly")

        self.play(Write(norm_eq), run_time=0.7)
        self.play(TransformFromCopy(norm_eq[0:2], ata), TransformFromCopy(norm_eq[4:6], atb), run_time=0.95)
        self.play(TransformFromCopy(VGroup(ata, atb), sol_box), Create(sol_rect), FadeIn(cap_ls), run_time=1.1)
        self.wait(0.35)


# ==============================================================================
# SLIDE 4: PART A3 & A4 — COLLINEAR MARKER FAILURE
# ==============================================================================
class Scene04PartA3A4(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 4.1 Move P3 -> (8,0) & Column 2 Zero ────────────────────────────
        self.next_section("4.1 A3: Collinear Points Make Column 2 Zero")
        header = make_header(
            "Part A3 & A4 · Collinear Marker Failure",
            "Moving P₃ to (8, 0) removes a pivot and creates an infinite family",
            tag_text="PART A", tag_color=CYAN,
        )

        pts_tex = MathTex(
            r"P_1(0,0),\; P_2(4,0),\; P_3(8,0) \;\text{all lie on } y = 0",
            font_size=25, color=TEXT_WHITE,
        ).move_to(UP * 1.95)

        m_col = MathTex(
            r"\left[\begin{array}{ccc|c|c} 0 & 0 & 1 & 5 & 1 \\ 4 & 0 & 1 & 5 & 9 \\ 8 & 0 & 1 & 5 & 17 \end{array}\right]",
            font_size=30,
        ).move_to(LEFT * 3.4 + UP * 0.35)

        # Highlight Column 2 (all zeros!)
        col2_rect = RoundedRectangle(
            corner_radius=0.06, width=0.45, height=1.65,
            stroke_color=CORAL, stroke_width=2.2, fill_color=CORAL, fill_opacity=0.15
        ).move_to(m_col.get_center() + LEFT * 0.72)
        col2_note = Text("Col 2 = 0 (no pivot!)", font=FONT_SANS, font_size=15, weight=BOLD, color=CORAL).next_to(
            col2_rect, DOWN, buff=0.18
        )

        arr = MathTex(r"\xrightarrow{\text{RREF}}", font_size=26, color=AMBER).move_to(UP * 0.35 + LEFT * 0.35)
        m_rref = MathTex(
            r"\left[\begin{array}{ccc|c|c} 1 & 0 & 0 & 0 & 2 \\ 0 & 0 & 1 & 5 & 1 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]",
            font_size=30,
        ).move_to(RIGHT * 2.8 + UP * 0.35)

        param_tex = MathTex(
            r"H = \begin{bmatrix} 0 & s & 5 \\ 2 & t & 1 \\ 0 & 0 & 1 \end{bmatrix}, \quad s, t \in \mathbb{R}\text{ free}",
            font_size=27, color=AMBER,
        ).move_to(DOWN * 1.55)
        cap = make_caption("b = s and d = t are free variables → infinitely many solutions!")

        self.play(FadeIn(header, shift=DOWN * 0.1), Write(pts_tex), run_time=0.7)
        self.play(Write(m_col), run_time=0.7)
        self.play(Create(col2_rect), FadeIn(col2_note), run_time=0.6)
        self.play(Write(arr), TransformFromCopy(m_col, m_rref), run_time=0.9)
        self.play(TransformFromCopy(m_rref, param_tex), FadeIn(cap), run_time=0.9)
        self.wait(0.35)

        # ── 4.2 Visual AR Failure Animation (free s, t shearing) ────────────
        self.next_section("4.2 A4: Why Collinear Markers Break AR Tracking")
        self.play(FadeOut(VGroup(pts_tex, m_col, col2_rect, col2_note, arr, m_rref, cap)), run_time=0.5)

        self.play(param_tex.animate.move_to(LEFT * 3.4 + UP * 1.15), run_time=0.6)

        screen_plane = make_plane([-4, 9, 2], [-1, 18, 3], 5.4, 4.3).shift(RIGHT * 3.3 + DOWN * 0.25)
        p_dots = VGroup(
            Dot(screen_plane.c2p(5, 1), color=EMERALD, radius=0.07),
            Dot(screen_plane.c2p(5, 9), color=EMERALD, radius=0.07),
            Dot(screen_plane.c2p(5, 17), color=EMERALD, radius=0.07),
        )
        base_line = Line(screen_plane.c2p(5, 1), screen_plane.c2p(5, 17), color=EMERALD, stroke_width=3.5)

        # Sprite with height y=3 at third vertex (0,3) -> screen (5+3s, 1+3t)
        s_tracker = ValueTracker(-2.0)
        t_tracker = ValueTracker(0.0)

        def get_poly():
            s = s_tracker.get_value()
            t = t_tracker.get_value()
            return Polygon(
                screen_plane.c2p(5, 1),
                screen_plane.c2p(5, 9),
                screen_plane.c2p(5 + 3 * s, 1 + 3 * t),
                color=CORAL, fill_color=CORAL, fill_opacity=0.35, stroke_width=2.6,
            )

        dyn_poly = always_redraw(get_poly)
        st_readout = always_redraw(
            lambda: MathTex(
                f"s = {s_tracker.get_value():+.1f},\\quad t = {t_tracker.get_value():+.1f}",
                font_size=26, color=CORAL,
            ).next_to(param_tex, DOWN, buff=0.35)
        )
        plain_box = Text(
            "In Plain Words (A4):\n3 dots on one line lock position along the line,\n"
            "but leave perpendicular scale, shear & flip unknown!",
            font=FONT_SANS, font_size=16, color=TEXT_WHITE, line_spacing=1.25,
        ).move_to(LEFT * 3.4 + DOWN * 1.05)

        self.play(Create(screen_plane), Create(base_line), FadeIn(p_dots), FadeIn(dyn_poly), FadeIn(st_readout), FadeIn(plain_box), run_time=0.8)
        self.play(s_tracker.animate.set_value(1.2), t_tracker.animate.set_value(3.2), run_time=1.1)
        self.play(s_tracker.animate.set_value(-2.5), t_tracker.animate.set_value(1.0), run_time=1.1)
        self.wait(0.35)


# ==============================================================================
# SLIDE 5: PART B1 & B2 — DETERMINANT, AREA SCALING & H^-1 MOUSE CLICKS
# ==============================================================================
class Scene05PartB1B2(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 5.1 B1: det(H) = Area Scaling Factor ────────────────────────────
        self.next_section("5.1 B1: det(H) = 4 Equals Area Scale Factor")
        header = make_header(
            "Part B1 & B2 · Determinants & Mouse-Click Inverse",
            "Area scaling via det(H) and inverting screen clicks with H⁻¹",
            tag_text="PART B", tag_color=AMBER,
        )

        det_eq = MathTex(
            r"\det H = \begin{vmatrix} 0 & -2 & 5 \\ 2 & 0 & 1 \\ 0 & 0 & 1 \end{vmatrix} = 1 \cdot \begin{vmatrix} 0 & -2 \\ 2 & 0 \end{vmatrix} = 4",
            font_size=28, color=AMBER,
        ).move_to(UP * 1.85)

        p_left = make_plane([-1, 5, 1], [-1, 4, 1], 3.4, 2.8).shift(LEFT * 3.8 + DOWN * 0.4)
        tri_l = Polygon(p_left.c2p(0, 0), p_left.c2p(4, 0), p_left.c2p(0, 3), color=CYAN, fill_color=CYAN, fill_opacity=0.35)
        area_l = MathTex(r"\text{Area}_{\text{before}} = \tfrac{1}{2}(4)(3) = 6", font_size=24, color=CYAN).next_to(p_left, DOWN, buff=0.2)

        p_right = make_plane([-2, 7, 1], [0, 10, 1], 3.8, 3.2).shift(RIGHT * 3.5 + DOWN * 0.35)
        tri_r = Polygon(p_right.c2p(5, 1), p_right.c2p(5, 9), p_right.c2p(-1, 1), color=EMERALD, fill_color=EMERALD, fill_opacity=0.35)
        area_r = MathTex(r"\text{Area}_{\text{after}} = \tfrac{1}{2}(6)(8) = 24", font_size=24, color=EMERALD).next_to(p_right, DOWN, buff=0.2)

        ratio_lbl = MathTex(r"\frac{24}{6} = 4 = |\det H|", font_size=28, color=AMBER).move_to(DOWN * 0.2)
        ratio_arr = Arrow(LEFT * 0.8, RIGHT * 0.8, color=AMBER, stroke_width=3, tip_length=0.15).next_to(ratio_lbl, UP, buff=0.15)

        self.play(FadeIn(header, shift=DOWN * 0.1), Write(det_eq), run_time=0.8)
        self.play(Create(p_left), DrawBorderThenFill(tri_l), Write(area_l), run_time=0.9)
        self.play(GrowArrow(ratio_arr), Create(p_right), DrawBorderThenFill(tri_r), Write(area_r), run_time=1.0)
        self.play(Write(ratio_lbl), run_time=0.7)
        self.wait(0.35)

        # ── 5.2 B2: H^-1 & Undoing Click (3,3) -> (1,1) ─────────────────────
        self.next_section("5.2 B2: H⁻¹ Maps Screen Click (3, 3) -> Sprite (1, 1)")
        self.play(FadeOut(VGroup(det_eq, p_left, tri_l, area_l, p_right, tri_r, area_r, ratio_lbl, ratio_arr)), run_time=0.5)

        inv_setup = MathTex(
            r"[H \mid I_3] \xrightarrow{\text{Gauss-Jordan}} H^{-1} = \begin{bmatrix} 0 & \tfrac{1}{2} & -\tfrac{1}{2} \\ -\tfrac{1}{2} & 0 & \tfrac{5}{2} \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=26, color=CYAN,
        ).move_to(UP * 1.90)

        # Limerse-style row-by-column multiplication of H^-1 * [3,3,1]^T
        h_inv_mat = Matrix(
            [[0, r"\tfrac{1}{2}", r"-\tfrac{1}{2}"], [r"-\tfrac{1}{2}", 0, r"\tfrac{5}{2}"], [0, 0, 1]],
            h_buff=1.1, v_buff=0.7,
        ).scale(0.68).move_to(LEFT * 3.8 + DOWN * 0.35)
        click_vec = Matrix([[3], [3], [1]], v_buff=0.7).scale(0.68).next_to(h_inv_mat, RIGHT, buff=0.22)
        click_vec.set_color(AMBER)
        eq_sign = MathTex("=", font_size=30).next_to(click_vec, RIGHT, buff=0.22)
        res_frame = Matrix([[1], [1], [1]], v_buff=0.7).scale(0.68).next_to(eq_sign, RIGHT, buff=0.22)
        res_entries = res_frame.get_entries()
        for ent in res_entries:
            ent.set_color(EMERALD)

        self.play(Write(inv_setup), run_time=0.8)
        self.play(FadeIn(h_inv_mat), FadeIn(click_vec), Write(eq_sign), Create(res_frame.get_brackets()), run_time=0.7)

        rows = h_inv_mat.get_rows()
        col0 = click_vec.get_columns()[0]

        expr1 = MathTex(r"0(3)+\tfrac{3}{2}-\tfrac{1}{2}", font_size=19, color=EMERALD)
        animate_row_col_dot(self, rows[0], col0, res_entries[0], expr1, res_entries[0], run_time=0.95)

        expr2 = MathTex(r"-\tfrac{3}{2}+0+\tfrac{5}{2}", font_size=19, color=EMERALD)
        animate_row_col_dot(self, rows[1], col0, res_entries[1], expr2, res_entries[1], run_time=0.95)

        self.play(Write(res_entries[2]), run_time=0.35)

        # Show geometric click round-trip on right
        click_summary = MathTex(
            r"\text{Screen } (3, 3) \xrightarrow{\;H^{-1}\;} \text{Sprite } (1, 1)",
            font_size=26, color=EMERALD,
        ).move_to(RIGHT * 3.4 + DOWN * 0.35)
        reuse_cap = make_caption("Reuse H⁻¹ for any mouse click in O(1) time without solving a linear system again!")
        self.play(Write(click_summary), FadeIn(reuse_cap), run_time=0.8)
        self.wait(0.35)


# ==============================================================================
# SLIDE 6: PART B3 & B4 — COMPOSITION, ORDER & MIRROR FLIP
# ==============================================================================
class Scene06PartB3B4(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 6.1 B3: Compose Rotate 30° -> Scale -> Mirror ───────────────────
        self.next_section("6.1 B3: Rotate 30° → Scale (2,1) → Mirror x-axis")
        header = make_header(
            "Part B3 & B4 · Composition, Order & Mirroring",
            "Right-to-left multiplication: M = Fₓ S R(30°)",
            tag_text="PART B", tag_color=AMBER,
        )

        # Left side: animated sprite triangle through R(30) -> S -> Fx
        plane = make_plane([-4, 8, 2], [-4, 5, 1], 4.8, 3.6).shift(LEFT * 3.7 + DOWN * 0.25)
        tri = Polygon(plane.c2p(0, 0), plane.c2p(4, 0), plane.c2p(0, 3), color=CYAN, fill_color=CYAN, fill_opacity=0.3, stroke_width=2.5)

        mats = MathTex(
            r"R(30^\circ) = \begin{bmatrix} \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \\ \tfrac{1}{2} & \tfrac{\sqrt{3}}{2} \end{bmatrix},\;"
            r"S = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix},\;"
            r"F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}",
            font_size=22, color=TEXT_WHITE,
        ).move_to(RIGHT * 2.8 + UP * 1.75)

        sr_tex = MathTex(
            r"S R(30^\circ) = \begin{bmatrix} \sqrt{3} & -1 \\ \tfrac{1}{2} & \tfrac{\sqrt{3}}{2} \end{bmatrix}",
            font_size=24, color=AMBER,
        ).move_to(RIGHT * 2.8 + UP * 0.35)
        m_tex = MathTex(
            r"M = F_x S R(30^\circ) = \begin{bmatrix} \sqrt{3} & -1 \\ -\tfrac{1}{2} & -\tfrac{\sqrt{3}}{2} \end{bmatrix}",
            font_size=24, color=CORAL,
        ).move_to(RIGHT * 2.8 + DOWN * 1.05)

        self.play(FadeIn(header, shift=DOWN * 0.1), Create(plane), DrawBorderThenFill(tri), Write(mats), run_time=0.9)

        # Rotate 30°
        r30 = np.array([[np.sqrt(3) / 2, -0.5], [0.5, np.sqrt(3) / 2]])
        pts0 = np.array([[0, 4, 0], [0, 0, 3]])
        pts1 = r30 @ pts0
        tri_r = Polygon(*[plane.c2p(pts1[0, i], pts1[1, i]) for i in range(3)], color=CYAN, fill_color=CYAN, fill_opacity=0.32, stroke_width=2.5)
        self.play(Transform(tri, tri_r), run_time=0.9)

        # Scale x by 2
        S = np.array([[2, 0], [0, 1]])
        pts2 = S @ pts1
        tri_s = Polygon(*[plane.c2p(pts2[0, i], pts2[1, i]) for i in range(3)], color=AMBER, fill_color=AMBER, fill_opacity=0.32, stroke_width=2.5)
        self.play(Transform(tri, tri_s), Write(sr_tex), run_time=1.0)

        # Mirror in x-axis
        Fx = np.array([[1, 0], [0, -1]])
        pts3 = Fx @ pts2
        tri_f = Polygon(*[plane.c2p(pts3[0, i], pts3[1, i]) for i in range(3)], color=CORAL, fill_color=CORAL, fill_opacity=0.35, stroke_width=2.5)
        self.play(Transform(tri, tri_f), Write(m_tex), run_time=1.0)
        self.wait(0.35)

        # ── 6.2 Order Non-Commutativity & Determinant Sign ─────────────────
        self.next_section("6.2 B3/B4: Non-Commutativity, det(M) = -2 & Plain Words")
        self.play(FadeOut(VGroup(plane, tri, mats, sr_tex, m_tex)), run_time=0.5)

        cmp_tex = MathTex(
            r"S R(30^\circ) = \begin{bmatrix} \sqrt{3} & -1 \\ \tfrac{1}{2} & \tfrac{\sqrt{3}}{2} \end{bmatrix}"
            r"\;\neq\;"
            r"\begin{bmatrix} \sqrt{3} & -\tfrac{1}{2} \\ 1 & \tfrac{\sqrt{3}}{2} \end{bmatrix} = R(30^\circ) S",
            font_size=26, color=AMBER,
        ).move_to(UP * 1.55)

        det_check = MathTex(
            r"\det(S R(30^\circ)) = +2 > 0 \quad\xrightarrow{\;\times F_x\;}\quad \det M = -\tfrac{3}{2} - \tfrac{1}{2} = -2 < 0",
            font_size=24, color=CORAL,
        ).move_to(UP * 0.30)

        orth_check = MathTex(
            r"\text{Extra Fact (1): } R(30^\circ)^T R(30^\circ) = I_2",
            font_size=23, color=CYAN,
        ).move_to(DOWN * 0.65)

        b4_box = Text(
            "In Plain Words (B4):  det < 0 → mirror-flipped orientation   |   det = 0 → squashed flat (zero area, non-invertible)",
            font=FONT_SANS, font_size=16, weight=BOLD, color=EMERALD,
        ).to_edge(DOWN, buff=0.78)

        self.play(Write(cmp_tex), run_time=0.9)
        self.play(Write(det_check), run_time=0.8)
        self.play(Write(orth_check), FadeIn(b4_box), run_time=0.7)
        self.wait(0.35)


# ==============================================================================
# SLIDE 7: PART C — SUBSPACES, BASIS, DIMENSION 4 & COLLINEARITY
# ==============================================================================
class Scene07PartC(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 7.1 C1 & C2: 6D Affine vs 4D Similarity Subspace ────────────────
        self.next_section("7.1 C1 & C2: 6D Affine Space vs 4D Similarity Subspace")
        header = make_header(
            "Part C · Subspaces, Span & Bases",
            "Why we drop [0 0 1] to 2×3 matrices, and the 4D similarity subspace",
            tag_text="PART C", tag_color=EMERALD,
        )

        drop_note = MathTex(
            r"H = \begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix} \;\longrightarrow\; "
            r"M_{2\times 3} = \left\{ \begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} \right\} \;(\dim = 6)",
            font_size=24, color=CYAN,
        ).move_to(UP * 1.95)

        w_def = MathTex(
            r"W = \left\{ \begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix} \right\} = \operatorname{span}\{B_1, B_2, B_3, B_4\}",
            font_size=25, color=AMBER,
        ).move_to(UP * 0.90)

        basis_4 = MathTex(
            r"B_1 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix},\;"
            r"B_2 = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \end{bmatrix},\;"
            r"B_3 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix},\;"
            r"B_4 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}",
            font_size=22, color=TEXT_WHITE,
        ).move_to(DOWN * 0.15)

        closure_txt = MathTex(
            r"\mathbf{0}\in W,\quad U+V \in W,\quad kU \in W \implies \dim(W) = 4,\quad M_{\text{A1}} = 0B_1 + 2B_2 + 5B_3 + 1B_4 \in W",
            font_size=22, color=EMERALD,
        ).move_to(DOWN * 1.30)

        cap_c5 = make_caption("In Plain Words (C5): Dimension 4 = just 4 independent dials (scale/rotation a,b + position tx,ty)", color=TEXT_WHITE)

        self.play(FadeIn(header, shift=DOWN * 0.1), Write(drop_note), run_time=0.8)
        self.play(Write(w_def), run_time=0.7)
        self.play(Write(basis_4), run_time=0.8)
        self.play(Write(closure_txt), FadeIn(cap_c5), run_time=0.9)
        self.wait(0.35)

        # ── 7.2 C3 & C4: Pure Rotations Fail + Independence vs A3 ───────────
        self.next_section("7.2 C3 & C4: Pure Rotations Fail & Collinear Dependence")
        self.play(FadeOut(VGroup(drop_note, w_def, basis_4, closure_txt, cap_c5)), run_time=0.5)

        # Left: unit circle a^2+b^2=1 failing subspace axioms
        c_plane = make_plane([-2.5, 2.5, 1], [-2.5, 2.5, 1], 3.3, 3.3).shift(LEFT * 3.9 + DOWN * 0.2)
        unit_circ = Circle(radius=c_plane.x_axis.unit_size * 1.0, color=CYAN, stroke_width=2.5).move_to(c_plane.c2p(0, 0))
        dot_0 = Dot(c_plane.c2p(0, 0), color=CORAL, radius=0.07)
        dot_I = Dot(c_plane.c2p(1, 0), color=EMERALD, radius=0.07)
        dot_2I = Dot(c_plane.c2p(2, 0), color=CORAL, radius=0.07)
        lbl_c3 = MathTex(r"a^2+b^2=1:\; \mathbf{0}\notin R,\; 2I \notin R", font_size=22, color=CORAL).next_to(c_plane, DOWN, buff=0.22)
        c3_title = Text("C3: Pure Rotations Fail", font=FONT_SANS, font_size=18, weight=BOLD, color=CORAL).next_to(c_plane, UP, buff=0.16)

        # Right: C4 determinant vs linear dependence
        c4_title = Text("C4: Homogeneous Independence vs A3", font=FONT_SANS, font_size=18, weight=BOLD, color=AMBER).move_to(RIGHT * 2.8 + UP * 1.75)
        c4_ind = MathTex(
            r"\det \begin{bmatrix} 0 & 4 & 0 \\ 0 & 0 & 3 \\ 1 & 1 & 1 \end{bmatrix} = 12 \neq 0 \;\text{(Independent)}",
            font_size=23, color=EMERALD,
        ).move_to(RIGHT * 2.8 + UP * 0.65)
        c4_dep = MathTex(
            r"\begin{bmatrix} 8 \\ 0 \\ 1 \end{bmatrix} = 2\begin{bmatrix} 4 \\ 0 \\ 1 \end{bmatrix} - \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix} \;\text{(Dependent in A3)}",
            font_size=23, color=CORAL,
        ).move_to(RIGHT * 2.8 + DOWN * 0.65)
        c4_cap = make_caption("Row dependence in A3 drops rank from 3 to 2 → infinite parametric family!")

        self.play(Create(c_plane), Create(unit_circ), FadeIn(dot_0), FadeIn(dot_I), FadeIn(dot_2I), Write(c3_title), Write(lbl_c3), run_time=0.95)
        self.play(Write(c4_title), Write(c4_ind), Write(c4_dep), FadeIn(c4_cap), run_time=1.0)
        self.wait(0.35)


# ==============================================================================
# SLIDE 8: PART D1 & D4 — STANDARD MATRICES, 3D HOMOGENEOUS SHEAR & ORDER
# ==============================================================================
class Scene08PartD1D4(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 8.1 D1: Basis Vectors e1, e2 -> Columns ─────────────────────────
        self.next_section("8.1 D1: Standard Matrices Built from T(e₁), T(e₂)")
        header = make_header(
            "Part D1 & D4 · Standard Matrices & Linearity",
            "Columns of A_T come from transforming unit basis arrows e₁ and e₂",
            tag_text="PART D", tag_color=CORAL,
        )

        plane = make_plane([-2, 3, 1], [-2, 3, 1], 3.8, 3.8).shift(LEFT * 3.8 + DOWN * 0.25)
        e1_arr = Arrow(plane.c2p(0, 0), plane.c2p(1, 0), buff=0, color=CORAL, stroke_width=3.5, tip_length=0.15)
        e2_arr = Arrow(plane.c2p(0, 0), plane.c2p(0, 1), buff=0, color=CYAN, stroke_width=3.5, tip_length=0.15)
        e1_lbl = MathTex(r"\mathbf{e}_1", font_size=22, color=CORAL).next_to(e1_arr, DOWN, buff=0.08)
        e2_lbl = MathTex(r"\mathbf{e}_2", font_size=22, color=CYAN).next_to(e2_arr, LEFT, buff=0.08)

        # Demonstrate Shear (x,y)->(x+ky,y) visually + list all 4 matrices
        e2_sheared = Arrow(plane.c2p(0, 0), plane.c2p(1.3, 1), buff=0, color=CYAN, stroke_width=3.5, tip_length=0.15)
        mats_d1 = MathTex(
            r"R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix},\quad "
            r"S_k = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix} \\[6pt]"
            r"F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix},\quad "
            r"K = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}",
            font_size=24,
        ).move_to(RIGHT * 2.7 + UP * 0.25)
        cap_d1 = make_caption("Every linear map satisfies A_T = [ T(e₁)  |  T(e₂) ]")

        self.play(FadeIn(header, shift=DOWN * 0.1), Create(plane), GrowArrow(e1_arr), GrowArrow(e2_arr), Write(e1_lbl), Write(e2_lbl), run_time=0.9)
        self.play(Transform(e2_arr, e2_sheared), Write(mats_d1), FadeIn(cap_d1), run_time=1.0)
        self.wait(0.35)

        # ── 8.2 Translation Fails on R^2, Linear in R^3 ─────────────────────
        self.next_section("8.2 D1: Translation Fails R², Becomes 3D Shear in R³")
        self.play(FadeOut(VGroup(plane, e1_arr, e2_arr, e1_lbl, e2_lbl, mats_d1, cap_d1)), run_time=0.45)

        fail_title = Text("Why 2D Translation Fails Linearity:", font=FONT_SANS, font_size=20, weight=BOLD, color=CORAL).move_to(LEFT * 3.3 + UP * 1.75)
        fail_math = MathTex(
            r"T(0,0) &= (5,1) \neq (0,0) \\"
            r"T(2\cdot(1,0)) &= (7,1) \\"
            r"2T(1,0) &= (12,2) \neq (7,1)",
            font_size=25, color=TEXT_WHITE,
        ).move_to(LEFT * 3.3 + UP * 0.35)

        hom_title = Text("Linear in Homogeneous R³:", font=FONT_SANS, font_size=20, weight=BOLD, color=EMERALD).move_to(RIGHT * 3.2 + UP * 1.75)
        hom_math = MathTex(
            r"H_{\mathbf{t}}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = "
            r"\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = "
            r"\begin{bmatrix} x+t_x \\ y+t_y \\ 1 \end{bmatrix}",
            font_size=23, color=EMERALD,
        ).move_to(RIGHT * 3.2 + UP * 0.45)
        proof_box = MathTex(
            r"T(\mathbf{u}+\mathbf{v}) = H_{\mathbf{t}}\mathbf{u} + H_{\mathbf{t}}\mathbf{v}, \qquad T(k\mathbf{u}) = k(H_{\mathbf{t}}\mathbf{u})",
            font_size=24, color=CYAN,
        ).move_to(DOWN * 1.25)
        cap_hom = make_caption("Pure matrix multiplication on R³ automatically satisfies additivity & scaling!")

        self.play(Write(fail_title), Write(fail_math), run_time=0.9)
        self.play(Write(hom_title), Write(hom_math), run_time=0.9)
        self.play(Write(proof_box), FadeIn(cap_hom), run_time=0.8)
        self.wait(0.35)

        # ── 8.3 D4: Rotation Then Shear != Shear Then Rotation ──────────────
        self.next_section("8.3 D4: Rotation Then Shear ≠ Shear Then Rotation")
        self.play(FadeOut(VGroup(fail_title, fail_math, hom_title, hom_math, proof_box, cap_hom)), run_time=0.45)

        d4_left = MathTex(
            r"K R(90^\circ) = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}",
            font_size=24, color=CYAN,
        ).move_to(LEFT * 3.3 + UP * 1.72)
        d4_right = MathTex(
            r"R(90^\circ) K = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}",
            font_size=24, color=AMBER,
        ).move_to(RIGHT * 3.3 + UP * 1.72)

        pl_l = make_plane([-2, 2, 1], [-2, 2, 1], 2.55, 2.55).move_to(LEFT * 3.3 + DOWN * 0.72)
        sq_l = Polygon(pl_l.c2p(0, 0), pl_l.c2p(1, 0), pl_l.c2p(1, 1), pl_l.c2p(0, 1), color=CYAN, fill_color=CYAN, fill_opacity=0.32)
        kr_poly = Polygon(pl_l.c2p(0, 0), pl_l.c2p(1, 1), pl_l.c2p(0, 1), pl_l.c2p(-1, 0), color=CYAN, fill_color=CYAN, fill_opacity=0.38)

        pl_r = make_plane([-2, 2, 1], [-2, 2, 1], 2.55, 2.55).move_to(RIGHT * 3.3 + DOWN * 0.72)
        sq_r = Polygon(pl_r.c2p(0, 0), pl_r.c2p(1, 0), pl_r.c2p(1, 1), pl_r.c2p(0, 1), color=AMBER, fill_color=AMBER, fill_opacity=0.32)
        rk_poly = Polygon(pl_r.c2p(0, 0), pl_r.c2p(0, 1), pl_r.c2p(-1, 2), pl_r.c2p(-1, 1), color=AMBER, fill_color=AMBER, fill_opacity=0.38)

        neq = MathTex(r"\neq", font_size=40, color=CORAL).move_to(DOWN * 0.72)
        cap_d4 = make_caption("Matrix multiplication is non-commutative: rotate-then-shear differs from shear-then-rotate!")

        self.play(Write(d4_left), Write(d4_right), Create(pl_l), Create(pl_r), FadeIn(sq_l), FadeIn(sq_r), run_time=0.9)
        self.play(Transform(sq_l, kr_poly), Transform(sq_r, rk_poly), Write(neq), FadeIn(cap_d4), run_time=1.2)
        self.wait(0.35)


# ==============================================================================
# SLIDE 9: PART D2, D3 & D5 — 3D CAMERA PROJECTION & 30° TILT
# ==============================================================================
class Scene09PartD2D3(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        # ── 9.1 D2: Camera Drops Depth z (Kernel = z-axis) ──────────────────
        self.next_section("9.1 D2: Camera P(x,y,z) = (x,y) Drops Depth z")
        header = make_header(
            "Part D2 & D3 · 3D Camera Projection & 30° Tilt",
            "How projecting onto the screen creates a blind-spot ray (kernel)",
            tag_text="PART D", tag_color=CORAL,
        )
        self.add_fixed_in_frame_mobjects(header)

        d2_math = MathTex(
            r"A_P = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}",
            font_size=26, color=CYAN,
        ).to_edge(LEFT, buff=0.65).shift(UP * 1.25)
        d2_info = MathTex(
            r"\ker(P) &= \operatorname{span}\{(0,0,1)^T\} \;\text{(not 1-to-1)} \\"
            r"\operatorname{range}(P) &= \mathbb{R}^2 \;\text{(onto)}",
            font_size=23, color=TEXT_WHITE,
        ).next_to(d2_math, DOWN, aligned_edge=LEFT, buff=0.28)
        cap_d2 = make_caption("All points Q, Q' along the z-axis collapse onto the exact same screen pixel!")
        self.add_fixed_in_frame_mobjects(d2_math, d2_info, cap_d2)

        axes3d = ThreeDAxes(
            x_range=[-2, 2, 1], y_range=[-2, 2, 1], z_range=[0, 3.5, 1],
            x_length=3.2, y_length=3.2, z_length=2.8,
            axis_config={"color": SLATE, "stroke_width": 1.6, "tip_length": 0.15, "tip_width": 0.12},
        ).shift(RIGHT * 2.8 + DOWN * 0.55)
        screen_sheet = Square(
            side_length=2.8, fill_color=CYAN, fill_opacity=0.14, stroke_color=CYAN, stroke_width=1.5
        ).move_to(axes3d.c2p(0, 0, 0))

        q1 = Dot3D(axes3d.c2p(0.0, 0.0, 1.2), color=AMBER, radius=0.09)
        q2 = Dot3D(axes3d.c2p(0.0, 0.0, 2.7), color=CORAL, radius=0.09)
        ray_z = DashedLine(axes3d.c2p(0, 0, 0), axes3d.c2p(0, 0, 3.1), color=AMBER, stroke_width=2.5)

        self.play(FadeIn(header), Write(d2_math), Write(d2_info), FadeIn(cap_d2), run_time=0.9)
        self.play(Create(axes3d), FadeIn(screen_sheet), Create(ray_z), FadeIn(q1), FadeIn(q2), run_time=0.8)
        self.play(q1.animate.move_to(axes3d.c2p(0, 0, 0)), q2.animate.move_to(axes3d.c2p(0, 0, 0)), run_time=1.3)
        self.wait(0.35)

        # ── 9.2 D3: Tilt 30° About x-axis -> New Kernel ─────────────────────
        self.next_section("9.2 D3: 30° Tilt Separates z-Points & Tilts Kernel")
        self.play(FadeOut(VGroup(q1, q2, ray_z)), run_time=0.4)

        d3_math = MathTex(
            r"A_P R_x(30^\circ) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{bmatrix}",
            font_size=24, color=AMBER,
        ).to_edge(LEFT, buff=0.55).shift(UP * 1.25)
        d3_rref = MathTex(
            r"\xrightarrow{\text{RREF}} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & -\tfrac{1}{\sqrt{3}} \end{bmatrix} \implies "
            r"\ker = \operatorname{span}\left\{\begin{bmatrix} 0 \\ \frac{1}{\sqrt{3}} \\ 1 \end{bmatrix}\right\}",
            font_size=21, color=EMERALD,
        ).next_to(d3_math, DOWN, aligned_edge=LEFT, buff=0.28)
        cap_d3 = make_caption("In Plain Words (D5): Tilting by 30° separates pure-z depths vertically & loses depth along the tilted ray!")

        self.add_fixed_in_frame_mobjects(d3_math, d3_rref, cap_d3)
        self.play(
            FadeOut(d2_math), FadeOut(d2_info), FadeOut(cap_d2),
            Write(d3_math), Write(d3_rref), FadeIn(cap_d3),
            run_time=0.9,
        )

        # Show tilted blind-spot ray (0, 1/sqrt(3), 1) in 3D + two points separated in y after tilt
        ray_tilted = DashedLine(
            axes3d.c2p(0, 0, 0),
            axes3d.c2p(0, 3.0 / np.sqrt(3), 3.0),
            color=EMERALD, stroke_width=2.6,
        )
        qt1 = Dot3D(axes3d.c2p(0, 1.2 / np.sqrt(3), 1.2), color=AMBER, radius=0.09)
        qt2 = Dot3D(axes3d.c2p(0, 2.6 / np.sqrt(3), 2.6), color=CORAL, radius=0.09)
        # Also show pure-z points now landing at DIFFERENT y-values on screen!
        pz_1 = Dot3D(axes3d.c2p(0.8, 0, 1.2), color=CYAN, radius=0.08)
        pz_2 = Dot3D(axes3d.c2p(0.8, 0, 2.5), color=CYAN, radius=0.08)
        proj_1 = Dot3D(axes3d.c2p(0.8, -0.6, 0), color=CYAN, radius=0.08)
        proj_2 = Dot3D(axes3d.c2p(0.8, -1.25, 0), color=CYAN, radius=0.08)

        self.play(Create(ray_tilted), FadeIn(qt1), FadeIn(qt2), FadeIn(pz_1), FadeIn(pz_2), run_time=0.8)
        self.play(Transform(pz_1, proj_1), Transform(pz_2, proj_2), run_time=1.1)
        self.wait(0.35)

        # ── 9.3 Closing Summary Card ────────────────────────────────────────
        self.next_section("9.3 Summary & Takeaways")
        self.play(
            FadeOut(VGroup(axes3d, screen_sheet, ray_tilted, qt1, qt2, pz_1, pz_2, d3_math, d3_rref, cap_d3)),
            run_time=0.5,
        )

        sum_title = Text("Key Takeaways — Project 5", font=FONT_SANS, font_size=28, weight=BOLD, color=CYAN).move_to(UP * 1.65)
        cards = VGroup(
            Text("Part A · 3 points uniquely solve H; 4 noisy points → Normal Equations; collinear → infinite family", font=FONT_SANS, font_size=17, color=TEXT_WHITE),
            Text("Part B · det(H) = 4 scales area; H⁻¹ undoes clicks; mirror flips orientation (det < 0)", font=FONT_SANS, font_size=17, color=AMBER),
            Text("Part C · Similarity maps form a 4D subspace; pure rotations fail; collinearity = dependence", font=FONT_SANS, font_size=17, color=EMERALD),
            Text("Part D · Homogeneous coords linearize translation; 3D→2D camera loses depth along its kernel", font=FONT_SANS, font_size=17, color=CORAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.30).move_to(DOWN * 0.2)
        thanks = Text("Thank You!  —  Questions?", font=FONT_SANS, font_size=20, weight=BOLD, color=SLATE).to_edge(DOWN, buff=0.85)

        self.add_fixed_in_frame_mobjects(sum_title, cards, thanks)
        self.play(FadeIn(sum_title), LaggedStart(*[FadeIn(c, shift=RIGHT * 0.15) for c in cards], lag_ratio=0.18), FadeIn(thanks), run_time=1.3)
        self.wait(0.5)
