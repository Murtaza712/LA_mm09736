# MATH 205 · Applied Course Project 5: Game Sprite and Camera
*Complete Walkthrough, Derivations & Study Notes*

> **Project Files:** `Project5 Sprite Camera.pdf` & `Project Rubric.pdf`  
> **Core Theme:** How games and AR apps place, undo, and project shapes with matrices (Modules 1–5).

---

## Table of Contents
- [0. Project Overview & Rubric Checklist](#0-project-overview--rubric-checklist)
- [1. The Problem Setup](#1-the-problem-setup)
- [2. Part A · Linear Systems (Module 1)](#2-part-a--linear-systems-module-1)
  - [A1. Solving the 3-Point System in One Gauss–Jordan Pass](#a1-solving-the-3-point-system-in-one-gaussjordan-pass)
  - [A2. 4-Point Overdetermined System & Least-Squares Best Fit](#a2-4-point-overdetermined-system--least-squares-best-fit)
  - [A3. Collinear Points & Parametric Solution Family](#a3-collinear-points--parametric-solution-family)
  - [A4. In Plain Words](#a4-in-plain-words)
- [3. Part B · Matrices and Determinants (Module 2)](#3-part-b--matrices-and-determinants-module-2)
  - [B1. Homogeneous Matrix $H$, $\det H$, and Area Scaling](#b1-homogeneous-matrix-h-det-h-and-area-scaling)
  - [B2. Finding $H^{-1}$ & Undoing a Mouse Click](#b2-finding-h-1--undoing-a-mouse-click)
  - [B3. Composing 2D Transformations & Non-Commutativity](#b3-composing-2d-transformations--non-commutativity)
  - [B4. In Plain Words](#b4-in-plain-words)
- [4. Part C · Subspaces, Span, Independence & Bases (Modules 3 & 4)](#4-part-c--subspaces-span-independence--bases-modules-3--4)
  - [C1. The Vector Space of $2 \times 3$ Affine Matrices](#c1-the-vector-space-of-2-times-3-affine-matrices)
  - [C2. The Subspace of Similarity Transformations](#c2-the-subspace-of-similarity-transformations)
  - [C3. Why Pure Rotations Do Not Form a Subspace](#c3-why-pure-rotations-do-not-form-a-subspace)
  - [C4. Linear Independence vs. Collinearity in Homogeneous Coordinates](#c4-linear-independence-vs-collinearity-in-homogeneous-coordinates)
  - [C5. In Plain Words](#c5-in-plain-words)
- [5. Part D · Linear Transformations (Module 5)](#5-part-d--linear-transformations-module-5)
  - [D1. Standard Matrices & Why Translation Needs Homogeneous Coordinates](#d1-standard-matrices--why-translation-needs-homogeneous-coordinates)
  - [D2. The 3D Camera Projection $P(x, y, z) = (x, y)$](#d2-the-3d-camera-projection-px-y-z--x-y)
  - [D3. Tilting the Model by $30^\circ$ Before Projecting](#d3-tilting-the-model-by-30circ-before-projecting)
  - [D4. Non-Commutativity of Rotation and Shear](#d4-non-commutativity-of-rotation-and-shear)
  - [D5. In Plain Words](#d5-in-plain-words)
- [6. Bonus Coding Implementation Plan (Python + Matplotlib)](#6-bonus-coding-implementation-plan-python--matplotlib)

---

## 0. Project Overview & Rubric Checklist

Before diving into the math, keep the grading structure in mind so no easy marks are lost:

| Deliverable | Marks | Key Requirements |
| :--- | :---: | :--- |
| **Written Report (PDF, max 6 pages)** | **10** (format) + **77** (math & words) | Hand work with **every row operation shown**; labelled figures; **contribution statement** listing who did what. |
| **Part A · Linear Systems** | **24** | Setup (7), hand elimination (10), solution type & parametric form (7). |
| **Part B · Matrices & Determinants** | **15** | $\det H$ & $H^{-1}$ (6), reuse/composition (6), meaning of $\det$ (3). |
| **Part C · Subspaces & Bases** | **15** | Both closure proofs on **general elements** (6), basis & dimension (6), failed axiom in non-example (3). |
| **Part D · Linear Transformations** | **15** | Standard matrices from $T(\mathbf{e}_i)$ (5), kernel/range from pivots & 1-to-1/onto (6), linearity proof & numerical counterexample (4). |
| **In Plain Words (A4, B4, C5, D5)** | **8** | 2 marks each. Must be **1–2 sentences in engineering language** (not matrix jargon) tied directly to the numbers. |
| **Demo Video (Group, $\le 8$ min)** | **10** | Peer-rated on Canvas. Cover: the tracking problem, how $H$ was found, $H^{-1}$ for mouse clicks, and what the camera loses. |
| **Canvas Comment (Individual)** | **3** | Post one comment listing **3 of the most interesting applications** seen across all projects. |
| **BONUS: Code (Optional)** | **+5** | Python/MATLAB script or notebook reproducing all hand results, plotting the sprite before/after, and animating the composed matrix. |

---

## 1. The Problem Setup

A triangular sprite has vertices in **sprite space**:
$$P_1 = (0, 0), \qquad P_2 = (4, 0), \qquad P_3 = (0, 3)$$

The game engine draws them on the **screen** at:
$$P'_1 = (5, 1), \qquad P'_2 = (5, 9), \qquad P'_3 = (-1, 1)$$

The placement is an unknown **2D affine map**:
$$x' = ax + by + t_x, \qquad y' = cx + dy + t_y$$

In **homogeneous coordinates**, each 2D point $(x, y)$ is written as $(x, y, 1)^T$, which turns the affine map into a single $3 \times 3$ matrix multiplication:
$$H = \begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = H \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

---

## 2. Part A · Linear Systems (Module 1)

### A1. Solving the 3-Point System in One Gauss–Jordan Pass

#### Step 1: Write the 6 equations
Plugging each pair $(x, y) \mapsto (x', y')$ into $x' = ax + by + t_x$ and $y' = cx + dy + t_y$:

**For the $x'$-coordinates (unknowns $a, b, t_x$):**
1. From $P_1(0,0) \mapsto P'_1(5,1)$: $\quad 0a + 0b + 1t_x = 5$
2. From $P_2(4,0) \mapsto P'_2(5,9)$: $\quad 4a + 0b + 1t_x = 5$
3. From $P_3(0,3) \mapsto P'_3(-1,1)$: $\quad 0a + 3b + 1t_x = -1$

**For the $y'$-coordinates (unknowns $c, d, t_y$):**
4. From $P_1(0,0) \mapsto P'_1(5,1)$: $\quad 0c + 0d + 1t_y = 1$
5. From $P_2(4,0) \mapsto P'_2(5,9)$: $\quad 4c + 0d + 1t_y = 9$
6. From $P_3(0,3) \mapsto P'_3(-1,1)$: $\quad 0c + 3d + 1t_y = 1$

Both systems share the exact same $3 \times 3$ coefficient matrix:
$$A = \begin{bmatrix} 0 & 0 & 1 \\ 4 & 0 & 1 \\ 0 & 3 & 1 \end{bmatrix}$$

#### Step 2: Solve both simultaneously in one Gauss–Jordan pass
We form the doubly-augmented matrix $[A \mid \mathbf{b}_x \mid \mathbf{b}_y]$:
$$\left[\begin{array}{ccc|c|c}
0 & 0 & 1 & 5 & 1 \\
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1
\end{array}\right]$$

1. **Swap $R_1 \leftrightarrow R_2$** to put a non-zero pivot in column 1:
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 1 & 5 & 9 \\
   0 & 0 & 1 & 5 & 1 \\
   0 & 3 & 1 & -1 & 1
   \end{array}\right]$$

2. **Swap $R_2 \leftrightarrow R_3$** to put a non-zero pivot in column 2:
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 1 & 5 & 9 \\
   0 & 3 & 1 & -1 & 1 \\
   0 & 0 & 1 & 5 & 1
   \end{array}\right]$$

3. **Eliminate column 3 above $R_3$** ($R_1 \leftarrow R_1 - R_3$ and $R_2 \leftarrow R_2 - R_3$):
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 0 & 0 & 8 \\
   0 & 3 & 0 & -6 & 0 \\
   0 & 0 & 1 & 5 & 1
   \end{array}\right]$$

4. **Scale pivots to $1$** ($R_1 \leftarrow \frac{1}{4}R_1$ and $R_2 \leftarrow \frac{1}{3}R_2$):
   $$\left[\begin{array}{ccc|c|c}
   1 & 0 & 0 & 0 & 2 \\
   0 & 1 & 0 & -2 & 0 \\
   0 & 0 & 1 & 5 & 1
   \end{array}\right]$$

#### Solution & Classification
* **Type:** **Unique solution** (3 pivots in 3 columns).
* **Values:**
  $$a = 0, \quad b = -2, \quad t_x = 5, \qquad c = 2, \quad d = 0, \quad t_y = 1$$

---

### A2. 4-Point Overdetermined System & Least-Squares Best Fit

A fourth point $P_4 = (4, 3)$ is measured on screen at $(-1.4, 9.3)$.

#### Step 1: Set up the 4-point system (8 equations)
The coefficient matrix $A_4$ is $4 \times 3$, and we have two RHS vectors $\mathbf{b}_x, \mathbf{b}_y \in \mathbb{R}^4$:
$$A_4 = \begin{bmatrix} 0 & 0 & 1 \\ 4 & 0 & 1 \\ 0 & 3 & 1 \\ 4 & 3 & 1 \end{bmatrix}, \qquad \mathbf{b}_x = \begin{bmatrix} 5 \\ 5 \\ -1 \\ -1.4 \end{bmatrix}, \qquad \mathbf{b}_y = \begin{bmatrix} 1 \\ 9 \\ 1 \\ 9.3 \end{bmatrix}$$

#### Step 2: Show inconsistency by row reduction
Augmenting $[A_4 \mid \mathbf{b}_x \mid \mathbf{b}_y]$:
$$\left[\begin{array}{ccc|c|c}
0 & 0 & 1 & 5 & 1 \\
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1 \\
4 & 3 & 1 & -1.4 & 9.3
\end{array}\right]$$

Perform the same initial swaps ($R_1 \leftrightarrow R_2$, then $R_2 \leftrightarrow R_3$):
$$\left[\begin{array}{ccc|c|c}
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1 \\
0 & 0 & 1 & 5 & 1 \\
4 & 3 & 1 & -1.4 & 9.3
\end{array}\right]$$

Eliminate column 1 in $R_4$ ($R_4 \leftarrow R_4 - R_1$):
$$\left[\begin{array}{ccc|c|c}
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1 \\
0 & 0 & 1 & 5 & 1 \\
0 & 3 & 0 & -6.4 & 0.3
\end{array}\right]$$

Eliminate column 2 in $R_4$ ($R_4 \leftarrow R_4 - R_2$):
$$\left[\begin{array}{ccc|c|c}
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1 \\
0 & 0 & 1 & 5 & 1 \\
0 & 0 & -1 & -5.4 & -0.7
\end{array}\right]$$

Eliminate column 3 in $R_4$ ($R_4 \leftarrow R_4 + R_3$):
$$\left[\begin{array}{ccc|c|c}
4 & 0 & 1 & 5 & 9 \\
0 & 3 & 1 & -1 & 1 \\
0 & 0 & 1 & 5 & 1 \\
0 & 0 & 0 & -0.4 & 0.3
\end{array}\right]$$

The last row reads $0 = -0.4$ (for $x'$) and $0 = 0.3$ (for $y'$). Both are contradictions, so the 4-point system is **inconsistent (no exact solution)**.

#### Step 3: Find the best fit using the Normal Equations ($A_4^T A_4 \mathbf{x} = A_4^T \mathbf{b}$)
First compute $A_4^T A_4$:
$$A_4^T A_4 = \begin{bmatrix} 0 & 4 & 0 & 4 \\ 0 & 0 & 3 & 3 \\ 1 & 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 4 & 0 & 1 \\ 0 & 3 & 1 \\ 4 & 3 & 1 \end{bmatrix} = \begin{bmatrix} 32 & 12 & 8 \\ 12 & 18 & 6 \\ 8 & 6 & 4 \end{bmatrix}$$

Now compute $A_4^T \mathbf{b}_x$ and $A_4^T \mathbf{b}_y$:
$$A_4^T \mathbf{b}_x = \begin{bmatrix} 0(5) + 4(5) + 0(-1) + 4(-1.4) \\ 0(5) + 0(5) + 3(-1) + 3(-1.4) \\ 5 + 5 - 1 - 1.4 \end{bmatrix} = \begin{bmatrix} 14.4 \\ -7.2 \\ 7.6 \end{bmatrix}$$
$$A_4^T \mathbf{b}_y = \begin{bmatrix} 0(1) + 4(9) + 0(1) + 4(9.3) \\ 0(1) + 0(9) + 3(1) + 3(9.3) \\ 1 + 9 + 1 + 9.3 \end{bmatrix} = \begin{bmatrix} 73.2 \\ 30.9 \\ 20.3 \end{bmatrix}$$

Solve $[A_4^T A_4 \mid A_4^T \mathbf{b}_x \mid A_4^T \mathbf{b}_y]$ by row reduction:
$$\left[\begin{array}{ccc|c|c}
32 & 12 & 8 & 14.4 & 73.2 \\
12 & 18 & 6 & -7.2 & 30.9 \\
8 & 6 & 4 & 7.6 & 20.3
\end{array}\right]$$

1. $R_1 \leftrightarrow R_3$, then $R_1 \leftarrow \frac{1}{8}R_1$:
   $$\left[\begin{array}{ccc|c|c}
   1 & 0.75 & 0.5 & 0.95 & 2.5375 \\
   12 & 18 & 6 & -7.2 & 30.9 \\
   32 & 12 & 8 & 14.4 & 73.2
   \end{array}\right]$$
2. $R_2 \leftarrow R_2 - 12R_1$ and $R_3 \leftarrow R_3 - 32R_1$:
   $$\left[\begin{array}{ccc|c|c}
   1 & 0.75 & 0.5 & 0.95 & 2.5375 \\
   0 & 9 & 0 & -18.6 & 0.45 \\
   0 & -12 & -8 & -16 & -8
   \end{array}\right]$$
3. $R_2 \leftarrow \frac{1}{9}R_2$:
   $$\left[\begin{array}{ccc|c|c}
   1 & 0.75 & 0.5 & 0.95 & 2.5375 \\
   0 & 1 & 0 & -31/15 & 0.05 \\
   0 & -12 & -8 & -16 & -8
   \end{array}\right]$$
4. $R_3 \leftarrow R_3 + 12R_2$, then $R_3 \leftarrow -\frac{1}{8}R_3$:
   $$\left[\begin{array}{ccc|c|c}
   1 & 0.75 & 0.5 & 0.95 & 2.5375 \\
   0 & 1 & 0 & -31/15 & 0.05 \\
   0 & 0 & 1 & 5.1 & 0.925
   \end{array}\right]$$
5. Back-substitute ($R_1 \leftarrow R_1 - 0.75R_2 - 0.5R_3$):
   $$\left[\begin{array}{ccc|c|c}
   1 & 0 & 0 & -0.05 & 2.0375 \\
   0 & 1 & 0 & -31/15 & 0.05 \\
   0 & 0 & 1 & 5.1 & 0.925
   \end{array}\right]$$

#### Best-Fit Solution & Comparison
* **Best-fit parameters:**
  $$(a, b, t_x) = \left(-0.05,\; -\frac{31}{15} \approx -2.0667,\; 5.1\right), \qquad (c, d, t_y) = (2.0375,\; 0.05,\; 0.925)$$
* **Comparison with A1:** The exact 3-point map from A1 would send $P_4(4,3)$ to $(-1, 9)$. Because the measured point $(-1.4, 9.3)$ has small measurement noise $(-0.4, +0.3)$, least-squares slightly perturbs every parameter from $(0, -2, 5)$ and $(2, 0, 1)$ to spread the residual error evenly across all four points.

---

### A3. Collinear Points & Parametric Solution Family

Move $P_3$ to $(8, 0)$, so the three sprite points are $(0,0), (4,0), (8,0)$ with screen images $(5,1), (5,9), (5,17)$.

#### Step 1: Row reduce $[A_{\text{col}} \mid \mathbf{b}_x \mid \mathbf{b}_y]$
$$\left[\begin{array}{ccc|c|c}
0 & 0 & 1 & 5 & 1 \\
4 & 0 & 1 & 5 & 9 \\
8 & 0 & 1 & 5 & 17
\end{array}\right]$$

1. Swap $R_1 \leftrightarrow R_2$:
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 1 & 5 & 9 \\
   0 & 0 & 1 & 5 & 1 \\
   8 & 0 & 1 & 5 & 17
   \end{array}\right]$$
2. $R_3 \leftarrow R_3 - 2R_1$:
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 1 & 5 & 9 \\
   0 & 0 & 1 & 5 & 1 \\
   0 & 0 & -1 & -5 & -1
   \end{array}\right]$$
3. $R_3 \leftarrow R_3 + R_2$, and $R_1 \leftarrow R_1 - R_2$:
   $$\left[\begin{array}{ccc|c|c}
   4 & 0 & 0 & 0 & 8 \\
   0 & 0 & 1 & 5 & 1 \\
   0 & 0 & 0 & 0 & 0
   \end{array}\right]$$
4. $R_1 \leftarrow \frac{1}{4}R_1$:
   $$\left[\begin{array}{ccc|c|c}
   1 & 0 & 0 & 0 & 2 \\
   0 & 0 & 1 & 5 & 1 \\
   0 & 0 & 0 & 0 & 0
   \end{array}\right]$$

#### Classification & Parametric Form
* **Type:** **Infinitely many solutions** (consistent system with a row of zeros; column 2 has no pivot, so $b$ and $d$ are **free variables**).
* Let $b = s \in \mathbb{R}$ and $d = t \in \mathbb{R}$. Then:
  $$\begin{bmatrix} a \\ b \\ t_x \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 5 \end{bmatrix} + s \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} c \\ d \\ t_y \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} + t \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \qquad s, t \in \mathbb{R}$$
  Equivalently, $H = \begin{bmatrix} 0 & s & 5 \\ 2 & t & 1 \\ 0 & 0 & 1 \end{bmatrix}$ for any $s, t \in \mathbb{R}$.

---

### A4. In Plain Words

> **Engineering Interpretation:** When all three tracked points on an AR marker lie in a straight line (here along $y=0$), the camera observations give zero information about how the marker is stretched, sheared, or tilted perpendicular to that line (the $y$-coefficients $b$ and $d$ can take any values $s, t \in \mathbb{R}$). Consequently, the AR app cannot uniquely recover the marker's 2D orientation or scale—an infinite family of distorted transforms all match the same three dots.

---

## 3. Part B · Matrices and Determinants (Module 2)

### B1. Homogeneous Matrix $H$, $\det H$, and Area Scaling

From A1, the $3 \times 3$ homogeneous matrix is:
$$H = \begin{bmatrix} 0 & -2 & 5 \\ 2 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}$$

#### Determinant of $H$
Expanding by cofactors along Row 3:
$$\det H = 0 - 0 + 1 \cdot \begin{vmatrix} 0 & -2 \\ 2 & 0 \end{vmatrix} = (0)(0) - (-2)(2) = 4$$

#### Area Comparison
* **Original sprite triangle** ($P_1(0,0), P_2(4,0), P_3(0,3)$):  
  Right triangle with base $4$ (along $x$-axis) and height $3$ (along $y$-axis):
  $$\text{Area}_{\text{before}} = \frac{1}{2}(4)(3) = 6$$
* **Transformed screen triangle** ($P'_1(5,1), P'_2(5,9), P'_3(-1,1)$):  
  Side $P'_1 P'_2 = (0, 8)$ (vertical, length $8$) and side $P'_1 P'_3 = (-6, 0)$ (horizontal, length $6$). Since they are perpendicular, it is a right triangle:
  $$\text{Area}_{\text{after}} = \frac{1}{2}(6)(8) = 24$$
* **Ratio:**
  $$\frac{\text{Area}_{\text{after}}}{\text{Area}_{\text{before}}} = \frac{24}{6} = 4 = |\det H|$$
  The determinant $4$ matches the exact area scaling factor.

---

### B2. Finding $H^{-1}$ & Undoing a Mouse Click

We find $H^{-1}$ by Gauss–Jordan elimination on $[H \mid I_3]$:
$$\left[\begin{array}{ccc|ccc}
0 & -2 & 5 & 1 & 0 & 0 \\
2 & 0 & 1 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 0 & 1
\end{array}\right]$$

1. Swap $R_1 \leftrightarrow R_2$:
   $$\left[\begin{array}{ccc|ccc}
   2 & 0 & 1 & 0 & 1 & 0 \\
   0 & -2 & 5 & 1 & 0 & 0 \\
   0 & 0 & 1 & 0 & 0 & 1
   \end{array}\right]$$
2. Eliminate column 3 ($R_1 \leftarrow R_1 - R_3$, $R_2 \leftarrow R_2 - 5R_3$):
   $$\left[\begin{array}{ccc|ccc}
   2 & 0 & 0 & 0 & 1 & -1 \\
   0 & -2 & 0 & 1 & 0 & -5 \\
   0 & 0 & 1 & 0 & 0 & 1
   \end{array}\right]$$
3. Scale pivots ($R_1 \leftarrow \frac{1}{2}R_1$, $R_2 \leftarrow -\frac{1}{2}R_2$):
   $$\left[\begin{array}{ccc|ccc}
   1 & 0 & 0 & 0 & \frac{1}{2} & -\frac{1}{2} \\
   0 & 1 & 0 & -\frac{1}{2} & 0 & \frac{5}{2} \\
   0 & 0 & 1 & 0 & 0 & 1
   \end{array}\right]$$

Thus:
$$H^{-1} = \begin{bmatrix} 0 & \frac{1}{2} & -\frac{1}{2} \\ -\frac{1}{2} & 0 & \frac{5}{2} \\ 0 & 0 & 1 \end{bmatrix}$$

#### Converting a mouse click at $(3, 3)$
$$\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = H^{-1} \begin{bmatrix} 3 \\ 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 0(3) + \frac{1}{2}(3) - \frac{1}{2}(1) \\ -\frac{1}{2}(3) + 0(3) + \frac{5}{2}(1) \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$$
The screen click $(3, 3)$ corresponds to sprite coordinate **$(1, 1)$**. *(Check: $H(1,1,1)^T = (-2+5,\; 2+1,\; 1)^T = (3,3,1)^T$.)*

---

### B3. Composing 2D Transformations & Non-Commutativity

The three $2 \times 2$ matrices are:
* **Rotate by $30^\circ$:**
  $$R(30^\circ) = \begin{bmatrix} \cos 30^\circ & -\sin 30^\circ \\ \sin 30^\circ & \cos 30^\circ \end{bmatrix} = \begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$$
* **Scale $x$ by $2$ and $y$ by $1$:**
  $$S = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$$
* **Mirror in the $x$-axis:**
  $$F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$

#### 1. Composing in order: rotate $30^\circ$, then scale, then mirror
Because transformations act on the left of column vectors, the product is $M = F_x S R(30^\circ)$:
$$S R(30^\circ) = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} = \begin{bmatrix} \sqrt{3} & -1 \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$$
$$M = F_x (S R(30^\circ)) = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} \sqrt{3} & -1 \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} = \begin{bmatrix} \sqrt{3} & -1 \\ -\frac{1}{2} & -\frac{\sqrt{3}}{2} \end{bmatrix}$$

#### 2. Reversing rotate and scale
If we scale first and then rotate ($R(30^\circ) S$):
$$R(30^\circ) S = \begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} \sqrt{3} & -\frac{1}{2} \\ 1 & \frac{\sqrt{3}}{2} \end{bmatrix} \neq S R(30^\circ)$$
Non-uniform scaling stretches along the axes, so doing it before vs. after a rotation produces a different shape/orientation.

#### 3. Mirror makes the determinant negative
$$\det(M) = \det(F_x)\det(S)\det(R(30^\circ)) = (-1)(2)(1) = -2 < 0$$
Direct check: $\det(M) = (\sqrt{3})\left(-\frac{\sqrt{3}}{2}\right) - (-1)\left(-\frac{1}{2}\right) = -\frac{3}{2} - \frac{1}{2} = -2$.

#### 4. Check rotation with Extra Fact (1): $R^T R = I$
$$R^T R = \begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} \begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} = \begin{bmatrix} \frac{3}{4} + \frac{1}{4} & -\frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4} \\ -\frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{4} & \frac{1}{4} + \frac{3}{4} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_2$$

---

### B4. In Plain Words

> **Engineering Interpretation:** A **negative determinant** ($\det = -2$) means the sprite has been flipped inside-out (mirror-reflected), reversing clockwise/counterclockwise vertex order while still scaling area by $|\det| = 2$. A **determinant of zero** means the sprite has been squashed flat onto a line or a single point (zero area on screen), making it impossible to invert the map to recover mouse clicks.

---

## 4. Part C · Subspaces, Span, Independence & Bases (Modules 3 & 4)

### C1. The Vector Space of $2 \times 3$ Affine Matrices

Every $2 \times 3$ matrix $M = \begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix}$ can be written as a unique linear combination of the six elementary matrices:
$$E_{11} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad E_{12} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad E_{13} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$$
$$E_{21} = \begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix}, \quad E_{22} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}, \quad E_{23} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

Specifically:
$$\begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} = a E_{11} + b E_{12} + t_x E_{13} + c E_{21} + d E_{22} + t_y E_{23}$$
Since setting this equal to the zero matrix forces $a = b = t_x = c = d = t_y = 0$, the set $\{E_{11}, E_{12}, E_{13}, E_{21}, E_{22}, E_{23}\}$ is linearly independent and spans $M_{2\times 3}$, so it is a basis. The six unknowns $(a, b, t_x, c, d, t_y)$ from A1 are literally the **coordinate vector** $(0, -2, 5, 2, 0, 1)^T$ of the A1 matrix relative to this basis.

---

### C2. The Subspace of Similarity Transformations

Let $W = \left\{ \begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix} : a, b, t_x, t_y \in \mathbb{R} \right\}$.

#### 1. Subspace Proof (General Elements)
* **Non-empty (Zero vector):** Choosing $a = b = t_x = t_y = 0$ gives $\begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} \in W$.
* **Closure under addition:** Let $U = \begin{bmatrix} a_1 & -b_1 & t_{x1} \\ b_1 & a_1 & t_{y1} \end{bmatrix} \in W$ and $V = \begin{bmatrix} a_2 & -b_2 & t_{x2} \\ b_2 & a_2 & t_{y2} \end{bmatrix} \in W$. Then:
  $$U + V = \begin{bmatrix} (a_1 + a_2) & -(b_1 + b_2) & (t_{x1} + t_{x2}) \\ (b_1 + b_2) & (a_1 + a_2) & (t_{y1} + t_{y2}) \end{bmatrix} \in W$$
  (diagonal entries match, off-diagonal entries are negatives of each other).
* **Closure under scalar multiplication:** For any $k \in \mathbb{R}$:
  $$kU = \begin{bmatrix} ka_1 & -(kb_1) & kt_{x1} \\ kb_1 & ka_1 & kt_{y1} \end{bmatrix} \in W$$
Hence $W$ is a **subspace** of $M_{2 \times 3}$.

#### 2. Basis and Dimension
Factoring any element of $W$ by its 4 free parameters:
$$\begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix} = a \underbrace{\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}}_{B_1} + b \underbrace{\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \end{bmatrix}}_{B_2} + t_x \underbrace{\begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}}_{B_3} + t_y \underbrace{\begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}}_{B_4}$$
* **Spanning:** By construction, $\text{span}\{B_1, B_2, B_3, B_4\} = W$.
* **Linear independence:** $aB_1 + bB_2 + t_x B_3 + t_y B_4 = \mathbf{0} \implies \begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} \implies a = b = t_x = t_y = 0$.
* **Dimension:** $\dim(W) = 4$.

#### 3. Does A1's answer lie in $W$?
In A1 we found $\begin{bmatrix} 0 & -2 & 5 \\ 2 & 0 & 1 \end{bmatrix}$. This matches $\begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix}$ with $a = 0, b = 2, t_x = 5, t_y = 1$ (it is $0 B_1 + 2 B_2 + 5 B_3 + 1 B_4$). **Yes**, A1's transformation lies in $W$ (it is a $90^\circ$ rotation, uniform scale by $2$, and translation by $(5,1)$).

---

### C3. Why Pure Rotations Do Not Form a Subspace

Pure rotations require $a^2 + b^2 = 1$ (with $t_x = t_y = 0$). This set fails the subspace axioms:
* **Fails Zero Vector Axiom:** For the zero matrix ($a=0, b=0$), $0^2 + 0^2 = 0 \neq 1$, so $\mathbf{0}$ is not in the set.
* **Fails Closure under Scalar Multiplication:** Take the identity rotation $I$ ($a=1, b=0$, so $1^2+0^2=1$) and scalar $k = 2$. Then $2I$ has $a=2, b=0$, giving $2^2 + 0^2 = 4 \neq 1$.
* **Fails Closure under Addition:** $I + I = 2I$ also has $2^2 + 0^2 = 4 \neq 1$.

---

### C4. Linear Independence vs. Collinearity in Homogeneous Coordinates

#### 1. Original points: $(0,0,1)^T, (4,0,1)^T, (0,3,1)^T$
Form the matrix with these vectors as columns and take the determinant (cofactor expansion on column 1):
$$\det \begin{bmatrix} 0 & 4 & 0 \\ 0 & 0 & 3 \\ 1 & 1 & 1 \end{bmatrix} = 1 \cdot \begin{vmatrix} 4 & 0 \\ 0 & 3 \end{vmatrix} = 12 \neq 0$$
Since the determinant is non-zero, the three homogeneous vectors are **linearly independent**.

#### 2. Collinear points in A3: $(0,0,1)^T, (4,0,1)^T, (8,0,1)^T$
Notice that:
$$\begin{bmatrix} 8 \\ 0 \\ 1 \end{bmatrix} = 2\begin{bmatrix} 4 \\ 0 \\ 1 \end{bmatrix} - 1\begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$$
The third vector is a linear combination of the first two, so the three vectors are **linearly dependent**. Since these three vectors are the exact rows of the coefficient matrix $A_{\text{col}}$ in A3, linear dependence guarantees $\text{rank}(A_{\text{col}}) < 3$, which is why A3 has a free variable and cannot have a unique solution.

---

### C5. In Plain Words

> **Engineering Interpretation:** "Dimension 4" means that any similarity placement of a sprite (rotate, uniformly scale, and translate) is completely controlled by just **4 independent sliders/numbers**—two for rotation-and-scale ($a, b$) and two for screen position ($t_x, t_y$)—rather than all 6 parameters of a general affine map (which also allows shearing and non-uniform stretching).

---

## 5. Part D · Linear Transformations (Module 5)

### D1. Standard Matrices & Why Translation Needs Homogeneous Coordinates

For any linear transformation $T: \mathbb{R}^2 \to \mathbb{R}^2$, its standard matrix is $[T(\mathbf{e}_1) \;\; T(\mathbf{e}_2)]$:

1. **Rotation by $\theta$:**
   $T(\mathbf{e}_1) = (\cos\theta, \sin\theta)^T$, $T(\mathbf{e}_2) = (-\sin\theta, \cos\theta)^T \implies R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$.
2. **Uniform scaling by $k$:**
   $T(\mathbf{e}_1) = (k, 0)^T$, $T(\mathbf{e}_2) = (0, k)^T \implies S_k = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}$.
3. **Reflection in the $x$-axis:**
   $T(\mathbf{e}_1) = (1, 0)^T$, $T(\mathbf{e}_2) = (0, -1)^T \implies F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$.
4. **Horizontal shear $(x, y) \mapsto (x + ky, y)$:**
   $T(\mathbf{e}_1) = (1, 0)^T$, $T(\mathbf{e}_2) = (k, 1)^T \implies K = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$.

#### Why Translation Is Not Linear on $\mathbb{R}^2$ (but Is Linear in Homogeneous Coordinates)
Consider translation $T(x, y) = (x + 5, y + 1)$:
* **Failure on $\mathbb{R}^2$:** Every linear map must send $\mathbf{0}$ to $\mathbf{0}$, yet $T(0, 0) = (5, 1) \neq (0, 0)$. Numerically, $T(2(1, 0)) = T(2, 0) = (7, 1)$, whereas $2T(1, 0) = 2(6, 1) = (12, 2) \neq (7, 1)$. So $T(c\mathbf{u}) \neq cT(\mathbf{u})$.
* **Linear in homogeneous coordinates:** Lifting $(x, y)$ to $(x, y, 1)^T \in \mathbb{R}^3$ turns translation into a **shear in 3D** represented by a $3 \times 3$ matrix:
  $$\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_x \\ y + t_y \\ 1 \end{bmatrix}$$
  This $3 \times 3$ matrix multiplication *is* a genuine linear transformation on $\mathbb{R}^3$ (fixing the origin $(0,0,0)^T$ while shifting the $z=1$ slice).

---

### D2. The 3D Camera Projection $P(x, y, z) = (x, y)$

#### 1. Proof of Linearity
For any $\mathbf{u} = (x_1, y_1, z_1)^T$, $\mathbf{v} = (x_2, y_2, z_2)^T \in \mathbb{R}^3$ and $c \in \mathbb{R}$:
* $P(\mathbf{u} + \mathbf{v}) = P(x_1+x_2,\; y_1+y_2,\; z_1+z_2) = (x_1+x_2,\; y_1+y_2) = P(\mathbf{u}) + P(\mathbf{v})$.
* $P(c\mathbf{u}) = P(cx_1, cy_1, cz_1) = (cx_1, cy_1) = cP(\mathbf{u})$.

#### 2. Standard Matrix
Evaluating $P(\mathbf{e}_1) = (1, 0)^T$, $P(\mathbf{e}_2) = (0, 1)^T$, $P(\mathbf{e}_3) = (0, 0)^T$:
$$A_P = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$$

#### 3. Kernel, Range, One-to-One, and Onto (from Pivots)
$A_P$ is already in RREF with **2 pivots** (in columns 1 and 2; column 3 is a free variable):
* **Kernel (Line of Sight):** Setting $A_P \mathbf{x} = \mathbf{0}$ gives $x = 0, y = 0$, and $z$ free:
  $$\ker(P) = \left\{ \begin{bmatrix} 0 \\ 0 \\ z \end{bmatrix} : z \in \mathbb{R} \right\} = \text{span}\left\{\begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}\right\}$$
* **Range:** Both rows have pivots, so the columns span all of $\mathbb{R}^2$:
  $$\text{range}(P) = \mathbb{R}^2$$
* **One-to-one?** **No**, because $\ker(P) \neq \{\mathbf{0}\}$ (entire $z$-axis collapses to $(0,0)$).
* **Onto?** **Yes**, because $\text{range}(P) = \mathbb{R}^2$ (every screen pixel $(x,y)$ is hit by $(x, y, 0)^T$).

---

### D3. Tilting the Model by $30^\circ$ Before Projecting

Given $R_x(30^\circ) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ 0 & \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$:

#### 1. Standard Matrix of $P R_x(30^\circ)$
$$A_P R_x(30^\circ) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ 0 & \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \frac{\sqrt{3}}{2} & -\frac{1}{2} \end{bmatrix}$$

#### 2. New Kernel
Solve $A_P R_x(30^\circ) \mathbf{x} = \mathbf{0}$:
1. $x = 0$
2. $\frac{\sqrt{3}}{2} y - \frac{1}{2} z = 0 \implies z = \sqrt{3}\, y$

With $y = t \in \mathbb{R}$ as the free variable:
$$\ker(P R_x(30^\circ)) = \text{span}\left\{ \begin{bmatrix} 0 \\ 1 \\ \sqrt{3} \end{bmatrix} \right\}$$

---

### D4. Non-Commutativity of Rotation and Shear

Using the matrices from D1 with $\theta = 90^\circ$ ($R(90^\circ) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$) and shear $k = 1$ ($K = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$):
* **Rotation then shear:**
  $$K R(90^\circ) = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$$
* **Shear then rotation:**
  $$R(90^\circ) K = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}$$
Since $K R(90^\circ) \neq R(90^\circ) K$, the order of rotation and shear matters.

---

### D5. In Plain Words

> **Engineering Interpretation:** Because the camera's kernel is an entire 1D line (every 3D point $(x, y, z)$ with the same $(x, y)$ maps to the exact same screen pixel), a single screen point throws away all depth $z$ along the line of sight. Tilting the model by $30^\circ$ in D3 rotates that lost line of sight by $30^\circ$ in the $yz$-plane (along $(0, 1, \sqrt{3})^T$), so points at different $z$-depths now separate vertically on screen and depth along the tilted ray is what gets lost instead.

---

## 6. Bonus Coding Implementation Plan (Python + Matplotlib)

When we implement the **+5 Bonus Notebook** later, here is what it will do to satisfy every rubric requirement:
1. **Numerical Verification (Parts A–D):**
   * Solve A1 via `numpy.linalg.solve`, A2 via normal equations $(A^T A)^{-1} A^T \mathbf{b}$, and verify A3's rank/nullspace.
   * Compute $\det(H)$ and $H^{-1}$, verify $H^{-1}(3, 3, 1)^T = (1, 1, 1)^T$, and check all B3 and D1–D4 matrix products.
2. **Sprite Plotting (Triangle + Custom PNG Sprite):**
   * Plot the original triangle $P_1, P_2, P_3$ and its transformed image $P'_1, P'_2, P'_3$, plus the mouse-click round-trip $(3,3) \leftrightarrow (1,1)$.
   * Load a downloaded PNG sprite (`matplotlib.image.imread`), map its pixel coordinates/corners through $H$ and the B3 sequence ($R(30^\circ) \to S \to F_x$), and display the sprite **before and after each step**.
3. **Animation:**
   * Use `matplotlib.animation.FuncAnimation` to smoothly interpolate the composed B3 transformation (and/or $H$) over time so you can show the live animation in your demo video.
