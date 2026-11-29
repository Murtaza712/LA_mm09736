# Linear Algebra - Comprehensive Course Notes (MATH 205)
*Compiled by Muhammad Murtaza (mm09736)*

> **Primary Video Resource:** [Khan Academy - Linear Algebra: Vectors and Spaces Playlist](https://youtube.com/playlist?list=PLFD0EB975BA0CC1E0&si=iGs-3q68QXF9kTuJ)

## Table of Contents
- [1. Linear Equations & Systems](#1-linear-equations--systems)
  - [The Matrix Form ($Ax = b$)](#the-matrix-form-ax--b)
  - [The Geometry of Solutions (2D)](#the-geometry-of-solutions-2d)
- [2. Matrix Fundamentals](#2-matrix-fundamentals)
  - [What is a Matrix?](#what-is-a-matrix)
  - [Special Matrices](#special-matrices)
  - [Basic Operations & Properties](#basic-operations--properties)
- [3. Matrix Multiplication ($AB$)](#3-matrix-multiplication-ab)
  - [The Compatibility Rule](#the-compatibility-rule)
  - [Example: Row by Column Multiplication](#example-row-by-column-multiplication)
  - [Crucial Properties](#crucial-properties)
- [4. Inverses & Determinants](#4-inverses--determinants)
  - [Inverse Matrices ($A^{-1}$)](#inverse-matrices-a-1)
  - [Introduction to Determinants](#introduction-to-determinants)
- [5. Elementary Matrices & The Master Theorem](#5-elementary-matrices--the-master-theorem)
  - [Elementary Row Operations (EROs) & Elementary Matrices](#elementary-row-operations-eros--elementary-matrices)
  - [Theorem 1.5.2 (Invertibility of Elementary Matrices)](#theorem-1-5-2)
  - [Theorem 1.4.3 (RREF of a Square Matrix)](#theorem-1-4-3)
  - [Theorem 1.5.3 (Equivalent Statements / The "Master Theorem")](#theorem-1-5-3)
  - [Theorem 1.6.1 (Number of Solutions to a Linear System)](#theorem-1-6-1)
  - [Theorem 1.6.2 (Solving Linear Systems with Inverses)](#theorem-1-6-2)
  - [Theorem 1.6.4 (Equivalent Statements / Continuation of Master Theorem)](#theorem-1-6-4)
- [6. Methods for Solving Systems ($Ax = b$)](#6-methods-for-solving-systems-ax--b)
  - [Method 1: The Inverse Method (Using $[A | I]$)](#method-1-the-inverse-method-using-a--i)
  - [Method 2: Gaussian Elimination (Row-Echelon Form - REF)](#method-2-gaussian-elimination-row-echelon-form---ref)
  - [Method 3: Gauss-Jordan Elimination (Reduced Row-Echelon Form - RREF)](#method-3-gauss-jordan-elimination-reduced-row-echelon-form---rref)
  - [How Many Solutions? Three Possibilities (via RREF)](#how-many-solutions-three-possibilities-via-rref)
  - [Free Variables & Parametric Form](#free-variables--parametric-form)
- [7. LU Decomposition](#7-lu-decomposition)
  - [Conditions for LU Decomposition](#conditions-for-lu-decomposition)
  - [The Shortcut Method: Build $L$ While You Build $U$](#the-shortcut-method-build-l-while-you-build-u)
  - [How to Solve $Ax = b$ using LU Decomposition](#how-to-solve-ax--b-using-lu-decomposition)
- [8. Determinants and Their Properties](#8-determinants-and-their-properties)
  - [What is a Determinant? (A Layman's Intro)](#what-is-a-determinant-a-laymans-intro)
  - [How Row Operations (EROs) Affect Determinants](#how-row-operations-eros-affect-determinants)
  - [Theorem 2.2.4 (Determinants of Elementary Matrices)](#theorem-2-2-4)
  - [Redundancy = Zero](#redundancy--zero)
  - [The Big Trap: Addition](#the-big-trap-addition)
  - [The Multiplicative Properties](#the-multiplicative-properties)
  - [Determinants and the Master Theorem](#determinants-and-the-master-theorem)
    - [Theorem 2.3.3 (Determinant Test for Invertibility)](#theorem-2-3-3)
    - [Theorem 2.3.6 (Equivalent Statements / The Master Theorem - Expanded)](#theorem-2-3-6)
- [9. Finding Determinants using Cofactor Expansions](#9-finding-determinants-using-cofactor-expansions)
  - [Minors and Cofactors](#minors-and-cofactors)
  - [Theorem 2.1.1 (Expansions by Cofactors)](#theorem-2-1-1)
  - [Determinants of Triangular Matrices](#determinants-of-triangular-matrices)
  - [The Adjoint Matrix ($Adj(A)$)](#the-adjoint-matrix-adja)
  - [Geometric Intuition: Why the Inverse Formula Works](#geometric-intuition-why-the-inverse-formula-works)
- [10. Cramer's Rule](#10-cramers-rule)
- [11. Vectors in 2D & 3D (Refresher)](#11-vectors-in-2d--3d-refresher)
  - [Vector Basics & Length](#vector-basics--length)
  - [The Dot Product](#the-dot-product)
  - [Projections (Splitting a Vector)](#projections-splitting-a-vector)
  - [Direction Cosines](#direction-cosines)
- [12. Euclidean n-Space ($\mathbb{R}^n$)](#12-euclidean-n-space-rn)
- [13. General Vector Spaces & Subspaces](#13-general-vector-spaces--subspaces)
  - [Motivation: Why "General" Vector Spaces?](#1-motivation-why-general-vector-spaces)
  - [The 10 Axioms of a Vector Space](#2-the-10-axioms-of-a-vector-space)
  - [The "Hall of Fame": Standard Vector Spaces](#3-the-hall-of-fame-standard-vector-spaces)
  - [Exam Strategy: Proving vs. Disproving](#4-exam-strategy-proving-vs-disproving-a-vector-space)
  - [Subspaces & The Subspace Test](#subspaces--the-subspace-test)
  - [Solution Space of $Ax = 0$ (Null Space)](#solution-space-of-ax--0-null-space)
  - [Linear Combinations & Span](#linear-combinations--span)
    - [Theorem 5.2.3 (Span is a Subspace)](#theorem-5-2-3)
  - [Linear Dependence & Linear Independence](#linear-dependence--linear-independence)
    - [Theorem 5.3.1 (The Redundancy Equivalence Theorem)](#theorem-5-3-1)
    - [Theorem 5.3.2 (Zero Vector and Two-Vector Dependency)](#theorem-5-3-2)
    - [Theorem 5.3.3 (More Vectors than Dimensions in $\mathbb{R}^n$)](#theorem-5-3-3)
  - [Comprehensive Worked Examples](#comprehensive-worked-examples)
  - [Basis of a Subspace](#basis-of-a-subspace)
    - [Theorem (Uniqueness of Basis Representation)](#theorem-uniqueness-basis)
  - [The Null Space of a Matrix & Finding its Basis](#the-null-space-of-a-matrix--finding-its-basis)
    - [Theorem (Null Space & Linear Independence Equivalence)](#theorem-null-independence)
  - [The Column Space of a Matrix](#the-column-space-of-a-matrix)
    - [Theorem (Solvability of $Ax = b$ via Column Space)](#theorem-column-space-consistency)
  - [Finding Bases for Null Space & Column Space (Unified Walkthrough)](#finding-bases-for-null-space--column-space-unified-walkthrough)
  - [Rank, Nullity & The Rank-Nullity Theorem](#rank-nullity--the-rank-nullity-theorem)
    - [Theorem (The Rank-Nullity Theorem / Dimension Theorem)](#theorem-rank-nullity)
- [14. Linear Transformations](#14-linear-transformations)
  - [Functions, Mappings, Domain, Codomain & Range](#functions-mappings-domain-codomain--range)
  - [Vector Transformations](#vector-transformations)
  - [Linear Transformations & The Two Axioms](#linear-transformations--the-two-axioms)
    - [Worked Example 1: Proving Linearity ($T: \mathbb{R}^2 \to \mathbb{R}^2$)](#worked-example-1-proving-linearity)
    - [Worked Example 2: Disproving Linearity (Counterexample with Powers)](#worked-example-2-disproving-linearity)
    - [Exam Quick-Check Rules for Linearity](#exam-quick-check-rules-for-linearity)
  - [Matrix-Vector Products as Linear Transformations](#matrix-vector-products-as-linear-transformations)
  - [The Standard Matrix of a Linear Transformation](#the-standard-matrix-of-a-linear-transformation)
    - [The Standard Basis & The Construction Theorem](#the-standard-basis--the-construction-theorem)
    - [Step-by-Step Construction Example ($T: \mathbb{R}^2 \to \mathbb{R}^3$)](#step-by-step-construction-example-t-mathbbr2-to-mathbbr3)
  - [The Geometric Gallery of Transformations (2D & 3D)](#the-geometric-gallery-of-transformations-2d--3d)
    - [1. Rotations in $\mathbb{R}^2$ ($R_\theta$)](#1-rotations-in-mathbbr2-r_theta)
    - [2. Reflections (Flipping Space)](#2-reflections-flipping-space)
    - [3. Orthogonal Projections (Flattening Space)](#3-orthogonal-projections-flattening-space)
    - [4. Dilations & Contractions (Scaling)](#4-dilations--contractions-scaling)
    - [5. Shears (Sliding Space)](#5-shears-sliding-space)
    - [Summary Gallery Reference Table](#summary-gallery-reference-table)
  - [General Linear Transformations (Calculus & Function Spaces)](#general-linear-transformations-calculus--function-spaces)
    - [The Derivative Operator](#the-derivative-operator)
    - [The Definite Integral Operator](#the-definite-integral-operator)
  - [Kernel and Range of a Linear Transformation](#kernel-and-range-of-a-linear-transformation)
    - [The Kernel ($\ker(T)$) & Nullity](#the-kernel-kert--nullity)
    - [The Range ($\text{range}(T)$) & Rank](#the-range-ranget--rank)
    - [The Dimension Theorem for Transformations](#the-dimension-theorem-for-transformations)
  - [One-to-One, Onto & Inverse Transformations](#one-to-one-onto--inverse-transformations)
    - [One-to-One (Injective) Transformations](#one-to-one-injective-transformations)
    - [Onto (Surjective) Transformations](#onto-surjective-transformations)
    - [The Pivot & Shape Decision Rules](#the-pivot--shape-decision-rules)
    - [Inverse Linear Transformations ($T^{-1}$)](#inverse-linear-transformations-t-1)
  - [Compositions of Linear Transformations](#compositions-of-linear-transformations)
    - [Definition & Proof of Linearity](#definition--proof-of-linearity)
    - [The Standard Matrix Composition Rule ($[T_2 \circ T_1] = [T_2][T_1]$)](#the-standard-matrix-composition-rule-t_2-circ-t_1--t_2t_1)
    - [Worked Pipeline Example: Reflect, Then Rotate](#worked-pipeline-example-reflect-then-rotate)
- [15. Inner Product Spaces, Orthogonality & Cauchy-Schwarz](#15-inner-product-spaces-orthogonality--cauchy-schwarz)
  - [1. Dot Product, Vector Length & Algebraic Proofs in $\mathbb{R}^n$](#1-dot-product-vector-length--algebraic-proofs-in-mathbbrn)
    - [Definitions, Matrix Transpose Form & Length Relation](#definitions-matrix-transpose-form--length-relation)
    - [Worked Examples (Video #21)](#worked-examples-video-21)
    - [Component-by-Component Proofs of Dot Product Properties (Video #22)](#component-by-component-proofs-of-dot-product-properties-video-22)
  - [2. General Real Inner Product Spaces & The Four Axioms (Lecture 17)](#2-general-real-inner-product-spaces--the-four-axioms-lecture-17)
    - [The Four Axioms, General Norm & General Distance](#the-four-axioms-general-norm--general-distance)
    - [Worked Proof 1: Continuous Functions $C[a,b]$ as an Inner Product Space](#worked-proof-1-continuous-functions-cab-as-an-inner-product-space)
    - [Worked Example 2: Weighted Euclidean Inner Products](#worked-example-2-weighted-euclidean-inner-products)
    - [Worked Example 3: Inner Products Generated by an Invertible Matrix $A$](#worked-example-3-inner-products-generated-by-an-invertible-matrix-a)
  - [3. The Cauchy-Schwarz Inequality (Video #23 & Lecture 20)](#3-the-cauchy-schwarz-inequality-video-23--lecture-20)
    - [Proof Method 1: Quadratic Critical-Point Proof ($t = \frac{B}{2A}$) — Video #23](#proof-method-1-quadratic-critical-point-proof-t--fracb2a--video-23)
    - [Proof Method 2: Orthogonal Decomposition & Pythagorean Proof — Lecture 20](#proof-method-2-orthogonal-decomposition--pythagorean-proof--lecture-20)
    - [Classic Exam Proof on $C[0,1]$: $\left(\int_0^1 f(x)\,dx\right)^2 \le \int_0^1 f(x)^2\,dx$](#classic-exam-proof-on-c01)
    - [Real-World Applications of Cauchy-Schwarz](#real-world-applications-of-cauchy-schwarz)
  - [4. The Vector Triangle Inequality & Strict Equality Condition (Video #24)](#4-the-vector-triangle-inequality--strict-equality-condition-video-24)
  - [5. Defining Angles & Orthogonal vs. Perpendicular (Video #25, Lecture 18 & Lecture 20)](#5-defining-angles--orthogonal-vs-perpendicular-video-25-lecture-18--lecture-20)
    - [Part I: Validating the Planar Triangle Construction in $\mathbb{R}^n$](#part-i-validating-the-planar-triangle-construction-in-mathbbrn)
    - [Part II: Deriving the Angle Formula via the Law of Cosines](#part-ii-deriving-the-angle-formula-via-the-law-of-cosines)
    - [Part III: Angles in General Inner Product Spaces (Polynomials, Matrices & Functions)](#part-iii-angles-in-general-inner-product-spaces-polynomials-matrices--functions)
    - [Part IV: Orthogonal vs. Perpendicular & Preview of Orthonormal Vectors](#part-iv-orthogonal-vs-perpendicular--preview-of-orthonormal-vectors)
  - [6. Orthonormal Sets, Orthonormal Bases & Linear Independence (Video #125 & Lecture 20)](#6-orthonormal-sets-orthonormal-bases--linear-independence-video-125--lecture-20)
    - [Orthonormal Sets, Kronecker Form & Worked Example (Video #125)](#orthonormal-sets-kronecker-form--worked-example-video-125)
    - [Theorem 6.3.3: Orthogonal Nonzero Sets Are Linearly Independent](#theorem-633-orthogonal-nonzero-sets-are-linearly-independent)
  - [7. Coordinates with Respect to an Orthonormal Basis (Video #126, Lectures 19–20)](#7-coordinates-with-respect-to-an-orthonormal-basis-video-126-lectures-1920)
    - [Derivation & Worked Examples (Video #126 & Lecture 20)](#derivation--worked-examples-video-126--lecture-20)
  - [8. Projections & The Gram-Schmidt Process (Lectures 18–20)](#8-projections--the-gram-schmidt-process-lectures-1820)
    - [Deriving the Projection Formula ($v_2$ and $v_3$)](#deriving-the-projection-formula-v_2-and-v_3)
    - [The Full Gram-Schmidt Algorithm & Watch-Outs](#the-full-gram-schmidt-algorithm--watch-outs)
    - [Worked Example 1: Polynomial Space $P_2$ on $[-1, 1]$ (Legendre Polynomials)](#worked-example-1-polynomial-space-p_2-on--1-1-legendre-polynomials)
    - [Worked Example 2: Euclidean $\mathbb{R}^3$ & Instant Coordinate Extraction](#worked-example-2-euclidean-mathbbr3--instant-coordinate-extraction)
    - [Worked Example 3: Function Space $P_1$ on Asymmetric Interval $[0, 1]$](#worked-example-3-function-space-p_1-on-asymmetric-interval-0-1)
  - [9. Orthogonal Matrices & Real-World Applications (Lectures 20–21)](#9-orthogonal-matrices--real-world-applications-lectures-2021)
- [16. Vocabulary Glossary](#16-vocabulary-glossary)

---

<div style="page-break-before: always; break-before: page;"></div>

## Index of Theorems
- [Theorem 1.4.1 (Properties of Matrix Arithmetic)](#theorem-1-4-1)
- [Theorem 1.4.2 (Properties of Zero Matrices)](#theorem-1-4-2)
- [Theorem 1.4.3 (RREF of a Square Matrix)](#theorem-1-4-3)
- [Theorem 1.4.4 (Uniqueness of Inverse)](#theorem-1-4-4)
- [Theorem 1.4.5 (The 2 x 2 Inverse Formula)](#theorem-1-4-5)
- [Theorem 1.4.6 (Inverse of a Product / The Reverse Rule)](#theorem-1-4-6)
- [Theorem 1.4.7 & 1.4.8 (Laws of Exponents for Matrices)](#theorem-1-4-7)
- [Theorem 1.4.9 (Properties of the Transpose)](#theorem-1-4-9)
- [Theorem 1.4.10 (Invertibility of a Transpose)](#theorem-1-4-10)
- [Theorem 1.5.2 (Invertibility of Elementary Matrices)](#theorem-1-5-2)
- [Theorem 1.5.3 (Equivalent Statements / The "Master Theorem")](#theorem-1-5-3)
- [Theorem 1.6.1 (Number of Solutions to a Linear System)](#theorem-1-6-1)
- [Theorem 1.6.2 (Solving Linear Systems with Inverses)](#theorem-1-6-2)
- [Theorem 1.6.3 (One-Sided Inverse Theorem)](#theorem-1-6-3)
- [Theorem 1.6.4 (Equivalent Statements / Continuation of Master Theorem)](#theorem-1-6-4)
- [Theorem 1.6.5 (Invertibility of a Product)](#theorem-1-6-5)
- [Theorem 2.1.1 (Expansions by Cofactors)](#theorem-2-1-1)
- [Theorem (Determinant of a Triangular Matrix)](#theorem-triangular-det)
- [Theorem (Cramer's Rule)](#theorem-2-1-4)
- [Theorem 2.2.4 (Determinants of Elementary Matrices)](#theorem-2-2-4)
- [Theorem 2.3.3 (Determinant Test for Invertibility)](#theorem-2-3-3)
- [Theorem 2.3.4 (Determinant of a Product)](#theorem-2-3-4)
- [Theorem 2.3.6 (Equivalent Statements / The Master Theorem - Expanded)](#theorem-2-3-6)
- [Theorem 3.3.3 (The Projection Theorem)](#theorem-3-3-3)
- [Theorem 4.1.2 (Properties of Euclidean Inner Product)](#theorem-4-1-2)
- [Theorem 4.1.3 (Cauchy-Schwarz Inequality in $\mathbb{R}^n$)](#theorem-4-1-3)
- [Theorem 4.1.4 (Properties of Length in $\mathbb{R}^n$)](#theorem-4-1-4)
- [Theorem 4.1.5 (Properties of Distance in $\mathbb{R}^n$)](#theorem-4-1-5)
- [Theorem 4.1.7 (Pythagorean Theorem in $\mathbb{R}^n$)](#theorem-4-1-7)
- [Theorem 5.2.1 (The Subspace Test)](#theorem-5-2-1)
- [Theorem 5.2.2 (Solution Space of a Homogeneous System / Null Space)](#theorem-5-2-2)
- [Theorem 5.2.3 (Span is a Subspace)](#theorem-5-2-3)
- [Theorem 5.3.1 (The Redundancy Equivalence Theorem)](#theorem-5-3-1)
- [Theorem 5.3.2 (Zero Vector and Two-Vector Dependency)](#theorem-5-3-2)
- [Theorem 5.3.3 (More Vectors than Dimensions in $\mathbb{R}^n$)](#theorem-5-3-3)
- [Theorem (Uniqueness of Basis Representation)](#theorem-uniqueness-basis)
- [Theorem (Null Space & Linear Independence Equivalence)](#theorem-null-independence)
- [Theorem (Solvability of $Ax = b$ via Column Space)](#theorem-column-space-consistency)
- [Theorem (The Rank-Nullity Theorem / Dimension Theorem)](#theorem-rank-nullity)
- [Theorem (The Standard Matrix of a Linear Transformation)](#theorem-standard-matrix)
- [Theorem (Standard Matrix of a Composition)](#theorem-composition-matrix)
- [Definition (General Real Inner Product & 4 Axioms)](#definition-inner-product-axioms)
- [Theorem (General Cauchy-Schwarz Inequality)](#theorem-general-cauchy-schwarz)
- [Theorem (Vector Triangle Inequality & Strict Equality Condition)](#theorem-vector-triangle-inequality)
- [Theorem (Law of Cosines Angle Formula in $\mathbb{R}^n$ & Inner Product Spaces)](#theorem-angle-between-vectors)
- [Theorem 6.3.3 (Orthogonal Nonzero Sets Are Linearly Independent)](#theorem-6-3-3)
- [Theorem (Coordinates in an Orthonormal Basis)](#theorem-orthonormal-coordinates)
- [Theorem (Gram-Schmidt Orthogonalization Process)](#theorem-gram-schmidt)

---

<div style="page-break-before: always; break-before: page;"></div>

## 1. Linear Equations & Systems
A **linear equation** in $n$ variables takes the form: $a_1x_1 + a_2x_2 + \dots + a_nx_n = b$.
All variables must be to the first power. No products of variables (like $xy$), and no functions of variables (like $\sqrt{x}$ or $\sin(x)$).

A **System of Linear Equations** is a set of these equations. We classify systems by their solutions:
*   **Consistent:** The system has *at least one* solution.
*   **Inconsistent:** The system has *no solution* at all.
*   **Homogeneous:** The equations all equal zero ($Ax = \mathbf{0}$). It is *always consistent* because $x = \mathbf{0}$ is always a solution (the "trivial solution").
*   **Non-Homogeneous:** The equations equal constants ($Ax = \mathbf{b}$).

> [!NOTE] Intuition: What is a "Trivial Solution"?
> In mathematics, **"trivial"** literally means so obvious and effortless that you didn't even have to do any math to find it.
> Look at the equation $A\mathbf{x} = \mathbf{0}$:
> $$A \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 0 \end{bmatrix}$$
> Because plugging in all zeros ($\mathbf{x} = \mathbf{0}$) **always** produces $\mathbf{0}$ for any matrix $A$, mathematicians call $\mathbf{x} = \mathbf{0}$ the **trivial solution**.
> *   **Trivial Solution:** $\mathbf{x} = \mathbf{0}$ (the guaranteed, freebie zero vector).
> *   **Non-Trivial Solution:** Any vector $\mathbf{x} \neq \mathbf{0}$ containing non-zero numbers that also happens to satisfy $A\mathbf{x} = \mathbf{0}$. Finding non-trivial solutions requires free variables in the matrix!


### The Matrix Form ($Ax = b$)
Any system of linear equations can be rewritten cleanly into a single matrix equation $Ax = b$.
For example, given the system:
$$
\begin{cases}
2x_1 + 3x_2 = 5 \\
4x_1 - 1x_2 = 6
\end{cases}
$$

We map the components directly into matrices:
*   **$A$ (The Coefficient Matrix):** Contains all the numbers attached to the variables.
    $$A = \begin{bmatrix} 2 & 3 \\ 4 & -1 \end{bmatrix}$$
*   **$x$ (The Unknown Variable Matrix):** A column vector containing the variables we are trying to solve for.
    $$x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$
*   **$b$ (The Constants Matrix):** A column vector containing the answers on the right-most part of the equation.
    $$b = \begin{bmatrix} 5 \\ 6 \end{bmatrix}$$

Putting it all together, $Ax = b$ looks exactly like this:
$$\begin{bmatrix} 2 & 3 \\ 4 & -1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 5 \\ 6 \end{bmatrix}$$

### The Geometry of Solutions (2D)
When analyzing a system of two variables, the equations represent lines in a 2D plane:
1.  **Intersecting Lines (Unique Solution):** The lines cross at exactly one point $(x_1, x_2)$. Consistent.
2.  **Parallel Lines (Zero Solutions):** The lines have the same slope but different intercepts. They never cross. Inconsistent.
3.  **Coincident Lines (Infinitely Many Solutions):** One equation is just a multiple of the other (e.g., $x+y=1$ and $2x+2y=2$). They represent the exact same line drawn twice. Consistent.

---

<div style="page-break-before: always; break-before: page;"></div>

## 2. Matrix Fundamentals

### What is a Matrix?
A rectangular array of numbers enclosed in brackets.
*   **Order (Size):** Always described as **Rows $\times$ Columns**. 
    *   *Example:* $\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}$ has $2$ rows and $3$ columns. It is a $2 \times 3$ matrix.
*   **Equality:** Two matrices are equal ($A = B$) ONLY if they have the exact same size AND corresponding entries match perfectly.
    *   *Example:* $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \neq \begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ (entries don't match).
*   **Row/Column Vectors:** A matrix with only one column ($m \times 1$) or one row ($1 \times n$).
    *   *Example:* $\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$ is a column vector ($3 \times 1$). $\begin{bmatrix} 1 & 2 & 3 \end{bmatrix}$ is a row vector ($1 \times 3$).

### Basic Operations & Properties
*   **Addition ($A + B$):** Must be the exact same size. Add entry-wise.
    *   *Example:* $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} + \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix} = \begin{bmatrix} 6 & 8 \\ 10 & 12 \end{bmatrix}$
*   **Scalar Multiplication ($cA$):** Multiply every entry by $c$.
    *   *Example:* $3 \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 3 & 6 \\ 9 & 12 \end{bmatrix}$

> ### <a id="theorem-1-4-1"></a><mark>Theorem 1.4.1 (Properties of Matrix Arithmetic)</mark>
> Assuming matrix sizes permit the operations, the following familiar laws hold:
> *   **Commutative Law for Addition:** $A + B = B + A$
> *   **Associative Laws:** $A + (B + C) = (A + B) + C$  and  $A(BC) = (AB)C$
> *   **Distributive Laws:** $A(B + C) = AB + AC$ and $(B + C)A = BA + CA$

*(Note: Scalar multiplication also distributes intuitively over addition and subtraction: $a(B \pm C) = aB \pm aC$, and scalars can be pulled out of matrix multiplication: $a(BC) = (aB)C = B(aC)$).*

### Special Matrices
*   **The Zero (Null) Matrix ($O$ or $0$):** A matrix where every entry is $0$.
    *   *Example:* $O = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$

> ### <a id="theorem-1-4-2"></a><mark>Theorem 1.4.2 (Properties of Zero Matrices)</mark>
> Assuming sizes allow operations:
> *   $A + 0 = 0 + A = A$
> *   $A - A = 0$
> *   $0 - A = -A$
> *   $A0 = 0$ and $0A = 0$

*   **Diagonal Matrix:** A square matrix where every entry *off* the main diagonal is zero. 
    *   *Example:* $\begin{bmatrix} 5 & 0 \\ 0 & -2 \end{bmatrix}$
*   **The Identity Matrix ($I$):** A diagonal matrix with $1$s on the main diagonal. $diag(1, 1, \dots, 1)$. Multiplying by it changes nothing: $AI = IA = A$.
    *   *Example:* $I_3 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

*   **Transpose ($A^T$):** Flips rows and columns over the main diagonal.
    *   *Example:* If $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}$, then $A^T = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$

> ### <a id="theorem-1-4-9"></a><mark>Theorem 1.4.9 (Properties of the Transpose)</mark>
> Assuming sizes allow operations:
> *   **Double Transpose:** $((A)^T)^T = A$
> *   **Addition/Subtraction:** $(A \pm B)^T = A^T \pm B^T$
> *   **Scalar Multiplication:** $(kA)^T = kA^T$
> *   **Multiplication (Reverse Rule):** $(AB)^T = B^TA^T$ (The order flips, just like inverses!).
> *   **Symmetric Matrix:** $A^T = A$. (The main diagonal acts like a mirror). 
> *   *Example:* $\begin{bmatrix} 1 & 5 \\ 5 & 2 \end{bmatrix}$
> *   **Skew-Symmetric Matrix:** $A^T = -A$. 
> *   *Example:* $\begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$

<mark style="background-color: lightgreen;">Proof</mark> **(Why the diagonal must be zero):** 
If $A^T = -A$, then for any entry on the main diagonal $a_{ii}$, the transpose entry is still $a_{ii}$. 
$$a_{ii} = -a_{ii}$$
$$2a_{ii} = 0$$
$$a_{ii} = 0$$

*   **Transpose Proofs & Tricks:**
*   <mark style="background-color: lightgreen;">Proof</mark> **of Theorem 1.4.9(d) ($(AB)^T = B^TA^T$):** 
Let's verify this for general $2 \times 2$ matrices $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ and $B = \begin{bmatrix} e & f \\ g & h \end{bmatrix}$.
**Left side:** 
$$AB = \begin{bmatrix} ae+bg & af+bh \\ ce+dg & cf+dh \end{bmatrix}$$
$$(AB)^T = \begin{bmatrix} ae+bg & ce+dg \\ af+bh & cf+dh \end{bmatrix}$$
**Right side:** 
$$B^T A^T = \begin{bmatrix} e & g \\ f & h \end{bmatrix} \begin{bmatrix} a & c \\ b & d \end{bmatrix} = \begin{bmatrix} ea+gb & ec+gd \\ fa+hb & fc+hd \end{bmatrix}$$
Since multiplication of normal numbers is commutative ($ea = ae$), the left and right sides are perfectly equal!

*   **Generalization ($n$ matrices):** The transpose of a product of any number of matrices is equal to the product of their transposes in reverse order:
$$(A_1 A_2 \dots A_n)^T = A_n^T \dots A_2^T A_1^T$$

*   <mark style="background-color: lightgreen;">Proof</mark> **that $A + A^T$ is symmetric:**
Take the transpose of the whole expression: 
$$(A + A^T)^T = A^T + (A^T)^T$$
$$= A^T + A$$
$$= A + A^T$$
Since it evaluates back to its original self, it is symmetric.

*   <mark style="background-color: lightgreen;">Proof</mark> **that $A - A^T$ is skew-symmetric:**
Take the transpose: 
$$(A - A^T)^T = A^T - (A^T)^T$$
$$= A^T - A$$
$$= -(A - A^T)$$
Since it evaluates to its own negative, it is skew-symmetric.

*   <mark style="background-color: lightgreen;">Proof</mark> **that $AA^T$ and $A^TA$ are symmetric:**
Take the transpose using Theorem 1.4.9(d):
$$(AA^T)^T = (A^T)^T A^T = A A^T \quad \text{(It equals itself!)}$$
$$(A^TA)^T = A^T (A^T)^T = A^T A \quad \text{(It equals itself!)}$$

---

<div style="page-break-before: always; break-before: page;"></div>

## 3. Matrix Multiplication ($AB$)

### The Compatibility Rule
You can only multiply $A \times B$ if the "inside" dimensions match. 
*   If $A$ is $(m \times \mathbf{n})$ and $B$ is $(\mathbf{n} \times p)$, they **can** be multiplied.
*   The resulting matrix will have the "outside" dimensions: $(m \times p)$.

### Example: Row by Column Multiplication
To find an entry in $AB$, take a row of $A$ and a column of $B$, multiply matching items, and sum them up (dot product).
$$A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}, \quad B = \begin{bmatrix} 7 & 8 \\ 9 & 1 \\ 2 & 3 \end{bmatrix}$$
$A$ is $2 \times 3$, $B$ is $3 \times 2$. The result $C = AB$ will be $2 \times 2$.
*   $C_{11} = (1 \cdot 7) + (2 \cdot 9) + (3 \cdot 2) = 7 + 18 + 6 = 31$
*   $C_{12} = (1 \cdot 8) + (2 \cdot 1) + (3 \cdot 3) = 8 + 2 + 9 = 19$
*   $C_{21} = (4 \cdot 7) + (5 \cdot 9) + (6 \cdot 2) = 28 + 45 + 12 = 85$
*   $C_{22} = (4 \cdot 8) + (5 \cdot 1) + (6 \cdot 3) = 32 + 5 + 18 = 55$
$$AB = \begin{bmatrix} 31 & 19 \\ 85 & 55 \end{bmatrix}$$

### Crucial Properties
*   **Order Matters!** Matrix multiplication is NOT commutative. **$AB \neq BA$** (in almost all cases). 
    *   <mark style="background-color: lightgreen;">Proof:</mark> **Why $(A+B)^2 \neq A^2 + B^2 + 2AB$**
        $$(A+B)^2 = (A+B)(A+B) = A(A+B) + B(A+B) = A^2 + AB + BA + B^2$$
        Because $AB$ and $BA$ are usually not equal, you cannot combine them into $2AB$. This identity only works if $A$ and $B$ commute!
*   **Associative Law:** $A(BC) = (AB)C$.
*   **Multiplying by a Diagonal Matrix:** Diagonal matrices act like a set of independent scale factors.
    *   **Left multiply ($DA$):** Scales row $i$ of $A$ by $d_i$.
        *Example:* $\begin{bmatrix} \mathbf{2} & 0 \\ 0 & \mathbf{3} \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} \mathbf{2} & \mathbf{2} \\ \mathbf{3} & \mathbf{3} \end{bmatrix}$ (Row 1 doubled, Row 2 tripled).
    *   **Right multiply ($AE$):** Scales column $j$ of $A$ by $e_j$.
        *Example:* $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} \mathbf{2} & 0 \\ 0 & \mathbf{3} \end{bmatrix} = \begin{bmatrix} \mathbf{2} & \mathbf{3} \\ \mathbf{2} & \mathbf{3} \end{bmatrix}$ (Column 1 doubled, Column 2 tripled).
*   **The Cancellation Law Does NOT Hold:** In standard arithmetic, if $ab = ac$ and $a \neq 0$, then $b = c$. Also, if $ad = 0$, then either $a = 0$ or $d = 0$. Neither rule applies to matrices!
    *   *Example 3:* Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 2 \end{bmatrix}, B = \begin{bmatrix} 1 & 1 \\ 3 & 4 \end{bmatrix}, C = \begin{bmatrix} 2 & 5 \\ 3 & 4 \end{bmatrix}, D = \begin{bmatrix} 3 & 7 \\ 0 & 0 \end{bmatrix}$.
        Notice that $AB = AC = \begin{bmatrix} 3 & 4 \\ 6 & 8 \end{bmatrix}$. Even though $A \neq 0$, we cannot "cancel" $A$ to conclude $B = C$ (since $B \neq C$).
        Furthermore, $AD = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = 0$. The product is zero, yet neither $A$ nor $D$ are zero matrices!

---

<div style="page-break-before: always; break-before: page;"></div>

## 4. Inverses & Determinants

### Inverse Matrices ($A^{-1}$)
*   **Definition:** If $Q$ and $A$ are square matrices of the same order $n$, $Q$ is an inverse of $A$ if and only if: 
    $$QA = AQ = I_n = I \iff Q = A^{-1}$$
*   **Nonsingular / Invertible:** $A$ has an inverse.
*   **Singular:** No inverse of $A$ exists.

> ### <a id="theorem-1-4-4"></a><mark>Theorem 1.4.4 (Uniqueness of Inverse)</mark>
> If $B$ and $C$ are both inverses of the matrix $A$, then $B = C$.

<mark style="background-color: lightgreen;">Proof:</mark> 
Since $B$ is an inverse of $A$, we have $BA = I$.
Multiplying both sides on the right by $C$:
$$(BA)C = IC = C$$
By the Associative Law, we can regroup the left side: $(BA)C = B(AC)$. 
Since $C$ is also an inverse of $A$, we know $AC = I$. Substituting this in gives:
$$B(AC) = B(I) = B$$
Because $(BA)C$ evaluates to $C$ (from the first step) and $B$ (from the second step), we conclude $\therefore C = B$.

> ### <a id="theorem-1-4-6"></a><mark>Theorem 1.4.6 (Inverse of a Product / The Reverse Rule)</mark>
> If $A$ and $B$ are invertible matrices of the same size, then $(AB)^{-1} = B^{-1}A^{-1}$. Notice the order flips!

<mark style="background-color: lightgreen;">Proof:</mark> To verify $B^{-1}A^{-1}$ is the true inverse of $AB$, we multiply them together to see if they simplify down to $I$:
$$(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AIA^{-1} = AA^{-1} = I$$
$$(B^{-1}A^{-1})(AB) = B^{-1}(A^{-1}A)B = B^{-1}IB = B^{-1}B = I$$
Since both left and right multiplication result in $I$, it is proven!

*   **Generalization ($n$ matrices):** A product of any number of invertible matrices is invertible. The inverse of the product is the product of the inverses, *in reverse order*.
$$(A_1 A_2 \dots A_n)^{-1} = A_n^{-1} A_{n-1}^{-1} \dots A_2^{-1} A_1^{-1}$$

> ### <a id="theorem-1-4-7"></a><mark>Theorem 1.4.7 & 1.4.8 (Laws of Exponents for Matrices)</mark>
> If $A$ is a square matrix and $r, s$ are integers, standard exponent laws apply: $A^r A^s = A^{r+s}$ and $(A^r)^s = A^{rs}$.
> Furthermore, if $A$ is *invertible*, the following holds:
> *   **(a) The Inverse of an Inverse:** $(A^{-1})^{-1} = A$.
> *   **(b) Powers of Inverses:** $(A^n)^{-1} = (A^{-1})^n$ for $n = 0, 1, 2, \dots$
> *   **(c) Scalar Multiplication:** For any nonzero scalar $k$, $(kA)^{-1} = \frac{1}{k} A^{-1}$.

<mark style="background-color: lightgreen;">Proof</mark> **(a):** By definition, we need a matrix that multiplies with $A^{-1}$ to give $I$.
$$AA^{-1} = I \quad \text{and} \quad A^{-1}A = I$$
Since $A$ perfectly satisfies the condition to be the inverse of $A^{-1}$, then $(A^{-1})^{-1} = A$.

<mark style="background-color: lightgreen;">Proof</mark> **(b):** Let's post-multiply $A^n$ by $(A^{-1})^n$ to see if they collapse into $I$:
$$A^n (A^{-1})^n = (\underbrace{A\dots A}_{n})(\underbrace{A^{-1}\dots A^{-1}}_{n})$$
$$= A\dots A(AA^{-1})A^{-1}\dots A^{-1}$$
$$= A\dots A(I)A^{-1}\dots A^{-1} = I$$
*(The chain cascades and cancels from the inside out. The same happens for pre-multiplication, proving it is the inverse).*

> ### <a id="theorem-1-4-10"></a><mark>Theorem 1.4.10 (Invertibility of a Transpose)</mark>
> If $A$ is invertible, then its transpose $A^T$ is also invertible, and $(A^T)^{-1} = (A^{-1})^T$.

<mark style="background-color: lightgreen;">Proof:</mark> By definition, if $(A^{-1})^T$ is truly the inverse of $A^T$, then multiplying them must equal $I$.
Let's multiply them, and use the transpose property $(AB)^T = B^TA^T$ to pull the $T$ outside:
$$A^T(A^{-1})^T = (A^{-1}A)^T = I^T = I$$
$$(A^{-1})^T A^T = (AA^{-1})^T = I^T = I$$
Both equations simplify to $I$, so $(A^{-1})^T$ is indeed the inverse!

> ### <a id="theorem-1-6-3"></a><mark>Theorem 1.6.3 (One-Sided Inverse Theorem)</mark>
> Let $A$ be a square matrix. If another square matrix $B$ satisfies $BA = I$, then $B = A^{-1}$. (Similarly, if $AB = I$, then $B = A^{-1}$). This means for square matrices, you only need to check *one* side to confirm it's the true inverse!

<mark style="background-color: lightgreen;">Proof:</mark> Given $BA = I$, we can use Theorem 1.5.3 (The Master Theorem) to show $A$ is invertible. Let $x_0$ be any solution to $Ax = 0$.
Left-multiply both sides of $Ax_0 = 0$ by $B$:
$$B(Ax_0) = B(0)$$
$$(BA)x_0 = 0$$
$$Ix_0 = 0$$
$$x_0 = 0$$
Since $Ax = 0$ yields only the trivial solution $x_0 = 0$, the Master Theorem guarantees that $A$ is invertible (meaning $A^{-1}$ exists). Knowing $A^{-1}$ exists, we can post-multiply our original given equation ($BA = I$) by $A^{-1}$:
$$(BA)A^{-1} = I A^{-1}$$
$$B(AA^{-1}) = A^{-1}$$
$$B(I) = A^{-1}$$
$$B = A^{-1}$$

### Introduction to Determinants
*(Note: We will explore determinants deeply in upcoming lectures. For now, here are the absolute basics needed for inverses).*

> ### <a id="theorem-1-4-5"></a><mark>Theorem 1.4.5 (The 2 x 2 Inverse Formula)</mark>
> For a $2 \times 2$ matrix $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:
> *   Calculate the **Determinant**: $\det(A) = ad - bc$.
> *   If $\det(A) = 0$, the matrix is **Singular** (no inverse).
> *   If $\det(A) \neq 0$, the matrix is **Nonsingular** (invertible), and the inverse is:
> $$A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$
> *(Swap the main diagonal entries, and flip the signs of the off-diagonal entries).*

**2. Determinant of a Diagonal Matrix**
If a matrix is diagonal, finding its determinant is incredibly easy: just multiply all the entries on the main diagonal together.
*   *Example:* If $D = \begin{bmatrix} 2 & 0 & 0 \\ 0 & -3 & 0 \\ 0 & 0 & 5 \end{bmatrix}$, then $\det(D) = (2)(-3)(5) = -30$.
*   *Trick:* Because of this, a diagonal matrix is invertible if and only if *every single entry* on its main diagonal is non-zero (otherwise the product/determinant would be 0).

---

<div style="page-break-before: always; break-before: page;"></div>

## 5. Elementary Matrices & The Master Theorem

### Elementary Row Operations (EROs) & Elementary Matrices
To solve any system, we manipulate its matrix using three "legal" moves called **EROs**:
1.  **Scaling:** Multiply a row by a nonzero constant.
2.  **Swapping:** Interchange two rows.
3.  **Replacement:** Add a multiple of one row to another.

**Elementary Matrices ($E$):** An elementary matrix is formed by applying exactly *one* ERO to the Identity Matrix $I$.
*   *The Magic Trick:* Applying an ERO to a matrix $A$ by hand produces the exact same result as left-multiplying that matrix by $E$. 
*   *Example (Swapping Rows):* Let's swap Row 1 and Row 2 of $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$. 
    If we swap rows on the Identity matrix $I$, we get our elementary matrix $E = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. 
    Now, watch the multiplication: $EA = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} c & d \\ a & b \end{bmatrix}$. The rows swapped!

> ### <a id="theorem-1-4-3"></a><mark>Theorem 1.4.3 (RREF of a Square Matrix)</mark>
> If $R$ is the reduced row-echelon form of an $n \times n$ matrix $A$, then either $R$ has a row of zeros or $R$ is the identity matrix $I_n$. 
> *(Note: If $R$ is $I_n$, $A$ is invertible. If $R$ has a row of zeros, $A$ is singular).*

> ### <a id="theorem-1-5-2"></a><mark>Theorem 1.5.2 (Invertibility of Elementary Matrices)</mark>
> Every elementary matrix is invertible, and the inverse is also an elementary matrix.

> ### <a id="theorem-1-5-3"></a><a id="theorem-153-equivalent-statements--the-master-theorem"></a><mark>Theorem 1.5.3 (Equivalent Statements / The "Master Theorem")</mark>
> If $A$ is an $n \times n$ matrix, the following statements are completely equivalent (they are all true, or all false):
> *   **(a)** $A$ is invertible.
> *   **(b)** $Ax = 0$ has only the trivial solution ($x = 0$).
> *   **(c)** The reduced row-echelon form (RREF) of $A$ is $I_n$.
> *   **(d)** $A$ is expressible as a product of elementary matrices.

<mark style="background-color: lightgreen;">Proof</mark> **(The Chain of Implications):** We prove they are equivalent by showing $(a) \implies (b) \implies (c) \implies (d) \implies (a)$.
*   **$(a) \implies (b)$:** Assume $A$ is invertible. Let $x_0$ be any solution to the equation $Ax_0 = 0$. Left-multiply both sides by $A^{-1}$:
    $$A^{-1}(Ax_0) = A^{-1}0$$
    $$(A^{-1}A)x_0 = 0$$
    $$Ix_0 = 0 \implies x_0 = 0$$
    Thus, only the trivial solution exists.
*   **$(b) \implies (c)$:** Assume $Ax = 0$ has only the trivial solution. If we write this as an augmented matrix $[A | 0]$ and row reduce it, the only solution being $x_1=0, x_2=0 \dots x_n=0$ means the final RREF equations are exactly:
    $$x_1 = 0, \quad x_2 = 0, \quad \dots \quad x_n = 0$$
    This means the RREF matrix looks like $[I_n | 0]$. If we drop the zero column, this proves the RREF of $A$ itself is exactly $I_n$.
*   **$(c) \implies (d)$:** Assume the RREF of $A$ is $I_n$. This means a sequence of elementary row operations turns $A$ into $I_n$. Let $E_1, E_2 \dots E_k$ be their corresponding elementary matrices:
    $$E_k \dots E_2 E_1 A = I_n$$
    Because every elementary matrix is invertible, we multiply both sides by their inverses to isolate $A$:
    $$A = E_1^{-1} E_2^{-1} \dots E_k^{-1} I_n$$
    $$A = E_1^{-1} E_2^{-1} \dots E_k^{-1}$$
    Since the inverse of an elementary matrix is just another elementary matrix, $A$ is successfully expressed as a product of elementary matrices!
*   **$(d) \implies (a)$:** Assume $A$ is a product of elementary matrices. Since every elementary matrix is invertible, $A$ is simply a product of invertible matrices. By Theorem 1.4.6, a product of invertible matrices is always invertible! Thus, $A$ is invertible, and the chain is complete.

> ### <a id="theorem-1-6-1"></a><mark>Theorem 1.6.1 (Number of Solutions to a Linear System)</mark>
> Every system of linear equations has no solutions, or has exactly one solution, or has infinitely many solutions.

<mark style="background-color: lightgreen;">Proof:</mark> The proof is complete if we can show that a system with more than one solution must automatically have infinitely many solutions. 
Assume $Ax = b$ has more than one solution. Let $x_1$ and $x_2$ be two *distinct* solutions.
Since they are solutions, we know:
$$Ax_1 = b \quad \text{and} \quad Ax_2 = b$$
Let's define a new vector $x_0 = x_1 - x_2$. Because $x_1$ and $x_2$ are distinct, $x_0 \neq 0$.
Now, let's multiply $A$ by $x_0$:
$$Ax_0 = A(x_1 - x_2) = Ax_1 - Ax_2 = b - b = 0$$
So, $Ax_0 = 0$.
Now, let $k$ be any arbitrary scalar constant. Let's test if a new vector $x = x_1 + k x_0$ is a solution:
$$A(x_1 + k x_0) = Ax_1 + A(k x_0)$$
$$= Ax_1 + k(Ax_0)$$
Substitute in what we know ($Ax_1 = b$ and $Ax_0 = 0$):
$$= b + k(0)$$
$$= b$$
Because $A(x_1 + k x_0) = b$, the vector $x_1 + k x_0$ is a valid solution! 
Since $k$ can be *any* real number, there are infinitely many values for $x_1 + k x_0$. Thus, the system has infinitely many solutions.

> ### <a id="theorem-1-6-2"></a><mark>Theorem 1.6.2 (Solving Linear Systems with Inverses)</mark>
> If $A$ is an invertible $n \times n$ matrix, then for each $n \times 1$ matrix $b$, the system of equations $Ax = b$ has exactly one solution, namely $x = A^{-1}b$.

<mark style="background-color: lightgreen;">Proof:</mark> Since $A(A^{-1}b) = (AA^{-1})b = Ib = b$, it follows that $x = A^{-1}b$ is a valid solution of $Ax = b$. To show that this is the *only* solution, we will assume that $x_0$ is an arbitrary solution and then show that $x_0$ must equal $A^{-1}b$.
If $x_0$ is any solution, then $Ax_0 = b$. Left-multiplying both sides by $A^{-1}$, we obtain:
$$A^{-1}(Ax_0) = A^{-1}b$$
$$(A^{-1}A)x_0 = A^{-1}b$$
$$Ix_0 = A^{-1}b$$
$$x_0 = A^{-1}b$$
This proves $x = A^{-1}b$ is the unique solution.

> ### <a id="theorem-1-6-4"></a><mark>Theorem 1.6.4 (Equivalent Statements / Continuation of Master Theorem)</mark>
> This theorem incorporates Determinants into the Master Theorem, adding statement (g). If $A$ is an $n \times n$ matrix, then the following are equivalent:
> *   **(a)** $A$ is invertible.
> *   **(b)** $Ax = 0$ has only the trivial solution.
> *   **(c)** The reduced row-echelon form of $A$ is $I_n$.
> *   **(d)** $A$ is expressible as a product of elementary matrices.
> *   **(e)** $Ax = b$ is consistent for every $n \times 1$ matrix $b$.
> *   **(f)** $Ax = b$ has exactly one solution for every $n \times 1$ matrix $b$.

<mark style="background-color: lightgreen;">Proof:</mark>
Since we proved in Theorem 1.5.3 that (a), (b), (c), and (d) are equivalent, it is sufficient to prove that $(a) \implies (f) \implies (e) \implies (a)$.
*   **$(a) \implies (f)$:** This was already proved in Theorem 1.6.2 (If $A$ is invertible, there is exactly one solution $x = A^{-1}b$).
*   **$(f) \implies (e)$:** This is self-evident. If $Ax = b$ has exactly one solution, then by definition it must be consistent.
*   **$(e) \implies (a)$:** If $Ax = b$ is consistent for every possible $b$, then in particular, the following $n$ systems are all consistent:
    $$Ax = \begin{bmatrix} 1 \\ 0 \\ \dots \\ 0 \end{bmatrix}, \quad Ax = \begin{bmatrix} 0 \\ 1 \\ \dots \\ 0 \end{bmatrix}, \quad \dots, \quad Ax = \begin{bmatrix} 0 \\ 0 \\ \dots \\ 1 \end{bmatrix}$$
    Let $x_1, x_2, \dots, x_n$ be the respective solutions of these systems. Let us form an $n \times n$ matrix $C$ using these solution vectors as its columns: $C = [x_1 | x_2 | \dots | x_n]$.
    As discussed in matrix multiplication rules (column-by-column), the successive columns of the product $AC$ will be $Ax_1, Ax_2, \dots, Ax_n$. Thus:
    $$AC = [Ax_1 | Ax_2 | \dots | Ax_n] = \begin{bmatrix} 1 & 0 & \dots & 0 \\ 0 & 1 & \dots & 0 \\ \dots & \dots & \dots & \dots \\ 0 & 0 & \dots & 1 \end{bmatrix} = I$$
    By Theorem 1.6.3 (One-Sided Inverse), since $AC = I$, it follows that $C = A^{-1}$. Thus, $A$ is invertible!

> ### <a id="theorem-1-6-5"></a><mark>Theorem 1.6.5 (Invertibility of a Product)</mark>
> Let $A$ and $B$ be square matrices of the same size. If $AB$ is invertible, then $A$ and $B$ must also be invertible.

<mark style="background-color: lightgreen;">Proof:</mark> Since $AB$ is invertible, it has an inverse, let's call it $C$. By the definition of an inverse, multiplying $AB$ by $C$ yields the identity matrix $I$:
$$(AB)C = I \quad \text{and} \quad C(AB) = I$$
Using the associative property of matrix multiplication, we can regroup these equations:
$$A(BC) = I \quad \text{and} \quad (CA)B = I$$
By **Theorem 1.6.3 (One-Sided Inverse Theorem)**, if a square matrix can be multiplied by another matrix to yield $I$, then it is invertible.
*   Since $A(BC) = I$, the matrix $BC$ acts as the inverse of $A$. Thus, $A$ is invertible.
*   Since $(CA)B = I$, the matrix $CA$ acts as the inverse of $B$. Thus, $B$ is invertible.
Therefore, both $A$ and $B$ must be invertible.

---

<div style="page-break-before: always; break-before: page;"></div>

## 6. Methods for Solving Systems ($Ax = b$)
There are three primary methods for solving systems, each with a specific use case:

### Method 1: The Inverse Method (Using $[A | I]$)
**Best for:** Solving *many* different systems that all share the exact same coefficient matrix $A$, but have different answers $b$. Once you find $A^{-1}$, you can just compute $x = A^{-1}b$ repeatedly.
1.  Setup the augmented matrix: **$[A | I]$**
2.  Apply EROs until the left side perfectly matches the Identity Matrix.
3.  The result on the right is your inverse: **$[I | A^{-1}]$**.

**Worked Example:** Find the inverse of $A = \begin{bmatrix} 2 & 4 \\ 1 & 3 \end{bmatrix}$.
*   **Step 1 (Setup):** $\begin{bmatrix} 2 & 4 & | & 1 & 0 \\ 1 & 3 & | & 0 & 1 \end{bmatrix}$
*   **Step 2 (Swap R1 & R2 to get a leading 1):** $\begin{bmatrix} 1 & 3 & | & 0 & 1 \\ 2 & 4 & | & 1 & 0 \end{bmatrix}$
*   **Step 3 ($R_2 \leftarrow R_2 - 2R_1$):** $\begin{bmatrix} 1 & 3 & | & 0 & 1 \\ 0 & -2 & | & 1 & -2 \end{bmatrix}$
*   **Step 4 ($R_2 \leftarrow R_2 \div -2$):** $\begin{bmatrix} 1 & 3 & | & 0 & 1 \\ 0 & 1 & | & -0.5 & 1 \end{bmatrix}$
*   **Step 5 ($R_1 \leftarrow R_1 - 3R_2$):** $\begin{bmatrix} 1 & 0 & | & 1.5 & -2 \\ 0 & 1 & | & -0.5 & 1 \end{bmatrix}$
*   **Result:** $A^{-1} = \begin{bmatrix} 1.5 & -2 \\ -0.5 & 1 \end{bmatrix}$.

<mark style="background-color: lightgreen;">Proof:</mark> **Why does this method work?**
Suppose $\theta_1, \theta_2, \dots, \theta_k$ are the EROs that turn an invertible matrix $A$ into $I$, with corresponding elementary matrices $E_1, E_2, \dots, E_k$.
Applying them one after another to $A$:
$$\theta_k \dots \theta_2 \theta_1 (A) = E_k \dots E_2 E_1 A = I$$
Writing $P$ for the product of all those elementary matrices, we get the seed equation:
$$PA = I \quad \text{where} \quad P = E_k \dots E_2 E_1$$
Since $A$ is invertible, multiply both sides of $PA = I$ on the right by $A^{-1}$:
$$PAA^{-1} = IA^{-1}$$
$$PI = A^{-1}$$
$$P = A^{-1}$$
This proves that $P$ (the exact same chain of row operations applied to the Identity matrix) equals the inverse! That's why $[A | I]$ becomes $[I | A^{-1}]$.

### Method 2: Gaussian Elimination (Row-Echelon Form - REF)
**Best for:** Solving a *single* system quickly by hand. 
You set up an augmented matrix $[A | b]$ and use EROs to create a "staircase" pattern known as **Row-Echelon Form (REF)**.
*   **The Rules of REF:**
    1.  Rows of all zeros must be at the very bottom.
    2.  The first non-zero number in a row must be a `1` (called a "leading 1").
    3.  Each leading `1` must be further to the right than the leading `1` in the row above it.
*   *Example of REF:* 
    $$\begin{bmatrix} \mathbf{1} & 2 & 3 & | & 9 \\ 0 & \mathbf{1} & 4 & | & 5 \\ 0 & 0 & \mathbf{1} & | & 2 \end{bmatrix}$$
*   **Next step:** Stop here, convert back to equations (e.g., the bottom row means $1z = 2$), and use **back-substitution** to find the rest of the variables.
    *   **Worked Example (Back-Substitution):**
        Using the REF matrix above:
        *   Row 3: $z = 2$
        *   Row 2: $y + 4z = 5 \implies y + 4(2) = 5 \implies y = -3$
        *   Row 1: $x + 2y + 3z = 9 \implies x + 2(-3) + 3(2) = 9 \implies x = 9$
        *   **Solution:** $(9, -3, 2)$

### Method 3: Gauss-Jordan Elimination (Reduced Row-Echelon Form - RREF)
**Best for:** Solving a *single* system completely so the matrix hands you the answers directly, with zero algebra required at the end.
You take your REF matrix one step further into **Reduced Row-Echelon Form (RREF)**.
*   **The Rules of RREF:**
    1.  It must meet all the rules of REF (the staircase of leading 1s).
    2.  **Crucial Addition:** Each leading `1` (pivot) must be the *only* non-zero number in its entire column. You must create zeros both ABOVE and BELOW every pivot.
*   **Worked Example (Continuing from REF to RREF):** 
    Let's take the REF matrix from Method 2 and turn it into RREF by clearing the numbers *above* the pivots.
    *   *Start (REF):* $\begin{bmatrix} 1 & 2 & 3 & | & 9 \\ 0 & 1 & 4 & | & 5 \\ 0 & 0 & 1 & | & 2 \end{bmatrix}$
    *   *Step 1 (Clear above $z$-pivot: $R_2 \leftarrow R_2 - 4R_3$ and $R_1 \leftarrow R_1 - 3R_3$):* $\begin{bmatrix} 1 & 2 & 0 & | & 3 \\ 0 & 1 & 0 & | & -3 \\ 0 & 0 & 1 & | & 2 \end{bmatrix}$
    *   *Step 2 (Clear above $y$-pivot: $R_1 \leftarrow R_1 - 2R_2$):* $\begin{bmatrix} 1 & 0 & 0 & | & 9 \\ 0 & 1 & 0 & | & -3 \\ 0 & 0 & 1 & | & 2 \end{bmatrix}$
    *   *Result:* The matrix is in RREF. The solution is exactly $(9, -3, 2)$ without doing any algebra on paper!

### How Many Solutions? Three Possibilities (via RREF)
A **Pivot** is the leading `1` in a row in RREF. By looking at the pivot columns in an augmented matrix $[A | b]$, you can instantly determine which of the exactly 3 possibilities holds:

**1. Unique Solution:** Every non-augmented column is a pivot column.
*Example:* 
$$\begin{bmatrix} 1 & 0 & 0 & | & a \\ 0 & 1 & 0 & | & b \\ 0 & 0 & 1 & | & c \end{bmatrix} \implies \begin{cases} x = a \\ y = b \\ z = c \end{cases}$$

**2. Infinitely Many Solutions:** The last column is not a pivot, AND at least one other column is not a pivot column (i.e. there is at least 1 free variable). 
*Example:*
$$\begin{bmatrix} 1 & -2 & 0 & 3 & | & 1 \\ 0 & 0 & 1 & 4 & | & -1 \end{bmatrix}$$
(Columns 2 and 4 lack pivots, so they are free variables).

**3. No Solution:** The last (augmented) column is a pivot column.
*Example:*
$$\begin{bmatrix} 1 & 0 & 0 & | & 0 \\ 0 & 1 & 0 & | & 0 \\ 0 & 0 & 0 & | & 1 \end{bmatrix} \implies 0 = 1$$

---

### Free Variables & Parametric Form
*   **Definition:** A variable $x_i$ is a free variable if its column, in a row-echelon form of the matrix, is not a pivot column.

**Recipe: Parametric Form**
1.  Write the system as an augmented matrix.
2.  Row reduce to reduced row-echelon form (RREF).
3.  Write the corresponding system of equations.
4.  Move all free variables to the right-hand side.

*Example (translating RREF to parametric form):*
Given the RREF matrix: $\begin{bmatrix} 1 & 0 & 5 & | & 1 \\ 0 & 1 & 2 & | & -1 \end{bmatrix}$
*   **Step 3 (Equations):** $\begin{cases} x + 5z = 1 \\ y + 2z = -1 \end{cases}$
*   **Step 4 (Move free variable $z$ to right):** $\begin{cases} x = 1 - 5z \\ y = -1 - 2z \\ z = z \quad \text{(any real number)} \end{cases}$

---

<div style="page-break-before: always; break-before: page;"></div>

## 7. LU Decomposition
LU Decomposition is essentially the matrix form of Gaussian Elimination. It is a method of taking a square matrix $A$ and factoring it into two separate matrices:
$$A = LU$$
*   **$L$ (Lower Triangular):** A lower triangular matrix with $1$s down the main diagonal. This matrix acts as a "memory bank" that records all the row operations you performed.
*   **$U$ (Upper Triangular):** An upper triangular matrix. This is exactly the Row-Echelon Form of matrix $A$. 

**The Advantage:**
If you need to solve $Ax = b$ for several *different* target vectors ($b$), standard Gaussian Elimination forces you to augment the matrix $[A | b]$ and do all the row operations from scratch every single time the $b$ changes. 
By decomposing $A$ into $L$ and $U$ once, you can reuse them to instantly solve for any future $b$ vectors without ever needing to recalculate the row operations.

### Conditions for LU Decomposition
Plain LU decomposition is only possible under one strict condition:
*   **No Row Swaps Allowed:** You must be able to reduce $A$ to Row-Echelon form ($U$) *without ever interchanging any rows*. If you hit a $0$ pivot and are forced to swap rows to keep going, plain LU decomposition fails for that matrix.

### The Shortcut Method: Build $L$ While You Build $U$
You do not need a separate pass to find $L$. You can pull it out "for free" while you perform Gaussian Elimination to find $U$.

1.  **Reduce $A$ to $U$:** Use standard Gaussian Elimination, but remember the golden rule: *no row swaps allowed*.
2.  **Use Only Row Additions:** To eliminate an entry below the pivot, always use an operation in the form: $R_i \rightarrow R_i - m_{ij}R_j$.
3.  **Drop into $L$:** Every time you perform that operation to kill an entry, take the multiplier you used ($m_{ij}$) and drop it directly into matrix $L$ at the exact same position $(i, j)$.
    *   *(Shortcut logic: Just drop the **opposite** of whatever you added to the row into the $L$ matrix).*
4.  **Finish $L$:** Place $1$s down the entire main diagonal of $L$, and $0$s everywhere above the diagonal. 

**Worked Example:**
Let $A = \begin{bmatrix} 1 & 4 & -3 \\ -2 & 8 & 5 \\ 3 & 4 & 7 \end{bmatrix}$. We will reduce it to $U$ and build $L$ simultaneously.

*   **Op 1:** Clear the $-2$ in position $(2,1)$. 
    *   Operation: $R_2 \rightarrow R_2 + 2R_1$. 
    *   The opposite of $+2$ is **$-2$**. Drop $-2$ into $L_{21}$.
*   **Op 2:** Clear the $3$ in position $(3,1)$.
    *   Operation: $R_3 \rightarrow R_3 - 3R_1$.
    *   The opposite of $-3$ is **$+3$**. Drop $+3$ into $L_{31}$.
*   **Op 3:** Clear the remaining number below the diagonal in position $(3,2)$.
    *   Operation: $R_3 \rightarrow R_3 + \frac{1}{2}R_2$.
    *   The opposite of $+\frac{1}{2}$ is **$-\frac{1}{2}$**. Drop $-0.5$ into $L_{32}$.

Your $U$ matrix is the result of those operations:
$$U = \begin{bmatrix} 1 & 4 & -3 \\ 0 & 16 & -1 \\ 0 & 0 & 15.5 \end{bmatrix}$$

Your $L$ matrix is built from the opposites, with $1$s on the diagonal:
$$L = \begin{bmatrix} 1 & 0 & 0 \\ \mathbf{-2} & 1 & 0 \\ \mathbf{3} & \mathbf{-0.5} & 1 \end{bmatrix}$$

### How to Solve $Ax = b$ using LU Decomposition
Once you have factored $A$ into $L$ and $U$, you solve the system in two incredibly fast steps using a "middleman" vector called $y$. 
Since $A = LU$, the equation $Ax = b$ becomes $LUx = b$. We group $Ux$ together and define it as $y$ (so $Ux = y$). This leaves us with $Ly = b$.

*   **Step 1: Solve $Ly = b$ (Forward Substitution)**
    Because $L$ is a lower triangular matrix, the very first equation only has one variable! You instantly find $y_1$, plug it into the second equation to find $y_2$, and work your way *downwards* to find the entire vector $y$.
*   **Step 2: Solve $Ux = y$ (Backward Substitution)**
    Now take your newly found $y$ vector and set it equal to $Ux$. Because $U$ is an upper triangular matrix (Row-Echelon form), the very last equation only has one variable. You instantly find $x_n$, and work your way *upwards* to find the entire vector $x$, which is your final answer!

*(The beauty of this method is that neither step requires row reduction—they just require simple algebraic substitution!)*

---

<div style="page-break-before: always; break-before: page;"></div>

## 8. Determinants and Their Properties

### What is a Determinant? (A Layman's Intro)
Every square matrix acts as a mathematical transformation that can stretch or shrink space. The **determinant**, denoted as $\det(A)$ or $|A|$, is a single scalar number that summarizes exactly how much that matrix scales things. 

*   If $\det(A) = 2$, the matrix doubles the area/volume of whatever it transforms.
*   If $\det(A) = 0$, the matrix completely crushes space flat (which is why a matrix with a determinant of zero has no inverse—you cannot mathematically "un-crush" a flat object!).

**Calculating a $2 \times 2$ Determinant:**
For a $2 \times 2$ matrix, finding this scaling factor is straightforward. We cross-multiply the diagonals and subtract them:
$$A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$$
$$\det(A) = ad - bc$$
*(Example: For $\begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}$, the determinant is $(3)(4) - (2)(1) = 12 - 2 = 10$.)*

While calculating the determinant of a $2 \times 2$ matrix is simple, expanding larger matrices by hand using brute-force formulas gets highly tedious. Instead, we use an algebraic toolkit of properties that allow us to evaluate and manipulate determinants efficiently.

### How Row Operations (EROs) Affect Determinants
Applying an Elementary Row Operation changes the determinant in specific, predictable ways:

1.  **Adding Rows (Replacement):** Adding a multiple of one row/col to another leaves the determinant **unchanged**.
    *   $R_i \rightarrow R_i + kR_j \implies \text{No Change}$
    *   *Proof ($2 \times 2$ case for $C_1 \rightarrow C_1 + C_2$):* 
    $$\begin{vmatrix} a + b & b \\ c + d & d \end{vmatrix} = (a+b)d - b(c+d) = ad + bd - bc - bd = ad - bc$$
    *(The extra terms always cancel out!)*
2.  **Swapping Rows:** Interchanging two rows/cols **flips the sign** of the determinant.
    *   $R_i \leftrightarrow R_j \implies \text{Multiplies } \det \text{ by } -1$
3.  **Scaling a Row:** Multiplying a single row/col by a scalar $k$ scales the determinant by $k$.
    *   $R_i \rightarrow kR_i \implies \text{Multiplies } \det \text{ by } k$
    *   *Proof ($2 \times 2$ case, factoring $k$ out of the first column):*
    $$\begin{vmatrix} ka & b \\ kc & d \end{vmatrix} = (ka)d - b(kc) = k(ad - bc) = k\det(A)$$
    *   *Warning:* Scaling the *entire* $n \times n$ matrix $A$ scales the determinant by $k^n$, so $\det(kA) = k^n \det(A)$.

> ### <a id="theorem-2-2-4"></a><mark>Theorem 2.2.4 (Determinants of Elementary Matrices)</mark>
> This theorem directly links the ERO determinant properties to Elementary Matrices ($E$). Since an elementary matrix is formed by applying exactly one ERO to the Identity Matrix $I_n$, and we know $\det(I_n) = 1$, we can determine $\det(E)$ instantly:
> *   **(a)** If $E$ results from multiplying a row of $I_n$ by $k$, then $\det(E) = k \cdot \det(I_n) = k$.
> *   **(b)** If $E$ results from interchanging two rows of $I_n$, then $\det(E) = -1 \cdot \det(I_n) = -1$.
> *   **(c)** If $E$ results from adding a multiple of one row of $I_n$ to another, then $\det(E) = 1 \cdot \det(I_n) = 1$.
>
> 
### Redundancy = Zero
If a matrix has structural redundancy, it represents a "collapsed" system that cannot be inverted. Thus, its determinant is instantly $0$. You do not need to do any math if you spot:

1.  **Zero Row/Col:** A matrix with a row or column of all zeros has $\det(A) = 0$.
    *   *Proof ($2 \times 2$ case):* $\begin{vmatrix} a & 0 \\ b & 0 \end{vmatrix} = \begin{vmatrix} a & b \\ 0 & 0 \end{vmatrix} = 0$
2.  **Identical Rows/Cols:** A matrix with two completely identical rows or columns has $\det(A) = 0$.
    *   *Proof ($2 \times 2$ case with identical columns):* $\begin{vmatrix} a & a \\ b & b \end{vmatrix} = ab - ab = 0$
3.  **Proportional Rows/Cols:** A matrix where one row/col is a scalar multiple of another has $\det(A) = 0$.
    *   *Example:* Column 2 is exactly twice column 3:
    $$\det \begin{bmatrix} -2 & 8 & 4 \\ 3 & 2 & 1 \\ 1 & 10 & 5 \end{bmatrix} = 0 \quad (C_2 = 2C_3)$$
    *(Once you spot a proportional pair, you already know the answer is zero—no need to expand anything).*

### The Big Trap: Addition
Determinants are **NOT** additive. 
$$\det(A + B) \neq \det(A) + \det(B)$$
*   *Counterexample:* Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$ and $B = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$. Then $A+B = \begin{bmatrix} 4 & 3 \\ 3 & 8 \end{bmatrix}$.
    $$\det(A) = 1, \quad \det(B) = 8, \quad \det(A+B) = 23$$
    $$\det(A) + \det(B) = 9 \neq 23$$

**The Addition Rule (The One Case Where It Does Add):**
If matrices $A$, $B$, and $C$ differ in only **one row** (say row $i$), and row $i$ of $C$ equals $(\text{row } i \text{ of } A) + (\text{row } i \text{ of } B)$, then the determinant is additive in that row *alone*.
*   *Example:*
    $$\begin{vmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{vmatrix} + \begin{vmatrix} a_{11} & a_{12} \\ b_{21} & b_{22} \end{vmatrix} = \begin{vmatrix} a_{11} & a_{12} \\ a_{21} + b_{21} & a_{22} + b_{22} \end{vmatrix}$$

### The Multiplicative Properties
Determinants behave very predictably under standard matrix algebra operations:
1.  **Products:** $\det(AB) = \det(A)\det(B)$ (for same-size square matrices, see Theorem 2.3.4 below).
2.  **Identity:** $\det(I) = 1$ (for an identity matrix of any size).
3.  **Inverses:** $\det(A^{-1}) = \frac{1}{\det(A)}$. *(This proves mathematically why $\det(A)$ cannot be $0$ for an invertible matrix!).*
4.  **Transposes:** $\det(A^T) = \det(A)$. *(Rows and columns are completely interchangeable when calculating a determinant).*
    *   *Proof ($2 \times 2$ case):* Transposing just swaps the off-diagonal entries, which the formula treats symmetrically. 
    $$A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}, \quad A^T = \begin{bmatrix} a & c \\ b & d \end{bmatrix}$$
    $$\det(A) = ad - bc$$
    $$\det(A^T) = ad - cb = ad - bc$$

> ### <a id="theorem-2-3-4"></a><mark>Theorem 2.3.4 (Determinant of a Product)</mark>
> If $A$ and $B$ are square matrices of the same size, then:
> $$\det(AB) = \det(A) \det(B)$$

<mark style="background-color: lightgreen;">Proof</mark> **(Two Cases):**
*   **Case 1 (Suppose $A$ is not invertible):**
    If $A$ is not invertible, then $\det(A) = 0$.
    By Theorem 1.6.5, if $AB$ is invertible, then $A$ and $B$ must be invertible. Therefore, if $A$ is not invertible, the product $AB$ is also not invertible.
    Therefore, $\det(AB) = 0$.
    Substituting into the formula: $\det(AB) = \det(A)\det(B) \implies 0 = 0 \cdot \det(B) \implies 0 = 0$. (QED for Case 1).
*   **Case 2 (Suppose $A$ is invertible):**
    By the Master Theorem, an invertible matrix $A$ is expressible as a product of elementary matrices:
    $$A = E_1 E_2 \dots E_r \quad \text{--- (1)}$$
    Now, let's take the determinant of $AB$:
    $$\det(AB) = \det(E_1 E_2 \dots E_r B)$$
    Using the property that $\det(EB) = \det(E)\det(B)$ for elementary matrices:
    $$\det(AB) = \det(E_1) \det(E_2) \dots \det(E_r) \det(B)$$
    $$\det(AB) = \det(E_1 E_2 \dots E_r) \det(B)$$
    Substitute $A$ back in using (1):
    $$\det(AB) = \det(A)\det(B)$$

### Determinants and the Master Theorem

> ### <a id="theorem-2-3-3"></a><mark>Theorem 2.3.3 (Determinant Test for Invertibility)</mark>
> A square matrix $A$ is invertible if and only if $\det(A) \neq 0$.

*   <mark style="background-color: lightgreen;">Proof:</mark> Let $R$ be the reduced row-echelon form of $A$. We can express $R$ as the product of elementary matrices applied to $A$:
    $$R = E_r \dots E_2 E_1 A$$
    Taking the determinant of both sides (using the multiplication property):
    $$\det(R) = \det(E_r) \dots \det(E_2) \det(E_1) \det(A)$$
    By Theorem 2.2.4, the determinants of elementary matrices are always non-zero. Therefore, $\det(R)$ will be zero if and only if $\det(A)$ is zero.
    *   **If $A$ is invertible:** The Master Theorem states $R = I_n$. Since $\det(I_n) = 1 \neq 0$, then $\det(R) \neq 0$, which forces $\det(A) \neq 0$.
    *   **If $\det(A) \neq 0$:** This forces $\det(R) \neq 0$. Because $\det(R)$ is not zero, $R$ cannot contain a row of zeros. By Theorem 1.4.3, an RREF matrix without a zero row must be the identity matrix $I_n$. If $R = I_n$, the Master Theorem states $A$ is invertible.

> ### <a id="theorem-2-3-6"></a><mark>Theorem 2.3.6 (Equivalent Statements / The Master Theorem - Expanded)</mark>
> This theorem incorporates Determinants into the Master Theorem, adding statement (g). If $A$ is an $n \times n$ matrix, then the following are equivalent:
> *   **(a)** $A$ is invertible.
> *   **(b)** $Ax = 0$ has only the trivial solution.
> *   **(c)** The reduced row-echelon form of $A$ is $I_n$.
> *   **(d)** $A$ is expressible as a product of elementary matrices.
> *   **(e)** $Ax = b$ is consistent for every $n \times 1$ matrix $b$.
> *   **(f)** $Ax = b$ has exactly one solution for every $n \times 1$ matrix $b$.
> *   **(g)** $\det(A) \neq 0$.

---

<div style="page-break-before: always; break-before: page;"></div>

## 9. Finding Determinants using Cofactor Expansions

To calculate the determinant of a large $n \times n$ matrix, we can recursively break it down into smaller $(n-1) \times (n-1)$ matrices.

### Minors and Cofactors
Before we can calculate a full determinant, we need to understand its building blocks: Minors and Cofactors.

<mark>Definition (Minors and Cofactors):</mark>
If $A$ is a square matrix, then the **minor of entry $a_{ij}$** is denoted by $M_{ij}$ and is defined to be the determinant of the submatrix that remains after the $i$-th row and $j$-th column are deleted from $A$. 
The number $(-1)^{i+j} M_{ij}$ is denoted by $C_{ij}$ and is called the **cofactor of entry $a_{ij}$**.

*   **The Relationship:** The cofactor and the minor differ only in sign: $C_{ij} = \pm M_{ij}$.
*   **The Checkerboard Trick:** A quick way to determine whether to use $+$ or $-$ is to use the "checkerboard" array pattern of signs. You start with a $+$ in the top left and alternate:
    $$\begin{bmatrix} + & - & + & - & \dots \\ - & + & - & + & \dots \\ + & - & + & - & \dots \\ \dots & \dots & \dots & \dots & \dots \end{bmatrix}$$
    *(Example: The entry $a_{11}$ gets a $+$ (since $(-1)^{1+1} = +1$), so $C_{11} = M_{11}$. The entry $a_{32}$ gets a $-$ (since $(-1)^{3+2} = -1$), so $C_{32} = -M_{32}$.)*

**Worked Example:** Finding Minors and Cofactors
Let $A = \begin{bmatrix} 3 & 1 & -4 \\ 2 & 5 & 6 \\ 1 & 4 & 8 \end{bmatrix}$.

1.  **Finding $M_{11}$ and $C_{11}$:**
    Cross out Row 1 and Column 1. The remaining submatrix is $\begin{bmatrix} 5 & 6 \\ 4 & 8 \end{bmatrix}$.
    $$M_{11} = \det \begin{bmatrix} 5 & 6 \\ 4 & 8 \end{bmatrix} = (5)(8) - (6)(4) = 40 - 24 = 16$$
    Since $(1, 1)$ is a $+$ on the checkerboard, $C_{11} = M_{11} = 16$.

2.  **Finding $M_{32}$ and $C_{32}$:**
    Cross out Row 3 and Column 2. The remaining submatrix is $\begin{bmatrix} 3 & -4 \\ 2 & 6 \end{bmatrix}$.
    $$M_{32} = \det \begin{bmatrix} 3 & -4 \\ 2 & 6 \end{bmatrix} = (3)(6) - (-4)(2) = 18 + 8 = 26$$
    Since $(3, 2)$ is a $-$ on the checkerboard, $C_{32} = -M_{32} = -26$.

> ### <a id="theorem-2-1-1"></a><mark>Theorem 2.1.1 (Expansions by Cofactors)</mark>
> The determinant of an $n \times n$ matrix $A$ can be computed by multiplying the entries in **any** row (or column) by their cofactors and adding the resulting products. 
> *   **Expansion along the $i$-th row:**
>     $$\det(A) = a_{i1}C_{i1} + a_{i2}C_{i2} + \dots + a_{in}C_{in}$$
> *   **Expansion along the $j$-th column:**
>     $$\det(A) = a_{1j}C_{1j} + a_{2j}C_{2j} + \dots + a_{nj}C_{nj}$$
>
> 
**Strategy: "Smart Choice" of Row or Column**
Because the theorem guarantees that *any* row or column will yield the correct determinant, you should always choose the row or column containing the **most zeros**. 
Since $0 \times C_{ij} = 0$, hunting for zeros allows you to entirely skip calculating massive sub-determinants, drastically pruning the recursive calculation tree.

**Worked Example:** Smart Choice on a $4 \times 4$ Matrix
Let $A = \begin{bmatrix} 1 & 0 & 0 & -1 \\ 3 & 1 & 2 & 2 \\ 1 & 0 & -2 & 1 \\ 2 & 0 & 0 & 1 \end{bmatrix}$.

1.  **Step 1:** Look for the most zeros. Column 2 is almost entirely zeros (`0, 1, 0, 0`). We expand along Column 2:
    $$\det(A) = (0 \cdot C_{12}) + (1 \cdot C_{22}) + (0 \cdot C_{32}) + (0 \cdot C_{42})$$
    Because of the zeros, the problem collapses instantly to just $1 \cdot C_{22}$.
    *   The entry is $1$.
    *   The sign for position $(2,2)$ is $+$ (since $(-1)^{2+2} = +1$).
    *   Cross out Row 2 and Column 2 to get the $3 \times 3$ minor.
    $$\det(A) = +1 \begin{vmatrix} 1 & 0 & -1 \\ 1 & -2 & 1 \\ 2 & 0 & 1 \end{vmatrix}$$
2.  **Step 2:** We now have a $3 \times 3$ matrix. Hunt for zeros again! Column 2 is `0, -2, 0`. Expand along this new Column 2.
    *   The only non-zero entry is $-2$.
    *   The sign for position $(2,2)$ in a $3 \times 3$ matrix is $+$ (since $(-1)^{2+2} = +1$).
    *   Cross out Row 2 and Column 2 to get the $2 \times 2$ minor.
    $$\det(A) = +1 \cdot \left( +(-2) \begin{vmatrix} 1 & -1 \\ 2 & 1 \end{vmatrix} \right) = -2 \begin{vmatrix} 1 & -1 \\ 2 & 1 \end{vmatrix}$$
3.  **Step 3:** Evaluate the final $2 \times 2$ determinant using $ad - bc$.
    $$\det \begin{bmatrix} 1 & -1 \\ 2 & 1 \end{bmatrix} = (1)(1) - (-1)(2) = 1 + 2 = 3$$
    Multiply by the scalar we pulled out:
    $$\det(A) = -2 \cdot 3 = -6$$
*(By hunting for zeros, we solved a $4 \times 4$ matrix by calculating only a single $2 \times 2$ determinant, completely avoiding the dozens of sub-determinants we would have otherwise had to compute!)*

### Determinants of Triangular Matrices
A square matrix with a solid block of zeros on one side of the main diagonal is called a **triangular matrix**. There are two types:
*   **Lower Triangular:** All entries *above* the main diagonal are zero. 
*   **Upper Triangular:** All entries *below* the main diagonal are zero. (Note: Every matrix in Row-Echelon Form is upper triangular since it naturally has zeros below the pivots!)
*   *(Note: Diagonal matrices, like the Identity matrix $I$, are both upper and lower triangular at the same time).*

Finding the determinant of any triangular matrix is remarkably simple:

> ### <a id="theorem-triangular-det"></a><mark>Theorem (Determinant of a Triangular Matrix)</mark>
> $$\det(\text{triangular matrix}) = \text{product of its diagonal entries}$$
> 
> <mark style="background-color: lightgreen;">Proof (Why?):</mark> This shortcut is a direct consequence of Theorem 2.1.1 (Cofactor Expansions). If you have a lower triangular matrix and you expand along the very first row, every single entry in that row is $0$ *except* for the first diagonal entry $a_{11}$. As you continue the recursive expansion down the matrix, you keep getting $0$s for every branch except the diagonal branch. The only surviving term at the end of the chain is $a_{11} \times a_{22} \times \dots \times a_{nn}$.

### The Adjoint Matrix ($Adj(A)$)

<mark>Definition (Matrix of Cofactors & Adjoint):</mark>
If $A$ is any $n \times n$ matrix and $C_{ij}$ is the cofactor of $a_{ij}$, then the matrix formed by all these cofactors is called the **matrix of cofactors from $A$**:
$$\begin{bmatrix} C_{11} & C_{12} & \dots & C_{1n} \\ C_{21} & C_{22} & \dots & C_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ C_{n1} & C_{n2} & \dots & C_{nn} \end{bmatrix}$$
The transpose of this matrix is called the **adjoint of $A$** and is denoted by $\text{adj}(A)$.

**Property of Cofactor Expansions:**
As we know, multiplying the entries of a row by their *own* cofactors gives the determinant. However, if one multiplies the entries in any row by the corresponding cofactors from a **different** row, the sum of these products is **always zero**. 

The generalized formula for the inverse of any square matrix $A$ is:
$$A^{-1} = \frac{1}{\det(A)} \text{adj}(A)$$
*(Recall from Section 4 that for a $2 \times 2$ matrix, $\text{adj}(A)$ is just swapping the main diagonal and flipping the signs of the off-diagonal: $\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$).*

**Worked Example:** Adjoint of a $3 \times 3$ Matrix
Let $A = \begin{bmatrix} 3 & 2 & -1 \\ 1 & 6 & 3 \\ 2 & -4 & 0 \end{bmatrix}$. 
If you calculate all 9 cofactors (using the $C_{ij} = (-1)^{i+j} M_{ij}$ formula and the checkerboard signs), you get the matrix of cofactors. Transposing that matrix yields:
$$\text{adj}(A) = \begin{bmatrix} 12 & 4 & 12 \\ 6 & 2 & -10 \\ -16 & 16 & 16 \end{bmatrix}$$

### Geometric Intuition: Why the Inverse Formula Works
To truly understand the formula $A^{-1} = \frac{1}{\det(A)}\text{adj}(A)$, we must view a matrix geometrically as an **action**, rather than algebraically as a shelf of numbers.

A square matrix acts as a transformation that grabs points on a grid and moves them. The columns of the matrix dictate exactly where the original $X$-axis and $Y$-axis land.
When a matrix transforms space, it can do three things:
1.  **Stretch/Squish** (Changing the area/volume).
2.  **Rotate** (Spinning the grid).
3.  **Skew** (Tilting the axes so they are no longer perpendicular).

**The Reversal Machine ($A^{-1}$)**
To find the inverse, we must perfectly reverse all three of these actions. The formula splits this into two elegant jobs:
*   **The Un-Stretching:** The determinant ($\det(A)$) tells us exactly how much the original matrix multiplied the area of the grid. If $\det(A) = 3$, the area tripled. To reverse this, we must shrink everything back down by $3$. This is why the formula scales the matrix by multiplying by $\frac{1}{\det(A)}$.
*   **The Un-Skewing & Un-Rotating:** The Adjoint ($\text{adj}(A)$) is built directly out of the "footprints" (the cofactors) of where the axes originally landed. By using these coordinates to map a path backward, the Adjoint inherently restores the axes back to their perfect, un-rotated $90^\circ$ orientation. 

$$A^{-1} = [\text{Un-stretch the Area}] \times [\text{Un-rotate and Un-skew}]$$
$$A^{-1} = \left[ \frac{1}{\det(A)} \right] \text{adj}(A)$$

*(Note: If a matrix crushes the 2D grid completely flat into a 1D line, the area becomes $0$. Because thousands of points get smashed together into the same line, the transformation cannot be reversed. This perfectly explains why a matrix with $\det(A) = 0$ has no inverse!)*

---

<div style="page-break-before: always; break-before: page;"></div>

## 10. Cramer's Rule
Cramer's Rule is a method for solving a system of linear equations using *only determinants*, completely bypassing Row Reduction (RREF) or calculating the full inverse matrix. It is extremely useful when you only need to solve for one specific variable in a system.

> ### <a id="theorem-2-1-4"></a><mark>Theorem (Cramer's Rule)</mark>
> If $Ax = b$ is a system of $n$ linear equations in $n$ unknowns such that $\det(A) \neq 0$, then the system has a unique solution. This solution is:
> $$x_1 = \frac{\det(A_1)}{\det(A)}, \quad x_2 = \frac{\det(A_2)}{\det(A)}, \quad \dots, \quad x_n = \frac{\det(A_n)}{\det(A)}$$
> where $A_j$ is the matrix obtained by replacing the entries in the $j$-th column of $A$ by the entries in the answer matrix $b$.

> [!NOTE] Not Part of Syllabus
> The following proof is not required for the exam, but it is an extremely elegant mathematical trick that is highly interesting to look at.

<mark style="background-color: lightgreen;">Proof:</mark> The mathematical proof of Cramer's Rule relies on a brilliant "Trojan Horse" trick using properties of determinants and the identity matrix.

**Step 1: The Setup**
Consider the system $Ax = B$. If $A$ is invertible (meaning $\det(A) \neq 0$), we know the unique solution is:
$$x = A^{-1}B$$
We also know that $A^{-1}A = I_n$. If we break the identity matrix into its column vectors $[e_1 | e_2 | \dots | e_n]$, we can write:
$$A^{-1}[c_1 | c_2 | \dots | c_n] = [e_1 | e_2 | \dots | e_n]$$
This means that for any column $k$, $A^{-1}c_k = e_k$.

**Step 2: The "Trojan Horse" Matrix ($D_k$)**
We construct a new matrix called $D_k$. This matrix is identical to the Identity matrix $I_n$, except we replace the $k$-th column with our solution vector $x$:
$$D_k = \begin{bmatrix} 1 & 0 & \dots & x_1 & \dots & 0 \\ 0 & 1 & \dots & x_2 & \dots & 0 \\ \vdots & \vdots & \ddots & \vdots & & \vdots \\ 0 & 0 & \dots & x_n & \dots & 1 \end{bmatrix}$$
If we calculate the determinant of $D_k$ by expanding along the $k$-th row, every entry is $0$ except for $x_k$, and its minor is simply $I_{n-1}$. Therefore:
$$\det(D_k) = x_k \quad \text{--- (Equation 1)}$$

**Step 3: Factoring out $A^{-1}$**
Let's rewrite the columns of $D_k$ using our knowledge from Step 1 ($e_k = A^{-1}c_k$) and our solution equation ($x = A^{-1}B$):
$$D_k = [A^{-1}c_1 | \dots | A^{-1}c_{k-1} | A^{-1}B | A^{-1}c_{k+1} | \dots | A^{-1}c_n]$$
We can factor out the $A^{-1}$ matrix from every column:
$$D_k = A^{-1} [c_1 | \dots | c_{k-1} | B | c_{k+1} | \dots | c_n]$$

**Step 4: The Reveal**
Look closely at the matrix left inside the brackets. It is exactly the original matrix $A$, but with the $k$-th column replaced by the answer vector $B$. By definition, this is exactly the matrix $A_k$ from Cramer's Rule!
Therefore:
$$D_k = A^{-1}A_k$$

**Step 5: The Final Determinant**
Take the determinant of both sides using the multiplicative property ($\det(AB) = \det(A)\det(B)$):
$$\det(D_k) = \det(A^{-1}A_k)$$
$$\det(D_k) = \det(A^{-1})\det(A_k)$$
Since $\det(A^{-1}) = \frac{1}{\det(A)}$, this becomes:
$$\det(D_k) = \frac{\det(A_k)}{\det(A)} \quad \text{--- (Equation 2)}$$

By combining Equation 1 ($\det(D_k) = x_k$) and Equation 2, we arrive at Cramer's Rule:
$$x_k = \frac{\det(A_k)}{\det(A)}$$

---

<div style="page-break-before: always; break-before: page;"></div>

## 11. Vectors in 2D & 3D (Refresher)
This section serves as a refresher on vector geometry from Calculus II, establishing the toolkit needed before defining formal Vector Spaces.

### Vector Basics & Length
*   **What is a Vector?** A quantity completely determined by magnitude (length) and direction. It is represented geometrically as a directed line segment (an arrow).
*   **Scalars ($k$):** A scalar is just a regular, everyday real number (like $5$, $-2$, or $0.5$). Its only job is to *scale* a vector. 
    *   *Note on Absolute Value:* The formula $|k| = -k$ if $k < 0$ is just a mathematical instruction for "flip the sign to make it positive." When you multiply a vector $\vec{v}$ by a negative scalar (e.g., $k = -2$), the negative sign flips the arrow's direction $180^\circ$, and the absolute value $|-2| = 2$ tells you to stretch its length by $2$.
*   **The Norm (Length):** The length of a vector $\vec{v} = \langle x, y, z \rangle$ is denoted by double bars $||\vec{v}||$ and is a direct 3D generalization of the Pythagorean theorem:
    $$||\vec{v}|| = \sqrt{x^2 + y^2 + z^2}$$
*   **Unit Vectors:** A vector with a length of exactly $1$ ($||\vec{v}|| = 1$). The standard unit vectors along the 3D axes are $\hat{i} = \langle 1, 0, 0 \rangle$, $\hat{j} = \langle 0, 1, 0 \rangle$, and $\hat{k} = \langle 0, 0, 1 \rangle$.

### The Dot Product
The dot product (or Euclidean inner product) multiplies two vectors together to produce a **single scalar number** (not a vector). It encodes both length and the angle between the vectors.
*   **Geometric Definition:**
    $$\vec{u} \cdot \vec{v} = ||\vec{u}|| \, ||\vec{v}|| \cos(\theta)$$
*   **Algebraic (Component) Formula:**
    $$\vec{u} \cdot \vec{v} = u_1v_1 + u_2v_2 + u_3v_3$$
*   **Dot Product with Itself:**
    $$\vec{u} \cdot \vec{u} = ||\vec{u}||^2$$
*   **Orthogonality (Perpendicularity):** Two vectors are orthogonal (perpendicular) if and only if the angle between them is $90^\circ$. Because $\cos(90^\circ) = 0$, their dot product evaluates exactly to zero:
    $$\vec{u} \cdot \vec{v} = 0 \iff \vec{u} \perp \vec{v}$$

### Projections (Splitting a Vector)
Often, we need to decompose a vector $\vec{u}$ into two perpendicular pieces: one pointing along a chosen direction $\vec{a}$, and one pointing perfectly perpendicular to $\vec{a}$. 

> ### <a id="theorem-3-3-3"></a><mark>Theorem 3.3.3 (The Projection Theorem)</mark>
> If $\vec{u}$ and $\vec{a}$ are vectors and $\vec{a} \neq \mathbf{0}$, then $\vec{u}$ can be expressed in exactly one way as:
> $$\vec{u} = \vec{w}_1 + \vec{w}_2$$
> Where $\vec{w}_1$ is a scalar multiple of $\vec{a}$ (the projection), and $\vec{w}_2$ is orthogonal to $\vec{a}$. 
> $$\vec{w}_1 = \text{proj}_{\vec{a}} \vec{u} = \frac{\vec{u} \cdot \vec{a}}{||\vec{a}||^2} \vec{a}$$

**Intuition Behind the Formula:**
Think of calculating an $x$-component in 2D physics using $||\vec{u}||\cos(\theta)$. The projection theorem is just the 3D "universal" version of that, allowing you to tilt your axis to any random vector $\vec{a}$.
1.  **The Length (The Shadow):** Using the geometric dot product formula, we can isolate $||\vec{u}||\cos(\theta)$ to find the exact length of the shadow $\vec{u}$ casts onto $\vec{a}$: 
    $$||\vec{u}|| \cos(\theta) = \frac{\vec{u} \cdot \vec{a}}{||\vec{a}||}$$
2.  **The Direction:** To force our scalar length to point in the correct direction without changing its size, we multiply it by the unit vector of $\vec{a}$, which is $\frac{\vec{a}}{||\vec{a}||}$.
3.  **The Result:** Multiplying the Length by the Direction gives:
    $$\left( \frac{\vec{u} \cdot \vec{a}}{||\vec{a}||} \right) \left( \frac{\vec{a}}{||\vec{a}||} \right) = \left( \frac{\vec{u} \cdot \vec{a}}{||\vec{a}||^2} \right) \vec{a}$$

**The Orthogonal Component ($\vec{w}_2$):**
In 2D physics, finding the vertical component is easy ($||\vec{u}||\sin(\theta)$) because there is only one "up" direction. In 3D space, there is a full $360^\circ$ disk of directions perpendicular to $\vec{a}$. To bypass nightmare 3D trigonometry, we use a simple vector addition shortcut.
Since walking along the shadow ($\vec{w}_1$) and then straight up the vertical piece ($\vec{w}_2$) gets you to the exact same destination as the original vector ($\vec{u}$), we know $\vec{w}_1 + \vec{w}_2 = \vec{u}$. 
By rearranging this algebraically, we get the orthogonal component instantly:
$$\vec{w}_2 = \vec{u} - \text{proj}_{\vec{a}} \vec{u}$$

### Direction Cosines
To perfectly describe a 3D direction without a full spherical coordinate system, we measure the angles the vector makes with the three axes: $\alpha$ (with the x-axis), $\beta$ (with the y-axis), and $\gamma$ (with the z-axis).
Using basic right-triangle trigonometry ($SOH CAH TOA$), the cosines of these angles are exactly the vector's coordinates divided by its total length (the hypotenuse):
$$\cos\alpha = \frac{x}{||\vec{v}||}, \quad \cos\beta = \frac{y}{||\vec{v}||}, \quad \cos\gamma = \frac{z}{||\vec{v}||}$$

*   **The Magic Identity:** Because of the 3D Pythagorean theorem ($x^2 + y^2 + z^2 = ||\vec{v}||^2$), squaring and adding these three cosines will always equal exactly $1$:
    $$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$$
*   **The Takeaway:** The vector formed by these cosines $\langle \cos\alpha, \cos\beta, \cos\gamma \rangle$ is simply the **Unit Vector** pointing in the exact same direction as $\vec{v}$.

---

<div style="page-break-before: always; break-before: page;"></div>

## 12. Euclidean n-Space ($\mathbb{R}^n$)
While 2D and 3D vectors map perfectly to physical space, mathematics allows us to generalize vectors to any number of dimensions ($n$). 

*   **n-tuples:** If $n$ is a positive integer, an **ordered n-tuple** is a sequence of $n$ real numbers $(x_1, x_2, \dots, x_n)$. 
*   **$\mathbb{R}^n$ (n-space):** The set of all such n-tuples is called $n$-space, denoted by $\mathbb{R}^n$.

Vectors in $\mathbb{R}^n$ behave exactly identically to 2D and 3D vectors. Addition, scalar multiplication, and even geometric concepts like length and angles all still apply.

### The Euclidean Inner Product (Dot Product)
> **Video Resources:**
> *   Definitions & Worked Examples: [Khan Academy - Vector dot product and vector length](https://youtu.be/WNuIhXo39_k?si=-Doq0xcqKk64q5Wd)
> *   Component-by-Component Proofs: [Khan Academy - Proving vector dot product properties](https://youtu.be/rVQ3G9epCjw?si=3rRxT-EBvQX3Lg3m)
> *   Cauchy-Schwarz Proof: [Khan Academy - Proof of the Cauchy-Schwarz inequality](https://youtu.be/r2PogGDl8_U?si=_XeQg3GSEh1sH2zv)
> *(See [Section 15](#15-inner-product-spaces-orthogonality--cauchy-schwarz) for all step-by-step video proofs, worked examples, and generalization to abstract inner product spaces).*

The dot product scales up infinitely. In $\mathbb{R}^n$, it is called the **Euclidean Inner Product**.
If $\vec{u} = \langle u_1, u_2, \dots, u_n \rangle$ and $\vec{v} = \langle v_1, v_2, \dots, v_n \rangle$, then:
$$\vec{u} \cdot \vec{v} = u_1v_1 + u_2v_2 + \dots + u_nv_n$$

> ### <a id="theorem-4-1-2"></a><mark>Theorem 4.1.2 (Properties of Euclidean Inner Product)</mark>
> If $\vec{u}, \vec{v}, \vec{w}$ are vectors in $\mathbb{R}^n$ and $k$ is a scalar:
> *   **(a) Symmetry:** $\vec{u} \cdot \vec{v} = \vec{v} \cdot \vec{u}$
> *   **(b) Distributivity:** $(\vec{u} + \vec{v}) \cdot \vec{w} = \vec{u} \cdot \vec{w} + \vec{v} \cdot \vec{w}$
> *   **(c) Homogeneity:** $(k\vec{u}) \cdot \vec{v} = k(\vec{u} \cdot \vec{v})$
> *   **(d) Positivity:** $\vec{v} \cdot \vec{v} \ge 0$, and $\vec{v} \cdot \vec{v} = 0 \iff \vec{v} = \mathbf{0}$

> ### <a id="theorem-4-1-3"></a><mark>Theorem 4.1.3 (Cauchy-Schwarz Inequality in $\mathbb{R}^n$)</mark>
> The absolute value of a dot product can never exceed the product of the vectors' lengths.
> $$|\vec{u} \cdot \vec{v}| \le ||\vec{u}|| \, ||\vec{v}||$$

### Norm and Distance in $\mathbb{R}^n$
> **Video Resources:**
> *   Norm & Dot Product Relation ($\|A\|^2 = A\cdot A$): [Khan Academy - Vector dot product and vector length](https://youtu.be/WNuIhXo39_k?si=-Doq0xcqKk64q5Wd)
> *   Triangle Inequality & Strict Equality Condition: [Khan Academy - Vector triangle inequality](https://youtu.be/PsNidCBr5II?si=iDyCWrdQcX7mPF0G)

The Pythagorean theorem and the distance formula scale up directly by adding more terms under the square root.

*   **Euclidean Norm (Length):** $||\vec{u}|| = \sqrt{u_1^2 + u_2^2 + \dots + u_n^2}$
*   **Euclidean Distance:** $d(\vec{u}, \vec{v}) = ||\vec{u} - \vec{v}|| = \sqrt{(u_1 - v_1)^2 + \dots + (u_n - v_n)^2}$

> ### <a id="theorem-4-1-4"></a><mark>Theorem 4.1.4 (Properties of Length in $\mathbb{R}^n$)</mark>
> *   **(a)** $||\vec{u}|| \ge 0$
> *   **(b)** $||\vec{u}|| = 0 \iff \vec{u} = \mathbf{0}$
> *   **(c)** $||k\vec{u}|| = |k| \, ||\vec{u}||$
> *   **(d) Triangle Inequality:** $||\vec{u} + \vec{v}|| \le ||\vec{u}|| + ||\vec{v}||$

<mark style="background-color: lightgreen;">Proof</mark> **(c) (Scaling Length):**
$$||k\vec{u}|| = \sqrt{(ku_1)^2 + (ku_2)^2 + \dots + (ku_n)^2}$$
$$= \sqrt{k^2 (u_1^2 + u_2^2 + \dots + u_n^2)}$$
$$= |k| \sqrt{u_1^2 + u_2^2 + \dots + u_n^2} = |k| \, ||\vec{u}||$$

<mark style="background-color: lightgreen;">Proof</mark> **(d) (Triangle Inequality):**
We start with the golden rule that squared length equals the dot product with itself:
$$||\vec{u} + \vec{v}||^2 = (\vec{u} + \vec{v}) \cdot (\vec{u} + \vec{v})$$
$$= ||\vec{u}||^2 + 2(\vec{u} \cdot \vec{v}) + ||\vec{v}||^2$$
Since any number is $\le$ its absolute value, we replace the middle term:
$$\le ||\vec{u}||^2 + 2|\vec{u} \cdot \vec{v}| + ||\vec{v}||^2$$
Apply the Cauchy-Schwarz Inequality ($|\vec{u} \cdot \vec{v}| \le ||\vec{u}|| \, ||\vec{v}||$):
$$\le ||\vec{u}||^2 + 2||\vec{u}||\,||\vec{v}|| + ||\vec{v}||^2$$
Factor the perfect square:
$$\le (||\vec{u}|| + ||\vec{v}||)^2$$
Taking the square root of both sides yields $||\vec{u} + \vec{v}|| \le ||\vec{u}|| + ||\vec{v}||$.

> ### <a id="theorem-4-1-5"></a><mark>Theorem 4.1.5 (Properties of Distance in $\mathbb{R}^n$)</mark>
> Distance shares similar logical rules to length.
> *   **(a)** $d(\vec{u}, \vec{v}) \ge 0$
> *   **(b)** $d(\vec{u}, \vec{v}) = 0 \iff \vec{u} = \vec{v}$
> *   **(c) Symmetry:** $d(\vec{u}, \vec{v}) = d(\vec{v}, \vec{u})$
> *   **(d) Triangle Inequality:** $d(\vec{u}, \vec{v}) \le d(\vec{u}, \vec{w}) + d(\vec{w}, \vec{v})$ (Taking a detour through $\vec{w}$ is always longer or equal to going straight).

### Orthogonality & The Pythagorean Theorem
> **Video Resource:** [Khan Academy - Defining the angle between vectors](https://youtu.be/5AWob_z74Ks?si=GcuaKrSUrWc4Mp3P) *(Law of Cosines angle derivation & Perpendicular vs. Orthogonal distinction — covered in full in [Section 15](#5-defining-angles--orthogonal-vs-perpendicular-video-25-lecture-18--lecture-20)).*

Even in hyperspace, we can determine if two vectors are perfectly perpendicular. 
**Definition:** Two vectors $\vec{u}$ and $\vec{v}$ in $\mathbb{R}^n$ are **orthogonal** if $\vec{u} \cdot \vec{v} = 0$.

> ### <a id="theorem-4-1-7"></a><mark>Theorem 4.1.7 (Pythagorean Theorem in $\mathbb{R}^n$)</mark>
> If $\vec{u}$ and $\vec{v}$ are orthogonal vectors, then:
> $$||\vec{u} + \vec{v}||^2 = ||\vec{u}||^2 + ||\vec{v}||^2$$

<mark style="background-color: lightgreen;">Proof</mark> **:**
$$||\vec{u} + \vec{v}||^2 = (\vec{u} + \vec{v}) \cdot (\vec{u} + \vec{v})$$
$$= ||\vec{u}||^2 + 2(\vec{u} \cdot \vec{v}) + ||\vec{v}||^2$$
Since the vectors are orthogonal, $\vec{u} \cdot \vec{v} = 0$. The middle term vanishes.
$$= ||\vec{u}||^2 + 0 + ||\vec{v}||^2 = ||\vec{u}||^2 + ||\vec{v}||^2$$

---

<div style="page-break-before: always; break-before: page;"></div>

## 13. General Vector Spaces & Subspaces

### 1. Motivation: Why "General" Vector Spaces?
Up to this point, you have thought of a vector as an **arrow** with direction and magnitude, or as a **column of numbers** in $\mathbb{R}^n$ (like $\begin{bmatrix} x \\ y \\ z \end{bmatrix}$).

However, mathematicians noticed a striking pattern:
* If you add two polynomials: $(2x^2 + x - 3) + (x^2 - 4x + 1) = 3x^2 - 3x - 2$, the algebra behaves identically to vector addition.
* If you scale a matrix by a scalar: $3 \begin{bmatrix} 1 & 2 \\ 0 & 4 \end{bmatrix} = \begin{bmatrix} 3 & 6 \\ 0 & 12 \end{bmatrix}$, it behaves identically to scaling an arrow.
* If you add two continuous functions: $(f + g)(x) = f(x) + g(x)$, all the same rules of arithmetic apply.

Because the underlying algebra is the exact same, mathematicians unified all these objects under one umbrella:
> **"Vector" is a job title, not an object shape.**
> Any mathematical set $V$ whose objects can be **added together** and **scaled by real numbers** such that the operations obey 10 common-sense arithmetic rules is called a **Vector Space**. 
> The objects living inside $V$ are formally called **vectors** (whether they are arrows, matrices, polynomials, or functions).

---

### 2. The 10 Axioms of a Vector Space
Let $V$ be a non-empty set of objects equipped with two operations:
1. **Vector Addition ($+$):** An operation that combines any two objects $\mathbf{u}, \mathbf{v} \in V$ to produce an object $\mathbf{u} + \mathbf{v}$.
2. **Scalar Multiplication ($\cdot$):** An operation that combines any real scalar $k \in \mathbb{R}$ with an object $\mathbf{u} \in V$ to produce an object $k\mathbf{u}$.

$V$ is a **Vector Space** if and only if **all 10 axioms** hold for all vectors $\mathbf{u}, \mathbf{v}, \mathbf{w} \in V$ and all real scalars $k, m \in \mathbb{R}$:

#### Part I: The 5 Vector Addition Axioms
1.  **Closure under Addition:** 
    $$\text{If } \mathbf{u}, \mathbf{v} \in V, \text{ then } \mathbf{u} + \mathbf{v} \in V$$
    *(Adding two objects in $V$ must produce another object that remains inside $V$. You cannot "fall out" of the set).*
2.  **Commutative Property:** 
    $$\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$$
    *(The order of addition does not matter).*
3.  **Associative Property (Addition):** 
    $$(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$$
    *(Grouping of additions does not matter).*
4.  **Additive Identity (Zero Vector):** 
    $$\text{There exists a unique element } \mathbf{0} \in V \text{ such that } \mathbf{u} + \mathbf{0} = \mathbf{u} \text{ for all } \mathbf{u} \in V$$
    *(There is a neutral "do-nothing" anchor element in the space. This implies $V$ can never be empty).*
5.  **Additive Inverse (Negative Vector):** 
    $$\text{For every } \mathbf{u} \in V, \text{ there exists an object } -\mathbf{u} \in V \text{ such that } \mathbf{u} + (-\mathbf{u}) = \mathbf{0}$$
    *(Every object can be cancelled out to return back to the zero element).*

#### Part II: The 5 Scalar Multiplication Axioms
6.  **Closure under Scalar Multiplication:** 
    $$\text{If } k \in \mathbb{R} \text{ and } \mathbf{u} \in V, \text{ then } k\mathbf{u} \in V$$
    *(Multiplying any object by any real scalar must keep the result strictly inside $V$).*
7.  **Distributive Property (Scalar over Vector Addition):** 
    $$k(\mathbf{u} + \mathbf{v}) = k\mathbf{u} + k\mathbf{v}$$
8.  **Distributive Property (Scalars over Vector):** 
    $$(k + m)\mathbf{u} = k\mathbf{u} + m\mathbf{u}$$
9.  **Associative Property (Scalar Multiplication):** 
    $$k(m\mathbf{u}) = (km)\mathbf{u}$$
10. **Scalar Identity (Preservation by 1):** 
    $$1\mathbf{u} = \mathbf{u}$$
    *(Scaling by the real number 1 leaves the vector unchanged).*

---

### 3. The "Hall of Fame": Standard Vector Spaces
Here are the classic vector spaces you will encounter in exams:

| Space Symbol | Description of Objects | Example Element | The Zero Vector ($\mathbf{0}$) |
| :--- | :--- | :--- | :--- |
| **$\mathbb{R}^n$** | Ordered $n$-tuples of real numbers | $\begin{bmatrix} x_1, x_2, \dots, x_n \end{bmatrix}^T$ | $\begin{bmatrix} 0, 0, \dots, 0 \end{bmatrix}^T$ |
| **$M_{m \times n}$** | All $m \times n$ matrices with real entries | $\begin{bmatrix} a & b \\ c & d \end{bmatrix} \in M_{2 \times 2}$ | The zero matrix $O_{m \times n}$ |
| **$P_n$** | All polynomials of degree $\le n$ | $p(x) = a_0 + a_1x + \dots + a_nx^n$ | The zero polynomial: $p(x) = 0$ |
| **$C(-\infty, \infty)$** | All real-valued continuous functions | $f(x) = \sin(x) + e^x$ | The constant zero function: $f(x) = 0$ |

---

### 4. Exam Strategy: Proving vs. Disproving a Vector Space

*   **To Prove a Set is a Vector Space:**
    You must theoretically prove that **all 10 axioms** hold. 
    *(In practice, properties like commutativity and associativity are inherited directly from real-number arithmetic. The real challenge is verifying that addition and scalar multiplication are well-defined and closed).*
*   **To Disprove a Set is a Vector Space:**
    You only need to show that **ONE single axiom fails**. 

#### The 3 "Quick-Kill" Tests for Exams:
When given a candidate set in an exam, do **NOT** test all 10 axioms. Run these 3 tests in order—they catch $95\%$ of invalid sets immediately:

1.  **Quick-Kill 1: The Zero Vector Test (Axiom 4)**
    *Does the set contain the natural zero object $\mathbf{0}$?*
    *   *Example of Failure:* The set of polynomials $V = \{p(x) \in P_2 \mid p(0) = 1\}$. 
    *   *Why it fails:* The zero polynomial is $p(x) = 0$, so $p(0) = 0 \neq 1$. Since $\mathbf{0} \notin V$, it fails Axiom 4 instantly!
2.  **Quick-Kill 2: The Negative Scalar Test (Axiom 6)**
    *If you multiply an element by $k = -1$ or $k = 0$, does it stay in the set?*
    *   *Example of Failure:* The set of all vectors in the first quadrant of $\mathbb{R}^2$: $V = \left\{\begin{bmatrix} x \\ y \end{bmatrix} \;\middle|\; x \ge 0, y \ge 0\right\}$.
    *   *Why it fails:* Take $\mathbf{u} = \begin{bmatrix} 2 \\ 3 \end{bmatrix} \in V$ and scalar $k = -1$. Then $k\mathbf{u} = \begin{bmatrix} -2 \\ -3 \end{bmatrix} \notin V$. It fails Axiom 6!
3.  **Quick-Kill 3: The Addition Closure Test (Axiom 1)**
    *If you add two arbitrary elements from the set, does the sum violate the set's membership rule?*
    *   *Example of Failure:* The set of all invertible $2 \times 2$ matrices.
    *   *Why it fails:* $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix}$ are both invertible. But their sum is $A + B = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$, which is **not** invertible! It fails Axiom 1!

---

### 5. Why Subspaces are the Secret Shortcut
Testing all 10 axioms every time is exhausting. 
Notice that almost all sets you investigate already live inside one of our trusted spaces (like $\mathbb{R}^n$, $M_{m \times n}$, or $P_n$). 
Because they live inside an existing vector space, they **automatically inherit** the 8 algebraic axioms (Axioms 2, 3, 5, 7, 8, 9, 10). 

This leads directly to the concept of **Subspaces**, where we can reduce 10 tedious tests down to **just 3 quick conditions**!

### Subspaces & The Subspace Test
> **Video Resource:** [Khan Academy - Linear Subspaces of $\mathbb{R}^n$](https://youtu.be/pMFv6liWK4M?si=vUzhx0MK-GSeuwX9)

A **subspace** $W$ of a vector space $V$ is a subset of $V$ that is *itself* a vector space under the addition and scalar multiplication defined on $V$.

Rather than testing all 10 axioms to verify if a subset is a subspace, we use a powerful shortcut: since $W$ lives inside an already verified vector space $V$, it automatically inherits properties like commutativity and associativity. We only need to check **three conditions**:

> ### <a id="theorem-5-2-1"></a><mark>Theorem 5.2.1 (The Subspace Test)</mark>
> A subset $V$ of $\mathbb{R}^n$ is a **linear subspace** if and only if it satisfies all three conditions:
> *   **(a) Contains the Zero Vector:** The zero vector $\mathbf{0}$ of $\mathbb{R}^n$ is in $V$.
> *   **(b) Closure under Scalar Multiplication:** For any vector $\mathbf{x} \in V$ and any scalar $c \in \mathbb{R}$, the product $c\mathbf{x}$ is also in $V$.
> *   **(c) Closure under Addition:** For any vectors $\mathbf{a}, \mathbf{b} \in V$, their sum $\mathbf{a} + \mathbf{b}$ is also in $V$.

*(Pro-tip: Always check condition (a) first! If $\mathbf{0} \notin V$, the candidate fails instantly and is NOT a subspace).*

#### Video Examples & Analysis:
*   **Example 1: The Zero Vector Subspace ($\{\mathbf{0}\}$):**
    A set containing *only* the zero vector in $\mathbb{R}^3$ (or $\mathbb{R}^n$) is a valid subspace:
    *   $\mathbf{0} \in \{\mathbf{0}\}$ (Contains zero).
    *   $c \cdot \mathbf{0} = \mathbf{0} \in \{\mathbf{0}\}$ (Closed under scalar multiplication).
    *   $\mathbf{0} + \mathbf{0} = \mathbf{0} \in \{\mathbf{0}\}$ (Closed under addition).
*   **Example 2: The Half-Plane (Counterexample):**
    Let $S$ be the set of vectors in $\mathbb{R}^2$ where the first coordinate is non-negative: $S = \left\{\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} \in \mathbb{R}^2 \;\middle|\; x_1 \ge 0\right\}$.
    *   Contains $\mathbf{0} = \begin{bmatrix}0\\0\end{bmatrix}$ because $0 \ge 0$.
    *   Closed under addition: If $a_1 \ge 0$ and $b_1 \ge 0$, then $a_1 + b_1 \ge 0$.
    *   **FAILS Closure under Scalar Multiplication:** Take $\mathbf{x} = \begin{bmatrix} 2 \\ 3 \end{bmatrix} \in S$ and scalar $c = -1$.
        $$c\mathbf{x} = -1\begin{bmatrix} 2 \\ 3 \end{bmatrix} = \begin{bmatrix} -2 \\ -3 \end{bmatrix}$$
        Here, the first coordinate $-2 < 0$, which falls outside $S$. Thus, $S$ is **NOT a subspace**!
*   **Example 3: Span of a Single Vector (Line through Origin):**
    The span of $\mathbf{v} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ in $\mathbb{R}^2$:
    $$\text{span}\left(\left\{\begin{bmatrix} 1 \\ 1 \end{bmatrix}\right\}\right) = \left\{ c\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} c \\ c \end{bmatrix} \;\middle|\; c \in \mathbb{R} \right\}$$
    Geometrically, this forms the line $y = x$ passing through the origin. Any two points on this line added together stay on the line, and scaling any point stays on the line. Hence, it is a valid 1D subspace of $\mathbb{R}^2$.
    *(Note: Any line that does NOT pass through the origin, e.g. $y = x + 1$, fails Rule 1 because it does not contain $\mathbf{0}$, so it can never be a subspace).*
*   **Example 4: Span of Any Set of Vectors:**
    The span of *any* set of vectors $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ is **100% guaranteed to be a valid subspace** (proven in Theorem 5.2.3 below).

---

### Solution Space of $Ax = 0$ (Null Space)

> ### <a id="theorem-5-2-2"></a><mark>Theorem 5.2.2 (Solution Space of a Homogeneous System)</mark>
> If $Ax = \mathbf{0}$ is a homogeneous linear system of $m$ equations in $n$ unknowns, then the set of solution vectors is a subspace of $\mathbb{R}^n$.

<mark style="background-color: lightgreen;">Proof:</mark>
Let $W$ be the set of all solution vectors to the homogeneous system $Ax = \mathbf{0}$. To prove $W$ is a subspace of $\mathbb{R}^n$, we verify the three conditions of Theorem 5.2.1 (The Subspace Test):

1.  **Non-empty / Contains the Zero Vector:**
    The zero vector $\mathbf{0} \in \mathbb{R}^n$ is always a solution because:
    $$A\mathbf{0} = \mathbf{0}$$
    (the trivial solution always exists). Thus, $\mathbf{0} \in W$, meaning $W$ is not empty.

2.  **Closure under Addition:**
    Let $\mathbf{x}$ and $\mathbf{x}'$ be any two solution vectors in $W$. Since they are solutions, by definition:
    $$A\mathbf{x} = \mathbf{0} \quad \text{and} \quad A\mathbf{x}' = \mathbf{0}$$
    Now, test their sum $\mathbf{x} + \mathbf{x}'$ by multiplying by $A$:
    $$A(\mathbf{x} + \mathbf{x}') = A\mathbf{x} + A\mathbf{x}' = \mathbf{0} + \mathbf{0} = \mathbf{0}$$
    Since $A(\mathbf{x} + \mathbf{x}') = \mathbf{0}$, the vector $\mathbf{x} + \mathbf{x}'$ is also a valid solution. Thus, $W$ is closed under addition.

3.  **Closure under Scalar Multiplication:**
    Let $\mathbf{x}$ be any solution vector in $W$ (so $A\mathbf{x} = \mathbf{0}$) and let $k$ be any real scalar. Test the scaled vector $k\mathbf{x}$ by multiplying by $A$:
    $$A(k\mathbf{x}) = k(A\mathbf{x}) = k(\mathbf{0}) = \mathbf{0}$$
    Since $A(k\mathbf{x}) = \mathbf{0}$, the vector $k\mathbf{x}$ is also a valid solution. Thus, $W$ is closed under scalar multiplication.

Because all three conditions of Theorem 5.2.1 are satisfied, the solution set $W$ is officially a **subspace of $\mathbb{R}^n$**.

> [!WARNING] Common Exam Trap: Non-Homogeneous Systems ($Ax = b$)
> Under what condition is the solution set of $A\mathbf{x} = \mathbf{b}$ a valid subspace of $\mathbb{R}^n$?
> **Answer: If and only if $\mathbf{b} = \mathbf{0}$ (the system is homogeneous)!**
> 
> **Why? The Golden Rule of Subspaces:**
> Every single subspace in the universe **MUST pass through the origin $(0, 0, \dots, 0)$**. If it does not contain the zero vector, it is immediately disqualified.
> *   **If $\mathbf{b} = \mathbf{0}$ (e.g., $x + y = 0$):**
>     *   Does the origin $(0,0)$ satisfy the equation? $0 + 0 = 0 \implies$ **YES!**
>     *   The line passes directly through $(0,0)$. Any scalar multiple or sum of solutions stays on the line $\implies$ **Valid Subspace!**
> *   **If $\mathbf{b} \neq \mathbf{0}$ (e.g., $x + y = 5$):**
>     *   Does the origin $(0,0)$ satisfy the equation? $0 + 0 = 5 \implies$ **NO! Impossible.**
>     *   The line is shifted away from the origin. Because it misses $(0,0)$, it fails the #1 rule of subspaces.
>     *   **Closure also fails:** If $\mathbf{x}$ and $\mathbf{x}'$ solve $A\mathbf{x} = \mathbf{b}$, their sum gives $A(\mathbf{x} + \mathbf{x}') = \mathbf{b} + \mathbf{b} = 2\mathbf{b} \neq \mathbf{b}$.
>     *   $\implies$ **NEVER a subspace!** (It is merely an affine space / shifted plane).

> [!TIP] Critical Concept: Does the Solution Space Require ONLY the Trivial Solution?
> **NO!** The solution set to $A\mathbf{x} = \mathbf{0}$ is a guaranteed valid subspace in **both** cases:
> 1.  **Case 1 (Only the Trivial Solution Exists):**
>     *   The only solution is $\mathbf{x} = \mathbf{0}$.
>     *   The solution space is the single point $\{\mathbf{0}\}$ (the trivial subspace).
>     *   *Dimension:* **0D (Dimension 0)**. A single point has zero directions of movement, and its basis is the empty set ($\emptyset$), which contains 0 vectors.
> 2.  **Case 2 (Non-Trivial Solutions Exist — Free Variables Present):**
>     *   There are infinitely many non-zero solutions.
>     *   These solutions form a **1D line**, a **2D plane**, or a higher-dimensional hyper-plane **passing through the origin**.
>     *   *Dimension:* $\dim(\text{Null}(A)) = \text{number of free variables} \ge 1$.
> 
> In **both** cases, the solution set passes through the origin and satisfies all closure laws, making it a 100% valid subspace!

---

### Linear Combinations & Span
> **Video Resource:** [Khan Academy - Linear Combinations and Span](https://youtu.be/Qm_OS-8COwU?si=RmmDgK9z6id4qWOC)

#### 1. Linear Combinations
Let $V$ be a vector space. A vector $\mathbf{w}$ in $V$ is called a **linear combination** of the vectors $\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k$ in $V$ if $\mathbf{w}$ can be expressed in the form:
$$\mathbf{w} = c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k$$
where $c_1, c_2, \dots, c_k$ are arbitrary scalars (called the *weights* or *coefficients*).

*   *Example in $\mathbb{R}^2$:* 
    Let $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ and $\mathbf{v}_2 = \begin{bmatrix} 0 \\ 3 \end{bmatrix}$. 
    If we pick scalars $c_1 = 3$ and $c_2 = -1$, the linear combination is:
    $$\mathbf{w} = 3\begin{bmatrix} 1 \\ 2 \end{bmatrix} + (-1)\begin{bmatrix} 0 \\ 3 \end{bmatrix} = \begin{bmatrix} 3 \\ 6 \end{bmatrix} + \begin{bmatrix} 0 \\ -3 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix}$$
    Therefore, $\begin{bmatrix} 3 \\ 3 \end{bmatrix}$ is a valid linear combination of $\mathbf{v}_1$ and $\mathbf{v}_2$.

#### 2. The Span of a Set of Vectors
If $S = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k\}$ is a non-empty set of vectors in a vector space $V$, then the **span** of $S$, denoted by $\text{span}(S)$ or $\text{span}\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$, is defined to be the set of **all possible linear combinations** of the vectors in $S$:
$$\text{span}(S) = \{c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k \mid c_1, c_2, \dots, c_k \in \mathbb{R}\}$$

*   **Spanning a Vector Space:** If every vector in $V$ can be expressed as a linear combination of vectors in $S$, then we say that $S$ **spans $V$**, or that $\text{span}(S) = V$. In this case, $S$ is called a **spanning set** for $V$.

**Geometric Visualization of Span:**
*   **Zero Vector alone:** $\text{span}\{\mathbf{0}\} = \{\mathbf{0}\}$ (a single point at the origin).
*   **One non-zero vector:** $\text{span}\{\mathbf{v}\}$ is a **1D line** passing through the origin in the direction of $\mathbf{v}$.
*   **Two non-collinear vectors:** $\text{span}\{\mathbf{v}_1, \mathbf{v}_2\}$ is a **2D flat plane** passing through the origin.
*   **Three non-coplanar vectors:** $\text{span}\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$ fills out an entire **3D volume** passing through the origin.

> ### <a id="theorem-5-2-3"></a><mark>Theorem 5.2.3 (Span is a Subspace)</mark>
> If $S = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k\}$ is a set of vectors in a vector space $V$, then:
> *   **(a)** The set $W = \text{span}(S)$ is a subspace of $V$.
> *   **(b)** $W$ is the *smallest* subspace of $V$ that contains $S$, in the sense that any other subspace of $V$ that contains $S$ must automatically contain $W$.

<mark style="background-color: lightgreen;">Proof (a):</mark>
To prove that $W = \text{span}(S)$ is a subspace of $V$, we verify the three conditions of Theorem 5.2.1 (The Subspace Test):
1.  **Contains the Zero Vector ($\mathbf{0} \in W$):**
    By setting all scalar coefficients to zero ($c_1 = c_2 = \dots = c_k = 0$), we get:
    $$\mathbf{0} = 0\mathbf{v}_1 + 0\mathbf{v}_2 + \dots + 0\mathbf{v}_k$$
    Since the zero vector can be expressed as a linear combination of vectors in $S$, $\mathbf{0} \in W$.
2.  **Closure under Addition:**
    Let $\mathbf{u}$ and $\mathbf{w}$ be any two arbitrary vectors in $W$. By definition of span:
    $$\mathbf{u} = c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k$$
    $$\mathbf{w} = d_1 \mathbf{v}_1 + d_2 \mathbf{v}_2 + \dots + d_k \mathbf{v}_k$$
    Adding them yields:
    $$\mathbf{u} + \mathbf{w} = (c_1 + d_1)\mathbf{v}_1 + (c_2 + d_2)\mathbf{v}_2 + \dots + (c_k + d_k)\mathbf{v}_k$$
    Since each $(c_i + d_i)$ is simply a real scalar, $\mathbf{u} + \mathbf{w}$ is expressible as a linear combination of vectors in $S$. Thus, $\mathbf{u} + \mathbf{w} \in W$.
3.  **Closure under Scalar Multiplication:**
    Let $k$ be any real scalar, and let $\mathbf{u} \in W$. Then:
    $$k\mathbf{u} = k(c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k) = (kc_1)\mathbf{v}_1 + (kc_2)\mathbf{v}_2 + \dots + (kc_k)\mathbf{v}_k$$
    Since each $(kc_i)$ is a real scalar, $k\mathbf{u}$ is a valid linear combination of vectors in $S$. Thus, $k\mathbf{u} \in W$.

Since all three conditions hold, $W = \text{span}(S)$ is guaranteed to be a **subspace of $V$**.

#### 3. Algebraic Verification Recipe: Does a set span $\mathbb{R}^n$?
To verify whether a given collection of vectors $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ spans the entire space $\mathbb{R}^n$:
1.  **Set up the generic equation:** Let $\mathbf{b} = \begin{bmatrix} b_1 & b_2 & \dots & b_n \end{bmatrix}^T$ be an arbitrary vector with unknown real entries. Set:
    $$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k = \mathbf{b}$$
2.  **Form the Augmented Matrix $[A \mid \mathbf{b}]$:** Place the vectors as columns of matrix $A$:
    $$[A \mid \mathbf{b}] = \left[ \begin{array}{cccc|c} \mathbf{v}_1 & \mathbf{v}_2 & \dots & \mathbf{v}_k & \mathbf{b} \end{array} \right]$$
3.  **Row-Reduce to Echelon Form:**
    *   **If the system is consistent for ALL possible vectors $\mathbf{b}$:** (i.e., every row contains a pivot, meaning no row of all zeros equals an expression in $b_i$), then the set **spans $\mathbb{R}^n$**.
    *   **If a zero row appears with a condition on $\mathbf{b}$:** (e.g., $[0 \, 0 \dots 0 \mid b_3 - 2b_1 + b_2]$), the system is *inconsistent* for any vector that does not satisfy $b_3 - 2b_1 + b_2 = 0$. The vectors **do not span $\mathbb{R}^n$**; instead, they span only the restricted subspace plane defined by that equation.

---

### Linear Dependence & Linear Independence
> **Video Resources:** 
> *   Conceptual Overview: [Khan Academy - Introduction to Linear Independence](https://youtu.be/CrV1xCWdY-g?si=J1__7pwZPAHoCnrI)
> *   Formal Definition & Proof: [Khan Academy - Linear Dependence Definition & Proof](https://youtu.be/Alhcv5d_XOs?si=uir2EAfCrEKR9y9X)
> *   Comprehensive 3D Walkthrough: [Khan Academy - Span & Linear Independence in $\mathbb{R}^3$ Example](https://youtu.be/9kW6zFK5E5c?si=J3XfcL8wyqZLLq6t)

#### 1. Intuition: "Redundancy" vs. "New Direction"
When assembling a collection of vectors, we want to know whether each vector we add is actually contributing useful geometric territory:
*   **Linearly Dependent (Redundant):** At least one vector in the set can already be constructed by taking a linear combination of the other vectors. Adding this vector provides **zero new directionality** and does not expand the dimension of the span:
    $$\text{span}(\mathbf{v}_1, \dots, \mathbf{v}_{k-1}, \mathbf{v}_k) = \text{span}(\mathbf{v}_1, \dots, \mathbf{v}_{k-1})$$
*   **Linearly Independent (No Waste):** No vector in the set can be formed from the others. Every single vector "breaks out" into a genuinely new dimension, expanding the dimension of the span by $+1$.

#### 2. The Formal Definition
Let $S = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k\}$ be a set of vectors in a vector space $V$. Consider the homogeneous vector equation:
$$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k = \mathbf{0}$$

This equation always has at least the **trivial solution**: $c_1 = c_2 = \dots = c_k = 0$.
*   **Linearly Independent (LI):** If the trivial solution is the **ONLY** solution to the equation.
*   **Linearly Dependent (LD):** If there exists a **non-trivial solution**—meaning we can find scalars $c_1, c_2, \dots, c_k$, **not all zero** (at least one $c_i \neq 0$), that satisfy the equation.

> ### <a id="theorem-5-3-1"></a><mark>Theorem 5.3.1 (The Redundancy Equivalence Theorem)</mark>
> A set $S$ with two or more vectors is linearly dependent if and only if at least one of the vectors in $S$ is expressible as a linear combination of the other vectors in $S$.
> Conversely, a set $S$ is linearly independent if and only if no vector in $S$ is expressible as a linear combination of the other vectors in $S$.

<mark style="background-color: lightgreen;">Proof (The Two-Way $\iff$ Chain):</mark>
*   **Direction 1 ($\impliedby$ Redundancy implies Linear Dependence):**
    Suppose one vector (without loss of generality, say $\mathbf{v}_1$) is a linear combination of the remaining vectors:
    $$\mathbf{v}_1 = a_2 \mathbf{v}_2 + a_3 \mathbf{v}_3 + \dots + a_k \mathbf{v}_k$$
    Subtract $\mathbf{v}_1$ from both sides:
    $$(-1)\mathbf{v}_1 + a_2 \mathbf{v}_2 + a_3 \mathbf{v}_3 + \dots + a_k \mathbf{v}_k = \mathbf{0}$$
    Notice the coefficient of $\mathbf{v}_1$ is $-1 \neq 0$. Because we have found a combination equal to $\mathbf{0}$ where at least one coefficient is non-zero, $S$ is **linearly dependent**.
*   **Direction 2 ($\implies$ Linear Dependence implies Redundancy):**
    Assume $S$ is linearly dependent. By definition, there exist scalars $c_1, c_2, \dots, c_k$, not all zero, such that:
    $$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k = \mathbf{0}$$
    Since not all scalars are zero, choose any vector whose coefficient is non-zero (say $c_1 \neq 0$). 
    Because $c_1 \neq 0$, we can isolate $c_1 \mathbf{v}_1$ and divide both sides by $c_1$:
    $$c_1 \mathbf{v}_1 = -c_2 \mathbf{v}_2 - c_3 \mathbf{v}_3 - \dots - c_k \mathbf{v}_k$$
    $$\mathbf{v}_1 = \left(-\frac{c_2}{c_1}\right)\mathbf{v}_2 + \left(-\frac{c_3}{c_1}\right)\mathbf{v}_3 + \dots + \left(-\frac{c_k}{c_1}\right)\mathbf{v}_k$$
    Thus, $\mathbf{v}_1$ is explicitly expressed as a linear combination of the other vectors.

> [!NOTE] Concept: "No Single Bad Apple"
> Redundancy is a collective property of the set, not a fault of a single vector. Any vector in the dependency equation with a non-zero coefficient can be isolated as the "redundant" one.

#### 3. Redundancy vs. Collinearity: The 2-Vector vs. 3+ Vector Rule
*   **For 2 vectors:** Linear dependence is **identical** to collinearity. Two vectors are dependent if and only if one is a scalar multiple of the other ($\mathbf{v}_2 = c\mathbf{v}_1$).
*   **For 3 or more vectors:** Linear dependence **does NOT require any two vectors to be collinear**. Three vectors can be linearly dependent simply by being **coplanar** (lying on the same 2D plane).
    *   *Counterexample:* $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \mathbf{v}_3 = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}$. No two vectors are scalar multiples (they are perpendicular / distinct), yet $\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2$. The set is linearly dependent because $\mathbf{v}_3$ is trapped in the $xy$-plane!

> ### <a id="theorem-5-3-2"></a><mark>Theorem 5.3.2 (Zero Vector and Two-Vector Dependency)</mark>
> *   **(a)** Any finite set of vectors that contains the zero vector $\mathbf{0}$ is **automatically linearly dependent**.
>     *Proof:* For $S = \{\mathbf{0}, \mathbf{v}_1, \dots, \mathbf{v}_k\}$, the equation $1\mathbf{0} + 0\mathbf{v}_1 + \dots + 0\mathbf{v}_k = \mathbf{0}$ has a non-zero coefficient ($1 \neq 0$) for $\mathbf{0}$.
> *   **(b)** A set with exactly two vectors is linearly independent if and only if neither vector is a scalar multiple of the other.

> ### <a id="theorem-5-3-3"></a><mark>Theorem 5.3.3 (More Vectors than Dimensions in $\mathbb{R}^n$)</mark>
> Let $S = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_r\}$ be a set of vectors in $\mathbb{R}^n$. If $r > n$ (more vectors than the dimension of the space), then $S$ is **guaranteed to be linearly dependent**.

<mark style="background-color: lightgreen;">Proof:</mark>
Let $\mathbf{v}_j = \begin{bmatrix} v_{1j} & v_{2j} & \dots & v_{nj} \end{bmatrix}^T$. The vector equation $c_1 \mathbf{v}_1 + \dots + c_r \mathbf{v}_r = \mathbf{0}$ equates to the homogeneous linear system:
$$\begin{cases}
v_{11}c_1 + v_{12}c_2 + \dots + v_{1r}c_r = 0 \\
v_{21}c_1 + v_{22}c_2 + \dots + v_{2r}c_r = 0 \\
\vdots \\
v_{n1}c_1 + v_{n2}c_2 + \dots + v_{nr}c_r = 0
\end{cases}$$
This is a homogeneous system of $n$ equations in $r$ unknowns ($c_1, \dots, c_r$). Because $r > n$ (more unknowns than equations), by Theorem 1.6.1/Gaussian elimination, the system **must have at least one free variable**. A free variable yields infinitely many non-trivial solutions. Since non-trivial solutions exist, the set $S$ is linearly dependent.

#### 4. Dimension of Span vs. Ambient Space ($\mathbb{R}^n$)
*   If a set of $k$ vectors has $m$ redundant vectors, the **dimension of its span** is:
    $$\text{Dimension of Span} = k - m \quad (\text{Rank})$$
*   **Ambient Space vs. Subspace:** If the vectors live in $\mathbb{R}^n$:
    *   If $k - m = n$, the span covers **all of $\mathbb{R}^n$**.
    *   If $k - m < n$, the span forms a **$(k-m)$-dimensional flat subspace** (a line, plane, etc.) slicing through the origin inside $\mathbb{R}^n$. It does *not* cover all of $\mathbb{R}^n$.
*   **Redundancy does NOT shrink span:** Having redundant vectors never reduces the territory your set can reach; it only means the set is inefficient (not minimal).

#### 5. The Master Theorem Connection ($n$ Vectors in $\mathbb{R}^n$)
When testing exactly $n$ vectors in $\mathbb{R}^n$, we form the square matrix $A = [\mathbf{v}_1 \mid \mathbf{v}_2 \mid \dots \mid \mathbf{v}_n]$. By the Master Theorem (Theorem 2.3.6):
$$\text{Linearly Independent} \iff \text{Spans } \mathbb{R}^n \iff A\mathbf{c} = \mathbf{0} \text{ has only trivial solution} \iff \det(A) \neq 0 \iff A \text{ is invertible}$$

---

### Comprehensive Worked Examples

#### Example 1: Testing 2 Vectors in $\mathbb{R}^2$ (Linearly Independent)
Vectors: $\mathbf{v}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \mathbf{v}_2 = \begin{bmatrix} 3 \\ 2 \end{bmatrix}$.
*   Set $c_1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + c_2 \begin{bmatrix} 3 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies \begin{cases} 2c_1 + 3c_2 = 0 \\ 1c_1 + 2c_2 = 0 \end{cases}$
*   Row operation ($R_1 \leftarrow R_1 - 2R_2$): $-c_2 = 0 \implies c_2 = 0 \implies c_1 = 0$.
*   **Result:** Only the trivial solution exists $\implies$ **Linearly Independent**. Since they are 2 independent vectors in $\mathbb{R}^2$, they span all of $\mathbb{R}^2$.

#### Example 2: Testing 3 Vectors in $\mathbb{R}^2$ (Linearly Dependent)
Vectors: $\mathbf{v}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \mathbf{v}_2 = \begin{bmatrix} 3 \\ 2 \end{bmatrix}, \mathbf{v}_3 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$.
*   By Theorem 5.3.3 ($r=3 > n=2$), this set is **instantly linearly dependent** without doing any algebra!
*   To find the non-trivial relation: $c_1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + c_2 \begin{bmatrix} 3 \\ 2 \end{bmatrix} + c_3 \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$
    $$\begin{cases} 2c_1 + 3c_2 + c_3 = 0 \\ c_1 + 2c_2 + 2c_3 = 0 \end{cases}$$
*   Setting the free variable $c_3 = -1$ yields $c_2 = 3$ and $c_1 = -4$:
    $$-4\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 3\begin{bmatrix} 3 \\ 2 \end{bmatrix} - 1\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$
*   Non-zero scalars found $\implies$ **Linearly Dependent**.

#### Example 3: Proving Span and Linear Independence in $\mathbb{R}^3$ Simultaneously
Let $S = \left\{ \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}, \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix}, \begin{bmatrix} -1 \\ 0 \\ 2 \end{bmatrix} \right\}$. 
Does $S$ span $\mathbb{R}^3$, and is $S$ linearly independent?

*   **Step 1: Set up for generic vector $\begin{bmatrix} a \\ b \\ c \end{bmatrix} \in \mathbb{R}^3$:**
    $$c_1 \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} + c_2 \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix} + c_3 \begin{bmatrix} -1 \\ 0 \\ 2 \end{bmatrix} = \begin{bmatrix} a \\ b \\ c \end{bmatrix}$$
    This yields the linear system:
    $$\begin{cases} 
    c_1 + 2c_2 - c_3 = a \quad \text{--- (Eq 1)} \\
    -c_1 + c_2 = b \quad \text{--- (Eq 2)} \\
    2c_1 + 3c_2 + 2c_3 = c \quad \text{--- (Eq 3)}
    \end{cases}$$
*   **Step 2: Eliminate $c_1$:**
    *   Add Eq 1 to Eq 2: $3c_2 - c_3 = a + b \quad \text{--- (Eq 4)}$
    *   Eq 3 minus $2 \times$ Eq 1: $-c_2 + 4c_3 = c - 2a \quad \text{--- (Eq 5)}$
*   **Step 3: Eliminate $c_2$:**
    *   Multiply Eq 5 by $3$ and add to Eq 4:
        $$11c_3 = 3(c - 2a) + (a + b) = 3c - 5a + b$$
        $$c_3 = \frac{1}{11}(-5a + b + 3c)$$
*   **Step 4: Back-substitute to isolate all scalars:**
    $$c_2 = \frac{1}{3}(a + b + c_3)$$
    $$c_1 = a - 2c_2 + c_3$$
*   **Conclusion 1 (Span):** For *any* arbitrary real values $a, b, c$, real solutions for $c_1, c_2, c_3$ exist (no division by zero occurs). Therefore, **$S$ spans all of $\mathbb{R}^3$**!
*   **Conclusion 2 (Linear Independence):** To test for linear independence, set $\begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$:
    $$c_3 = \frac{1}{11}(0) = 0 \implies c_2 = \frac{1}{3}(0) = 0 \implies c_1 = 0$$
    The only solution to the homogeneous equation is the trivial solution $c_1 = c_2 = c_3 = 0$. Therefore, **$S$ is linearly independent**!

---

### Basis of a Subspace
> **Video Resource:** [Khan Academy - Basis of a Subspace](https://youtu.be/zntNi3-ybfQ?si=U2jXGzhiX4S3_JRD)

When we combine **Spanning** (coverage) and **Linear Independence** (minimalism/zero waste), we arrive at the central definition of modern linear algebra: the **Basis**.

<mark>Definition (Basis of a Subspace):</mark>
Let $V$ be a subspace of $\mathbb{R}^n$. A set of vectors $B = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k\}$ is called a **basis** for the subspace $V$ if and only if it satisfies two conditions:
1.  **$B$ Spans $V$:** $\text{span}(B) = V$ (The vectors can construct every single vector in $V$).
2.  **$B$ is Linearly Independent:** $c_1 \mathbf{v}_1 + \dots + c_k \mathbf{v}_k = \mathbf{0} \implies c_1 = \dots = c_k = 0$ (No vector in $B$ is redundant).

#### The Intuition: "A Minimal Spanning Set"
*   **A Spanning Set alone** might be bloated. If you have 10 vectors that span a 2D plane, they can reach everywhere on the plane, but 8 of them are useless clutter (redundant).
*   **A Linearly Independent Set alone** is efficient, but it might not be big enough. A single vector in $\mathbb{R}^3$ has zero waste, but it only reaches a 1D line, leaving out the rest of the 3D space.
*   **A Basis is "Goldilocks":** It has *just enough* vectors to cover the entire subspace, but *not a single vector more*. If you remove even one vector from a basis, it can no longer span the space. If you add even one vector, it becomes linearly dependent.
*   **A Coordinate Grid:** A basis provides a unique coordinate frame for its subspace.

---

#### Video Example 1: Testing if a Set Forms a Basis for $\mathbb{R}^2$
Let $S = \left\{ \begin{bmatrix} 2 \\ 3 \end{bmatrix}, \begin{bmatrix} 7 \\ 0 \end{bmatrix} \right\}$. Is $S$ a basis for $\mathbb{R}^2$?

*   **Step 1: Test Spanning Condition ($\text{span}(S) = \mathbb{R}^2$)**
    We test whether an arbitrary vector $\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} \in \mathbb{R}^2$ can be written as:
    $$c_1 \begin{bmatrix} 2 \\ 3 \end{bmatrix} + c_2 \begin{bmatrix} 7 \\ 0 \end{bmatrix} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$
    This produces the system of equations:
    $$\begin{cases} 
    2c_1 + 7c_2 = x_1 \quad \text{--- (Eq 1)} \\ 
    3c_1 + 0c_2 = x_2 \quad \text{--- (Eq 2)} 
    \end{cases}$$
    From Eq 2:
    $$c_1 = \frac{x_2}{3}$$
    Substitute $c_1$ into Eq 1:
    $$2\left(\frac{x_2}{3}\right) + 7c_2 = x_1 \implies 7c_2 = x_1 - \frac{2}{3}x_2 \implies c_2 = \frac{x_1}{7} - \frac{2}{21}x_2$$
    Notice that no matter what real numbers we choose for $x_1$ and $x_2$, we obtain valid, real values for $c_1$ and $c_2$. Therefore, **$S$ spans all of $\mathbb{R}^2$**!

*   **Step 2: Test Linear Independence**
    We test if $c_1 \begin{bmatrix} 2 \\ 3 \end{bmatrix} + c_2 \begin{bmatrix} 7 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$ allows any non-trivial solution.
    Using our solved equations from Step 1, plug in $x_1 = 0$ and $x_2 = 0$:
    $$c_1 = \frac{0}{3} = 0$$
    $$c_2 = \frac{0}{7} - \frac{2}{21}(0) = 0$$
    The *only* solution is the trivial solution $c_1 = 0$ and $c_2 = 0$. Therefore, **$S$ is linearly independent**!

*   **Conclusion:** Because $S$ satisfies both conditions, $S$ is officially a **basis for $\mathbb{R}^2$**.

---

#### Video Example 2: Why Redundancy Disqualifies a Basis
Suppose we take the same set $S$ and add a third vector that is a linear combination of them, say $\mathbf{v}_{\text{special}} = \mathbf{v}_1 + \mathbf{v}_2 = \begin{bmatrix} 9 \\ 3 \end{bmatrix}$:
$$S' = \left\{ \begin{bmatrix} 2 \\ 3 \end{bmatrix}, \begin{bmatrix} 7 \\ 0 \end{bmatrix}, \begin{bmatrix} 9 \\ 3 \end{bmatrix} \right\}$$
*   Does $S'$ span $\mathbb{R}^2$? **Yes.** Adding more vectors never shrinks your span.
*   Is $S'$ linearly independent? **No!** Because $1\mathbf{v}_1 + 1\mathbf{v}_2 - 1\mathbf{v}_{\text{special}} = \mathbf{0}$ provides a non-trivial solution ($c_1=1, c_2=1, c_3=-1$).
*   **Verdict:** $S'$ is **NOT a basis**. A basis cannot contain any redundant vectors.

---

#### Standard Basis vs. Multiple Bases
*   **The Standard Basis of $\mathbb{R}^2$:** The most intuitive and simplest basis for $\mathbb{R}^2$ is made of the standard unit vectors:
    $$T = \{\hat{i}, \hat{j}\} = \left\{ \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix} \right\}$$
    Any vector $\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$ is trivially $x_1\begin{bmatrix}1\\0\end{bmatrix} + x_2\begin{bmatrix}0\\1\end{bmatrix}$.
*   **Infinitely Many Bases:** A subspace does not have just one basis! As shown above, both $S = \left\{\begin{bmatrix}2\\3\end{bmatrix}, \begin{bmatrix}7\\0\end{bmatrix}\right\}$ and $T = \left\{\begin{bmatrix}1\\0\end{bmatrix}, \begin{bmatrix}0\\1\end{bmatrix}\right\}$ are valid bases for $\mathbb{R}^2$. In fact, every non-zero subspace has **infinitely many different bases**.

---

#### Fundamental Theorem: Uniqueness of Basis Representation

> ### <a id="theorem-uniqueness-basis"></a><mark>Theorem (Uniqueness of Basis Representation)</mark>
> Let $B = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n\}$ be a basis for a subspace $V$. Then every vector $\mathbf{a} \in V$ can be expressed as a linear combination of the basis vectors in **one and only one unique way**.

<mark style="background-color: lightgreen;">Proof (by Contradiction):</mark>
Suppose there exists some vector $\mathbf{a} \in V$ that can be represented as a linear combination of the basis vectors in **two different ways**:
$$\mathbf{a} = c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_n \mathbf{v}_n \quad \text{--- (Representation 1)}$$
$$\mathbf{a} = d_1 \mathbf{v}_1 + d_2 \mathbf{v}_2 + \dots + d_n \mathbf{v}_n \quad \text{--- (Representation 2)}$$
where at least one coefficient is different (i.e., $c_i \neq d_i$ for some $i$).

Now, subtract Representation 2 from Representation 1:
$$\mathbf{a} - \mathbf{a} = (c_1 - d_1)\mathbf{v}_1 + (c_2 - d_2)\mathbf{v}_2 + \dots + (c_n - d_n)\mathbf{v}_n$$
$$\mathbf{0} = (c_1 - d_1)\mathbf{v}_1 + (c_2 - d_2)\mathbf{v}_2 + \dots + (c_n - d_n)\mathbf{v}_n$$

Notice what this equation represents: it is a linear combination of the vectors in $B$ that equals the zero vector $\mathbf{0}$.
However, by definition, $B$ is a basis, which means its vectors are **linearly independent**.
By the definition of linear independence, the *only* solution to a linear combination equaling $\mathbf{0}$ is the trivial solution where **every single coefficient is zero**:
$$c_1 - d_1 = 0 \implies c_1 = d_1$$
$$c_2 - d_2 = 0 \implies c_2 = d_2$$
$$\vdots$$
$$c_n - d_n = 0 \implies c_n = d_n$$

This directly contradicts our assumption that there was at least one index where $c_i \neq d_i$!
Therefore, the two representations must be identical. Every vector in $V$ has a **strictly unique coordinate representation** relative to a basis. $\blacksquare$

---

### The Null Space of a Matrix & Finding its Basis
> **Video Resources:** 
> *   Theory & Subspace Proof: [Khan Academy - The Null Space of a Matrix](https://youtu.be/jCwRV1QL_Xs?si=pT1t04snAQg2Wjw7)
> *   Calculation & Basis Walkthrough: [Khan Academy - Null Space 2: Calculating the Null Space of a Matrix](https://youtu.be/qvyboGryeA8?si=fa2s5FjFNxjti9nC)
> *   Connection to Linear Independence: [Khan Academy - Null space 3: Relation to linear independence](https://youtu.be/vFctYRhK2M0?si=m817tQm5qm3hWnnX)

#### 1. What is the Null Space?
Let $A$ be an $m \times n$ matrix (having $m$ rows and $n$ columns).
The **Null Space of $A$** (often denoted $\text{Null}(A)$ or $N(A)$, and sometimes called the **Kernel** $\ker(A)$) is the set of all vectors $\mathbf{x} \in \mathbb{R}^n$ that satisfy the homogeneous matrix equation:
$$A\mathbf{x} = \mathbf{0}$$

$$\text{Null}(A) = \{\mathbf{x} \in \mathbb{R}^n \mid A\mathbf{x} = \mathbf{0}\}$$

*   **Dimensional Compatibility & Where it Lives:**
    Because $A$ is $m \times n$:
    $$\underset{(m \times n)}{A} \;\; \underset{(n \times 1)}{\mathbf{x}} = \underset{(m \times 1)}{\mathbf{0}}$$
    *   The vector $\mathbf{x}$ must have $n$ entries to multiply with $A$. Therefore, **$\text{Null}(A)$ is a subspace of $\mathbb{R}^n$** (the domain / input space).
    *   The output $\mathbf{0}$ has $m$ entries, residing in $\mathbb{R}^m$ (the codomain / output space).
*   **The Practical Meaning:** Solving for the null space is identical to solving the homogeneous linear system of equations $A\mathbf{x} = \mathbf{0}$.
*   **Trivial vs. Non-Trivial Solutions in the Null Space:**
    *   $\mathbf{x} = \mathbf{0}$ is always in $\text{Null}(A)$ because $A\mathbf{0} = \mathbf{0}$ (the **trivial solution**).
    *   If the only solution is $\mathbf{x} = \mathbf{0}$, then $\text{Null}(A) = \{\mathbf{0}\}$. This is the **trivial subspace**—a single point at the origin. Its basis is the empty set $\emptyset$, so its **dimension is strictly 0 (0D)**.
    *   If the matrix has free variables, there exist infinitely many **non-trivial solutions** ($\mathbf{x} \neq \mathbf{0}$). These form a 1D line, 2D plane, or higher-dimensional hyper-plane passing through the origin.
    *   *Key Takeaway:* $\text{Null}(A)$ is a guaranteed, valid subspace of $\mathbb{R}^n$ **regardless** of whether it contains only the trivial solution or infinitely many non-trivial solutions!


---

#### 2. Formal Proof: Why $\text{Null}(A)$ is Always a Valid Subspace of $\mathbb{R}^n$
To prove that $\text{Null}(A)$ is a subspace of $\mathbb{R}^n$, we test the three subspace conditions:

1.  **Contains the Zero Vector ($\mathbf{0} \in \text{Null}(A)$):**
    For any $m \times n$ matrix $A$, multiplying by the zero vector in $\mathbb{R}^n$ yields:
    $$A\mathbf{0}_n = \mathbf{0}_m$$
    Since the zero vector satisfies the equation $A\mathbf{x} = \mathbf{0}$, $\mathbf{0} \in \text{Null}(A)$.

2.  **Closed under Vector Addition:**
    Let $\mathbf{v}_1, \mathbf{v}_2 \in \text{Null}(A)$. By definition, $A\mathbf{v}_1 = \mathbf{0}$ and $A\mathbf{v}_2 = \mathbf{0}$.
    Using the distributive property of matrix multiplication:
    $$A(\mathbf{v}_1 + \mathbf{v}_2) = A\mathbf{v}_1 + A\mathbf{v}_2 = \mathbf{0} + \mathbf{0} = \mathbf{0}$$
    Since their sum also maps to $\mathbf{0}$, $(\mathbf{v}_1 + \mathbf{v}_2) \in \text{Null}(A)$.

3.  **Closed under Scalar Multiplication:**
    Let $\mathbf{v}_1 \in \text{Null}(A)$ (so $A\mathbf{v}_1 = \mathbf{0}$) and let $c$ be any real scalar ($c \in \mathbb{R}$).
    $$A(c\mathbf{v}_1) = c(A\mathbf{v}_1) = c(\mathbf{0}) = \mathbf{0}$$
    Since the scaled vector also maps to $\mathbf{0}$, $c\mathbf{v}_1 \in \text{Null}(A)$.

Since all 3 criteria hold, $\text{Null}(A)$ is **guaranteed to be a linear subspace of $\mathbb{R}^n$**.

---

#### 3. Step-by-Step Recipe: Calculating a Basis for $\text{Null}(A)$
To find a basis for the null space of a matrix $A$:
1.  **Row-Reduce to RREF:** Transform matrix $A$ into its Reduced Row-Echelon Form ($\text{RREF}(A)$) by applying Elementary Row Operations (EROs). (Since the right-hand side is $\mathbf{0}$, row operations never alter the zero vector, so working directly on $A$ is sufficient).
2.  **Identify Pivot vs. Free Variables:**
    *   **Pivot Variables:** Variables corresponding to columns with leading $1$s.
    *   **Free Variables:** Variables corresponding to columns *without* leading $1$s.
3.  **Express Pivot Variables in Terms of Free Variables:** Rewrite the equations from RREF so that each pivot variable is isolated on the left.
4.  **Write the General Solution in Parametric Vector Form:** Decompose the solution vector $\mathbf{x}$ as a linear combination of constant vectors, factored by each free variable.
5.  **Extract the Basis Vectors:** The constant vectors attached to the free variables form a **basis** for $\text{Null}(A)$.
    *   *Why are they linearly independent?* Each basis vector has a $1$ in the row of its corresponding free variable and $0$ in the rows of all other free variables. This identity-like structure makes it impossible for any vector to be a combination of the others!
    *   *Dimension (Nullity):* The dimension of the null space, $\dim(\text{Null}(A))$ (called the **nullity** of $A$), is **strictly equal to the number of free variables**.

---

#### 4. Complete Worked Example from the Video ($3 \times 4$ Matrix)
Find a basis and the dimension for the null space of the $3 \times 4$ matrix:
$$A = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 4 \\ 1 & 3 & 5 & 7 \end{bmatrix}$$

##### Step 1: Set up the homogeneous equation
We seek all vectors $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} \in \mathbb{R}^4$ such that:
$$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 4 \\ 1 & 3 & 5 & 7 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$$

##### Step 2: Row-reduce $A$ to RREF
*   $R_2 \leftarrow R_2 - R_1$:
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 3 \\ 1 & 3 & 5 & 7 \end{bmatrix}$$
*   $R_3 \leftarrow R_3 - R_1$:
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 3 \\ 0 & 2 & 4 & 6 \end{bmatrix}$$
*   $R_3 \leftarrow R_3 - 2R_2$:
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$
*   $R_1 \leftarrow R_1 - R_2$:
    $$\text{RREF}(A) = \begin{bmatrix} 1 & 0 & -1 & -2 \\ 0 & 1 & 2 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

##### Step 3: Identify variables and isolate pivot variables
*   Columns 1 and 2 contain pivots $\implies x_1, x_2$ are **pivot variables**.
*   Columns 3 and 4 contain no pivots $\implies x_3, x_4$ are **free variables**.

From Row 1:
$$x_1 - x_3 - 2x_4 = 0 \implies x_1 = x_3 + 2x_4$$
From Row 2:
$$x_2 + 2x_3 + 3x_4 = 0 \implies x_2 = -2x_3 - 3x_4$$

##### Step 4: Write in parametric vector form
$$\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} x_3 + 2x_4 \\ -2x_3 - 3x_4 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} x_3 \\ -2x_3 \\ x_3 \\ 0 \end{bmatrix} + \begin{bmatrix} 2x_4 \\ -3x_4 \\ 0 \\ x_4 \end{bmatrix}$$

Factor out the free parameters $x_3$ and $x_4$:
$$\mathbf{x} = x_3 \begin{bmatrix} 1 \\ -2 \\ 1 \\ 0 \end{bmatrix} + x_4 \begin{bmatrix} 2 \\ -3 \\ 0 \\ 1 \end{bmatrix}$$

##### Step 5: State the Null Space and Basis
*   **The Null Space:**
    $$\text{Null}(A) = \text{span}\left( \left\{ \begin{bmatrix} 1 \\ -2 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 2 \\ -3 \\ 0 \\ 1 \end{bmatrix} \right\} \right)$$
*   **The Basis for $\text{Null}(A)$:**
    $$B_{\text{null}} = \left\{ \begin{bmatrix} 1 \\ -2 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 2 \\ -3 \\ 0 \\ 1 \end{bmatrix} \right\}$$
*   **Dimension (Nullity):**
    $$\text{nullity}(A) = \dim(\text{Null}(A)) = 2 \quad (\text{equal to the number of free variables})$$

---

#### 5. The Grand Connection: Null Space & Linear Independence
> **Video Resource:** [Khan Academy - Null space 3: Relation to linear independence](https://youtu.be/vFctYRhK2M0?si=m817tQm5qm3hWnnX)

By writing the matrix-vector product $A\mathbf{x}$ in its **column picture**:
$$A\mathbf{x} = \begin{bmatrix} | & | & & | \\ \mathbf{v}_1 & \mathbf{v}_2 & \dots & \mathbf{v}_n \\ | & | & & | \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} = x_1 \mathbf{v}_1 + x_2 \mathbf{v}_2 + \dots + x_n \mathbf{v}_n = \mathbf{0}$$

We uncover an immediate and powerful equivalence between the null space and the columns of $A$:

*   **Case 1: The Columns of $A$ are Linearly Independent**
    *   By definition of linear independence, the *only* solution to $x_1 \mathbf{v}_1 + x_2 \mathbf{v}_2 + \dots + x_n \mathbf{v}_n = \mathbf{0}$ is $x_1 = x_2 = \dots = x_n = 0$.
    *   This means the **only** vector in $\text{Null}(A)$ is the zero vector:
        $$\text{Null}(A) = \{\mathbf{0}\}$$
    *   Because there is only the trivial solution, **there are zero free variables** ($\text{nullity}(A) = 0$). Every single column is a pivot column!
    *   *Square $n \times n$ Matrix Connection:* If $A$ is $n \times n$ and its columns are linearly independent, then every column has a leading pivot, so:
        $$\text{RREF}(A) = I_n = \begin{bmatrix} 1 & 0 & \dots & 0 \\ 0 & 1 & \dots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \dots & 1 \end{bmatrix}$$
        *(This connects directly back to the Master Theorem: $A$ is invertible $\iff \det(A) \neq 0 \iff \text{Null}(A) = \{\mathbf{0}\}$).*

*   **Case 2: The Columns of $A$ are Linearly Dependent**
    *   By definition of linear dependence, there exist non-trivial weights (at least one $x_i \neq 0$) such that $x_1 \mathbf{v}_1 + \dots + x_n \mathbf{v}_n = \mathbf{0}$.
    *   This means $\text{Null}(A)$ contains non-zero vectors:
        $$\text{Null}(A) \neq \{\mathbf{0}\} \quad (\text{Contains infinitely many vectors})$$
    *   $\text{RREF}(A)$ will have **at least one free variable** (at least one column without a pivot), meaning $\text{nullity}(A) \ge 1$.

> ### <a id="theorem-null-independence"></a><mark>Theorem (Null Space & Linear Independence Equivalence)</mark>
> For any $m \times n$ matrix $A$:
> $$\text{Columns of } A \text{ are Linearly Independent} \iff \text{Null}(A) = \{\mathbf{0}\} \iff \text{Nullity}(A) = 0 \iff \text{Zero Free Variables}$$

---

<div style="page-break-before: always; break-before: page;"></div>

### The Column Space of a Matrix
> **Video Resource:** [Khan Academy - Column space of a matrix](https://youtu.be/st6D5OdFV9M?si=gZhA-vEjqZ87meq6)

#### 1. What is the Column Space?
Let $A$ be an $m \times n$ matrix (having $m$ rows and $n$ columns). Written in terms of its column vectors:
$$A = \begin{bmatrix} | & | & & | \\ \mathbf{a}_1 & \mathbf{a}_2 & \dots & \mathbf{a}_n \\ | & | & & | \end{bmatrix}$$
where each column vector $\mathbf{a}_j$ has $m$ entries ($\mathbf{a}_j \in \mathbb{R}^m$).

The **Column Space of $A$** (denoted $\text{Col}(A)$ or $C(A)$, and sometimes called the **Range** of the linear transformation defined by $A$) is the set of all possible linear combinations of the column vectors of $A$:
$$\text{Col}(A) = \text{span}(\{\mathbf{a}_1, \mathbf{a}_2, \dots, \mathbf{a}_n\}) = \left\{ A\mathbf{x} \mid \mathbf{x} \in \mathbb{R}^n \right\}$$

*   **Where does the Column Space live? (Domain vs. Codomain):**
    *   $\mathbf{x}$ has $n$ entries, so $\mathbf{x} \in \mathbb{R}^n$ (the domain / input space).
    *   The matrix-vector product $A\mathbf{x}$ has $m$ entries, so $A\mathbf{x} \in \mathbb{R}^m$ (the codomain / output space).
    *   Therefore, **$\text{Col}(A)$ is a subspace of $\mathbb{R}^m$**, whereas **$\text{Null}(A)$ is a subspace of $\mathbb{R}^n$**.

---

#### 2. Formal Proof: Why $\text{Col}(A)$ is Always a Valid Subspace of $\mathbb{R}^m$
To verify that $\text{Col}(A)$ constitutes a valid linear subspace of $\mathbb{R}^m$, we test the three subspace conditions:

1.  **Contains the Zero Vector ($\mathbf{0} \in \text{Col}(A)$):**
    Choose the input vector $\mathbf{x} = \mathbf{0} \in \mathbb{R}^n$.
    $$A\mathbf{0}_n = \mathbf{0}_m$$
    Since the zero vector of $\mathbb{R}^m$ can be generated by multiplying $A$ by an input vector in $\mathbb{R}^n$, $\mathbf{0}_m \in \text{Col}(A)$.

2.  **Closed under Vector Addition:**
    Let $\mathbf{u}, \mathbf{v} \in \text{Col}(A)$. By definition of the column space, there exist vectors $\mathbf{x}_1, \mathbf{x}_2 \in \mathbb{R}^n$ such that:
    $$\mathbf{u} = A\mathbf{x}_1 \quad \text{and} \quad \mathbf{v} = A\mathbf{x}_2$$
    Adding them:
    $$\mathbf{u} + \mathbf{v} = A\mathbf{x}_1 + A\mathbf{x}_2 = A(\mathbf{x}_1 + \mathbf{x}_2)$$
    Since $\mathbb{R}^n$ is closed under addition, $(\mathbf{x}_1 + \mathbf{x}_2) \in \mathbb{R}^n$. Because their sum is expressed as $A$ times a valid vector in $\mathbb{R}^n$, $(\mathbf{u} + \mathbf{v}) \in \text{Col}(A)$.

3.  **Closed under Scalar Multiplication:**
    Let $\mathbf{u} \in \text{Col}(A)$ (so $\mathbf{u} = A\mathbf{x}_1$) and let $c$ be any real scalar ($c \in \mathbb{R}$).
    $$c\mathbf{u} = c(A\mathbf{x}_1) = A(c\mathbf{x}_1)$$
    Since $c\mathbf{x}_1 \in \mathbb{R}^n$, the scaled vector is also in the column space: $c\mathbf{u} \in \text{Col}(A)$.

Since all three conditions are satisfied, $\text{Col}(A)$ is **guaranteed to be a linear subspace of $\mathbb{R}^m$**.

---

#### 3. Linear Systems & Solvability via Column Space
Recall the column interpretation of matrix-vector multiplication:
$$A\mathbf{x} = \begin{bmatrix} | & | & & | \\ \mathbf{a}_1 & \mathbf{a}_2 & \dots & \mathbf{a}_n \\ | & | & & | \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \dots + x_n \mathbf{a}_n$$
The expression $A\mathbf{x}$ is literally a linear combination of the columns of $A$.

When we examine the non-homogeneous equation $A\mathbf{x} = \mathbf{b}$, we are asking:
*"Can the target vector $\mathbf{b}$ be constructed as a linear combination of the columns of $A$?"*
If yes, a solution $\mathbf{x}$ exists. If no, no solution exists.

> ### <a id="theorem-column-space-consistency"></a><mark>Theorem (Solvability of $Ax = b$ via Column Space)</mark>
> For any $m \times n$ matrix $A$ and any target vector $\mathbf{b} \in \mathbb{R}^m$:
> The linear system $A\mathbf{x} = \mathbf{b}$ is **consistent** (has at least one solution) if and only if $\mathbf{b}$ belongs to the column space of $A$:
> $$A\mathbf{x} = \mathbf{b} \text{ has a solution} \iff \mathbf{b} \in \text{Col}(A)$$

---

<div style="page-break-before: always; break-before: page;"></div>

### Finding Bases for Null Space & Column Space (Unified Walkthrough)
> **Video Resource:** [Khan Academy - Null space and column space basis](https://youtu.be/_uTAdf_AsfQ?si=rYwvAlgsEzvjOH9B)

In this video, Sal Khan works through a single comprehensive example that unifies solving for the **Null Space basis**, identifying the **Column Space basis**, and seeing firsthand how column redundancy works.

Find a basis and dimension for both $\text{Null}(A)$ and $\text{Col}(A)$ for the $3 \times 4$ matrix:
$$A = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 2 & 1 & 4 & 3 \\ 3 & 4 & 1 & 2 \end{bmatrix}$$
with column vectors:
$$\mathbf{a}_1 = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}, \quad \mathbf{a}_2 = \begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix}, \quad \mathbf{a}_3 = \begin{bmatrix} 1 \\ 4 \\ 1 \end{bmatrix}, \quad \mathbf{a}_4 = \begin{bmatrix} 1 \\ 3 \\ 2 \end{bmatrix}$$

---

#### Step 1: Gaussian Elimination to Reduced Row-Echelon Form ($\text{RREF}$)
We row-reduce the matrix $A$:
$$A = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 2 & 1 & 4 & 3 \\ 3 & 4 & 1 & 2 \end{bmatrix}$$

1.  Eliminate entries below the first pivot in Column 1 ($R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 - 3R_1$):
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & -1 & 2 & 1 \\ 0 & 1 & -2 & -1 \end{bmatrix}$$

2.  Scale Row 2 to make the pivot positive ($R_2 \leftarrow -R_2$):
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & -2 & -1 \\ 0 & 1 & -2 & -1 \end{bmatrix}$$

3.  Eliminate Row 3 using Row 2 ($R_3 \leftarrow R_3 - R_2$):
    $$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & -2 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

4.  Eliminate the entry above the second pivot in Row 1 ($R_1 \leftarrow R_1 - R_2$):
    $$\text{RREF}(A) = \begin{bmatrix} 1 & 0 & 3 & 2 \\ 0 & 1 & -2 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$

---

#### Step 2: Basis and Dimension for the Null Space ($\text{Null}(A)$)
From $\text{RREF}(A)$:
*   **Pivot Columns:** Columns 1 and 2 contain leading $1$s $\implies x_1, x_2$ are **pivot variables**.
*   **Free Columns:** Columns 3 and 4 contain no pivots $\implies x_3, x_4$ are **free variables**.

Rewrite the system $A\mathbf{x} = \mathbf{0}$ with pivot variables expressed in terms of free variables:
$$x_1 + 3x_3 + 2x_4 = 0 \implies x_1 = -3x_3 - 2x_4$$
$$x_2 - 2x_3 - x_4 = 0 \implies x_2 = 2x_3 + x_4$$

Write the general solution vector $\mathbf{x} \in \mathbb{R}^4$ in **parametric vector form**:
$$\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} -3x_3 - 2x_4 \\ 2x_3 + x_4 \\ x_3 \\ x_4 \end{bmatrix} = x_3 \begin{bmatrix} -3 \\ 2 \\ 1 \\ 0 \end{bmatrix} + x_4 \begin{bmatrix} -2 \\ 1 \\ 0 \\ 1 \end{bmatrix}$$

*   **Basis for $\text{Null}(A)$:**
    $$B_{\text{null}} = \left\{ \begin{bmatrix} -3 \\ 2 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} -2 \\ 1 \\ 0 \\ 1 \end{bmatrix} \right\}$$
*   **Dimension (Nullity):**
    $$\text{Nullity}(A) = \dim(\text{Null}(A)) = 2 \quad (\text{equal to the } 2 \text{ free variables})$$

---

#### Step 3: Basis and Dimension for the Column Space ($\text{Col}(A)$)
By definition, $\text{Col}(A) = \text{span}(\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3, \mathbf{a}_4\})$.
To find a **basis**, we must find a linearly independent subset that still spans the space (i.e., we must identify and remove all redundant columns).

Let the columns of $\text{RREF}(A)$ be denoted $\mathbf{r}_1, \mathbf{r}_2, \mathbf{r}_3, \mathbf{r}_4$:
$$\mathbf{r}_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \quad \mathbf{r}_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \quad \mathbf{r}_3 = \begin{bmatrix} 3 \\ -2 \\ 0 \end{bmatrix}, \quad \mathbf{r}_4 = \begin{bmatrix} 2 \\ -1 \\ 0 \end{bmatrix}$$

By immediate visual inspection of the RREF columns:
$$\mathbf{r}_3 = 3\mathbf{r}_1 - 2\mathbf{r}_2$$
$$\mathbf{r}_4 = 2\mathbf{r}_1 - 1\mathbf{r}_2$$

##### The Critical Principle: Row Operations Preserve Column Relations
Elementary row operations never change the solution set to $A\mathbf{x} = \mathbf{0}$. Therefore, **any linear dependence relationship between columns in $\text{RREF}(A)$ holds identically between the columns of the original matrix $A$**:
$$\mathbf{a}_3 = 3\mathbf{a}_1 - 2\mathbf{a}_2$$
$$\mathbf{a}_4 = 2\mathbf{a}_1 - 1\mathbf{a}_2$$

Let's verify this directly using the original columns of $A$:
$$3\mathbf{a}_1 - 2\mathbf{a}_2 = 3\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} - 2\begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix} = \begin{bmatrix} 3 - 2 \\ 6 - 2 \\ 9 - 8 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \\ 1 \end{bmatrix} = \mathbf{a}_3 \quad \checkmark$$
$$2\mathbf{a}_1 - 1\mathbf{a}_2 = 2\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} - 1\begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix} = \begin{bmatrix} 2 - 1 \\ 4 - 1 \\ 6 - 4 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \\ 2 \end{bmatrix} = \mathbf{a}_4 \quad \checkmark$$

*   Because $\mathbf{a}_3$ and $\mathbf{a}_4$ are linear combinations of $\mathbf{a}_1$ and $\mathbf{a}_2$, they are **redundant vectors**. Discarding them does not reduce the span:
    $$\text{Col}(A) = \text{span}(\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3, \mathbf{a}_4\}) = \text{span}(\{\mathbf{a}_1, \mathbf{a}_2\})$$
*   Because columns 1 and 2 are pivot columns (forming the standard unit vectors $\begin{bmatrix}1\\0\\0\end{bmatrix}$ and $\begin{bmatrix}0\\1\\0\end{bmatrix}$ in RREF), $\mathbf{a}_1$ and $\mathbf{a}_2$ are guaranteed to be **linearly independent**.

Therefore, the **pivot columns of the ORIGINAL matrix $A$ form a basis for $\text{Col}(A)$**:
$$B_{\text{col}} = \left\{ \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix} \right\}$$

> [!CAUTION]
> ### Major Warning: Never Take Basis Vectors from $\text{RREF}(A)$ for $\text{Col}(A)$
> While you can read the basis for the *null space* directly from the RREF equations, you **MUST NEVER** take the columns of $\text{RREF}(A)$ as the basis for $\text{Col}(A)$!
> *   Row operations preserve the row space, but **alter the column space**.
> *   Notice that the columns of $\text{RREF}(A)$ have a $0$ in their third row. They only span vectors in the $xy$-plane of $\mathbb{R}^3$.
> *   However, the original columns of $A$ span a completely different 2D tilted plane through the origin in $\mathbb{R}^3$!
> *   **Golden Rule:** Use $\text{RREF}(A)$ strictly to discover **which column indices** are pivot columns (here: columns 1 and 2), and then extract those exact column indices from the **original matrix $A$**.

---

### Conceptual Deep-Dive: Why Null Space Feels So Different from Row & Column Space

A common source of confusion is: *Why do we find bases for Row Space and Column Space so simply (just picking vectors), while Null Space requires solving equations manually?*

Here is the mystery debunked:

#### 1. Why Row Space & Column Space feel so "easy"
Look at matrix $A$:
$$A = \begin{bmatrix} 
\mathbf{2} & \mathbf{3} \\ 
\mathbf{-1} & \mathbf{4} 
\end{bmatrix}$$

Ask yourself: **Where are the column vectors?**
* They are printed **right in front of your eyes** on the paper! Column 1 is $\begin{bmatrix} 2 \\ -1 \end{bmatrix}$ and Column 2 is $\begin{bmatrix} 3 \\ 4 \end{bmatrix}$.

Ask yourself: **Where are the row vectors?**
* They are **already printed right there**! Row 1 is $\begin{bmatrix} 2 & 3 \end{bmatrix}$ and Row 2 is $\begin{bmatrix} -1 & 4 \end{bmatrix}$.

When you find a basis for the Column Space or Row Space, **you already have the vectors**. You are simply asking: 
> *"Which of these vectors that I can already see are redundant copies?"*

Row reduction is just a **filter** that says: *"Keep column 1 and column 2, discard column 3."* You don't have to create any new vectors—you just pick the winners from the matrix.

#### 2. Why Null Space requires "manual calculation"
Now ask yourself: **Where are the Null Space vectors?**
* Are they printed inside matrix $A$? **NO!** 
* Matrix $A$ contains *zero* Null Space vectors.

The Null Space is the answer to a mystery:
$$A \mathbf{x} = \mathbf{0}$$
> *"What secret, unknown vectors $\mathbf{x}$ in the universe get completely crushed to zero when multiplied by $A$?"*

Because the vectors $\mathbf{x}$ are **not in the matrix**, you cannot just "pick" them. **You literally have to solve the system to hunt them down!** That is why you must write out the equations in parametric form: you are discovering vectors that were never printed on the page.

#### 3. Why do Non-Pivot Columns give the Dimension (Free Variables)?
Think of variables as **dials on a machine**:
When you have a system in RREF:
$$\begin{bmatrix} 
\mathbf{1} & 0 & 3 & 5 \\ 
0 & \mathbf{1} & -2 & 4 
\end{bmatrix} 
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

Notice what each row says:
* **Row 1 has a pivot at $x_1$:** 
  $$x_1 + 3x_3 + 5x_4 = 0 \implies \mathbf{x_1 = -3x_3 - 5x_4}$$
  Variable $x_1$ is **locked in handcuffs**. It has zero freedom—its value is strictly controlled by whatever $x_3$ and $x_4$ are.
* **Row 2 has a pivot at $x_2$:**
  $$x_2 - 2x_3 + 4x_4 = 0 \implies \mathbf{x_2 = 2x_3 - 4x_4}$$
  Variable $x_2$ is also **locked in handcuffs**.

Now look at **Columns 3 and 4 (the NON-PIVOT columns)**:
* There is no equation locking $x_3$ or $x_4$.
* Because nobody controls $x_3$ and $x_4$, **they are free variables (unlocked knobs)** you can turn to any number you want!

**How each free variable creates 1 Basis Vector:**
1. **Turn Knob 1 ($x_3 = 1$, others $0$):** Produces the first independent direction: $\mathbf{v}_1 = \begin{bmatrix} -3 \\ 2 \\ 1 \\ 0 \end{bmatrix}$.
2. **Turn Knob 2 ($x_4 = 1$, others $0$):** Produces the second independent direction: $\mathbf{v}_2 = \begin{bmatrix} -5 \\ -4 \\ 0 \\ 1 \end{bmatrix}$.

Because there are **2 free knobs (2 non-pivot columns)**, you get **2 independent basis vectors**. That is why:
$$\mathbf{\text{Dimension of Null Space}} = \textbf{Number of Non-Pivot Columns (Free Variables)!}$$

#### 4. What if there are NO free variables? (RREF is the Identity Matrix)
If every column has a pivot, $\text{RREF}(A) = I$:
* Every variable is locked: $x_1 = 0, x_2 = 0, \dots, x_n = 0$.
* **Null Space:** $\text{Null}(A) = \{\mathbf{0}\}$ (only the trivial solution exists).
* **Dimension (Nullity):** **$0$** (a 0D point at the origin).
* **Basis:** **$\emptyset$ (The Empty Set)**. *(Never write $\{\mathbf{0}\}$ as a basis—a basis can never contain the linearly dependent zero vector!)*

#### Summary Comparison:
| Subspace | Are vectors visible in $A$? | How to find the Basis |
| :--- | :--- | :--- |
| **Column Space** | **YES!** (Columns of $A$) | Find pivot column locations in REF, then **pick** those exact columns from original $A$. |
| **Row Space** | **YES!** (Rows of $A$) | Row reduce to REF, then **pick** the non-zero rows directly from REF. |
| **Null Space** | **NO!** (Hidden solutions $\mathbf{x}$) | Must **solve** $A\mathbf{x} = \mathbf{0}$, set each free variable knob to $1$, and factor out the basis vectors! |

---

<div style="page-break-before: always; break-before: page;"></div>


### Rank, Nullity & The Rank-Nullity Theorem
> **Video Resources:**
> *   Theory of Nullity & Subspace Dimension: [Khan Academy - Dimension of the null space or nullity](https://youtu.be/abYAUqs_n6I?si=_ZSX6UP-iZ99lgMU)
> *   Theory of Rank & Column Space Basis: [Khan Academy - Dimension of the column space or rank](https://youtu.be/JUgrBkPteTg?si=XHnXVRT7-_4wbtvP)

#### 1. Core Definitions
*   **Dimension of a Subspace ($\dim(V)$):** The number of vectors in any basis for that subspace. (All bases for a given subspace are proven to have the exact same number of elements).
*   **Rank ($\text{Rank}(A)$):** The dimension of the column space of $A$:
    $$\text{Rank}(A) = \dim(\text{Col}(A)) = \text{Number of Pivot Columns in } \text{RREF}(A)$$
*   **Nullity ($\text{Nullity}(A)$):** The dimension of the null space of $A$:
    $$\text{Nullity}(A) = \dim(\text{Null}(A)) = \text{Number of Free Variables (Non-Pivot Columns) in } \text{RREF}(A)$$

---

#### 2. Crucial Terminology Distinction: "Independent Variables" vs. "Linearly Independent Vectors"
A frequent source of student confusion is mixing up the everyday algebraic term *"independent variables"* with the geometric concept of *"linearly independent vectors"*:

| Concept | Type of Entity | Meaning in the System $A\mathbf{x} = \mathbf{0}$ |
| :--- | :--- | :--- |
| **Free Variables** | **Scalars** ($x_i$) | **Independent Variables:** You are 100% free to choose any real number for them. |
| **Pivot Variables** | **Scalars** ($x_i$) | **Dependent Variables:** Their values are strictly fixed/dependent on the values chosen for the free variables. |
| **Pivot Columns of $A$** | **Vectors** ($\mathbf{a}_i \in \mathbb{R}^m$) | **Linearly Independent Vectors:** None of them can be formed by the others; they form the basis for $\text{Col}(A)$. |
| **Free Columns of $A$** | **Vectors** ($\mathbf{a}_i \in \mathbb{R}^m$) | **Linearly Dependent Vectors:** They are redundant combinations of the pivot columns. |
| **Solution Vectors ($\mathbf{v}_i$)** | **Vectors** ($\mathbf{v}_i \in \mathbb{R}^n$) | **Linearly Independent Vectors:** The vectors factored out by the free variables in parametric form form the basis for $\text{Null}(A)$. |

> **Key Takeaway:** Free variables are *algebraically independent variables*. In the matrix, their columns are *linearly dependent (redundant)*, but in the null space, each free variable creates a *linearly independent direction* ($\mathbf{v}_i$) in $\mathbb{R}^n$ that satisfies $A\mathbf{x} = \mathbf{0}$.

---

#### 3. Complete Nullity Walkthrough: $2 \times 5$ Matrix (Video 12)
Find the nullity and a basis for the null space of:
$$B = \begin{bmatrix} 1 & 1 & 2 & 3 & 2 \\ 1 & 1 & 3 & 1 & 4 \end{bmatrix}$$
Here $B$ is a $2 \times 5$ matrix ($m = 2$ rows, $n = 5$ columns).

##### Step 1: Row reduce to RREF
*   $R_2 \leftarrow R_2 - R_1$:
    $$\begin{bmatrix} 1 & 1 & 2 & 3 & 2 \\ 0 & 0 & 1 & -2 & 2 \end{bmatrix}$$
*   $R_1 \leftarrow R_1 - 2R_2$:
    $$\text{RREF}(B) = \begin{bmatrix} 1 & 1 & 0 & 7 & -2 \\ 0 & 0 & 1 & -2 & 2 \end{bmatrix}$$

##### Step 2: Identify variables & isolate pivots
*   Pivot columns: Columns 1 and 3 $\implies x_1, x_3$ are **pivot variables**.
*   Non-pivot columns: Columns 2, 4, and 5 $\implies x_2, x_4, x_5$ are **free variables** (3 free variables).
*   Equations:
    $$x_1 = -x_2 - 7x_4 + 2x_5$$
    $$x_3 = 2x_4 - 2x_5$$

##### Step 3: Write solution in parametric vector form
$$\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \\ x_5 \end{bmatrix} = x_2 \begin{bmatrix} -1 \\ \mathbf{1} \\ 0 \\ \mathbf{0} \\ \mathbf{0} \end{bmatrix} + x_4 \begin{bmatrix} -7 \\ \mathbf{0} \\ 2 \\ \mathbf{1} \\ \mathbf{0} \end{bmatrix} + x_5 \begin{bmatrix} 2 \\ \mathbf{0} \\ -2 \\ \mathbf{0} \\ \mathbf{1} \end{bmatrix} = x_2 \mathbf{v}_1 + x_4 \mathbf{v}_2 + x_5 \mathbf{v}_3$$

##### Step 4: Proving Linear Independence (The Embedded Identity Matrix)
Look at rows 2, 4, and 5 (the entries corresponding to the free variables):
$$\begin{bmatrix} \text{Row 2 } (x_2) \\ \text{Row 4 } (x_4) \\ \text{Row 5 } (x_5) \end{bmatrix} \implies \begin{bmatrix} \mathbf{1} & \mathbf{0} & \mathbf{0} \\ \mathbf{0} & \mathbf{1} & \mathbf{0} \\ \mathbf{0} & \mathbf{0} & \mathbf{1} \end{bmatrix} = I_3$$
Because each basis vector has a $1$ where all other vectors have $0$, no vector can ever be constructed as a linear combination of the others!
*   **Basis for $\text{Null}(B)$:**
    $$B_{\text{null}} = \left\{ \begin{bmatrix} -1 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}, \begin{bmatrix} -7 \\ 0 \\ 2 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 2 \\ 0 \\ -2 \\ 0 \\ 1 \end{bmatrix} \right\}$$
*   **Nullity:**
    $$\text{Nullity}(B) = \dim(\text{Null}(B)) = 3 \quad (\text{equal to the } 3 \text{ free variables})$$

---

#### 4. Complete Rank Walkthrough: $4 \times 5$ Matrix (Video 13)
Find the rank and a basis for the column space of a $4 \times 5$ matrix $A = [\mathbf{a}_1 \; \mathbf{a}_2 \; \mathbf{a}_3 \; \mathbf{a}_4 \; \mathbf{a}_5]$.

##### Step 1: Row reduce $A$ to RREF
Through elementary row operations:
$$\text{RREF}(A) = R = \begin{bmatrix} 1 & 0 & -1 & 0 & 4 \\ 0 & 1 & 2 & 0 & 1 \\ 0 & 0 & 0 & 1 & -3 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}$$

##### Step 2: Locate pivot columns
*   Column 1 has leading 1 in Row 1.
*   Column 2 has leading 1 in Row 2.
*   Column 4 has leading 1 in Row 3.
*   Pivot columns in $R$: **Columns 1, 2, and 4**.

##### Step 3: Extract the basis from the ORIGINAL matrix $A$
*   The pivot columns of the original matrix form a basis for $\text{Col}(A)$:
    $$B_{\text{col}} = \{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_4\}$$
*   **Rank:**
    $$\text{Rank}(A) = \dim(\text{Col}(A)) = 3 \quad (\text{equal to the } 3 \text{ pivot columns})$$
*   **Nullity & Total Dimensions Check:**
    $$\text{Nullity}(A) = 5 - 3 = 2 \quad (\text{columns 3 and 5 are non-pivot columns})$$
    $$\text{Rank}(A) + \text{Nullity}(A) = 3 + 2 = 5 = n \quad \checkmark$$

##### Step 4: The Optical Illusion Debunked (Why Pivot Columns are Independent and Non-Pivots are Dependent)
A common student trap is thinking: *"In RREF, the pivot variables are isolated in terms of free variables ($x_1 = x_3 - 4x_5$), so don't the pivot columns depend on the non-pivot columns?"*

**The Answer:** It is the exact **opposite**! In terms of *vectors*, the non-pivot columns are completely built from the pivot columns:
1.  **Examine Column 3 ($\mathbf{r}_3$):**
    $$\mathbf{r}_3 = \begin{bmatrix} -1 \\ 2 \\ 0 \\ 0 \end{bmatrix} = -1 \begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix} + 2 \begin{bmatrix} 0 \\ 1 \\ 0 \\ 0 \end{bmatrix} = -\mathbf{r}_1 + 2\mathbf{r}_2 \implies \mathbf{a}_3 = -\mathbf{a}_1 + 2\mathbf{a}_2$$
    Column 3 is a direct linear combination of Columns 1 and 2. It is **redundant (linearly dependent)**!
2.  **Examine Column 5 ($\mathbf{r}_5$):**
    $$\mathbf{r}_5 = \begin{bmatrix} 4 \\ 1 \\ -3 \\ 0 \end{bmatrix} = 4\mathbf{r}_1 + 1\mathbf{r}_2 - 3\mathbf{r}_4 \implies \mathbf{a}_5 = 4\mathbf{a}_1 + 1\mathbf{a}_2 - 3\mathbf{a}_4$$
    Column 5 is a direct linear combination of Columns 1, 2, and 4. It is **redundant (linearly dependent)**!
3.  **Can Pivot Columns Build Each Other?**
    Try to build $\mathbf{r}_1$ using $\mathbf{r}_2$ and $\mathbf{r}_4$:
    $$\begin{bmatrix} \mathbf{1} \\ 0 \\ 0 \\ 0 \end{bmatrix} \stackrel{?}{=} c_2 \begin{bmatrix} \mathbf{0} \\ 1 \\ 0 \\ 0 \end{bmatrix} + c_4 \begin{bmatrix} \mathbf{0} \\ 0 \\ 1 \\ 0 \end{bmatrix} \implies c_2(0) + c_4(0) = 0 \neq \mathbf{1}$$
    It is mathematically impossible! Each pivot column has a leading $1$ where all other pivot columns have zeros. Therefore, **the pivot columns are strictly linearly independent**.

*   **The Builders:** Pivot columns $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_4$ are the independent generators $\implies$ **Basis for $\text{Col}(A)$**.
*   **The Clones:** Non-pivot columns $\mathbf{a}_3, \mathbf{a}_5$ are redundant copies $\implies$ **Discarded from the basis**.
*   **The Sliders:** Free variables $x_3, x_5$ are algebraic sliders. Because columns 3 and 5 are clones, you can dial their weights to anything, and the pivot columns can always counter-balance them to $\mathbf{0}$.

---

#### 5. The Rank-Nullity Theorem (The Dimension Theorem)

> ### <a id="theorem-rank-nullity"></a><mark>Theorem (The Rank-Nullity Theorem / Dimension Theorem)</mark>
> For any $m \times n$ matrix $A$ with $n$ columns:
> $$\text{Rank}(A) + \text{Nullity}(A) = n$$
> $$\dim(\text{Col}(A)) + \dim(\text{Null}(A)) = n$$

---

#### 6. Core Intuition: Conservation of Dimensions
Why does this theorem hold so universally?

Think of every column of an $m \times n$ matrix $A$ as representing one variable of your input space $\mathbb{R}^n$. You start with an available budget of **$n$ total dimensions**.

When you perform Gaussian elimination on $A$, every column must fall into one of two mutually exclusive categories:
1.  **Pivot Column (Independent Output Dimension):**
    The column points in a brand-new direction that cannot be created by any previous columns. It extends the reach of your span, providing a genuine new dimension in the output space.
    $$\text{Useful Dimension} \implies \text{Contributes } +1 \text{ to } \text{Rank}(A)$$
2.  **Free Variable Column (Redundant Column / Degree of Freedom to $\mathbf{0}$):**
    The column is a linear combination of earlier pivot columns. It adds zero new dimensions to the output span (it is redundant). But because it duplicates earlier directions, it creates an independent way for non-zero inputs to cancel each other out to $\mathbf{0}$ ($A\mathbf{x} = \mathbf{0}$).
    $$\text{Redundant Dimension} \implies \text{Contributes } +1 \text{ to } \text{Nullity}(A)$$

Because **every column in a matrix is either a pivot column or a free variable column**, the sum of the two must equal the total number of columns:
$$\underbrace{\text{Rank}(A)}_{\text{Pivot Columns (Output Span Dimension)}} + \underbrace{\text{Nullity}(A)}_{\text{Free Columns (Degrees of Freedom to } \mathbf{0})} = \underbrace{n}_{\text{Total Columns (Input Dimension)}}$$

In our worked examples:
*   For the $3 \times 4$ matrix: $\text{Rank} + \text{Nullity} = 2 + 2 = 4 = n \quad \checkmark$
*   For the $2 \times 5$ matrix $B$: $\text{Rank} + \text{Nullity} = 2 + 3 = 5 = n \quad \checkmark$
*   For the $4 \times 5$ matrix $A$: $\text{Rank} + \text{Nullity} = 3 + 2 = 5 = n \quad \checkmark$

---

#### 7. The Grand Unification: The Invertibility Master Theorem
For a square $n \times n$ matrix $A$ and its induced linear operator $T_A: \mathbb{R}^n \to \mathbb{R}^n$ defined by $T_A(\mathbf{x}) = A\mathbf{x}$, the Rank-Nullity Theorem, systems theory, determinant theory, and transformation theory coalesce into one unified web of equivalence. 

The following statements are **completely equivalent** (if any single one is true, **all** are true; if any single one is false, **all** are false):

```mermaid
flowchart TD
    Inv["1. A is Invertible<br/>(A⁻¹ exists)"]
    Det["2. det(A) ≠ 0"]
    RREF["3. RREF(A) = Iₙ<br/>(n pivots)"]
    Rank["4. Rank(A) = n<br/>Nullity(A) = 0"]
    Ax0["5. Ax = 0 has ONLY<br/>trivial solution x = 0"]
    Axb["6. Ax = b has a UNIQUE<br/>solution for every b"]
    Basis["7. Columns / Rows form<br/>a BASIS of ℝⁿ"]
    Map["8. T_A is an ISOMORPHISM<br/>(Both 1-to-1 and Onto)"]

    Inv <--> Det
    Inv <--> RREF
    RREF <--> Rank
    Rank <--> Ax0
    Rank <--> Axb
    Rank <--> Basis
    Rank <--> Map
```

##### The Four Thematic Pillars:

1. **Determinants & Row Operations:**
   * $A$ is invertible ($A^{-1}$ exists).
   * $\det(A) \neq 0$.
   * $\text{RREF}(A) = I_n$ (the $n \times n$ identity matrix).
   * $A$ has $n$ pivot positions (a pivot in every row and every column).
   * $A$ is expressible as a finite product of elementary matrices: $A = E_1 E_2 \cdots E_k$.
   * $A^T$ is invertible (with $(A^T)^{-1} = (A^{-1})^T$).

2. **Systems of Linear Equations:**
   * $A\mathbf{x} = \mathbf{0}$ has **only the trivial solution** ($\mathbf{x} = \mathbf{0}$).
   * $A\mathbf{x} = \mathbf{b}$ is **consistent** for every vector $\mathbf{b} \in \mathbb{R}^n$.
   * $A\mathbf{x} = \mathbf{b}$ has **exactly one unique solution** for every $\mathbf{b} \in \mathbb{R}^n$, explicitly given by $\mathbf{x} = A^{-1}\mathbf{b}$.

3. **Vector Spaces & Subspaces:**
   * The column vectors of $A$ are **linearly independent**.
   * The column vectors of $A$ **span $\mathbb{R}^n$**.
   * The column vectors of $A$ form a **basis for $\mathbb{R}^n$**.
   * $\text{Col}(A) = \mathbb{R}^n$ (column space fills the entire space).
   * The row vectors of $A$ are **linearly independent**, span $\mathbb{R}^n$, and form a **basis for $\mathbb{R}^n$** ($\text{Row}(A) = \mathbb{R}^n$).
   * $\text{Rank}(A) = n$ (matrix has **full rank**).
   * $\text{Null}(A) = \{\mathbf{0}\}$ (null space contains only the zero vector).
   * $\text{Nullity}(A) = 0$ (zero free variables).

4. **Linear Transformations ($T_A(\mathbf{x}) = A\mathbf{x}$):**
   * $\ker(T_A) = \{\mathbf{0}\}$ (trivial kernel).
   * $\text{nullity}(T_A) = 0$.
   * $T_A$ is **one-to-one** (injective).
   * $\text{range}(T_A) = \text{Col}(A) = \mathbb{R}^n$ (range equals the entire codomain).
   * $T_A$ is **onto** (surjective).
   * $T_A$ is an **isomorphism** (a bijective linear operator).
   * The inverse transformation $T_A^{-1}$ exists and is given by $T_A^{-1}(\mathbf{y}) = A^{-1}\mathbf{y}$.


---

## 14. Linear Transformations

### Functions, Mappings, Domain, Codomain & Range
> **Video Resource:** [Khan Academy - A more formal understanding of functions](https://youtu.be/BQMyeQOLvpg?si=GJvFXg8XYXt4tH6D)

Before analyzing matrices as geometric engines, we formalize the algebraic machinery of functions and mappings.

#### 1. Formal Definition of a Function
A **function** (or **mapping**) is a rule/relation that associates **every** element in an input set $X$ with a unique element in a target set $Y$.
*   **Notation:** 
    $$f: X \to Y \quad \text{or} \quad x \mapsto f(x)$$
    *(Read as: "$f$ maps $X$ into $Y$" or "$x$ is mapped/associated to $f(x)$").*

#### 2. Domain vs. Codomain vs. Range
*   **Domain:** The set $X$ containing all allowable input objects. It is an explicit part of the function's definition.
*   **Codomain:** The set $Y$ that the function maps into; represents all *potential* output candidates.
*   **Range (Image):** The set of values in the codomain that the function *actually hits*:
    $$\text{Range}(f) = \{y \in Y \mid \exists x \in X \text{ such that } f(x) = y\} \subseteq Y$$
    *(Crucial Exam Rule: The Range is always a **subset** of the Codomain: $\text{Range} \subseteq \text{Codomain}$. They are NOT necessarily equal!).*

#### 3. Scalar-Valued vs. Vector-Valued Functions
*   **Scalar-Valued (Real-Valued) Function:** The codomain is 1-dimensional ($\mathbb{R}$ or a subset of $\mathbb{R}$). 
*   **Vector-Valued Function:** The codomain is multi-dimensional ($\mathbb{R}^m$ where $m > 1$).

#### Worked Examples from Video 1:
*   **Example 1: Classic Scalar Map**
    $$f: \mathbb{R} \to \mathbb{R}, \quad f(x) = x^2$$
    *   **Domain:** $\mathbb{R}$ (all real numbers).
    *   **Codomain:** $\mathbb{R}$ (all real numbers).
    *   **Range:** $[0, \infty)$ (non-negative real numbers, because squares cannot be negative).
*   **Example 2: Constant Map (Collapsing Dimension)**
    $$G: \mathbb{R}^2 \to \mathbb{R}, \quad G(x_1, x_2) = 2$$
    *   **Domain:** $\mathbb{R}^2$ (the entire 2D Cartesian plane).
    *   **Codomain:** $\mathbb{R}$ (the 1D real line).
    *   **Range:** The singleton set $\{2\}$.
    *   *Visual:* The entire infinite 2D plane is squashed down to a single point at $2$ on the real number line.
*   **Example 3: Non-Linear Vector-Valued Function & The Range Restriction**
    $$H: \mathbb{R}^2 \to \mathbb{R}^3, \quad H(x_1, x_2) = \begin{bmatrix} x_1 + x_2 \\ x_2 - x_1 \\ x_1 x_2 \end{bmatrix}$$
    *   **Domain:** $\mathbb{R}^2$, **Codomain:** $\mathbb{R}^3$.
    *   **Point in the Range:** Let $(x_1, x_2) = (2, 3)$.
        $$H(2, 3) = \begin{bmatrix} 2 + 3 \\ 3 - 2 \\ 2 \cdot 3 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \\ 6 \end{bmatrix} \in \text{Range}(H)$$
    *   **Counterexample (Why Codomain $\neq$ Range):** Is $\mathbf{y} = \begin{bmatrix} 5 \\ 1 \\ 0 \end{bmatrix}$ in the range of $H$?
        $$\begin{cases} x_1 + x_2 = 5 \\ x_2 - x_1 = 1 \end{cases} \implies 2x_2 = 6 \implies x_2 = 3, \, x_1 = 2$$
        For this unique solution, the third coordinate *must* be $x_1 x_2 = 2 \cdot 3 = 6 \neq 0$.
        Therefore, no input $(x_1, x_2)$ can ever map to $\begin{bmatrix} 5 \\ 1 \\ 0 \end{bmatrix}$. While $\begin{bmatrix} 5 \\ 1 \\ 0 \end{bmatrix} \in \mathbb{R}^3$ (Codomain), it is strictly **outside the Range**.

---

### Vector Transformations
> **Video Resource:** [Khan Academy - Vector transformations](https://youtu.be/gAbadNuQEjI?si=cWdoAQH7jxJi9rjS)

In Linear Algebra, when a function takes vectors as inputs and produces vectors as outputs, we call it a **transformation** (denoted capital $T$):
$$T: \mathbb{R}^n \to \mathbb{R}^m$$
*   **Why use the word "Transformation" instead of "Function"?**
    *   In standard calculus, functions are often visualized as static graphs ($y = f(x)$).
    *   In linear algebra and computer graphics, vectors represent positions or directions in space. Calling $T$ a *transformation* emphasizes that it actively **moves, rotates, stretches, squashes, or projects** vectors from an input space $\mathbb{R}^n$ into an output space $\mathbb{R}^m$.

#### Worked Example from Video 2:
Define $T: \mathbb{R}^3 \to \mathbb{R}^2$ by the rule:
$$T(x_1, x_2, x_3) = \begin{bmatrix} x_1 + 2x_2 \\ 3x_3 \end{bmatrix}$$
*   **Domain:** $\mathbb{R}^3$ (3D space).
*   **Codomain:** $\mathbb{R}^2$ (2D plane).
*   **Evaluation 1:** Plug in $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$:
    $$T\left(\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}\right) = \begin{bmatrix} 1 + 2(1) \\ 3(1) \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} \in \mathbb{R}^2$$
*   **Evaluation 2:** Plug in $\mathbf{v}_2 = \begin{bmatrix} 2 \\ 4 \\ 1 \end{bmatrix}$:
    $$T\left(\begin{bmatrix} 2 \\ 4 \\ 1 \end{bmatrix}\right) = \begin{bmatrix} 2 + 2(4) \\ 3(1) \end{bmatrix} = \begin{bmatrix} 10 \\ 3 \end{bmatrix} \in \mathbb{R}^2$$

---

### Linear Transformations & The Two Axioms
> **Video Resource:** [Khan Academy - Linear transformations](https://youtu.be/4PCktDZJH8E?si=diutF34Mc6jhwAh3)

Not all vector transformations are created equal. In Linear Algebra, we focus almost exclusively on **linear transformations**—transformations that respect and preserve the core vector space operations: addition and scaling.

> ### <a id="definition-linear-transformation"></a><mark>Definition: Linear Transformation</mark>
> A transformation $T: \mathbb{R}^n \to \mathbb{R}^m$ is called a **linear transformation** if and only if it satisfies the following two conditions for all vectors $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$ and every scalar $c \in \mathbb{R}$:
> 1.  **Additivity (Preservation of Addition):**
>     $$T(\mathbf{u} + \mathbf{v}) = T(\mathbf{u}) + T(\mathbf{v})$$
>     *(Transforming a sum is the same as summing the individual transformations).*
> 2.  **Homogeneity (Preservation of Scalar Multiplication):**
>     $$T(c\mathbf{u}) = cT(\mathbf{u})$$
>     *(Scaling a vector before transforming gives the exact same result as scaling after transforming).*

#### Immediate Consequences & The Superposition Principle:
*   **The Zero-Vector Test:** Setting $c = 0$ in the homogeneity axiom yields:
    $$T(\mathbf{0}) = T(0 \cdot \mathbf{u}) = 0 \cdot T(\mathbf{u}) = \mathbf{0}$$
    > **CRITICAL EXAM QUICK-KILL RULE:** Every linear transformation **MUST** map the zero vector of the domain to the zero vector of the codomain:
    > $$T(\mathbf{0}) = \mathbf{0}$$
    > If $T(\mathbf{0}) \neq \mathbf{0}$ (e.g., $T(x) = x + 3$ or $T(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ where $\mathbf{b} \neq \mathbf{0}$), it **fails instantly** and is NOT linear!
*   **The Master Superposition Property:** Combining both axioms into a single test:
    $$T(c_1\mathbf{u}_1 + c_2\mathbf{u}_2 + \dots + c_k\mathbf{u}_k) = c_1T(\mathbf{u}_1) + c_2T(\mathbf{u}_2) + \dots + c_kT(\mathbf{u}_k)$$
    *(A transformation is linear if and only if it preserves all linear combinations).*

---

#### Worked Example 1: Proving Linearity
> Prove that the transformation $T: \mathbb{R}^2 \to \mathbb{R}^2$ defined by:
> $$T\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 + x_2 \\ 3x_1 \end{bmatrix}$$
> is a valid linear transformation.

<mark style="background-color: lightgreen;">Step 1: Test Additivity $T(\mathbf{a} + \mathbf{b}) \stackrel{?}{=} T(\mathbf{a}) + T(\mathbf{b})$</mark>
Let $\mathbf{a} = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}$ and $\mathbf{b} = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}$. Then their vector sum is:
$$\mathbf{a} + \mathbf{b} = \begin{bmatrix} a_1 + b_1 \\ a_2 + b_2 \end{bmatrix}$$
Apply the transformation rule to the sum:
$$T(\mathbf{a} + \mathbf{b}) = \begin{bmatrix} (a_1 + b_1) + (a_2 + b_2) \\ 3(a_1 + b_1) \end{bmatrix} = \begin{bmatrix} (a_1 + a_2) + (b_1 + b_2) \\ 3a_1 + 3b_1 \end{bmatrix}$$
Now evaluate $T(\mathbf{a})$ and $T(\mathbf{b})$ separately and sum them:
$$T(\mathbf{a}) = \begin{bmatrix} a_1 + a_2 \\ 3a_1 \end{bmatrix}, \quad T(\mathbf{b}) = \begin{bmatrix} b_1 + b_2 \\ 3b_1 \end{bmatrix}$$
$$T(\mathbf{a}) + T(\mathbf{b}) = \begin{bmatrix} (a_1 + a_2) + (b_1 + b_2) \\ 3a_1 + 3b_1 \end{bmatrix}$$
Since both sides match identically, **Additivity holds!** $\checkmark$

<mark style="background-color: lightgreen;">Step 2: Test Homogeneity $T(c\mathbf{a}) \stackrel{?}{=} cT(\mathbf{a})$</mark>
Let $c \in \mathbb{R}$. The scaled vector is $c\mathbf{a} = \begin{bmatrix} ca_1 \\ ca_2 \end{bmatrix}$.
Apply the transformation:
$$T(c\mathbf{a}) = \begin{bmatrix} ca_1 + ca_2 \\ 3(ca_1) \end{bmatrix} = \begin{bmatrix} c(a_1 + a_2) \\ c(3a_1) \end{bmatrix} = c \begin{bmatrix} a_1 + a_2 \\ 3a_1 \end{bmatrix} = c T(\mathbf{a})$$
Since both sides match, **Homogeneity holds!** $\checkmark$

**Conclusion:** Because both axioms are satisfied, $T$ is proven to be a **linear transformation**. $\blacksquare$

---

#### Worked Example 2: Disproving Linearity (Counterexample with Powers)
> Determine whether the transformation $T: \mathbb{R}^2 \to \mathbb{R}^2$ defined by:
> $$T\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1^2 \\ 0 \end{bmatrix}$$
> is a linear transformation.

<mark style="background-color: #ffcccc;">Testing Homogeneity:</mark>
Let $\mathbf{a} = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}$ and let $c$ be an arbitrary scalar.
The scaled vector is $c\mathbf{a} = \begin{bmatrix} ca_1 \\ ca_2 \end{bmatrix}$.
Apply the transformation:
$$T(c\mathbf{a}) = \begin{bmatrix} (ca_1)^2 \\ 0 \end{bmatrix} = \begin{bmatrix} c^2 a_1^2 \\ 0 \end{bmatrix} = c^2 \begin{bmatrix} a_1^2 \\ 0 \end{bmatrix} = c^2 T(\mathbf{a})$$
For linearity, we require:
$$T(c\mathbf{a}) = c T(\mathbf{a})$$
However, our calculation produced $c^2 T(\mathbf{a})$. 
*   **Concrete Numerical Counterexample:** Choose $c = 2$ and $\mathbf{a} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$:
    $$T(2\mathbf{a}) = T\left(\begin{bmatrix} 2 \\ 0 \end{bmatrix}\right) = \begin{bmatrix} 2^2 \\ 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 0 \end{bmatrix}$$
    $$2 T(\mathbf{a}) = 2 T\left(\begin{bmatrix} 1 \\ 0 \end{bmatrix}\right) = 2 \begin{bmatrix} 1^2 \\ 0 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$$
    Clearly, $\begin{bmatrix} 4 \\ 0 \end{bmatrix} \neq \begin{bmatrix} 2 \\ 0 \end{bmatrix}$.

**Conclusion:** $T(c\mathbf{a}) \neq cT(\mathbf{a})$. The transformation **fails Homogeneity** and is **NOT linear**. $\blacksquare$

---

#### Exam Quick-Check Rules for Linearity
When scanning candidate transformations on an exam, use these fast visual heuristics:

| Feature in $T(\mathbf{x})$ | Linearity Status | Reason / Counterexample |
| :--- | :--- | :--- |
| **Linear Combinations only** (e.g. $2x_1 - 5x_2$) | **Linear** $\checkmark$ | Satisfies both additivity and scalar preservation. |
| **Constants / Shifts** (e.g. $x_1 + 3$) | **NON-Linear** $\times$ | $T(\mathbf{0}) \neq \mathbf{0}$ (Zero test fails!). |
| **Powers / Exponents** (e.g. $x_1^2, \sqrt{x_2}$) | **NON-Linear** $\times$ | Fails scalar homogeneity ($T(c\mathbf{x}) = c^k T(\mathbf{x}) \neq c T(\mathbf{x})$). |
| **Cross-Products** (e.g. $x_1 x_2$) | **NON-Linear** $\times$ | $(ca_1)(ca_2) = c^2 a_1 a_2 \implies$ fails homogeneity. |
| **Absolute Values / Norms** (e.g. $\|x_1\|$) | **NON-Linear** $\times$ | Fails negative scalars: $|-1 \cdot 2| = 2 \neq -1 \cdot |2|$. |
| **Trig / Transcendentals** (e.g. $\sin(x_1), e^{x_2}$) | **NON-Linear** $\times$ | $\sin(u+v) \neq \sin(u) + \sin(v)$. |

---

### Matrix-Vector Products as Linear Transformations
> **Video Resource:** [Khan Academy - Matrix vector products as linear transformations](https://youtu.be/ondmopWLiEg?si=jGtIkIwCoqrgdPo0)

So far, we have viewed $A\mathbf{x} = \mathbf{b}$ as a static system of linear equations to solve for $\mathbf{x}$. We now reverse the perspective: **we fix the matrix $A$ and let the vector $\mathbf{x}$ vary freely**.

When written as:
$$\mathbf{b} = T(\mathbf{x}) = A\mathbf{x}$$
$A$ acts as a computational machine (or function) that inputs a vector $\mathbf{x} \in \mathbb{R}^n$ and outputs a transformed vector $\mathbf{b} \in \mathbb{R}^m$.

#### 1. Column Vector Expansion
Let $A$ be an $m \times n$ matrix with columns $\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n \in \mathbb{R}^m$. By definition of matrix-vector multiplication:
$$A\mathbf{x} = \begin{bmatrix} \big| & \big| & & \big| \\ \mathbf{v}_1 & \mathbf{v}_2 & \dots & \mathbf{v}_n \\ \big| & \big| & & \big| \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} = x_1\mathbf{v}_1 + x_2\mathbf{v}_2 + \dots + x_n\mathbf{v}_n$$
Because each column $\mathbf{v}_i \in \mathbb{R}^m$, any linear combination of them produces a vector in $\mathbb{R}^m$. Thus, multiplication by $A$ defines a valid mapping:
$$T_A: \mathbb{R}^n \to \mathbb{R}^m$$

#### 2. Rigorous Proof: Matrix Multiplication is Always Linear
> **Theorem:** For any $m \times n$ matrix $A$, the transformation $T(\mathbf{x}) = A\mathbf{x}$ is guaranteed to be a linear transformation.

<mark style="background-color: lightgreen;">Proof of Additivity: $A(\mathbf{a} + \mathbf{b}) = A\mathbf{a} + A\mathbf{b}$</mark>
Let $\mathbf{a}, \mathbf{b} \in \mathbb{R}^n$. The vector sum $\mathbf{a} + \mathbf{b}$ has components $(a_i + b_i)$.
$$A(\mathbf{a} + \mathbf{b}) = (a_1 + b_1)\mathbf{v}_1 + (a_2 + b_2)\mathbf{v}_2 + \dots + (a_n + b_n)\mathbf{v}_n$$
Using the distributive property of vector scalar multiplication:
$$= (a_1\mathbf{v}_1 + b_1\mathbf{v}_1) + (a_2\mathbf{v}_2 + b_2\mathbf{v}_2) + \dots + (a_n\mathbf{v}_n + b_n\mathbf{v}_n)$$
Regrouping terms by vector $\mathbf{a}$ and vector $\mathbf{b}$:
$$= (a_1\mathbf{v}_1 + a_2\mathbf{v}_2 + \dots + a_n\mathbf{v}_n) + (b_1\mathbf{v}_1 + b_2\mathbf{v}_2 + \dots + b_n\mathbf{v}_n)$$
$$= A\mathbf{a} + A\mathbf{b} \quad \blacksquare$$

<mark style="background-color: lightgreen;">Proof of Homogeneity: $A(c\mathbf{a}) = c(A\mathbf{a})$</mark>
Let $c \in \mathbb{R}$. The scaled vector $c\mathbf{a}$ has components $c a_i$.
$$A(c\mathbf{a}) = (c a_1)\mathbf{v}_1 + (c a_2)\mathbf{v}_2 + \dots + (c a_n)\mathbf{v}_n$$
Factoring the scalar $c$ from the linear combination:
$$= c(a_1\mathbf{v}_1 + a_2\mathbf{v}_2 + \dots + a_n\mathbf{v}_n) = c(A\mathbf{a}) \quad \blacksquare$$

#### Real-World Takeaway (GPU Architecture)
In modern computing, video game graphics cards (GPUs in consoles like PlayStation and Xbox, or Nvidia architecture) are literally dedicated, hardware-level matrix multipliers. Millions of 3D vertices defining polygons are multiplied by transformation matrices in parallel at 120+ frames per second to render real-time rotations, perspectives, and lighting.

---

### The Standard Matrix of a Linear Transformation
> **Video Resource:** [Khan Academy - Linear transformations as matrix vector products](https://youtu.be/PErhLkQcpZ8?si=6t3Vbk2alYFKU9DR)

We just established that every matrix multiplication $A\mathbf{x}$ defines a linear transformation. We now tackle the **fundamental converse**:
> Can *every* linear transformation $T: \mathbb{R}^n \to \mathbb{R}^m$ be written as a matrix multiplication $T(\mathbf{x}) = A\mathbf{x}$?
> **Answer:** YES! And there is a foolproof, universal recipe to construct this matrix $A$.

#### The Standard Basis & The Construction Theorem
Recall that the **standard basis** for the domain $\mathbb{R}^n$ consists of the columns of the $n \times n$ identity matrix $I_n$:
$$\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{bmatrix}, \quad \mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \\ \vdots \\ 0 \end{bmatrix}, \quad \dots, \quad \mathbf{e}_n = \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 1 \end{bmatrix}$$
Every vector $\mathbf{x} \in \mathbb{R}^n$ can be uniquely decomposed as a linear combination of these basis vectors:
$$\mathbf{x} = x_1\mathbf{e}_1 + x_2\mathbf{e}_2 + \dots + x_n\mathbf{e}_n$$

Applying the linearity of $T$ (the Superposition Principle):
$$T(\mathbf{x}) = T(x_1\mathbf{e}_1 + x_2\mathbf{e}_2 + \dots + x_n\mathbf{e}_n)$$
$$= x_1 T(\mathbf{e}_1) + x_2 T(\mathbf{e}_2) + \dots + x_n T(\mathbf{e}_n)$$
Rewriting this sum of vectors as a matrix-vector product:
$$= \begin{bmatrix} \big| & \big| & & \big| \\ T(\mathbf{e}_1) & T(\mathbf{e}_2) & \dots & T(\mathbf{e}_n) \\ \big| & \big| & & \big| \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} = [T]\mathbf{x}$$

> ### <a id="theorem-standard-matrix"></a><mark>Theorem: The Standard Matrix of a Linear Transformation</mark>
> Let $T: \mathbb{R}^n \to \mathbb{R}^m$ be any linear transformation. Then there exists a unique $m \times n$ matrix $[T]$ (often denoted $A$) such that $T(\mathbf{x}) = [T]\mathbf{x}$ for all $\mathbf{x} \in \mathbb{R}^n$.
> This matrix is formed by packing the transformed standard basis vectors as its columns:
> $$[T] = \begin{bmatrix} T(\mathbf{e}_1) & T(\mathbf{e}_2) & \dots & T(\mathbf{e}_n) \end{bmatrix}_{m \times n}$$

#### Step-by-Step Construction Example ($T: \mathbb{R}^2 \to \mathbb{R}^3$)
Let $T: \mathbb{R}^2 \to \mathbb{R}^3$ be defined by:
$$T\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 + 3x_2 \\ 5x_2 - x_1 \\ 4x_1 + x_2 \end{bmatrix}$$

*   **Step 1: Evaluate $T$ at each standard basis vector of the domain ($\mathbb{R}^2$):**
    *   For $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$:
        $$T(\mathbf{e}_1) = T\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 + 3(0) \\ 5(0) - 1 \\ 4(1) + 0 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 4 \end{bmatrix}$$
    *   For $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$:
        $$T(\mathbf{e}_2) = T\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 + 3(1) \\ 5(1) - 0 \\ 4(0) + 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 5 \\ 1 \end{bmatrix}$$

*   **Step 2: Assemble the transformed vectors as columns of $A$:**
    $$A = [T] = \begin{bmatrix} T(\mathbf{e}_1) & T(\mathbf{e}_2) \end{bmatrix} = \begin{bmatrix} 1 & 3 \\ -1 & 5 \\ 4 & 1 \end{bmatrix}_{3 \times 2}$$

*   **Step 3: Verification:**
    $$A\mathbf{x} = \begin{bmatrix} 1 & 3 \\ -1 & 5 \\ 4 & 1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 + 3x_2 \\ -x_1 + 5x_2 \\ 4x_1 + x_2 \end{bmatrix} = T(\mathbf{x}) \quad \checkmark$$

---

### The Geometric Gallery of Transformations (2D & 3D)
> **Lecture Reference:** Lecture 13 (Sajal Rana) & [Khan Academy - Rotations in $\mathbb{R}^2$](https://youtu.be/lPWfIq5DzqI?si=EWc5ysQPTRT5JTrC)

Because every linear operator $T: \mathbb{R}^2 \to \mathbb{R}^2$ is completely determined by where it sends $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, we can effortlessly construct the standard matrices for all classical geometric operations.

#### 1. Rotations in $\mathbb{R}^2$ ($R_\theta$)
To rotate every vector in $\mathbb{R}^2$ counterclockwise by an angle $\theta$ around the origin:
*   $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ rotates along the unit circle to $(\cos\theta, \sin\theta) \implies T(\mathbf{e}_1) = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}$.
*   $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ (at $90^\circ$) rotates to angle $90^\circ + \theta$. By trig identities, $\cos(90^\circ+\theta) = -\sin\theta$ and $\sin(90^\circ+\theta) = \cos\theta \implies T(\mathbf{e}_2) = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}$.

Glued into column vectors, the **Rotation Matrix** is:
$$R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

*   **Quarter-Turn ($90^\circ$ Rotation, $\theta = \pi/2$):**
    $$R_{90^\circ} = \begin{bmatrix} \cos 90^\circ & -\sin 90^\circ \\ \sin 90^\circ & \cos 90^\circ \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$
    *(Notice: $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, swinging the $x$-axis vector up to the $y$-axis).*
*   **$45^\circ$ Rotation ($\theta = \pi/4$):**
    $$R_{45^\circ} = \begin{bmatrix} \frac{\sqrt{2}}{2} & -\frac{\sqrt{2}}{2} \\ \frac{\sqrt{2}}{2} & \frac{\sqrt{2}}{2} \end{bmatrix}$$
*   **$180^\circ$ Rotation ($\theta = \pi$):**
    $$R_{180^\circ} = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I$$

#### 2. Reflections (Flipping Space)
*   **Reflection across the $x$-axis:**
    Preserves $x$, flips sign of $y$: $\mathbf{e}_1 \to \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, $\mathbf{e}_2 \to \begin{bmatrix} 0 \\ -1 \end{bmatrix}$.
    $$[\text{Ref}_x] = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$
*   **Reflection across the $y$-axis:**
    Flips sign of $x$, preserves $y$: $\mathbf{e}_1 \to \begin{bmatrix} -1 \\ 0 \end{bmatrix}$, $\mathbf{e}_2 \to \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.
    $$[\text{Ref}_y] = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$$
*   **Reflection across the line $y = x$:**
    Swaps the coordinates: $(x, y) \to (y, x)$. $\mathbf{e}_1 \to \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $\mathbf{e}_2 \to \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.
    $$[\text{Ref}_{y=x}] = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$$

#### 3. Orthogonal Projections (Flattening Space)
Projections drop a vector orthogonally onto a lower-dimensional axis or plane, discarding perpendicular components:
*   **Projection onto the $x$-axis in $\mathbb{R}^2$:**
    $T(x, y) = (x, 0) \implies \mathbf{e}_1 \to \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, $\mathbf{e}_2 \to \begin{bmatrix} 0 \\ 0 \end{bmatrix}$.
    $$[P_x] = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$$
*   **Projection onto the $y$-axis in $\mathbb{R}^2$:**
    $T(x, y) = (0, y) \implies [P_y] = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$
*   **Projection onto the $xy$-plane in $\mathbb{R}^3$:**
    $T(x, y, z) = (x, y, 0)$. It kills the $z$-coordinate:
    $$[P_{xy}] = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix}$$

#### 4. Dilations & Contractions (Scaling)
Scales all components uniformly by a factor $k > 0$:
$$[T] = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix} = k I$$
*   If $k > 1$, it is a **dilation** (expansion).
*   If $0 < k < 1$, it is a **contraction** (compression).

#### 5. Shears (Sliding Space)
A shear slides coordinates parallel to an axis proportionally to their distance from that axis:
*   **Horizontal Shear (along $x$-axis by factor $k$):**
    Each point $(x, y) \to (x + ky, y)$. Points on the $x$-axis ($y = 0$) stay still; points higher up shift horizontally.
    $$\mathbf{e}_1 \to \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad \mathbf{e}_2 \to \begin{bmatrix} k \\ 1 \end{bmatrix} \implies [\text{Shear}_x] = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$$
*   **Vertical Shear (along $y$-axis by factor $k$):**
    $(x, y) \to (x, y + kx)$.
    $$[\text{Shear}_y] = \begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}$$

#### Summary Gallery Reference Table
| Transformation Name | Standard Matrix $[T]$ | Geometric Effect |
| :--- | :---: | :--- |
| **Identity** | $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ | Leaves all vectors unchanged ($T(\mathbf{x}) = \mathbf{x}$) |
| **Rotation by $\theta$** | $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ | Rotates plane counterclockwise by angle $\theta$ |
| **Reflection ($x$-axis)** | $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ | Negates vertical component; mirrors across $x$-axis |
| **Reflection ($y=x$)** | $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ | Swaps coordinates $(x, y) \to (y, x)$ |
| **Projection ($x$-axis)** | $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ | Collapses 2D plane down to 1D line ($y = 0$) |
| **Horizontal Shear** | $\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$ | Slants shapes horizontally while preserving area |

---

### General Linear Transformations (Calculus & Function Spaces)
> **Lecture Reference:** Lecture 14 (Sajal Rana)

Linear transformations are not restricted to finite-dimensional Euclidean space $\mathbb{R}^n$. The same two linearity rules govern operations on abstract vector spaces, such as polynomial spaces $P_n$ and continuous function spaces $C[a, b]$.

#### The Derivative Operator
Let $V = P_n$ (polynomials of degree $\le n$) and $W = P_{n-1}$. Define the derivative transformation $D: P_n \to P_{n-1}$ by:
$$D(p) = \frac{d}{dx}[p(x)] = p'(x)$$

*   **Test Additivity:** For any two polynomials $p(x), q(x)$:
    $$D(p + q) = (p + q)' = p' + q' = D(p) + D(q) \quad \checkmark$$
*   **Test Homogeneity:** For any scalar $c \in \mathbb{R}$:
    $$D(cp) = (cp)' = c p' = c D(p) \quad \checkmark$$
Therefore, **differentiation is a linear transformation!**

#### The Definite Integral Operator
Let $V = C[a, b]$ (continuous functions on $[a, b]$) and $W = \mathbb{R}$. Define $I: C[a, b] \to \mathbb{R}$ by:
$$I(f) = \int_a^b f(x) \, dx$$

*   $\int_a^b (f(x) + g(x)) \, dx = \int_a^b f(x) \, dx + \int_a^b g(x) \, dx \implies I(f + g) = I(f) + I(g)$
*   $\int_a^b c f(x) \, dx = c \int_a^b f(x) \, dx \implies I(cf) = c I(f)$
Therefore, **definite integration is a linear transformation!**

---

### Kernel and Range of a Linear Transformation
> **Lecture Reference:** Lecture 14 (Sajal Rana)

Just as every matrix has a Null Space and a Column Space, every general linear transformation $T: V \to W$ possesses two fundamental spaces: what gets lost, and what gets reached.

#### The Kernel ($\ker(T)$) & Nullity
> **Definition:** The **kernel** (or null space) of $T: V \to W$ is the set of all vectors in the domain $V$ that map to the zero vector $\mathbf{0}_W$ in the codomain:
> $$\ker(T) = \{\mathbf{v} \in V \mid T(\mathbf{v}) = \mathbf{0}_W\}$$

*   **Where it lives:** The Kernel is ALWAYS a valid subspace of the **DOMAIN** $V$: $\ker(T) \subseteq V$.
*   **Nullity of $T$:** The dimension of the kernel:
    $$\text{nullity}(T) = \dim(\ker(T))$$
*   **Matrix Bridge:** For a matrix transformation $T_A(\mathbf{x}) = A\mathbf{x}$, the kernel is precisely the null space of $A$:
    $$\ker(T_A) = \text{Null}(A) = \{\mathbf{x} \in \mathbb{R}^n \mid A\mathbf{x} = \mathbf{0}\}$$
*   **Calculus Examples:**
    *   For the derivative operator $D(p) = p'$ on $P_n$:
        $$\ker(D) = \{p \in P_n \mid p'(x) = 0\} = \{\text{constant polynomials}\} \implies \text{nullity}(D) = 1$$
    *   For the integral operator $I(f) = \int_a^b f(x)dx$:
        $$\ker(I) = \left\{f \in C[a, b] \;\middle|\; \int_a^b f(x) \, dx = 0\right\}$$

#### The Range ($\text{range}(T)$) & Rank
> **Definition:** The **range** (or image) of $T: V \to W$ is the set of all vectors in the codomain $W$ that are the image of at least one vector in $V$:
> $$\text{range}(T) = \{T(\mathbf{v}) \mid \mathbf{v} \in V\}$$

*   **Where it lives:** The Range is ALWAYS a valid subspace of the **CODOMAIN** $W$: $\text{range}(T) \subseteq W$.
*   **Rank of $T$:** The dimension of the range:
    $$\text{rank}(T) = \dim(\text{range}(T))$$
*   **Matrix Bridge:** For a matrix transformation $T_A(\mathbf{x}) = A\mathbf{x}$, the range is precisely the column space of $A$:
    $$\text{range}(T_A) = \text{Col}(A) = \text{span}(\text{columns of } A)$$

#### The Dimension Theorem for Transformations
> ### <a id="theorem-rank-nullity-transformations"></a><mark>Theorem: The Rank-Nullity Theorem for Transformations</mark>
> Let $T: V \to W$ be a linear transformation from a finite-dimensional vector space $V$ into a vector space $W$. Then:
> $$\text{rank}(T) + \text{nullity}(T) = \dim(V)$$
> $$\dim(\text{range}(T)) + \dim(\ker(T)) = \dim(\text{Domain})$$
> *(Conservation of Dimensions: The dimension of the input space is partitioned between what survives into the range and what collapses into the kernel).*

---

### One-to-One, Onto & Inverse Transformations
> **Lecture Reference:** Lecture 15 (Sajal Rana)

When analyzing a transformation $T: V \to W$, two central questions determine whether information is preserved and whether the target space is completely filled:
1. Does $T$ lose information by collapsing distinct inputs together? (**One-to-One / Injective**)
2. Does $T$ reach every possible target in the codomain? (**Onto / Surjective**)

#### One-to-One (Injective) Transformations
> **Definition:** A transformation $T: V \to W$ is **one-to-one** (injective) if distinct inputs always yield distinct outputs:
> $$T(\mathbf{u}) = T(\mathbf{v}) \implies \mathbf{u} = \mathbf{v}$$
> Equivalently: if $\mathbf{u} \neq \mathbf{v}$, then $T(\mathbf{u}) \neq T(\mathbf{v})$.

> ### <a id="theorem-one-to-one-kernel"></a><mark>Theorem: The Trivial Kernel Test for One-to-One</mark>
> A linear transformation $T: V \to W$ is **one-to-one if and only if its kernel contains ONLY the zero vector**:
> $$T \text{ is one-to-one} \iff \ker(T) = \{\mathbf{0}\} \iff \text{nullity}(T) = 0$$

<mark style="background-color: lightgreen;">Formal Proof (Bidirectional $\iff$):</mark>

1. **Backward Direction ($\impliedby$): Assume $\ker(T) = \{\mathbf{0}\}$, prove $T$ is one-to-one.**
   * Let $\mathbf{u}, \mathbf{v} \in V$ such that $T(\mathbf{u}) = T(\mathbf{v})$.
   * Subtracting gives: $T(\mathbf{u}) - T(\mathbf{v}) = \mathbf{0}$.
   * By linearity: $T(\mathbf{u} - \mathbf{v}) = \mathbf{0}$.
   * This means the difference vector $(\mathbf{u} - \mathbf{v})$ lies in $\ker(T)$.
   * Since $\ker(T) = \{\mathbf{0}\}$, the only vector in the kernel is the zero vector:
     $$\mathbf{u} - \mathbf{v} = \mathbf{0} \implies \mathbf{u} = \mathbf{v}$$
   * Therefore, $T$ is one-to-one.

2. **Forward Direction ($\implies$): Assume $T$ is one-to-one, prove $\ker(T) = \{\mathbf{0}\}$.**
   * By linearity, we always have $T(\mathbf{0}) = \mathbf{0}$, so $\mathbf{0} \in \ker(T)$.
   * Now let $\mathbf{v} \in \ker(T)$, meaning $T(\mathbf{v}) = \mathbf{0}$.
   * Since $T(\mathbf{0}) = \mathbf{0}$, we have $T(\mathbf{v}) = T(\mathbf{0})$.
   * Because $T$ is assumed to be one-to-one, $T(\mathbf{v}) = T(\mathbf{0})$ forces:
     $$\mathbf{v} = \mathbf{0}$$
   * Hence, no non-zero vector can belong to $\ker(T)$, proving $\ker(T) = \{\mathbf{0}\}$.

$$\blacksquare$$

<mark style="background-color: #fff2a8;">The Intuition — Why Do We Only Solve $A\mathbf{x} = \mathbf{0}$ Instead of Checking Every Arbitrary $A\mathbf{x} = \mathbf{b}$?</mark>
* **The Question:** *"One-to-one means NO output $\mathbf{b}$ anywhere can have two different inputs. Why do we only test $A\mathbf{x} = \mathbf{0}$ instead of testing an arbitrary $A\mathbf{x} = \mathbf{b}$?"*
* **1. Any collision at ANY $\mathbf{b}$ automatically shows up at $\mathbf{0}$ (The $\mathbf{b}$ Cancels Out!):**
  Suppose two distinct inputs $\mathbf{u} \neq \mathbf{w}$ hit the same arbitrary vector $\mathbf{b}$: $A\mathbf{u} = \mathbf{b}$ and $A\mathbf{w} = \mathbf{b}$. Subtracting them gives:
  $$A\mathbf{u} - A\mathbf{w} = \mathbf{b} - \mathbf{b} \implies A(\mathbf{u} - \mathbf{w}) = \mathbf{0}$$
  The arbitrary $\mathbf{b}$ **completely cancels out**! Every collision at any $\mathbf{b}$ creates a non-zero solution $(\mathbf{u} - \mathbf{w}) \neq \mathbf{0}$ to $A\mathbf{x} = \mathbf{0}$. So if $A\mathbf{x} = \mathbf{0}$ has ONLY $\mathbf{x} = \mathbf{0}$, no collision can happen at *any* $\mathbf{b}$!
* **2. Any collapse at $\mathbf{0}$ copies itself to EVERY reachable $\mathbf{b}$ ($\mathbf{x} = \mathbf{x}_p + \mathbf{x}_h$):**
  Suppose a target $\mathbf{b}$ is reached by a particular input $\mathbf{x}_p$, so $T(\mathbf{x}_p) = \mathbf{b}$.
  If the kernel is non-trivial, there exists a non-zero vector $\mathbf{v}_h \in \ker(T)$ where $T(\mathbf{v}_h) = \mathbf{0}$.
  Now test the shifted input $(\mathbf{x}_p + c\mathbf{v}_h)$:
  $$T(\mathbf{x}_p + c\mathbf{v}_h) = T(\mathbf{x}_p) + cT(\mathbf{v}_h) = \mathbf{b} + \mathbf{0} = \mathbf{b}$$
  Every single reachable $\mathbf{b}$ inherits infinitely many pre-images $\mathbf{x}_p + c\mathbf{v}_h$!
* **3. Why this ONLY works for Linear maps:**
  For a non-linear function like $f(x) = (x - 2)^2$, $f(x) = 0$ has only one solution ($x = 2$), yet $f(x) = 1$ has two ($x = 1, 3$) because $f(u) - f(w) \neq f(u - w)$. Linearity makes $\mathbf{0}$ a universal detector for the entire space!

#### Onto (Surjective) Transformations
> **Definition:** A transformation $T: V \to W$ is **onto** (surjective) if its range completely covers its entire codomain:
> $$\text{range}(T) = W$$
> Equivalently: for **every** target vector $\mathbf{w} \in W$, there exists at least one input $\mathbf{v} \in V$ such that $T(\mathbf{v}) = \mathbf{w}$.

*   **Dimension Requirement for Onto:** $\text{rank}(T) = \dim(W)$.

#### The Pivot & Shape Decision Rules
For matrix transformations $T_A: \mathbb{R}^n \to \mathbb{R}^m$ where $A$ is an $m \times n$ matrix:

| Property | Definition | Matrix / Pivot Condition | Shape Limitation |
| :--- | :--- | :--- | :--- |
| **One-to-One** (Injective) | $\ker(T) = \{\mathbf{0}\}$ | **Pivot in EVERY column** of $A$<br>($\text{nullity}(A) = 0$, columns are linearly independent) | Requires $n \le m$.<br>*(A "wide" matrix $n > m$ can **never** be one-to-one; it must have free variables!)* |
| **Onto** (Surjective) | $\text{range}(T) = \mathbb{R}^m$ | **Pivot in EVERY row** of $A$<br>($\text{rank}(A) = m$, columns span $\mathbb{R}^m$) | Requires $m \le n$.<br>*(A "tall" matrix $m > n$ can **never** be onto; rank cannot reach $m$!)* |
| **Invertible** (Bijective) | Both 1-to-1 and Onto | **Pivot in EVERY row and column**<br>($A$ is square $n \times n$ and $\det(A) \neq 0$) | Requires $m = n$ (Square matrix). |

#### Inverse Linear Transformations ($T^{-1}$)
If $T: \mathbb{R}^n \to \mathbb{R}^n$ is both one-to-one and onto, it is a **bijection** (or **isomorphism**). It possesses a unique inverse transformation $T^{-1}: \mathbb{R}^n \to \mathbb{R}^n$ that completely reverses the mapping:
$$(T^{-1} \circ T)(\mathbf{x}) = \mathbf{x} \quad \text{and} \quad (T \circ T^{-1})(\mathbf{y}) = \mathbf{y}$$

*   **Matrix Inverse Relationship:**
    $$[T^{-1}] = [T]^{-1}$$
*   **Rotation Example:** The inverse of rotating counterclockwise by $\theta$ is rotating counterclockwise by $-\theta$:
    $$[R_\theta]^{-1} = R_{-\theta} = \begin{bmatrix} \cos(-\theta) & -\sin(-\theta) \\ \sin(-\theta) & \cos(-\theta) \end{bmatrix} = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix} = R_\theta^T$$
    *(Notice: for any rotation matrix, its inverse is simply its transpose: $R_\theta^{-1} = R_\theta^T$!).*

---

### Compositions of Linear Transformations
> **Video Resource:** [Khan Academy - Compositions of linear transformations](https://youtu.be/f_DTiXZpb8M?si=VghPW3fxIH6iprx7) & Lecture 16 (Sajal Rana)

#### Definition & Proof of Linearity
Let $T_1: \mathbb{R}^n \to \mathbb{R}^k$ and $T_2: \mathbb{R}^k \to \mathbb{R}^m$ be linear transformations. The **composition** $(T_2 \circ T_1): \mathbb{R}^n \to \mathbb{R}^m$ is defined by chaining the outputs:
$$(T_2 \circ T_1)(\mathbf{x}) = T_2(T_1(\mathbf{x}))$$

*   **Proof that Composition is Linear:**
    1.  **Additivity:**
        $$(T_2 \circ T_1)(\mathbf{u} + \mathbf{v}) = T_2(T_1(\mathbf{u} + \mathbf{v})) = T_2(T_1(\mathbf{u}) + T_1(\mathbf{v})) = T_2(T_1(\mathbf{u})) + T_2(T_1(\mathbf{v})) = (T_2 \circ T_1)(\mathbf{u}) + (T_2 \circ T_1)(\mathbf{v})$$
    2.  **Homogeneity:**
        $$(T_2 \circ T_1)(c\mathbf{u}) = T_2(T_1(c\mathbf{u})) = T_2(c T_1(\mathbf{u})) = c T_2(T_1(\mathbf{u})) = c (T_2 \circ T_1)(\mathbf{u})$$

#### The Standard Matrix Composition Rule ($[T_2 \circ T_1] = [T_2][T_1]$)
Because the composition is linear, it must have its own standard matrix. By substituting matrix products:
$$(T_2 \circ T_1)(\mathbf{x}) = T_2(T_1(\mathbf{x})) = [T_2]([T_1]\mathbf{x}) = ([T_2][T_1])\mathbf{x}$$

> ### <a id="theorem-composition-matrix"></a><mark>Theorem: Standard Matrix of a Composition</mark>
> The standard matrix of the composition $(T_2 \circ T_1)$ is the **matrix product** of the standard matrices of $T_2$ and $T_1$:
> $$[T_2 \circ T_1] = [T_2] [T_1]$$
> **CRITICAL ORDER WARNING:** In $(T_2 \circ T_1)$, $T_1$ acts FIRST and $T_2$ acts SECOND. In matrix multiplication, the first transformation matrix is on the **RIGHT** ($[T_2][T_1]\mathbf{x}$).

#### Worked Pipeline Example: Reflect, Then Rotate
> Find the standard matrix for the linear transformation $T: \mathbb{R}^2 \to \mathbb{R}^2$ that **first reflects** vectors across the $x$-axis, and **then rotates** the result counterclockwise by $90^\circ$.

*   **Step 1: Identify individual matrices:**
    *   First action ($T_1 = \text{Ref}_x$):
        $$[T_1] = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$
    *   Second action ($T_2 = R_{90^\circ}$):
        $$[T_2] = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$
*   **Step 2: Multiply in reverse order ($[T] = [T_2][T_1]$):**
    $$[T] = [T_2][T_1] = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} (0)(1) + (-1)(0) & (0)(0) + (-1)(-1) \\ (1)(1) + (0)(0) & (1)(0) + (0)(-1) \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$$
*   **Step 3: Geometric Interpretation:**
    The resulting matrix is $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, which we recognize immediately from our Gallery as the matrix for **reflection across the line $y = x$**!
    Reflecting across the $x$-axis followed by a $90^\circ$ counterclockwise rotation produces exactly a reflection across $y = x$.

---

<div style="page-break-before: always; break-before: page;"></div>

## 15. Inner Product Spaces, Orthogonality & Cauchy-Schwarz

In 2D and 3D space, we can visually measure a vector's **length** with a ruler and the **angle** between two vectors with a protractor. In this unit, we build those geometric concepts purely from algebra—first across $n$-dimensional space $\mathbb{R}^n$ (even $\mathbb{R}^{50}$ or $\mathbb{R}^{100}$), and then across *any* abstract vector space (polynomials, matrices, and continuous functions) using **four simple axioms**.

---

### 1. Dot Product, Vector Length & Algebraic Proofs in $\mathbb{R}^n$
> **Video Resources & Lecture Reference:**
> *   Definitions, Length & Worked Examples: [Khan Academy - Vector dot product and vector length](https://youtu.be/WNuIhXo39_k?si=-Doq0xcqKk64q5Wd)
> *   Component-by-Component Proofs: [Khan Academy - Proving vector dot product properties](https://youtu.be/rVQ3G9epCjw?si=3rRxT-EBvQX3Lg3m)
> *   Slides: Lecture 17.1 (Sajal Rana)

#### Definitions, Matrix Transpose Form & Length Relation
Let $A = \begin{bmatrix} A_1 \\ A_2 \\ \vdots \\ A_n \end{bmatrix}$ and $B = \begin{bmatrix} B_1 \\ B_2 \\ \vdots \\ B_n \end{bmatrix}$ be vectors in $\mathbb{R}^n$, and let $c \in \mathbb{R}$ be any scalar:

1.  **Vector Addition:** Add corresponding components:
    $$A + B = \begin{bmatrix} A_1 + B_1 \\ A_2 + B_2 \\ \vdots \\ A_n + B_n \end{bmatrix}$$
2.  **Scalar Multiplication:** Scale each component by $c$:
    $$cA = \begin{bmatrix} cA_1 \\ cA_2 \\ \vdots \\ cA_n \end{bmatrix}$$
3.  **Vector Dot Product (Euclidean Inner Product):** Multiply corresponding components and sum them up to produce a **single real scalar** (never a vector!):
    $$A \cdot B = A_1 B_1 + A_2 B_2 + \dots + A_n B_n \in \mathbb{R}$$
    *   **Matrix Transpose Representation (Lecture 17, Slide 8):** Viewing $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$ as $n \times 1$ column matrices, their dot product is identical to the $1 \times 1$ matrix product $\mathbf{v}^T \mathbf{u}$ (or $\mathbf{u}^T \mathbf{v}$):
        $$\langle \mathbf{u}, \mathbf{v} \rangle = \mathbf{u} \cdot \mathbf{v} = \mathbf{v}^T \mathbf{u} = \begin{bmatrix} v_1 & v_2 & \dots & v_n \end{bmatrix} \begin{bmatrix} u_1 \\ u_2 \\ \vdots \\ u_n \end{bmatrix} = u_1 v_1 + u_2 v_2 + \dots + u_n v_n$$
        *(This transpose trick $\mathbf{v}^T \mathbf{u}$ reappears constantly in orthogonal projections, Gram-Schmidt, and orthogonal matrices).*
4.  **Vector Length / Magnitude (Norm):** Generalizing the Pythagorean theorem to $n$ components:
    $$\|A\| = \sqrt{A_1^2 + A_2^2 + \dots + A_n^2}$$
5.  **The Golden Bridge Between Dot Product and Length:** Dotting a vector $A$ with itself gives:
    $$A \cdot A = A_1(A_1) + A_2(A_2) + \dots + A_n(A_n) = A_1^2 + A_2^2 + \dots + A_n^2$$
    Notice that this sum of squares is the *exact* expression inside the radical of $\|A\|$! Therefore:
    $$\|A\| = \sqrt{A \cdot A} \quad \Longleftrightarrow \quad \mathbf{\|A\|^2 = A \cdot A}$$

---

#### Worked Examples (Video #21)
*   **Dot Product Example 1 ($\mathbb{R}^2$):** Let $A = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$ and $B = \begin{bmatrix} 7 \\ 1 \end{bmatrix}$.
    $$A \cdot B = (2)(7) + (5)(1) = 14 + 5 = \mathbf{19}$$
*   **Dot Product Example 2 ($\mathbb{R}^3$):** Let $A = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$ and $B = \begin{bmatrix} -2 \\ 0 \\ 5 \end{bmatrix}$.
    $$A \cdot B = (1)(-2) + (2)(0) + (3)(5) = -2 + 0 + 15 = \mathbf{13}$$
*   **Vector Length Example ($\mathbb{R}^2$):** Let $B = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$ (2 units right, 5 units up).
    $$\|B\| = \sqrt{2^2 + 5^2} = \sqrt{4 + 25} = \mathbf{\sqrt{29}}$$

---

#### Component-by-Component Proofs of Dot Product Properties (Video #22)
> **Video Resource:** [Khan Academy - Proving vector dot product properties](https://youtu.be/rVQ3G9epCjw?si=3rRxT-EBvQX3Lg3m)

Why prove properties that look "obvious"? Because the dot product is a brand-new operation defined on *vectors*—we cannot assume real-number algebra applies to vectors until we drop down into components and use real-number axioms!

Let $\vec{v} = [v_1, v_2, \dots, v_n]^T$, $\vec{w} = [w_1, w_2, \dots, w_n]^T$, $\vec{x} = [x_1, x_2, \dots, x_n]^T \in \mathbb{R}^n$, and $c \in \mathbb{R}$.

1.  <mark style="background-color: lightgreen;">Proof</mark> **of Commutative Property ($\vec{v} \cdot \vec{w} = \vec{w} \cdot \vec{v}$):**
    *   Expand both sides by definition:
        $$\vec{v} \cdot \vec{w} = v_1 w_1 + v_2 w_2 + \dots + v_n w_n$$
        $$\vec{w} \cdot \vec{v} = w_1 v_1 + w_2 v_2 + \dots + w_n v_n$$
    *   Each term $v_i w_i$ is now ordinary multiplication of real scalars. By the **commutative property of real numbers** ($v_i w_i = w_i v_i$), every pair of matching terms is identical:
        $$\vec{v} \cdot \vec{w} = w_1 v_1 + w_2 v_2 + \dots + w_n v_n = \vec{w} \cdot \vec{v} \quad \blacksquare$$

2.  <mark style="background-color: lightgreen;">Proof</mark> **of Distributive Property ($(\vec{v} + \vec{w}) \cdot \vec{x} = \vec{v} \cdot \vec{x} + \vec{w} \cdot \vec{x}$):**
    *   **Left-Hand Side:** First add the vectors $\vec{v} + \vec{w} = [v_1 + w_1, \; v_2 + w_2, \; \dots, \; v_n + w_n]^T$, then dot with $\vec{x}$:
        $$(\vec{v} + \vec{w}) \cdot \vec{x} = (v_1 + w_1)x_1 + (v_2 + w_2)x_2 + \dots + (v_n + w_n)x_n$$
    *   **Right-Hand Side:** Compute the two scalar dot products separately and add them as real numbers:
        $$\vec{v} \cdot \vec{x} + \vec{w} \cdot \vec{x} = (v_1 x_1 + v_2 x_2 + \dots + v_n x_n) + (w_1 x_1 + w_2 x_2 + \dots + w_n x_n)$$
        $$= (v_1 x_1 + w_1 x_1) + (v_2 x_2 + w_2 x_2) + \dots + (v_n x_n + w_n x_n)$$
    *   Factoring $x_i$ out of each pair via the **distributive property of real numbers** gives $(v_1 + w_1)x_1 + \dots + (v_n + w_n)x_n$, matching the LHS! $\blacksquare$

3.  <mark style="background-color: lightgreen;">Proof</mark> **of Scalar Associativity ($(c\vec{v}) \cdot \vec{w} = c(\vec{v} \cdot \vec{w})$):**
    *   **Left-Hand Side:** Since $c\vec{v} = [cv_1, cv_2, \dots, cv_n]^T$, dotting with $\vec{w}$ yields:
        $$(c\vec{v}) \cdot \vec{w} = (cv_1)w_1 + (cv_2)w_2 + \dots + (cv_n)w_n = cv_1 w_1 + cv_2 w_2 + \dots + cv_n w_n$$
    *   **Right-Hand Side:** Multiply scalar $c$ across the real sum $\vec{v} \cdot \vec{w}$ using real distributivity:
        $$c(\vec{v} \cdot \vec{w}) = c(v_1 w_1 + v_2 w_2 + \dots + v_n w_n) = cv_1 w_1 + cv_2 w_2 + \dots + cv_n w_n$$
    *   Both sides match identically! *(By commutativity, this also equals $\vec{v} \cdot (c\vec{w})$).* $\blacksquare$

---

### 2. General Real Inner Product Spaces & The Four Axioms (Lecture 17)
> **Lecture Reference:** [`LA LEC 17.pdf`](../lectures/LA%20LEC%2017.pdf) (Sajal Rana — *Inner Product Spaces: Definition & Axioms*)

Notice that in $\mathbb{R}^n$, all geometric properties (length, distance, angle, orthogonality) actually flowed from just **four algebraic rules** of the dot product. Mathematicians turn those four rules into a general definition so we can measure "lengths" and "angles" in *any* real vector space $V$ (polynomials $P_n$, matrices $M_{m\times n}$, continuous functions $C[a,b]$)!

#### The Four Axioms, General Norm & General Distance

> ### <a id="definition-inner-product-axioms"></a><mark>Definition: Real Inner Product & Inner Product Space</mark>
> An **inner product** on a real vector space $V$ is a function that associates a real number $\langle \mathbf{u}, \mathbf{v} \rangle \in \mathbb{R}$ with each pair of vectors $\mathbf{u}, \mathbf{v} \in V$ in such a way that the following **four axioms** hold for all $\mathbf{u}, \mathbf{v}, \mathbf{w} \in V$ and all scalars $k \in \mathbb{R}$:
> 1.  **Symmetry:** $\langle \mathbf{u}, \mathbf{v} \rangle = \langle \mathbf{v}, \mathbf{u} \rangle$
> 2.  **Additivity:** $\langle \mathbf{u} + \mathbf{v}, \mathbf{w} \rangle = \langle \mathbf{u}, \mathbf{w} \rangle + \langle \mathbf{v}, \mathbf{w} \rangle$
> 3.  **Homogeneity:** $\langle k\mathbf{u}, \mathbf{v} \rangle = k\langle \mathbf{u}, \mathbf{v} \rangle$
> 4.  **Positivity (Positive-Definiteness):** $\langle \mathbf{v}, \mathbf{v} \rangle \ge 0$, and $\langle \mathbf{v}, \mathbf{v} \rangle = 0 \iff \mathbf{v} = \mathbf{0}$
>
> A real vector space $V$ equipped with an inner product is called a **real inner product space**.

Once an inner product $\langle \mathbf{u}, \mathbf{v} \rangle$ is defined on $V$, **norm (length)** and **distance** are automatically defined by it:
*   **Norm (Length) of $\mathbf{u} \in V$:**
    $$\|\mathbf{u}\| = \langle \mathbf{u}, \mathbf{u} \rangle^{1/2} = \sqrt{\langle \mathbf{u}, \mathbf{u} \rangle}$$
*   **Distance between $\mathbf{u}, \mathbf{v} \in V$:**
    $$d(\mathbf{u}, \mathbf{v}) = \|\mathbf{u} - \mathbf{v}\| = \langle \mathbf{u} - \mathbf{v}, \mathbf{u} - \mathbf{v} \rangle^{1/2}$$

> **EXAM TRAP WARNING (Lecture 17, Slide 15):** Never assume a candidate formula $\langle \mathbf{u}, \mathbf{v} \rangle$ is an inner product! Every single one of the 4 axioms must hold. The two most common failures on exams are **Symmetry** (e.g., $\langle \mathbf{u},\mathbf{v}\rangle = 2u_1v_1 + u_1v_2$) and **Positivity** (e.g., negative or zero weights like $\langle \mathbf{u},\mathbf{v}\rangle = u_1v_1 - u_2v_2$ or $\langle \mathbf{u},\mathbf{v}\rangle = u_1v_1 + 0\cdot u_2v_2$, where a nonzero vector gives $\langle \mathbf{v},\mathbf{v}\rangle \le 0$!).

---

#### Worked Proof 1: Continuous Functions $C[a,b]$ as an Inner Product Space
> **Problem (Lecture 17, Slides 9–11):** Let $f = f(x)$ and $g = g(x)$ be continuous functions in $C[a,b]$. Prove that:
> $$\langle f, g \rangle = \int_a^b f(x)g(x)\,dx$$
> defines a valid inner product on $C[a,b]$.

Let $f, g, s \in C[a,b]$ and let $k \in \mathbb{R}$ be any scalar. We verify all four axioms:
1.  **Symmetry:** Since real function values commute ($f(x)g(x) = g(x)f(x)$):
    $$\langle f, g \rangle = \int_a^b f(x)g(x)\,dx = \int_a^b g(x)f(x)\,dx = \langle g, f \rangle \quad \checkmark$$
2.  **Additivity:** Using linearity of the definite integral:
    $$\langle f + g, s \rangle = \int_a^b [f(x) + g(x)]s(x)\,dx = \int_a^b f(x)s(x)\,dx + \int_a^b g(x)s(x)\,dx = \langle f, s \rangle + \langle g, s \rangle \quad \checkmark$$
3.  **Homogeneity:** Factoring the constant $k$ out of the integral:
    $$\langle kf, g \rangle = \int_a^b k f(x)g(x)\,dx = k \int_a^b f(x)g(x)\,dx = k\langle f, g \rangle \quad \checkmark$$
4.  **Positivity (Boundedness Argument — Slide 11):**
    Since $f \in C[a,b]$ is continuous on the closed interval $[a,b]$, $f^2(x) = [f(x)]^2$ is also continuous on $[a,b]$ and is therefore non-negative and bounded ($0 \le f^2(x) \le M$, where $M = \max_{[a,b]} f^2$). Integrating across $[a,b]$:
    $$\int_a^b 0\,dx \le \int_a^b f^2(x)\,dx \le \int_a^b M\,dx \implies 0 \le \langle f, f \rangle \le M(b - a)$$
    Hence $\langle f, f \rangle = \int_a^b f^2(x)\,dx \ge 0$. Moreover, because $f^2(x) \ge 0$ is continuous on $[a,b]$, the area under $y = f^2(x)$ on $[a,b]$ is zero if and only if $f(x) = 0$ for every $x \in [a,b]$ (i.e., $f = \mathbf{0}$). $\checkmark$

**Conclusion:** All four axioms hold, so $\langle f, g \rangle = \int_a^b f(x)g(x)\,dx$ defines an inner product on $C[a,b]$ (with function norm $\|f\| = \sqrt{\int_a^b f^2(x)\,dx}$). $\blacksquare$

---

#### Worked Example 2: Weighted Euclidean Inner Products
For any **strictly positive weights** $w_1, w_2, \dots, w_n > 0$, the **weighted Euclidean inner product** on $\mathbb{R}^n$:
$$\langle \mathbf{u}, \mathbf{v} \rangle = w_1 u_1 v_1 + w_2 u_2 v_2 + \dots + w_n u_n v_n$$
satisfies all four inner-product axioms (strict positivity $w_i > 0$ is essential so Axiom 4 holds!).

*   **How Changing the Inner Product Changes Length & Distance (Lecture 17, Slide 12):**
    Take $\mathbf{u} = (1, 0)$ and $\mathbf{v} = (0, 1)$ in $\mathbb{R}^2$ (so $\mathbf{u} - \mathbf{v} = (1, -1)$):
    1.  **Ordinary Euclidean inner product ($\mathbf{u} \cdot \mathbf{v} = u_1v_1 + u_2v_2$):**
        $$\|\mathbf{u}\| = \sqrt{1^2 + 0^2} = \mathbf{1}, \qquad d(\mathbf{u}, \mathbf{v}) = \|\mathbf{u} - \mathbf{v}\| = \sqrt{1^2 + (-1)^2} = \mathbf{\sqrt{2}}$$
    2.  **Weighted Euclidean inner product ($\langle \mathbf{u}, \mathbf{v} \rangle = 3u_1v_1 + 2u_2v_2$):**
        $$\|\mathbf{u}\| = \big[3(1)(1) + 2(0)(0)\big]^{1/2} = \mathbf{\sqrt{3}}, \qquad d(\mathbf{u}, \mathbf{v}) = \big[3(1)(1) + 2(-1)(-1)\big]^{1/2} = \mathbf{\sqrt{5}}$$
    *(Same two vectors, different inner product $\implies$ completely different lengths and distances!).*

---

#### Worked Example 3: Inner Products Generated by an Invertible Matrix $A$
If $A$ is any **invertible** $n \times n$ matrix, the formula below defines a valid inner product on $\mathbb{R}^n$ called the **inner product generated by $A$** (Lecture 17, Slide 13):
$$\langle \mathbf{u}, \mathbf{v} \rangle = A\mathbf{u} \cdot A\mathbf{v} = (A\mathbf{v})^T (A\mathbf{u}) = \mathbf{v}^T A^T A \mathbf{u}$$
*(Why must $A$ be invertible? For Positivity Axiom 4: $\langle \mathbf{v}, \mathbf{v} \rangle = \|A\mathbf{v}\|^2 = 0 \iff A\mathbf{v} = \mathbf{0}$. This forces $\mathbf{v} = \mathbf{0}$ if and only if $\ker(A) = \{\mathbf{0}\}$, i.e., $A$ is invertible!).*

*   **Special Case 1 ($A = I$):** $\langle \mathbf{u}, \mathbf{v} \rangle = I\mathbf{u} \cdot I\mathbf{v} = \mathbf{u} \cdot \mathbf{v}$ (recovers the standard Euclidean inner product).
*   **Special Case 2 (Diagonal Square-Root Weights):** Every weighted Euclidean inner product $\langle \mathbf{u}, \mathbf{v} \rangle = w_1u_1v_1 + \dots + w_nu_nv_n$ is generated by:
    $$A = \begin{bmatrix} \sqrt{w_1} & 0 & \dots & 0 \\ 0 & \sqrt{w_2} & \dots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \dots & \sqrt{w_n} \end{bmatrix}$$
    For example, $\langle \mathbf{u}, \mathbf{v} \rangle = 3u_1v_1 + 2u_2v_2$ is generated by $A = \begin{bmatrix} \sqrt{3} & 0 \\ 0 & \sqrt{2} \end{bmatrix}$.

---

### 3. The Cauchy-Schwarz Inequality (Video #23 & Lecture 20)
> **Video Resource & Lecture Reference:**
> *   Algebraic Quadratic Proof: [Khan Academy - Proof of the Cauchy-Schwarz inequality](https://youtu.be/r2PogGDl8_U?si=_XeQg3GSEh1sH2zv)
> *   Orthogonal Decomposition Proof & Applications: [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slides 5–8, 11, 16)

> ### <a id="theorem-general-cauchy-schwarz"></a><mark>Theorem: The Cauchy-Schwarz Inequality</mark>
> For any two vectors $\mathbf{u}, \mathbf{v}$ in a real inner product space $V$ (or $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$ with the dot product):
> $$|\langle \mathbf{u}, \mathbf{v} \rangle| \le \|\mathbf{u}\| \|\mathbf{v}\| \qquad \Big(\text{in } \mathbb{R}^n: \; |\mathbf{x} \cdot \mathbf{y}| \le \|\mathbf{x}\| \|\mathbf{y}\|\Big)$$
> **Equality Condition:** $|\langle \mathbf{u}, \mathbf{v} \rangle| = \|\mathbf{u}\| \|\mathbf{v}\|$ holds **if and only if** one vector is a scalar multiple of the other (i.e., the two vectors are **collinear / linearly dependent**).

We present **both proofs**—Sal's pure quadratic optimization proof from Video #23 and Sajal Rana's geometric right-triangle decomposition proof from Lecture 20—since either can be used on an exam!

---

#### Proof Method 1: Quadratic Critical-Point Proof ($t = \frac{B}{2A}$) — Video #23
Let $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$ be nonzero vectors (if either is $\mathbf{0}$, both sides are $0$ and $0 \le 0$ holds trivially).

1.  **Construct a non-negative function of $t \in \mathbb{R}$:**
    Define $P(t) = \|t\mathbf{y} - \mathbf{x}\|^2$. Because the length of any real vector is $\ge 0$, $P(t) \ge 0$ for *every* real number $t \in \mathbb{R}$.
2.  **Expand using $\| \mathbf{v} \|^2 = \mathbf{v} \cdot \mathbf{v}$ and dot product distributivity/commutativity:**
    $$P(t) = (t\mathbf{y} - \mathbf{x}) \cdot (t\mathbf{y} - \mathbf{x}) = (t\mathbf{y}) \cdot (t\mathbf{y}) - \mathbf{x} \cdot (t\mathbf{y}) - (t\mathbf{y}) \cdot \mathbf{x} + (-\mathbf{x}) \cdot (-\mathbf{x})$$
    $$P(t) = (\mathbf{y} \cdot \mathbf{y})t^2 - 2(\mathbf{x} \cdot \mathbf{y})t + (\mathbf{x} \cdot \mathbf{x}) \ge 0$$
3.  **Substitute scalar constants:** Let $A = \mathbf{y} \cdot \mathbf{y} = \|\mathbf{y}\|^2$, $B = 2(\mathbf{x} \cdot \mathbf{y})$, and $C = \mathbf{x} \cdot \mathbf{x} = \|\mathbf{x}\|^2$. Then:
    $$P(t) = At^2 - Bt + C \ge 0 \quad \text{for all } t \in \mathbb{R}$$
4.  **Evaluate at the vertex $t = \frac{B}{2A}$:**
    Since $\mathbf{y} \neq \mathbf{0}$, $A = \|\mathbf{y}\|^2 > 0$ (strictly positive, so we never divide by zero!). Plugging $t = \frac{B}{2A}$ into $P(t) \ge 0$:
    $$A\left(\frac{B^2}{4A^2}\right) - B\left(\frac{B}{2A}\right) + C \ge 0 \implies \frac{B^2}{4A} - \frac{2B^2}{4A} + C \ge 0 \implies -\frac{B^2}{4A} + C \ge 0 \implies C \ge \frac{B^2}{4A}$$
    Multiply both sides by $4A$ (since $A > 0$, the inequality sign does **not** flip!):
    $$4AC \ge B^2$$
5.  **Back-substitute $A, B, C$ and simplify:**
    $$4\|\mathbf{y}\|^2 \|\mathbf{x}\|^2 \ge \big(2(\mathbf{x} \cdot \mathbf{y})\big)^2 = 4(\mathbf{x} \cdot \mathbf{y})^2$$
    Divide both sides by $4$ and take the principal (non-negative) square root—remembering $\sqrt{(\mathbf{x}\cdot\mathbf{y})^2} = |\mathbf{x}\cdot\mathbf{y}|$ in case $\mathbf{x}\cdot\mathbf{y} < 0$:
    $$\|\mathbf{y}\| \|\mathbf{x}\| \ge |\mathbf{x} \cdot \mathbf{y}| \quad \Longleftrightarrow \quad \mathbf{|\mathbf{x} \cdot \mathbf{y}| \le \|\mathbf{x}\| \|\mathbf{y}\|} \quad \blacksquare$$
6.  **Verifying the Equality Condition ($\mathbf{x} = c\mathbf{y}$):**
    *   *Forward:* If $\mathbf{x} = c\mathbf{y}$, then:
        $$|\mathbf{x} \cdot \mathbf{y}| = |(c\mathbf{y}) \cdot \mathbf{y}| = |c(\mathbf{y} \cdot \mathbf{y})| = |c| \|\mathbf{y}\|^2 = \big(|c|\|\mathbf{y}\|\big)\|\mathbf{y}\| = \|c\mathbf{y}\| \|\mathbf{y}\| = \|\mathbf{x}\| \|\mathbf{y}\|$$
    *   *Converse:* Equality $4AC = B^2$ means $P\left(\frac{B}{2A}\right) = \left\|\frac{B}{2A}\mathbf{y} - \mathbf{x}\right\|^2 = 0 \implies \mathbf{x} = \left(\frac{B}{2A}\right)\mathbf{y}$, so $\mathbf{x}$ is a scalar multiple of $\mathbf{y}$!

---

#### Proof Method 2: Orthogonal Decomposition & Pythagorean Proof — Lecture 20
This proof from **Lecture 20 (Slides 5–8)** works in **any general inner product space $V$** in just three lines!

1.  **Trivial Case ($\mathbf{v} = \mathbf{0}$):** Both $|\langle \mathbf{u}, \mathbf{0} \rangle| = 0$ and $\|\mathbf{u}\|\|\mathbf{0}\| = 0$, so equality holds trivially.
2.  **Orthogonal Decomposition ($\mathbf{v} \neq \mathbf{0}$):** Split $\mathbf{u}$ into its projection along $\mathbf{v}$ plus a piece $\mathbf{w}$ orthogonal to $\mathbf{v}$:
    $$\mathbf{u} = \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{v}\|^2}\mathbf{v} + \mathbf{w}, \qquad \text{where } \mathbf{w} = \mathbf{u} - \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{v}\|^2}\mathbf{v} \text{ is orthogonal to } \mathbf{v} \; (\langle \mathbf{w}, \mathbf{v} \rangle = 0)$$
3.  **Apply the Pythagorean Theorem:** Because the two pieces are orthogonal, $\|\mathbf{a} + \mathbf{w}\|^2 = \|\mathbf{a}\|^2 + \|\mathbf{w}\|^2$:
    $$\|\mathbf{u}\|^2 = \left\|\frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{v}\|^2}\mathbf{v}\right\|^2 + \|\mathbf{w}\|^2 = \frac{|\langle \mathbf{u}, \mathbf{v} \rangle|^2}{\|\mathbf{v}\|^4}\|\mathbf{v}\|^2 + \|\mathbf{w}\|^2 = \frac{|\langle \mathbf{u}, \mathbf{v} \rangle|^2}{\|\mathbf{v}\|^2} + \|\mathbf{w}\|^2 \ge \frac{|\langle \mathbf{u}, \mathbf{v} \rangle|^2}{\|\mathbf{v}\|^2}$$
    *(since $\|\mathbf{w}\|^2 \ge 0$).*
4.  **Multiply by $\|\mathbf{v}\|^2$ and take square roots:**
    $$\|\mathbf{u}\|^2 \|\mathbf{v}\|^2 \ge |\langle \mathbf{u}, \mathbf{v} \rangle|^2 \implies \mathbf{|\langle \mathbf{u}, \mathbf{v} \rangle| \le \|\mathbf{u}\| \|\mathbf{v}\|} \quad \blacksquare$$
    *   **Equality Condition:** The single $\ge$ step turns into $=$ precisely when $\|\mathbf{w}\|^2 = 0 \iff \mathbf{w} = \mathbf{0} \iff \mathbf{u} = \left(\frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{v}\|^2}\right)\mathbf{v}$ ($\mathbf{u}$ is a scalar multiple of $\mathbf{v}$!).

---

#### <a id="classic-exam-proof-on-c01"></a>Classic Exam Proof on $C[0,1]$: $\left(\int_0^1 f(x)\,dx\right)^2 \le \int_0^1 f(x)^2\,dx$
> **Problem (Lecture 20, Slide 16):** Using the inner product $\langle f, g \rangle = \int_0^1 f(x)g(x)\,dx$ on $C[0,1]$, use Cauchy-Schwarz to prove:
> $$\left(\int_0^1 f(x)\,dx\right)^2 \le \int_0^1 f(x)^2\,dx$$

<mark style="background-color: lightgreen;">Proof:</mark>
1.  Apply Cauchy-Schwarz ($|\langle f, g \rangle| \le \|f\| \|g\| \iff \langle f, g \rangle^2 \le \|f\|^2 \|g\|^2$) to $f(x)$ and the constant function **$g(x) = 1$**:
2.  Compute each piece on $[0, 1]$:
    $$\langle f, 1 \rangle = \int_0^1 f(x) \cdot 1\,dx = \int_0^1 f(x)\,dx, \qquad \|f\|^2 = \int_0^1 f(x)^2\,dx, \qquad \|1\|^2 = \int_0^1 1^2\,dx = 1$$
3.  Substitute directly into $\langle f, 1 \rangle^2 \le \|f\|^2 \|1\|^2$:
    $$\left(\int_0^1 f(x)\,dx\right)^2 \le \left(\int_0^1 f(x)^2\,dx\right)(1) = \int_0^1 f(x)^2\,dx \quad \blacksquare$$
    *(Note: If the interval were $[a, b]$ instead of $[0, 1]$, $\|1\|^2 = \int_a^b 1\,dx = b - a$, giving $\left(\int_a^b f(x)\,dx\right)^2 \le (b - a)\int_a^b f(x)^2\,dx$!).*

---

#### Real-World Applications of Cauchy-Schwarz
Dividing $|\langle \mathbf{u}, \mathbf{v} \rangle| \le \|\mathbf{u}\| \|\mathbf{v}\|$ by $\|\mathbf{u}\| \|\mathbf{v}\|$ guarantees the universal alignment bound (Lecture 20, Slide 11):
$$-1 \le \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\| \|\mathbf{v}\|} \le 1$$
1.  **Radar & Sonar (Matched Filters):** A receiver correlates an incoming echo with a stored template via $\langle \text{signal}, \text{template} \rangle$. By the Cauchy-Schwarz equality condition, correlation peaks *precisely* when $\text{signal} = k \cdot \text{template}$!
2.  **AI, Search & Recommendation (Cosine Similarity):** Large language models embed words/documents as vectors in high-dimensional spaces like $\mathbb{R}^{1536}$. Cosine similarity $\cos\theta = \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\|\|\mathbf{v}\|}$ is guaranteed to stay inside $[-1, 1]$ solely because of Cauchy-Schwarz.
3.  **Statistics (Pearson Correlation Coefficient $r$):** After mean-centering two datasets, their sample correlation $r$ is literally $\frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\|\|\mathbf{v}\|}$—which is why $-1 \le r \le 1$ always holds!

---

### 4. The Vector Triangle Inequality & Strict Equality Condition (Video #24)
> **Video Resource:** [Khan Academy - Vector triangle inequality](https://youtu.be/PsNidCBr5II?si=iDyCWrdQcX7mPF0G)

> ### <a id="theorem-vector-triangle-inequality"></a><mark>Theorem: The Vector Triangle Inequality</mark>
> For any vectors $\mathbf{x}, \mathbf{y}$ in $\mathbb{R}^n$ (or any inner product space $V$):
> $$\|\mathbf{x} + \mathbf{y}\| \le \|\mathbf{x}\| + \|\mathbf{y}\|$$
> **Strict Equality Condition (Nonzero Vectors):** $\|\mathbf{x} + \mathbf{y}\| = \|\mathbf{x}\| + \|\mathbf{y}\|$ holds **if and only if** $\mathbf{x} = c\mathbf{y}$ for a **strictly positive scalar $c > 0$** (collinear and pointing in the *exact same* direction).

<mark style="background-color: lightgreen;">Step-by-Step Proof (Video #24):</mark>
1.  **Start with the squared length using $\|\mathbf{v}\|^2 = \mathbf{v} \cdot \mathbf{v}$:**
    $$\|\mathbf{x} + \mathbf{y}\|^2 = (\mathbf{x} + \mathbf{y}) \cdot (\mathbf{x} + \mathbf{y})$$
2.  **Distribute twice and simplify via commutativity ($\mathbf{x} \cdot \mathbf{y} = \mathbf{y} \cdot \mathbf{x}$):**
    $$= \mathbf{x} \cdot (\mathbf{x} + \mathbf{y}) + \mathbf{y} \cdot (\mathbf{x} + \mathbf{y}) = \mathbf{x} \cdot \mathbf{x} + \mathbf{x} \cdot \mathbf{y} + \mathbf{y} \cdot \mathbf{x} + \mathbf{y} \cdot \mathbf{y}$$
    $$= \|\mathbf{x}\|^2 + 2(\mathbf{x} \cdot \mathbf{y}) + \|\mathbf{y}\|^2$$
3.  **Apply the Absolute Value + Cauchy-Schwarz Chain:**
    Notice that $\mathbf{x} \cdot \mathbf{y}$ has **no absolute value bars** yet (it could be negative!). Since any real scalar satisfies $\mathbf{x} \cdot \mathbf{y} \le |\mathbf{x} \cdot \mathbf{y}|$, and Cauchy-Schwarz gives $|\mathbf{x} \cdot \mathbf{y}| \le \|\mathbf{x}\| \|\mathbf{y}\|$:
    $$\mathbf{x} \cdot \mathbf{y} \;\stackrel{(1)}{\le}\; |\mathbf{x} \cdot \mathbf{y}| \;\stackrel{(2)}{\le}\; \|\mathbf{x}\| \|\mathbf{y}\|$$
    Replacing $\mathbf{x} \cdot \mathbf{y}$ with $\|\mathbf{x}\| \|\mathbf{y}\|$ in our expansion:
    $$\|\mathbf{x} + \mathbf{y}\|^2 \le \|\mathbf{x}\|^2 + 2\|\mathbf{x}\| \|\mathbf{y}\| + \|\mathbf{y}\|^2$$
4.  **Factor the perfect binomial square and take the principal square root:**
    $$\|\mathbf{x} + \mathbf{y}\|^2 \le \big(\|\mathbf{x}\| + \|\mathbf{y}\|\big)^2 \implies \mathbf{\|\mathbf{x} + \mathbf{y}\| \le \|\mathbf{x}\| + \|\mathbf{y}\|} \quad \blacksquare$$

> **CRITICAL EXAM SUBTLETY — Why Equality Requires $c > 0$ (and NOT just $c \neq 0$!):**
> Look at the two inequalities in Step 3: $\mathbf{x} \cdot \mathbf{y} \stackrel{(1)}{\le} |\mathbf{x} \cdot \mathbf{y}| \stackrel{(2)}{\le} \|\mathbf{x}\| \|\mathbf{y}\|$.
> *   Inequality **(2)** (Cauchy-Schwarz) becomes an equality whenever $\mathbf{x} = c\mathbf{y}$ for *any* nonzero $c$ (positive or negative).
> *   However, Inequality **(1)** ($\mathbf{x} \cdot \mathbf{y} = |\mathbf{x} \cdot \mathbf{y}|$) ONLY holds when $\mathbf{x} \cdot \mathbf{y} \ge 0$! Substituting $\mathbf{x} = c\mathbf{y}$ gives $\mathbf{x} \cdot \mathbf{y} = c\|\mathbf{y}\|^2$, which is positive **if and only if $c > 0$**.
> *   *Geometric intuition:* If $c > 0$, $\mathbf{x}$ and $\mathbf{y}$ point in the **same direction**, flattening the triangle into a straight line of total length $\|\mathbf{x}\| + \|\mathbf{y}\|$. If $c < 0$, $\mathbf{y}$ folds *backwards* against $\mathbf{x}$, making $\|\mathbf{x} + \mathbf{y}\| = \big|\|\mathbf{x}\| - \|\mathbf{y}\|\big| < \|\mathbf{x}\| + \|\mathbf{y}\|$.

---

### 5. Defining Angles & Orthogonal vs. Perpendicular (Video #25, Lecture 18 & Lecture 20)
> **Video Resource & Lecture References:**
> *   Triangle Construction, Law of Cosines & Perpendicular vs. Orthogonal: [Khan Academy - Defining the angle between vectors](https://youtu.be/5AWob_z74Ks?si=GcuaKrSUrWc4Mp3P)
> *   Orthogonality in Function Spaces: [`LA LEC 18.pdf`](../lectures/LA%20LEC%2018.pdf) (Slides 4–6)
> *   Angles in Abstract Inner Product Spaces: [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slides 8–10)

How do we define the angle $\theta$ between two vectors $\vec{A}, \vec{B} \in \mathbb{R}^{100}$ where we cannot visualize arrows—or between two polynomials or two matrices?

---

#### Part I: Validating the Planar Triangle Construction in $\mathbb{R}^n$
Let $\vec{A}, \vec{B} \in \mathbb{R}^n$ be nonzero vectors. Imagine forming a standard 2D Euclidean triangle whose three scalar side lengths are $\|\vec{A}\|$, $\|\vec{B}\|$, and $\|\vec{A} - \vec{B}\|$.

Before we can define $\theta$ as the interior angle of that planar triangle, we must prove **such a triangle can always be drawn**—meaning no single side length can ever exceed the sum of the other two! Using the Vector Triangle Inequality ($\|\mathbf{u} + \mathbf{v}\| \le \|\mathbf{u}\| + \|\mathbf{v}\|$):
1.  **Side $\|\vec{A}\|$:** Write $\vec{A} = \vec{B} + (\vec{A} - \vec{B})$:
    $$\|\vec{A}\| = \|\vec{B} + (\vec{A} - \vec{B})\| \le \|\vec{B}\| + \|\vec{A} - \vec{B}\| \quad \checkmark$$
2.  **Side $\|\vec{B}\|$:** Write $\vec{B} = \vec{A} + (\vec{B} - \vec{A})$ and note $\|\vec{B} - \vec{A}\| = \|(-1)(\vec{A} - \vec{B})\| = \|\vec{A} - \vec{B}\|$:
    $$\|\vec{B}\| = \|\vec{A} + (\vec{B} - \vec{A})\| \le \|\vec{A}\| + \|\vec{B} - \vec{A}\| = \|\vec{A}\| + \|\vec{A} - \vec{B}\| \quad \checkmark$$
3.  **Side $\|\vec{A} - \vec{B}\|$:** Write $\vec{A} - \vec{B} = \vec{A} + (-\vec{B})$ and note $\|-\vec{B}\| = \|\vec{B}\|$:
    $$\|\vec{A} - \vec{B}\| = \|\vec{A} + (-\vec{B})\| \le \|\vec{A}\| + \|-\vec{B}\| = \|\vec{A}\| + \|\vec{B}\| \quad \checkmark$$

Because none of the three sides can ever exceed the sum of the other two, a valid planar triangle with sides $\|\vec{A}\|$, $\|\vec{B}\|$, and $\|\vec{A} - \vec{B}\|$ **always exists** in every $\mathbb{R}^n$!

---

#### Part II: Deriving the Angle Formula via the Law of Cosines
In a planar triangle with sides $a = \|\vec{A}\|$, $b = \|\vec{B}\|$, and opposite side $c = \|\vec{A} - \vec{B}\|$, the **Law of Cosines** ($c^2 = a^2 + b^2 - 2ab\cos\theta$) states:
$$\|\vec{A} - \vec{B}\|^2 = \|\vec{A}\|^2 + \|\vec{B}\|^2 - 2\|\vec{A}\| \|\vec{B}\| \cos\theta$$

1.  **Expand the Left-Hand Side using the dot product ($\|\mathbf{v}\|^2 = \mathbf{v} \cdot \mathbf{v}$):**
    $$\|\vec{A} - \vec{B}\|^2 = (\vec{A} - \vec{B}) \cdot (\vec{A} - \vec{B}) = \vec{A} \cdot \vec{A} - \vec{A} \cdot \vec{B} - \vec{B} \cdot \vec{A} + \vec{B} \cdot \vec{B} = \|\vec{A}\|^2 - 2(\vec{A} \cdot \vec{B}) + \|\vec{B}\|^2$$
2.  **Equate the Dot-Product Expansion to the Law of Cosines:**
    $$\|\vec{A}\|^2 - 2(\vec{A} \cdot \vec{B}) + \|\vec{B}\|^2 = \|\vec{A}\|^2 + \|\vec{B}\|^2 - 2\|\vec{A}\| \|\vec{B}\| \cos\theta$$
3.  **Cancel $\|\vec{A}\|^2$ and $\|\vec{B}\|^2$ from both sides, then divide by $-2$:**
    $$\mathbf{\vec{A} \cdot \vec{B} = \|\vec{A}\| \|\vec{B}\| \cos\theta} \quad \Longleftrightarrow \quad \mathbf{\cos\theta = \frac{\vec{A} \cdot \vec{B}}{\|\vec{A}\| \|\vec{B}\|}}$$

*   **Collinear Boundary Cases (Flattened Triangles — Video #25 & Lecture 20, Slide 9):**
    *   If $\vec{A} = c\vec{B}$ with **$c > 0$** (same direction): $\cos\theta = 1 \implies \mathbf{\theta = 0^\circ}$.
    *   If $\vec{A} = c\vec{B}$ with **$c < 0$** (opposite directions): $\cos\theta = -1 \implies \mathbf{\theta = 180^\circ}$.

---

#### Part III: Angles in General Inner Product Spaces (Polynomials, Matrices & Functions)
In a general inner product space $V$ (where there are no arrows to draw!), **Lecture 20 (Slides 8–10)** flips the logic: the formula itself **becomes the definition** of the angle $\theta \in [0, \pi]$ between any two nonzero vectors $\mathbf{u}, \mathbf{v} \in V$:

> ### <a id="theorem-angle-between-vectors"></a><mark>Definition: Angle in Any Inner Product Space</mark>
> For any two nonzero vectors $\mathbf{u}, \mathbf{v}$ in a real inner product space $V$:
> $$\cos\theta = \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\| \|\mathbf{v}\|} \quad \Longrightarrow \quad \theta = \arccos\!\left(\frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\| \|\mathbf{v}\|}\right)$$
> *(Why is $\arccos$ always valid? Because the Cauchy-Schwarz Inequality guarantees $-1 \le \frac{\langle \mathbf{u}, \mathbf{v} \rangle}{\|\mathbf{u}\| \|\mathbf{v}\|} \le 1$!).*

##### Worked Angle Examples Across Abstract Spaces (Lecture 20, Slide 10)
1.  **Polynomials on $[-1, 1]$ with $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$:**
    *   **Between $1$ and $x$:** $\langle 1, x \rangle = \int_{-1}^1 x\,dx = 0$ (odd function on symmetric interval) $\implies \cos\theta = 0 \implies \mathbf{\theta = 90^\circ}$ (**orthogonal!**).
    *   **Between $1$ and $x^2$:**
        $$\langle 1, x^2 \rangle = \int_{-1}^1 x^2\,dx = \frac{2}{3}, \qquad \|1\|^2 = \int_{-1}^1 1\,dx = 2, \qquad \|x^2\|^2 = \int_{-1}^1 x^4\,dx = \frac{2}{5}$$
        $$\cos\theta = \frac{2/3}{\sqrt{2 \cdot (2/5)}} = \frac{2/3}{2/\sqrt{5}} = \frac{\sqrt{5}}{3} \approx 0.745 \implies \mathbf{\theta \approx 41.8^\circ}$$
    *   *Interval dependence:* On $[1, 2]$ instead of $[-1, 1]$, $1$ and $x^2$ have $\cos\theta = \frac{7/3}{\sqrt{31/5}} \approx 0.937 \implies \mathbf{\theta \approx 20.4^\circ}$! The angle depends on which inner product you choose.
2.  **Matrices in $M_{2\times 2}$ with Frobenius Inner Product $\langle A, B \rangle = \text{tr}(A^T B)$ *(multiply matching entries and sum)*:**
    *   Take $I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$:
        $$\langle I, B \rangle = 1(1) + 0(1) + 0(1) + 1(1) = 2, \qquad \|I\| = \sqrt{1^2 + 1^2} = \sqrt{2}, \qquad \|B\| = \sqrt{1+1+1+1} = 2$$
        $$\cos\theta = \frac{2}{\sqrt{2} \cdot 2} = \frac{1}{\sqrt{2}} \implies \mathbf{\theta = 45^\circ}$$
    *   Take $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: $\langle A, B \rangle = 0 \implies \mathbf{\theta = 90^\circ}$.
3.  **Trigonometric Functions on $[0, 2\pi]$ with $\langle f, g \rangle = \int_0^{2\pi} f(x)g(x)\,dx$:**
    *   $\langle \sin x, \cos x \rangle = \int_0^{2\pi} \sin x \cos x\,dx = 0$ (positive and negative lobes cancel) $\implies \mathbf{\theta = 90^\circ}$ (*the seed of Fourier series!*).

---

#### Part IV: Orthogonal vs. Perpendicular & Preview of Orthonormal Vectors
In everyday geometry, people treat "perpendicular" and "orthogonal" as synonyms. In Linear Algebra, **they are NOT identical**—and professors love testing both distinctions!

| Term | Exact Mathematical Requirement | Zero Vector $\mathbf{0}$ Allowed? | Abstract / Non-Dot-Product Spaces? |
| :--- | :--- | :---: | :---: |
| **Perpendicular** | Geometric angle $\theta = 90^\circ$ in Euclidean space ($\vec{A} \cdot \vec{B} = 0$ **AND** $\vec{A} \neq \mathbf{0}, \vec{B} \neq \mathbf{0}$) | **NO!** ($\cos\theta = \frac{0}{0}$ is undefined for $\mathbf{0}$) | **NO!** (Functions/polynomials aren't geometric arrows) |
| **Orthogonal** | Purely algebraic condition: **$\langle \mathbf{u}, \mathbf{v} \rangle = 0$** | **YES!** ($\mathbf{0}$ is orthogonal to *every* vector, even itself!) | **YES!** (Applies in *every* inner product space $V$) |

*   **Takeaway 1 (Video #25 — Zero Vector Rule in $\mathbb{R}^n$):**
    *   All perpendicular vectors are orthogonal ($\theta = 90^\circ \implies \vec{A}\cdot\vec{B} = 0$).
    *   However, $\vec{A}\cdot\vec{B} = 0$ only implies **perpendicular** if **both $\vec{A} \neq \mathbf{0}$ and $\vec{B} \neq \mathbf{0}$**. Because $\mathbf{0} \cdot \vec{v} = 0$ for every $\vec{v}$, the **zero vector $\mathbf{0}$ is orthogonal to everything (including $\mathbf{0}$ itself), yet perpendicular to nothing!**
*   **Takeaway 2 (Lecture 18, Slides 4–6 — Orthogonal & Orthonormal Vectors in General Spaces):**
    *   In any inner product space $V$, $\mathbf{u}$ and $\mathbf{v}$ are **orthogonal** if $\langle \mathbf{u}, \mathbf{v} \rangle = 0$.
    *   If, in addition, each vector has **unit norm** ($\|\mathbf{u}\| = \|\mathbf{v}\| = 1$), they are called **orthonormal vectors**.
    *   **Worked Example on $C[-1, 1]$ (Lecture 18, Slide 5):** Using $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$, take:
        $$f(x) = \frac{1}{\sqrt{2}}, \qquad g(x) = \sqrt{\frac{3}{2}}\,x$$
        1.  *Orthogonality:* $\langle f, g \rangle = \int_{-1}^1 \frac{1}{\sqrt{2}}\sqrt{\frac{3}{2}}\,x\,dx = \frac{\sqrt{3}}{2}\int_{-1}^1 x\,dx = 0 \implies f, g$ are **orthogonal** (though not "perpendicular", since they are functions!).
        2.  *Unit Norms:*
            $$\|f\|^2 = \int_{-1}^1 \frac{1}{2}\,dx = 1 \implies \|f\| = 1, \qquad \|g\|^2 = \int_{-1}^1 \frac{3}{2}x^2\,dx = \frac{3}{2}\left[\frac{x^3}{3}\right]_{-1}^1 = 1 \implies \|g\| = 1$$
        Because $\langle f, g \rangle = 0$ **and** $\|f\| = \|g\| = 1$, $f$ and $g$ are both **orthogonal and orthonormal** on $[-1, 1]$!

---

### 6. Orthonormal Sets, Orthonormal Bases & Linear Independence (Video #125 & Lecture 20)
> **Video Resource & Lecture Reference:**
> *   [Khan Academy - Introduction to orthonormal bases](https://youtu.be/7BFx8pt2aTQ?si=uFZMdoeVuACWe5sD)
> *   Slides: [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slides 3–4, Anton & Rorres Theorem 6.3.3)

#### Orthonormal Sets, Kronecker Form & Worked Example (Video #125)
A set of vectors $B = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k\}$ in an inner product space $V$ is called an **orthonormal set** if:
1.  **Orthogonality:** Every pair of distinct vectors is orthogonal: $\langle \mathbf{v}_i, \mathbf{v}_j \rangle = 0$ for all $i \neq j$.
2.  **Normalization:** Every vector has unit length (norm $1$): $\|\mathbf{v}_i\| = 1 \iff \langle \mathbf{v}_i, \mathbf{v}_i \rangle = 1$ for all $i = 1, \dots, k$.

Written compactly using Kronecker delta notation:
$$\langle \mathbf{v}_i, \mathbf{v}_j \rangle = \begin{cases} 1 & \text{if } i = j \\ 0 & \text{if } i \neq j \end{cases}$$
If $B$ is an orthonormal set **and** spans $V$ ($V = \text{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$), then $B$ is an **orthonormal basis** for $V$.

*   **Worked Example (Video #125):** Test whether $B = \{\mathbf{v}_1, \mathbf{v}_2\}$ in $\mathbb{R}^3$ is an orthonormal set:
    $$\mathbf{v}_1 = \begin{bmatrix} 1/3 \\ 2/3 \\ 2/3 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} 2/3 \\ 1/3 \\ -2/3 \end{bmatrix}$$
    *   *Check Lengths (Normalization):*
        $$\|\mathbf{v}_1\|^2 = \left(\frac{1}{3}\right)^2 + \left(\frac{2}{3}\right)^2 + \left(\frac{2}{3}\right)^2 = \frac{1}{9} + \frac{4}{9} + \frac{4}{9} = \frac{9}{9} = 1 \implies \|\mathbf{v}_1\| = 1 \quad \checkmark$$
        $$\|\mathbf{v}_2\|^2 = \left(\frac{2}{3}\right)^2 + \left(\frac{1}{3}\right)^2 + \left(-\frac{2}{3}\right)^2 = \frac{4}{9} + \frac{1}{9} + \frac{4}{9} = \frac{9}{9} = 1 \implies \|\mathbf{v}_2\| = 1 \quad \checkmark$$
    *   *Check Orthogonality:*
        $$\mathbf{v}_1 \cdot \mathbf{v}_2 = \left(\frac{1}{3}\right)\left(\frac{2}{3}\right) + \left(\frac{2}{3}\right)\left(\frac{1}{3}\right) + \left(\frac{2}{3}\right)\left(-\frac{2}{3}\right) = \frac{2}{9} + \frac{2}{9} - \frac{4}{9} = 0 \quad \checkmark$$
    *   *Conclusion:* $B$ is an **orthonormal set** (and an orthonormal basis for the 2D plane $V = \text{span}(\mathbf{v}_1, \mathbf{v}_2)$).

---

#### Theorem 6.3.3: Orthogonal Nonzero Sets Are Linearly Independent
> ### <a id="theorem-6-3-3"></a><mark>Theorem 6.3.3 (Orthogonal Sets Are Linearly Independent)</mark>
> If $S = \{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n\}$ is an **orthogonal set of nonzero vectors** in a real inner product space $V$, then **$S$ is linearly independent**.
> *(Normalization is NOT required for linear independence—orthogonal + nonzero is already enough!)*

*   **Why This Matters for Gram-Schmidt:** It guarantees Gram-Schmidt never "fails" when fed a basis—since the generated vectors $\mathbf{v}_i$ are orthogonal and nonzero, they are automatically linearly independent (no separate RREF check needed!).

<mark style="background-color: lightgreen;">Proof 1 (Direct Inner-Product Proof — Lecture 20, Slide 4):</mark>
1.  Suppose $k_1\mathbf{v}_1 + k_2\mathbf{v}_2 + \dots + k_n\mathbf{v}_n = \mathbf{0}$.
2.  Fix any index $i$ ($1 \le i \le n$) and take the inner product of both sides with $\mathbf{v}_i$:
    $$k_1\langle \mathbf{v}_1, \mathbf{v}_i \rangle + k_2\langle \mathbf{v}_2, \mathbf{v}_i \rangle + \dots + k_i\langle \mathbf{v}_i, \mathbf{v}_i \rangle + \dots + k_n\langle \mathbf{v}_n, \mathbf{v}_i \rangle = \langle \mathbf{0}, \mathbf{v}_i \rangle = 0$$
3.  Since $S$ is orthogonal, $\langle \mathbf{v}_j, \mathbf{v}_i \rangle = 0$ for all $j \neq i$, so every cross term vanishes:
    $$k_i\langle \mathbf{v}_i, \mathbf{v}_i \rangle = 0$$
4.  Since $\mathbf{v}_i \neq \mathbf{0}$, $\langle \mathbf{v}_i, \mathbf{v}_i \rangle = \|\mathbf{v}_i\|^2 > 0$, forcing $k_i = 0$. Since $i$ was arbitrary, $k_1 = k_2 = \dots = k_n = 0$, so $S$ is linearly independent. $\blacksquare$

<mark style="background-color: lightgreen;">Proof 2 (Contradiction for Orthonormal Sets — Video #125):</mark>
Assume an orthonormal set $B = \{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ is linearly dependent, so some $\mathbf{v}_i = c\mathbf{v}_j$ ($i \neq j, \; c \neq 0$). Substituting into $\mathbf{v}_i \cdot \mathbf{v}_j = 0$:
$$0 = (c\mathbf{v}_j) \cdot \mathbf{v}_j = c(\mathbf{v}_j \cdot \mathbf{v}_j) = c\|\mathbf{v}_j\|^2 = c(1) = c \implies c = 0$$
Contradiction (since $c \neq 0$)! Therefore $B$ is linearly independent. $\blacksquare$

---

### 7. Coordinates with Respect to an Orthonormal Basis (Video #126, Lectures 19–20)
> **Video Resource & Lecture References:**
> *   [Khan Academy - Coordinates with respect to orthonormal bases](https://youtu.be/SWbis2zWIvo?si=o-09WfnAMsozvxoE)
> *   Slides: [`LA LEC 19.pdf`](../lectures/LA%20LEC%2019.pdf) (Slide 10) & [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slide 15)

Why go through the work of building an orthonormal basis? Because finding coordinates in a skewed basis requires solving an $n \times n$ linear system (and changing one coefficient shifts the others), whereas in an orthonormal basis **every coordinate is a single independent inner product**!

> ### <a id="theorem-orthonormal-coordinates"></a><mark>Theorem: Coordinates in an Orthonormal Basis</mark>
> If $B = \{\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_k\}$ is an **orthonormal basis** for an inner product space $V$, then every vector $\mathbf{x} \in V$ can be written as:
> $$\mathbf{x} = c_1\mathbf{e}_1 + c_2\mathbf{e}_2 + \dots + c_k\mathbf{e}_k, \qquad \text{where } \mathbf{c_i = \langle \mathbf{x}, \mathbf{e}_i \rangle}$$
> In coordinate-vector notation:
> $$[\mathbf{x}]_B = \begin{bmatrix} \langle \mathbf{x}, \mathbf{e}_1 \rangle \\ \langle \mathbf{x}, \mathbf{e}_2 \rangle \\ \vdots \\ \langle \mathbf{x}, \mathbf{e}_k \rangle \end{bmatrix}$$

#### Derivation & Worked Examples (Video #126 & Lecture 20)
*   **Quick Proof:** Take the inner product of $\mathbf{x} = c_1\mathbf{e}_1 + \dots + c_i\mathbf{e}_i + \dots + c_k\mathbf{e}_k$ with $\mathbf{e}_i$:
    $$\langle \mathbf{x}, \mathbf{e}_i \rangle = c_1\underbrace{\langle \mathbf{e}_1, \mathbf{e}_i \rangle}_{0} + \dots + c_i\underbrace{\langle \mathbf{e}_i, \mathbf{e}_i \rangle}_{1} + \dots + c_k\underbrace{\langle \mathbf{e}_k, \mathbf{e}_i \rangle}_{0} = c_i \quad \blacksquare$$
*   **Worked Example 1 (Video #126 — $\mathbb{R}^2$):** Let $B = \{\mathbf{v}_1, \mathbf{v}_2\}$ with $\mathbf{v}_1 = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}$ and $\mathbf{v}_2 = \begin{bmatrix} -4/5 \\ 3/5 \end{bmatrix}$.
    *   *Verify orthonormal:* $\|\mathbf{v}_1\|^2 = \frac{9}{25} + \frac{16}{25} = 1$, $\|\mathbf{v}_2\|^2 = \frac{16}{25} + \frac{9}{25} = 1$, and $\mathbf{v}_1 \cdot \mathbf{v}_2 = -\frac{12}{25} + \frac{12}{25} = 0$.
    *   *Find $[\mathbf{x}]_B$ for $\mathbf{x} = \begin{bmatrix} 9 \\ -2 \end{bmatrix}$ without solving a $2\times 2$ system:*
        $$c_1 = \mathbf{v}_1 \cdot \mathbf{x} = \frac{3}{5}(9) + \frac{4}{5}(-2) = \frac{27}{5} - \frac{8}{5} = \frac{19}{5}, \qquad c_2 = \mathbf{v}_2 \cdot \mathbf{x} = -\frac{4}{5}(9) + \frac{3}{5}(-2) = -\frac{36}{5} - \frac{6}{5} = -\frac{42}{5}$$
        $$[\mathbf{x}]_B = \begin{bmatrix} 19/5 \\ -42/5 \end{bmatrix}$$
*   **Worked Example 2 (Lecture 20, Slide 15 — $\mathbb{R}^3$):** Given orthonormal basis $\mathbf{e}_1 = \left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0\right)$, $\mathbf{e}_2 = \left(-\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0\right)$, $\mathbf{e}_3 = (0, 0, 1)$, express $\mathbf{w} = (5, -2, 3)$:
    $$c_1 = \langle \mathbf{w}, \mathbf{e}_1 \rangle = \frac{5 - 2}{\sqrt{2}} = \frac{3}{\sqrt{2}}, \qquad c_2 = \langle \mathbf{w}, \mathbf{e}_2 \rangle = \frac{-5 - 2}{\sqrt{2}} = -\frac{7}{\sqrt{2}}, \qquad c_3 = \langle \mathbf{w}, \mathbf{e}_3 \rangle = 3$$
    $$\mathbf{w} = \frac{3}{\sqrt{2}}\mathbf{e}_1 - \frac{7}{\sqrt{2}}\mathbf{e}_2 + 3\mathbf{e}_3$$

---

### 8. Projections & The Gram-Schmidt Process (Lectures 18–20)
> **Lecture References:** [`LA LEC 18.pdf`](../lectures/LA%20LEC%2018.pdf) (Slides 7–13), [`LA LEC 19.pdf`](../lectures/LA%20LEC%2019.pdf) (Slides 6–24), [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slide 17)

#### Deriving the Projection Formula ($\mathbf{v}_2$ and $\mathbf{v}_3$)
Goal: Given **any basis** $\{\mathbf{u}_1, \mathbf{u}_2, \dots, \mathbf{u}_n\}$ of an inner product space $V$, strip out the overlapping components step-by-step to produce an **orthogonal basis** $\{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n\}$, then normalize each vector $\mathbf{e}_i = \frac{\mathbf{v}_i}{\|\mathbf{v}_i\|}$ to get an **orthonormal basis**.

1.  **Step 1 ($\mathbf{v}_1$):** Keep the first vector as our anchor: $\mathbf{v}_1 = \mathbf{u}_1$.
2.  **Step 2 ($\mathbf{v}_2$, Orthogonal to $\mathbf{v}_1$ — Lecture 18, Slide 9):**
    Write $\mathbf{u}_2 = k\mathbf{v}_1 + \mathbf{v}_2$, where $k\mathbf{v}_1$ is the projection along $\mathbf{v}_1$ and $\mathbf{v}_2 = \mathbf{u}_2 - k\mathbf{v}_1$ is orthogonal to $\mathbf{v}_1$. Taking the inner product with $\mathbf{v}_1$:
    $$0 = \langle \mathbf{v}_2, \mathbf{v}_1 \rangle = \langle \mathbf{u}_2, \mathbf{v}_1 \rangle - k\langle \mathbf{v}_1, \mathbf{v}_1 \rangle \implies k = \frac{\langle \mathbf{u}_2, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}$$
    $$\therefore \; \mathbf{v}_2 = \mathbf{u}_2 - \frac{\langle \mathbf{u}_2, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}\mathbf{v}_1$$
3.  **Step 3 ($\mathbf{v}_3$, Orthogonal to both $\mathbf{v}_1$ and $\mathbf{v}_2$ — Lecture 18, Slides 10–11):**
    Write $\mathbf{u}_3 = k_1\mathbf{v}_1 + k_2\mathbf{v}_2 + \mathbf{v}_3$, where $k_1\mathbf{v}_1 + k_2\mathbf{v}_2$ lies in the plane $W = \text{span}(\mathbf{v}_1, \mathbf{v}_2)$ and $\mathbf{v}_3 = \mathbf{u}_3 - k_1\mathbf{v}_1 - k_2\mathbf{v}_2$ is orthogonal to both $\mathbf{v}_1$ and $\mathbf{v}_2$.
    *   Take $\langle \mathbf{v}_3, \mathbf{v}_1 \rangle = 0$ (using $\langle \mathbf{v}_2, \mathbf{v}_1 \rangle = 0$): $k_1 = \frac{\langle \mathbf{u}_3, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}$.
    *   Take $\langle \mathbf{v}_3, \mathbf{v}_2 \rangle = 0$ (using $\langle \mathbf{v}_1, \mathbf{v}_2 \rangle = 0$): $k_2 = \frac{\langle \mathbf{u}_3, \mathbf{v}_2 \rangle}{\|\mathbf{v}_2\|^2}$.
    $$\therefore \; \mathbf{v}_3 = \mathbf{u}_3 - \frac{\langle \mathbf{u}_3, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}\mathbf{v}_1 - \frac{\langle \mathbf{u}_3, \mathbf{v}_2 \rangle}{\|\mathbf{v}_2\|^2}\mathbf{v}_2$$

---

#### The Full Gram-Schmidt Algorithm & Watch-Outs
> ### <a id="theorem-gram-schmidt"></a><mark>Theorem: The Gram-Schmidt Orthogonalization Process</mark>
> Let $V$ be a real inner product space with basis $\{\mathbf{u}_1, \mathbf{u}_2, \dots, \mathbf{u}_n\}$. An **orthogonal basis** $\{\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n\}$ is constructed recursively by:
> $$\mathbf{v}_1 = \mathbf{u}_1$$
> $$\mathbf{v}_2 = \mathbf{u}_2 - \frac{\langle \mathbf{u}_2, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}\mathbf{v}_1$$
> $$\mathbf{v}_3 = \mathbf{u}_3 - \frac{\langle \mathbf{u}_3, \mathbf{v}_1 \rangle}{\|\mathbf{v}_1\|^2}\mathbf{v}_1 - \frac{\langle \mathbf{u}_3, \mathbf{v}_2 \rangle}{\|\mathbf{v}_2\|^2}\mathbf{v}_2$$
> $$\mathbf{v}_k = \mathbf{u}_k - \sum_{j=1}^{k-1} \frac{\langle \mathbf{u}_k, \mathbf{v}_j \rangle}{\|\mathbf{v}_j\|^2}\mathbf{v}_j$$
> **Normalization Step:** To obtain an **orthonormal basis**, divide each $\mathbf{v}_i$ by its norm:
> $$\mathbf{e}_i = \frac{\mathbf{v}_i}{\|\mathbf{v}_i\|}, \qquad i = 1, 2, \dots, n$$

*   **Common Exam Mistake (Lecture 18, Slide 16):** Each $\mathbf{v}_k$ must subtract projections onto **every** earlier $\mathbf{v}_1, \dots, \mathbf{v}_{k-1}$ (using $\mathbf{v}_j$, NOT $\mathbf{u}_j$!)—skipping a term ruins orthogonality.
*   **Dependent Inputs Signal (Lecture 20, Slide 17):** If you feed a *linearly dependent* set into Gram-Schmidt, it produces a **zero vector** partway through (at the redundant vector).

---

#### Worked Example 1: Polynomial Space $P_2$ on $[-1, 1]$ (Legendre Polynomials)
> **Problem (Lecture 19, Slides 4–9):** Let $P_2$ have $\langle p, q \rangle = \int_{-1}^1 p(x)q(x)\,dx$. Apply Gram-Schmidt to $S = \{1, x, x^2\}$ ($\mathbf{u}_1 = 1, \; \mathbf{u}_2 = x, \; \mathbf{u}_3 = x^2$) to find an orthonormal basis.

*   **Step 1 ($\mathbf{v}_1$):**
    $$\mathbf{v}_1 = \mathbf{u}_1 = 1, \qquad \|\mathbf{v}_1\| = \left(\int_{-1}^1 1\,dx\right)^{1/2} = \sqrt{2} \quad (\|\mathbf{v}_1\|^2 = 2)$$
*   **Step 2 ($\mathbf{v}_2$):** Note $\langle x, 1 \rangle = \int_{-1}^1 x\,dx = 0$ *(odd function on symmetric interval $[-1, 1]$ vanishes!)*:
    $$\mathbf{v}_2 = x - \frac{0}{2}(1) = x, \qquad \|\mathbf{v}_2\| = \left(\int_{-1}^1 x^2\,dx\right)^{1/2} = \sqrt{\frac{2}{3}} \quad \left(\|\mathbf{v}_2\|^2 = \frac{2}{3}\right)$$
*   **Step 3 ($\mathbf{v}_3$):**
    $$\langle \mathbf{u}_3, \mathbf{v}_1 \rangle = \int_{-1}^1 x^2\,dx = \left[\frac{x^3}{3}\right]_{-1}^1 = \frac{2}{3}, \qquad \langle \mathbf{u}_3, \mathbf{v}_2 \rangle = \int_{-1}^1 x^3\,dx = 0 \; (\text{odd!})$$
    $$\mathbf{v}_3 = x^2 - \frac{2/3}{2}(1) - 0 = x^2 - \frac{1}{3}, \qquad \|\mathbf{v}_3\| = \left[\int_{-1}^1 \left(x^2 - \frac{1}{3}\right)^2 dx\right]^{1/2} = \sqrt{\frac{8}{45}} = \frac{2\sqrt{2}}{3\sqrt{5}}$$
*   **Normalize to Orthonormal Basis (Rescaled Legendre Polynomials):**
    $$\left\{\frac{\mathbf{v}_1}{\|\mathbf{v}_1\|}, \; \frac{\mathbf{v}_2}{\|\mathbf{v}_2\|}, \; \frac{\mathbf{v}_3}{\|\mathbf{v}_3\|}\right\} = \mathbf{\left\{\frac{1}{\sqrt{2}}, \quad \sqrt{\frac{3}{2}}\,x, \quad \frac{\sqrt{5}}{2\sqrt{2}}(3x^2 - 1)\right\}}$$

---

#### Worked Example 2: Euclidean $\mathbb{R}^3$ & Instant Coordinate Extraction
> **Problem (Lecture 19, Slides 13–18):** Apply Gram-Schmidt to $\mathbf{u}_1 = (1, 1, 0)$, $\mathbf{u}_2 = (1, 0, 1)$, $\mathbf{u}_3 = (0, 1, 1)$ in $\mathbb{R}^3$, normalize, and express $\mathbf{w} = (3, 1, 2)$ in the resulting orthonormal basis.

*   **Step 1:** $\mathbf{v}_1 = (1, 1, 0)$, $\|\mathbf{v}_1\|^2 = 1^2 + 1^2 + 0^2 = 2$.
*   **Step 2:** $\langle \mathbf{u}_2, \mathbf{v}_1 \rangle = 1(1) + 0(1) + 1(0) = 1$:
    $$\mathbf{v}_2 = (1, 0, 1) - \frac{1}{2}(1, 1, 0) = \left(\frac{1}{2}, -\frac{1}{2}, 1\right), \qquad \|\mathbf{v}_2\|^2 = \frac{1}{4} + \frac{1}{4} + 1 = \frac{3}{2}$$
*   **Step 3:** $\langle \mathbf{u}_3, \mathbf{v}_1 \rangle = 0(1) + 1(1) + 1(0) = 1$, and $\langle \mathbf{u}_3, \mathbf{v}_2 \rangle = 0(\frac{1}{2}) + 1(-\frac{1}{2}) + 1(1) = \frac{1}{2}$:
    $$\mathbf{v}_3 = (0, 1, 1) - \frac{1}{2}(1, 1, 0) - \frac{1/2}{3/2}\left(\frac{1}{2}, -\frac{1}{2}, 1\right) = \left(-\frac{1}{2}, \frac{1}{2}, 1\right) - \frac{1}{3}\left(\frac{1}{2}, -\frac{1}{2}, 1\right) = \left(-\frac{2}{3}, \frac{2}{3}, \frac{2}{3}\right)$$
    $$\|\mathbf{v}_3\|^2 = \frac{4}{9} + \frac{4}{9} + \frac{4}{9} = \frac{12}{9} = \frac{4}{3} \implies \|\mathbf{v}_3\| = \frac{2}{\sqrt{3}}$$
*   **Normalize:**
    $$\mathbf{e}_1 = \frac{1}{\sqrt{2}}(1, 1, 0), \qquad \mathbf{e}_2 = \frac{1}{\sqrt{6}}(1, -1, 2), \qquad \mathbf{e}_3 = \frac{1}{\sqrt{3}}(-1, 1, 1)$$
*   **Instant Coordinates for $\mathbf{w} = (3, 1, 2)$:**
    $$c_1 = \langle \mathbf{w}, \mathbf{e}_1 \rangle = \frac{3 + 1 + 0}{\sqrt{2}} = 2\sqrt{2}, \quad c_2 = \langle \mathbf{w}, \mathbf{e}_2 \rangle = \frac{3 - 1 + 4}{\sqrt{6}} = \sqrt{6}, \quad c_3 = \langle \mathbf{w}, \mathbf{e}_3 \rangle = \frac{-3 + 1 + 2}{\sqrt{3}} = 0$$
    $$\therefore \; \mathbf{w} = 2\sqrt{2}\,\mathbf{e}_1 + \sqrt{6}\,\mathbf{e}_2 + 0\,\mathbf{e}_3$$

---

#### Worked Example 3: Function Space $P_1$ on Asymmetric Interval $[0, 1]$
> **Problem (Lecture 19, Slides 19–23):** Orthonormalize $S = \{1, x\}$ in $P_1$ with $\langle p, q \rangle = \int_0^1 p(x)q(x)\,dx$.

*   **Step 1:** $\mathbf{v}_1 = 1$, $\|\mathbf{v}_1\|^2 = \int_0^1 1\,dx = 1 \implies \mathbf{e}_1 = 1$.
*   **Step 2:** $\langle \mathbf{u}_2, \mathbf{v}_1 \rangle = \int_0^1 x\,dx = \frac{1}{2} \implies \mathbf{v}_2 = x - \frac{1/2}{1}(1) = x - \frac{1}{2}$.
*   **Step 3 (Normalize $\mathbf{v}_2$):**
    $$\|\mathbf{v}_2\|^2 = \int_0^1 \left(x - \frac{1}{2}\right)^2 dx = \int_0^1 \left(x^2 - x + \frac{1}{4}\right)dx = \frac{1}{3} - \frac{1}{2} + \frac{1}{4} = \frac{1}{12} \implies \|\mathbf{v}_2\| = \frac{1}{2\sqrt{3}}$$
    $$\mathbf{e}_2 = \frac{x - 1/2}{1/(2\sqrt{3})} = 2\sqrt{3}\left(x - \frac{1}{2}\right) = \sqrt{3}(2x - 1)$$
    **Orthonormal Basis (Shifted Legendre Polynomials):** $\{1, \; \sqrt{3}(2x - 1)\}$.

---

### 9. Orthogonal Matrices & Real-World Applications (Lectures 20–21)
> **Lecture References:** [`LA LEC 20.pdf`](../lectures/LA%20LEC%2020.pdf) (Slides 12–13) & [`LA LEC 21.pdf`](../lectures/LA%20LEC%2021.pdf) (Slide 5)

An $n \times n$ matrix $Q$ whose columns form an **orthonormal basis** of $\mathbb{R}^n$ is called an **orthogonal matrix**, and satisfies:
$$Q^T Q = I \quad \Longleftrightarrow \quad \mathbf{Q^{-1} = Q^T}$$
*   **Key Properties:**
    1.  **Free Inversion:** Inverting $Q$ costs zero row reduction—just take its transpose $Q^T$!
    2.  **Preserves Lengths & Angles:** $\langle Q\mathbf{x}, Q\mathbf{y} \rangle = (Q\mathbf{x})^T(Q\mathbf{y}) = \mathbf{x}^T Q^T Q \mathbf{y} = \mathbf{x}^T \mathbf{y} = \langle \mathbf{x}, \mathbf{y} \rangle$ (pure rotation/reflection, no stretching/shearing).
    3.  **Determinant is $\pm 1$ (Lecture 21, Slide 5):** Since $Q^{-1} = Q^T$, $\frac{1}{\det(Q)} = \det(Q^T) = \det(Q) \implies [\det(Q)]^2 = 1 \implies \det(Q) = \pm 1$ ($\det(Q) = +1$ is a *proper orthogonal* / rotation matrix).
*   **Real-World Uses (Lecture 20, Slide 13):** **$QR$ Factorization ($A = QR$)** via Gram-Schmidt solves least-squares regression stably; **OFDM (Wi-Fi/5G)** & **JPEG/MP3** use orthogonal frequency/cosine bases; **Game Engines** run Gram-Schmidt to snap drifted 3D rotation matrices back to $90^\circ$.

---

<div style="page-break-before: always; break-before: page;"></div>

## 16. Vocabulary Glossary
Here is a master list of all the terminology introduced in this document:

*   **Linear Equation:** An equation where all variables are to the first power, and there are no products of variables or special functions.
*   **System of Linear Equations:** A set of multiple linear equations evaluated together.
*   **Consistent System:** A system that has at least one valid solution.
*   **Inconsistent System:** A system that has absolutely no valid solutions.
*   **Homogeneous System:** A system where all equations equal exactly zero ($A\mathbf{x}=\mathbf{0}$).
*   **Trivial Solution:** The guaranteed, effortless solution $\mathbf{x}=\mathbf{0}$ for any homogeneous system $A\mathbf{x}=\mathbf{0}$. Forms a 0D subspace if it is the only solution.
*   **Non-Trivial Solution:** Any non-zero vector $\mathbf{x} \neq \mathbf{0}$ that satisfies $A\mathbf{x}=\mathbf{0}$. Requires free variables and generates higher-dimensional subspaces (1D lines, 2D planes, etc.) through the origin.
*   **Matrix:** A rectangular array of numbers.
*   **Order of a Matrix:** The size of the matrix, read as Rows $\times$ Columns.
*   **Zero (Null) Matrix ($O$):** A matrix where every single entry is $0$.
*   **Diagonal Matrix:** A square matrix where every entry *off* the main diagonal is zero.
*   **Identity Matrix ($I$):** A diagonal matrix populated entirely with $1$s on the main diagonal. Acts as the number "1" for matrices.
*   **Transpose ($A^T$):** The operation of flipping a matrix's rows and columns over its main diagonal.
*   **Symmetric Matrix:** A square matrix that perfectly equals its own transpose ($A = A^T$).
*   **Skew-Symmetric Matrix:** A square matrix that equals the negative of its own transpose ($A = -A^T$). The main diagonal must be all zeros.
*   **Invertible (Nonsingular) Matrix:** A square matrix $A$ that possesses a valid inverse matrix $A^{-1}$, meaning $AA^{-1} = I$.
*   **Singular Matrix:** A square matrix that does not have an inverse.
*   **Elementary Row Operations (EROs):** The three legal moves used to solve systems (Scaling a row, Swapping rows, or Adding a multiple of one row to another).
*   **Elementary Matrix:** A matrix generated by applying exactly one ERO to the Identity matrix.
*   **Row-Echelon Form (REF):** A stair-step matrix format where leading entries are $1$, zeros are below the leading $1$s, and rows of all zeros are at the bottom.
*   **Reduced Row-Echelon Form (RREF):** The strictest matrix format. It meets all REF criteria, PLUS every leading $1$ is the *only* non-zero number in its entire column.
*   **Pivot (Leading 1):** The first non-zero number in a row of an REF or RREF matrix.
*   **Free Variable:** A variable in a system whose corresponding matrix column does *not* contain a pivot.
*   **Parametric Form:** The final format of equations where leading variables are defined in terms of free variables.
*   **Linear Combination:** A vector obtained by multiplying a collection of vectors by scalar constants and adding the results ($c_1 \mathbf{v}_1 + \dots + c_k \mathbf{v}_k$).
*   **Span ($\text{span}(S)$):** The set of all possible linear combinations that can be generated by a set of vectors $S$. The span of any subset is guaranteed to be a subspace.
*   **Spanning Set:** A set of vectors $S$ whose linear combinations completely cover the vector space $V$ ($\text{span}(S) = V$).
*   **Linearly Independent (LI):** A set of vectors where the vector equation $c_1 \mathbf{v}_1 + \dots + c_k \mathbf{v}_k = \mathbf{0}$ has *only* the trivial solution ($c_1 = \dots = c_k = 0$). Every vector contributes a brand-new dimension with zero redundancy.
*   **Linearly Dependent (LD):** A set of vectors where at least one vector can be expressed as a linear combination of the others (at least one non-zero scalar solves $c_1 \mathbf{v}_1 + \dots + c_k \mathbf{v}_k = \mathbf{0}$).
*   **Collinear Vectors:** Vectors that lie along the exact same 1D line through the origin (multiples of each other). For exactly 2 vectors, collinearity is identical to linear dependence.
*   **Coplanar Vectors:** Vectors that lie in the exact same 2D plane through the origin. Three vectors in $\mathbb{R}^3$ are linearly dependent if and only if they are coplanar.
*   **Basis:** A set of vectors that is both linearly independent (zero redundancy) and spans the subspace ($\text{span}(B) = V$). It serves as a minimal spanning set and defines a unique coordinate system for every vector in that subspace.
*   **Standard Basis:** The canonical basis for $\mathbb{R}^n$ consisting of standard unit vectors $\mathbf{e}_1, \dots, \mathbf{e}_n$ (such as $\hat{i} = \begin{bmatrix}1\\0\end{bmatrix}$ and $\hat{j} = \begin{bmatrix}0\\1\end{bmatrix}$ in $\mathbb{R}^2$).
*   **Null Space (Kernel):** The set of all vectors $\mathbf{x} \in \mathbb{R}^n$ that satisfy the homogeneous matrix equation $A\mathbf{x} = \mathbf{0}$. It is always a valid subspace of $\mathbb{R}^n$.
*   **Nullity:** The dimension of the null space ($\dim(\text{Null}(A))$), which is strictly equal to the number of free variables in $\text{RREF}(A)$.
*   **Column Space ($\text{Col}(A)$ or Range):** The subspace of $\mathbb{R}^m$ formed by the span of the column vectors of an $m \times n$ matrix $A$, representing all possible output vectors $A\mathbf{x}$.
*   **Rank ($\text{rank}(A)$):** The dimension of the column space of $A$ ($\dim(\text{Col}(A))$), which is strictly equal to the number of pivot columns in $\text{RREF}(A)$.
*   **Rank-Nullity Theorem (Dimension Theorem):** The fundamental conservation law stating that for any $m \times n$ matrix $A$, $\text{Rank}(A) + \text{Nullity}(A) = n$ (Pivot columns + Free columns = Total columns).
*   **Transformation (Mapping):** A function that operates on vectors ($T: \mathbb{R}^n \to \mathbb{R}^m$), actively moving, stretching, rotating, or projecting vectors from an input space to an output space.
*   **Domain:** The set of all valid input vectors for a transformation ($\mathbb{R}^n$).
*   **Codomain:** The target universe of all potential output vectors for a transformation ($\mathbb{R}^m$).
*   **Range (Image of $T$):** The actual subset of the codomain consisting of all vectors that are mapped to by at least one input vector: $\text{Range}(T) \subseteq \text{Codomain}$.
*   **Linear Transformation:** A transformation $T: \mathbb{R}^n \to \mathbb{R}^m$ that strictly preserves vector addition ($T(\mathbf{u}+\mathbf{v}) = T(\mathbf{u})+T(\mathbf{v})$) and scalar multiplication ($T(c\mathbf{u}) = cT(\mathbf{u})$).
*   **Superposition Principle:** The combined linearity test stating that $T(c_1\mathbf{v}_1 + c_2\mathbf{v}_2) = c_1T(\mathbf{v}_1) + c_2T(\mathbf{v}_2)$. Linearity preserves all linear combinations.
*   **Standard Matrix ($[T]$):** The unique $m \times n$ matrix representing a linear transformation $T: \mathbb{R}^n \to \mathbb{R}^m$, constructed by setting its columns to the images of the standard basis vectors: $[T] = \begin{bmatrix} T(\mathbf{e}_1) & \dots & T(\mathbf{e}_n) \end{bmatrix}$.
*   **Kernel ($\ker(T)$):** The set of all domain vectors mapped to $\mathbf{0}$ by $T$: $\ker(T) = \{\mathbf{v} \in V \mid T(\mathbf{v}) = \mathbf{0}\}$. It is a subspace of the domain $V$.
*   **One-to-One (Injective):** A transformation where distinct inputs always map to distinct outputs ($T(\mathbf{u}) = T(\mathbf{v}) \implies \mathbf{u} = \mathbf{v}$). Holds if and only if $\ker(T) = \{\mathbf{0}\}$ (pivot in every column).
*   **Onto (Surjective):** A transformation whose range covers the entire codomain ($\text{range}(T) = W$). Holds if and only if there is a pivot in every row.
*   **Isomorphism (Invertible Transformation):** A linear transformation that is both one-to-one and onto (bijective), allowing a unique inverse transformation $T^{-1}$ to reverse the mapping.
*   **Composition of Transformations ($T_2 \circ T_1$):** Applying $T_1$ first, then $T_2$ to the output: $(T_2 \circ T_1)(\mathbf{x}) = T_2(T_1(\mathbf{x}))$. Its standard matrix is the product $[T_2][T_1]$ in reverse order.
*   **Inner Product ($\langle \mathbf{u}, \mathbf{v} \rangle$):** A generalized scalar product on a real vector space $V$ satisfying symmetry, additivity, homogeneity, and positivity ($\langle \mathbf{v}, \mathbf{v} \rangle \ge 0$, $= 0 \iff \mathbf{v} = \mathbf{0}$).
*   **Real Inner Product Space:** Any real vector space $V$ equipped with a valid inner product (e.g., $\mathbb{R}^n$ with the dot product, or $C[a,b]$ with $\int_a^b f(x)g(x)\,dx$).
*   **Weighted Euclidean Inner Product:** An inner product on $\mathbb{R}^n$ of the form $\langle \mathbf{u}, \mathbf{v} \rangle = w_1u_1v_1 + \dots + w_nu_nv_n$ with strictly positive weights $w_i > 0$, generated by $A = \text{diag}(\sqrt{w_1}, \dots, \sqrt{w_n})$.
*   **Norm / Length ($\|\mathbf{u}\|$):** The generalized magnitude of a vector in an inner product space, defined as $\|\mathbf{u}\| = \langle \mathbf{u}, \mathbf{u} \rangle^{1/2}$.
*   **Cauchy-Schwarz Inequality:** The universal bound $|\langle \mathbf{u}, \mathbf{v} \rangle| \le \|\mathbf{u}\| \|\mathbf{v}\|$ in any inner product space, with equality if and only if one vector is a scalar multiple of the other.
*   **Triangle Inequality:** The bound $\|\mathbf{x} + \mathbf{y}\| \le \|\mathbf{x}\| + \|\mathbf{y}\|$, with strict equality (for nonzero vectors) if and only if $\mathbf{x} = c\mathbf{y}$ for $c > 0$.
*   **Perpendicular Vectors:** Two **nonzero** Euclidean vectors whose geometric angle is $\theta = 90^\circ$ (undefined for the zero vector $\mathbf{0}$).
*   **Orthogonal Vectors:** Any two vectors in an inner product space satisfying $\langle \mathbf{u}, \mathbf{v} \rangle = 0$ (includes $\mathbf{0}$, which is orthogonal to every vector, and applies to functions/polynomials/matrices).
*   **Orthonormal Vectors:** Vectors in an inner product space that are mutually orthogonal ($\langle \mathbf{u}, \mathbf{v} \rangle = 0$) AND normalized to unit length ($\|\mathbf{u}\| = \|\mathbf{v}\| = 1$).
*   **Orthonormal Basis:** An orthonormal set of vectors that spans a subspace $V$, allowing instant coordinate extraction via $c_i = \langle \mathbf{x}, \mathbf{e}_i \rangle$.
*   **Gram-Schmidt Process:** The recursive algorithm that converts any basis $\{\mathbf{u}_1, \dots, \mathbf{u}_n\}$ into an orthogonal basis $\{\mathbf{v}_1, \dots, \mathbf{v}_n\}$ by subtracting each vector's projections onto all previous $\mathbf{v}_j$, then normalizing to $\{\mathbf{e}_1, \dots, \mathbf{e}_n\}$.
*   **Orthogonal Matrix ($Q$):** A square matrix whose columns form an orthonormal basis of $\mathbb{R}^n$, satisfying $Q^T Q = I$ (so $Q^{-1} = Q^T$) and $\det(Q) = \pm 1$.


