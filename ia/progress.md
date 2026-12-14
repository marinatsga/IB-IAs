# IA progress: Euler angles, gimbal lock and quaternions

**RQ:** Why does describing a rotation with Euler angles cause gimbal lock, and how does representing it with an axis and an angle, using quaternions, avoid it?

**Student:** Marina · IB Math AA HL · Teacher: Mr Jake
**Deadline:** all maths finished by 14 Dec (essay writing comes later)
**Hard rules:** no matrices anywhere in the IA · AA HL tools only (complex numbers, vectors, trig identities, proof) plus quaternions · technology checks results, it never replaces a proof · `u` = unit rotation axis (never `k`)

## Notation (keep consistent everywhere)
- Hamilton quaternions: i² = j² = k² = ijk = −1
- q = w + v, where w is real (the scalar part) and v = v₁i + v₂j + v₃k is pure (the vector part)
- Product: (a, x)(b, y) = (ab − x·y, ay + bx + x×y)
- Conjugate q̄ = w − v; for a unit quaternion q⁻¹ = q̄
- Rotation quaternion: q = cos(θ/2) + sin(θ/2)u, where u is a unit vector and θ is the rotation angle
- Euler angles: α about z, β about y, γ about x; q = q_z q_y q_x (x is applied first)
- Write cross products in **component form**, not as a 3×3 determinant (because of the no-matrices rule)

**Full step list:** see `ia/workbook.md`. Every task is broken into numbered sub-steps there, tagged [MUST], [SHOULD] or [OPTIONAL].

## Task tracker
Status: `not started` · `in progress` · `done` · `stuck` · `needs revisit` (a twin problem is still to be solved)

| # | Task | Planned | Status | Date | What I can now explain |
|---|------|---------|--------|------|------------------------|
| 0 | Recap: why multiplying by e^(iθ) rotates by θ; what i, j, k mean in quaternions | Dec 6 | done (small fixes owed) | Dec 7 | Can show that multiplying √3 + i by i keeps the modulus (2), adds 90° to the argument, and gives a perpendicular arrow |
| 1 | Multiplication table of i, j, k | Dec 6 | not started | | |
| 2 | Non-commutativity: (1+i)(1+j) vs (1+j)(1+i) | Dec 6 | not started | | |
| 3 | xy = −(x·y) + x×y for pure quaternions | Dec 6 | not started | | |
| 4 | Conjugate, norm, inverse | Dec 6 | not started | | |
| 5 | q_z q_y at β = 90° | Dec 6–7 | not started | | |
| 6 | Full product q_z q_y q_x, compound angles | Dec 7 | not started | | |
| 7 | Interpretation: (30°,30°) vs (0°,0°); β = −90° | Dec 7 | not started | | |
| 8 | One-page outline for Mr Jake (Marina writes it) | Dec 7 | not started | | |
| 9 | Derive Rodrigues' formula | Dec 8 | not started | | |
| 10 | Sanity checks of Rodrigues | Dec 8 | not started | | |
| 11 | q v q̄ = Rodrigues | Dec 9 | not started | | |
| 12 | Why θ/2; q and −q; θ = 2π | Dec 9 | not started | | |
| 13 | Numerical example: rotate i by 90° about z | Dec 9 | not started | | |
| 14 | Code verification (ia/*.py) | Dec 10 | not started | | |
| 15 | Blender demo and screenshots | Dec 11 | not started | | |
| 16 | Insight: five bullet points answering the RQ | Dec 12 | not started | | |
| 17 | Full audit from a blank page | Dec 12 | not started | | |
| ext | Slerp vs Euler interpolation (cut first) | if time | not started | | |

## Self-assessment (Dec 6)
- Complex numbers (rotation by e^(iθ)): not remembered, so Task 0 was added
- Cross product from components: 4/5 · proof of cos(A − B): 5/5 · dot product: 3–4/5, so recap it in Task 3

## Needs revisit (twin problems still to do)
- Task 0: twin solved. Still owed: rewrite line (c3) with tan⁻¹ and a quadrant correction (tan⁻¹(−√3) = −π/3, not 2π/3), and answer the 3 check questions.
- C3: **i** × **j** given as (0, 0, −1). Correct is (0, 0, 1) = **k**. Twin: compute **j** × **i** line by line.

## Reflection notes for Criterion D (add as we go)
- In the plane, i is a 90° turn, but quaternion i is NOT a 90° rotation of 3D space (half angles, Task 12). Don't push the analogy too far.
- A zero dot product shows that two arrows are perpendicular, but not which way the turn went (+90° or −90°). The change in argument gives the direction.
- "Same distance from the origin, angle increased by θ" is the definition of a rotation in polar form. State it as a definition in the IA, not as something obvious.

## Sources to cite (add as we go)
- TO FIND: a reliable source on Hamilton's 1843 discovery (Brougham Bridge) and on Gibbs and Heaviside taking i, j, k for vector analysis

## AI-use log (for the acknowledgement)
- Dec 6: Claude set up the task plan and progress file and checks my working. I attempt every task first.
- Dec 13: Claude wrote ia/workbook.md, a step-by-step list of the calculations to do. It contains the method for each step, but not the worked solutions (only check targets).
- Dec 14: At my request, Claude produced a full worked answer key for every workbook task (MUST, SHOULD and OPTIONAL): ia/worked_answers.pdf. It also wrote the Task 14 scripts in ia/code/ (quat.py, verify_step1_3.py, verify_step4.py, independent_check.py, blender_demo.py, slerp_vs_euler.py) and rendered the Blender images with them. I use the answer key to check my own working; the IA text is my own write-up.

## Session log
- **Dec 6, session 1.** Goal: build the quaternion toolkit (Tasks 1–4) and start Step 4 (Task 5).
  - Marina was confused by i² = j² = k² = ijk = −1 (vector i, j, k vs quaternion i, j, k). Explained it, and inserted Task 0 (complex numbers recap) before Task 1.
- **Dec 7, session 2.** C1 and C2 correct. C3 named the operations but gave no values. Marina rightly flagged two steps in Task 0 that were asserted rather than justified, so Claude re-explained them with a reason for every line and worked z = 1 + i in full. From now on, every line in every proof gets a stated reason. We are about 1 day behind plan; re-plan after Task 1.
- **Dec 7, session 3.** Task 0 twin marked. Notation slips: wrote tan for tan⁻¹ twice, used θ for an argument, wrote √3² without brackets. One wrong line: tan⁻¹(−√3) written as 2π/3 (needs a quadrant correction). Cross product sign error in C3. Next: fixes, then Task 1.
- **Dec 13, session 4.** Marina asked for every remaining step in full detail. Claude wrote ia/workbook.md (Sections 0–13) and checked the answer key with sympy and scipy (Step 4 at β = ±90°, Step 3 symbolic, Task 13 and its twin, Blender quaternion predictions). Flagged that the 14 Dec target is not realistic for the MUST tasks (~8 h) unless work has been done offline. Priority order is in workbook Section 1.
- **Dec 14, session 5.** Marina asked for worked answers to every task, including the optional ones. Claude wrote ia/worked_answers.pdf (29 pages, a reason on every line), wrote and ran the Task 14 scripts in ia/code/ (all checks pass: (P), q v q-bar = (R) on random cases, sympy confirms the Step 4 results at beta = +-90 degrees, Blender XYZ Euler = q_z q_y q_x), and rendered the Task 15 / book-test scenes with Blender headless. Still Marina's to do: book photos, her own Blender screenshots, own-words write-up, timed audit (17.1-17.2), checking the sources.
