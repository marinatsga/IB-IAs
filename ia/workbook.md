# IA maths workbook: every step, in order

**RQ:** Why does describing a rotation with Euler angles cause gimbal lock, and how does representing it with an axis and an angle, using quaternions, avoid it?

If you complete every **[MUST]** item below, send me the working, and it passes marking, then the mathematics of the IA is finished. **[SHOULD]** items strengthen Criteria C, D and E. **[OPTIONAL]** items are extras.

---

## 0. How to use this workbook

**Line format (every line, every task).** Write the equation, then the reason in brackets. Examples:
- `ij = k   (multiply both sides on the right by k, then k² = −1)`
- `= cos(A − G)   (compound angle identity)`

Allowed reasons are: a definition, a rule R1 to R4, a result you proved earlier (cite it by its number, e.g. "by 3.4"), or a standard AA identity (name it).

**Never write** "it can be shown", "clearly" or "obviously". Never use a matrix or a determinant. Write cross products in component form.

**Sending work to me.** Send each task as you finish it, with its number. I mark it line by line. If you're stuck for more than 10 minutes on one line, send what you have and say which line. I'll give a nudge first, then the key step, then the next line.

**Working order vs IA order.** You work in the order of this workbook, which puts Step 4 early because Mr Jake wants it shown first. The **IA itself** presents the steps in the order 1 → 2 → 3 → 4 → 5:

| IA section | Content | Workbook tasks |
|---|---|---|
| 1. Introduction | Blender curiosity, RQ, plan | — (you write it later) |
| 2. Rotation in the plane | Complex numbers, e^(iθ) | Task 0 |
| 3. Quaternions | Axioms, table, non-commutativity, dot/cross form, conjugate | Tasks 1–4 |
| 4. Rodrigues' formula | Derivation and checks | Tasks 9–10 |
| 5. Quaternion rotation | q v q̄ = Rodrigues, θ/2, ±q, worked example | Tasks 11–13 |
| 6. Gimbal lock | Euler product, β = ±90°, interpretation | Tasks 5–7 (+ 7D, 7E) |
| 7. Technology checks | Python, Blender | Tasks 14–15 |
| 8. Conclusion | Answer to RQ, limitations | Tasks 16–17 |

---

## Where you are now (updated 13 Dec)
Legend: ✅ done · 🔧 done but fixes owed · ⬜ not started

| Task | What | Status |
|---|---|---|
| 0A | Meaning of i² = j² = k² = ijk = −1, check questions C1–C3 | ✅ C1, C2 · 🔧 C3 cross product (fix 0.2) |
| 0B | Proof that multiplying by e^(iθ) rotates by θ | ✅ explained · ⬜ your write-up (0.5) |
| 0C | Worked example z = 1 + i (Claude) | ✅ |
| 0D | Your twin z = √3 + i | ✅ · 🔧 line c3 (fix 0.1) |
| 0 | Check questions 2 and 3 | 🔧 owed (0.3, 0.4) |
| 1–17 | Everything else | ⬜ |

This workbook contains **everything from start to finish**: what you've done (with the marking), and every remaining step.

---

## 1. Time reality check (read this first)

Your target was all the maths finished by **14 December**. The work recorded so far covers Task 0 only (see "Where you are now"). The **[MUST]** tasks below take about **8 hours** by hand. If you've done some of them since 7 December, send them now and I'll mark them. If not, this can't all be finished by tomorrow at a quality that earns a 7. Decide which of these applies (only you and Mr Jake know):

- **14 Dec is your own target** and the school deadline is later: carry on in the priority order below.
- **14 Dec is a hard school deadline:** tell Mr Jake today what is done and what is left, using Section 13 as the list.

**Priority order (never cut Tier 1):**
1. **Tier 1 [MUST]:** Tasks 1, 3, 4 → 5, 6, 7 (A–C, F) → 9 → 11 → 12 → 16
2. **Tier 2 [SHOULD]:** Tasks 2, 10, 13, 7D, 14, 15
3. **Tier 3:** Task 8 (if not sent yet), 17 (can be shortened to Step 4 only), 7E
4. **Cut first:** slerp (Section 12)

---

## 2. Before you start: the notation page [MUST, 10 min]

Write this as one page. It goes at the start of IA section 3, and every later symbol must be on it.

- **2.1** Define a quaternion q = w + xi + yj + zk with w, x, y, z ∈ ℝ. Call w the **scalar (real) part** and **v** = xi + yj + zk the **vector part**. Write q = w + **v** and also (w, **v**).
- **2.2** A **pure** quaternion has w = 0. Identify the pure quaternion xi + yj + zk with the vector (x, y, z). One sentence: this is how a 3D point becomes a quaternion.
- **2.3** Hamilton's relation: i² = j² = k² = ijk = −1. Note that it is four separate equations and does **not** say i = j = k.
- **2.4** The rules:
  - (R1) multiplication is associative
  - (R2) it is distributive over addition
  - (R3) real numbers commute with everything
  - (R4) the order of i, j and k may never be swapped
- **2.5** Symbols reserved for the whole IA: **u** = unit rotation axis (|**u**| = 1); θ = rotation angle; φ = argument of a complex number; α, β, γ = Euler angles about z, y, x; A = α/2, G = γ/2; c = cos(θ/2), s = sin(θ/2); δ = (α − γ)/2; σ = (α + γ)/2.
- **2.6** Dot product **a**·**b** = a₁b₁ + a₂b₂ + a₃b₃. Cross product **a** × **b** = (a₂b₃ − a₃b₂, a₃b₁ − a₁b₃, a₁b₂ − a₂b₁).
- **2.7** Three vector facts you'll quote later, each with a one-line justification:
  - (V1) **a** × **a** = **0**
  - (V2) **a** × **b** = −(**b** × **a**)
  - (V3) (**a** × **b**)·**a** = 0, i.e. the cross product is perpendicular to both vectors. Prove V3 by expanding with components.

---

## 3. STEP 1: from complex numbers to quaternions

### Task 0: rotation in the plane, and what i, j, k mean [MUST]
**IA role:** IA sections 2 and 3. Section 2 is the "2D rotation is easy" starting point that quaternions generalise, and section 3 opens with what quaternion i, j, k are. Criteria A and E.

**Status:** ✅ 0A, 0B, 0C and 0D done (6–7 Dec) · 🔧 fixes 0.1–0.4 owed · ⬜ write-up 0.5–0.7 to do

#### 0A. What i² = j² = k² = ijk = −1 means ✅ (explained 6 Dec, your answers 7 Dec)
This goes at the start of IA section 3, in your own words.

1. The line is shorthand for **four** equations: i² = −1, j² = −1, k² = −1 and ijk = −1. It does **not** say i = j = k. Different things can share a property: 3² = (−3)² = 9, but 3 ≠ −3.
2. In quaternions, i, j and k are **numbers**: three new imaginary units, each behaving like the complex i. A quaternion is q = w + xi + yj + zk with w, x, y, z real. In vectors, **i** is the arrow (1, 0, 0), and you can't square an arrow. Vectors only have the dot and cross products.
3. **History (cite a source).** Hamilton invented quaternions in 1843 and carved i² = j² = k² = ijk = −1 into Brougham Bridge in Dublin. Gibbs and Heaviside later took the part xi + yj + zk as a "vector" and kept the letters.
4. **The two meanings fit together** (proved in Task 3): for pure quaternions, **xy** = −(**x**·**y**) + **x** × **y**. With **x** = **y** = i: **i**·**i** = 1 and **i** × **i** = **0**, so ii = −1 + 0 = −1.

**Your answers:**
- **C1.** "No, because 3² = (−3)² but 3 ≠ −3." ✓
- **C2.** "3 is the real part, −2i + 5j + k is the vector part." ✓ In the IA, write it as w = 3, **v** = −2i + 5j + k.
- **C3.** "Dot product = 0, cross product = (0, 0, −1)."
  - **i**·**j** = 0 ✓
  - **i** × **j** = (0, 0, −1) ✗. The correct working is (0·0 − 0·1, 0·0 − 1·0, 1·1 − 0·0) = (0, 0, 1) = **k**. Right-hand rule: x curled into y gives +z. **Fix owed: 0.2.**

#### 0B. Why multiplying by e^(iθ) rotates the plane ✅ (explained 6–7 Dec)
This is the proof for IA section 2. Every line has its reason in brackets.

1. Any complex number can be written z = re^(iφ), with r = |z| and φ = arg z. *(Modulus-argument form, exponential notation.)*
2. e^(iθ) = cos θ + i sin θ. Its modulus is √(cos²θ + sin²θ) = 1 and its argument is θ. *(Euler's formula; Pythagorean identity.)*
3. z·e^(iθ) = re^(iφ)·e^(iθ) = re^(i(φ + θ)). *(Index law eᵃeᵇ = eᵃ⁺ᵇ.)*
4. A point P is fixed exactly by its distance r from O and its angle φ from the positive x-axis. *(Polar coordinates.)*
5. Rotating P anticlockwise by θ about O swings P round a circle centred at O, like a clock hand. The length stays r and the angle becomes φ + θ. *(This is the **definition** of rotation, written in polar form. It isn't deduced from anything.)*
6. By lines 3 and 5, multiplying by e^(iθ) keeps r and changes φ to φ + θ. So it is a rotation by θ, and this holds for **every** z, so the whole plane rotates.
7. θ = 90°: e^(iπ/2) = cos 90° + i sin 90° = i. *(cos 90° = 0, sin 90° = 1.)* So **multiplying by i is a quarter turn.**
8. Check: 2·i = 2i, so (2, 0) moves to (0, 2), which is +90°. Then 2i·i = 2i² = −2, so (0, 2) moves to (−2, 0), another +90°.
9. i² = −1 means two quarter turns make a half turn, which sends every z to −z. This is the geometric meaning of "a number that squares to −1".

#### 0C. Worked example (done by Claude, 7 Dec): z = 1 + i ✅
*Not for the IA. Your own twin (0D) goes in the IA instead.*

- (a) The point is (1, 1). r = √(1² + 1²) = √2. It's in the first quadrant, and tan φ = 1, so φ = π/4. So z = √2 e^(iπ/4).
- (b) (1 + i)·i = i + i² = i − 1 = −1 + i. *(Expanding the brackets; i² = −1.)*
- (c) The point is (−1, 1). Modulus √2, which is unchanged ✓. It's in the second quadrant, with reference angle 45°, so φ′ = 180° − 45° = 135°. The angle went up by +90° ✓. Dot product check: (1, 1)·(−1, 1) = 0, so the arrows are perpendicular ✓.

#### 0D. Your twin: z = √3 + i, multiplied by i ✅ (marked 7 Dec)
Your working, with the marking:

| Line | Your working | Mark |
|---|---|---|
| a1 | z = √3 + i → (√3, 1) | ✓ |
| a2 | r = √(√3² + 1²) = 2 | ✓ Write (√3)² with brackets (Criterion B) |
| a3 | φ = tan(1/√3) = π/6 = 30° | ✗ Notation: must be **tan⁻¹**. Also state "first quadrant". |
| b1 | z × i = i√3 + i² = i√3 − 1 = −1 + i√3 | ✓ Add the expansion line (√3 + i)·i = √3·i + i·i first |
| c1 | (−1, √3) | ✓ |
| c2 | r = √((−1)² + √3²) = 2 | ✓ Same modulus (bracket fix as in a2) |
| c3 | θ = tan(√3/−1) = tan(−√3) = 2π/3 = 120 | ✗ tan⁻¹ needed; **tan⁻¹(−√3) = −π/3, not 2π/3** (quadrant correction missing); use φ′ not θ (θ is the rotation angle); add the degree sign. **Fix owed: 0.1** |
| c4 | 120° − 30° = 90° | ✓ |
| c5 | (√3, 1)·(−1, √3) = −√3 + √3 = 0 ∴ 90° | ✓ The calculation is right. But it shows the arrows are **perpendicular**, not which direction (±90°), and it checks one example rather than proving anything. Say "check", not "proof". |
| sketch | Argand diagram with both points | Draw (−1, √3) at 120°, i.e. steeper. Mark the right angle and label both moduli 2 |

#### Still to do for Task 0
- **0.1** 🔧 Rewrite line c3 correctly: use tan⁻¹, start from the calculator value −π/3, state the quadrant of (−1, √3), and conclude φ′ = 2π/3. (This also answers check question 1: why do we need the quadrant?)
- **0.2** 🔧 Compute **j** × **i** with the component formula (2.6), line by line. State how it relates to **i** × **j**, and what your earlier error was.
- **0.3** 🔧 Check question 2: predict (1 + i)·i² using rotation only, then compute it.
- **0.4** 🔧 Check question 3: why does |e^(iθ)| = 1 matter? What does multiplying by 2e^(iθ) do to z?
- **0.5** ⬜ Write 0B in your own words for IA section 2 (you may shorten lines 4–5 to one line, but keep "definition of rotation").
- **0.6** ⬜ Put your 0D twin in the IA with all fixes applied, plus an accurate Argand diagram.
- **0.7** ⬜ Write 2–3 sentences on why 3D needs more. A 3D rotation needs an **axis** (a direction) as well as an angle. The complex numbers have only one imaginary unit, so they describe only one plane. So we need more imaginary units. Mention Hamilton (1843) and **cite a source**.
- **0.8 [OPTIONAL stretch]** Multiply √3 + i by e^(iπ/3) = ½ + (√3/2)i. Predict the modulus and argument first, then expand to check.

**Reflection for the IA (D):**
- In the plane, i is a 90° turn, but quaternion i is *not* a 90° rotation of 3D space (Task 12). Write one sentence saying this analogy has a limit.
- A zero dot product shows two arrows are perpendicular but not the direction of the turn; the change in argument gives the direction.
- "Same distance, angle + θ" is the *definition* of rotation, not a deduction.

### Task 1: the multiplication table [MUST, 20 min]
**IA role:** section 3. Every later calculation uses this table. Deriving it, rather than quoting it, is a Criterion E point.

Start from 2.3 and R1 to R4 only. In every line, **say which side you multiply on**.
- **1.1 Find ij.** Write ijk = −1. Multiply both sides **on the right** by k. On the left side, use R1 to regroup (ijk)k as (ij)(kk). Replace kk using 2.3. Use R3 to move the real number to the front. On the right side, simplify (−1)k. Solve for ij.
- **1.2 Find jk.** Write ijk = −1. Multiply both sides **on the left** by i. Regroup i(ijk) as (ii)(jk). Replace ii, simplify and solve for jk.
- **1.3 Find ji.** Take your result from 1.2. Multiply both sides **on the left** by j. Regroup j(jk) as (jj)k, replace jj and read off ji.
- **1.4 Find kj.** Take your result from 1.1. Multiply both sides **on the right** by j. Regroup (ij)j as i(jj), replace jj and read off kj.
- **1.5 Find ik.** Take your result from 1.1. Multiply both sides **on the left** by i. Regroup, replace ii and read off ik.
- **1.6 Find ki.** Substitute k = ij (from 1.1) into ki to get (ij)i. Regroup as i(ji). Use 1.3, then 1.5.
- **1.7** Fill in the 3 × 3 table (row × column), and include the diagonal.
- **1.8** State the pattern in one sentence. Use the words "cyclic order i → j → k → i" and "reversing the order changes the sign".

**Check:** the diagonal is all −1, every off-diagonal pair has opposite signs, and the cyclic products are positive.
**Examiner questions:**
- (a) Why may you not multiply the left side on the right and the right side on the left?
- (b) Where exactly did you use associativity?
- (c) Compare your table with the cross products **i** × **j** etc. from 0.2. What do you notice? (Task 3 explains it.)

### Task 2: non-commutativity [SHOULD, 15 min + 10 min book test]
**IA role:** the opening "order matters" example. The book test is your own experiment for Criterion C.

- **2.1** Expand (1 + i)(1 + j) into 4 terms, **keeping each product in order**: 1·1, 1·j, i·1, i·j. Simplify with the table.
- **2.2** Expand (1 + j)(1 + i) the same way.
- **2.3** Compare the two results, and state exactly which part differs.
- **2.4** Let q_x = (1 + i)/√2 and q_y = (1 + j)/√2. Use R3 to write q_x q_y and q_y q_x, each as ½(…).
- **2.5** Show q_x = cos 45° + sin 45° i. Note: in Task 11 you'll prove that this represents a rotation of **90°** about the x-axis, because the angle in q is θ/2. Leave a forward reference.
- **2.6 Book test.** Hold a book flat with its cover facing up and the spine towards you. (i) Turn it 90° about the x-axis, then 90° about the y-axis, and photograph it. (ii) Reset, then do y first and x second, and photograph it. Use the same fixed axes each time and draw them on paper under the book. Do the two final orientations differ? Put both photos in the IA.
- **2.7** One sentence: in a rotation product the **rightmost** factor acts first (you prove this in 5.1). So which photo matches q_y q_x?

### Task 3: the dot and cross product form [MUST, 30 min]
**IA role:** the bridge between quaternions and the vector algebra you know. It makes the Step 3 proof possible without matrices. Criterion E.

Let **x** = x₁i + x₂j + x₃k and **y** = y₁i + y₂j + y₃k.
- **3.1** Expand **xy** using R2 into **nine** terms. Write each one as (real coefficient)(unit)(unit), keeping the order: x₁y₁ ii, x₁y₂ ij, x₁y₃ ik, x₂y₁ ji, x₂y₂ jj, x₂y₃ jk, x₃y₁ ki, x₃y₂ kj, x₃y₃ kk. Use R3 to move the real numbers to the front.
- **3.2** Replace each unit product using your Task 1 table.
- **3.3 Collect the real terms.** There are three, from the diagonal. Factor out −1 and recognise **x**·**y** (2.6).
- **3.4 Collect the i terms** (from jk and kj), then the **j terms** (from ki and ik), then the **k terms** (from ij and ji). Compare each bracket with the matching component of **x** × **y** in 2.6.
- **3.5** Conclude: **xy** = −(**x**·**y**) + **x** × **y**. Label this result **(P)**.
- **3.6 General product.** For p = a + **x** and q = b + **y**, expand (a + **x**)(b + **y**) into 4 terms. Use R3 on a**y** and **x**b, and use (P) on **xy**. Collect the scalar part and the vector part to get (ab − **x**·**y**, a**y** + b**x** + **x** × **y**). Label this **(G)**. Every later product in the workbook uses (G).
- **3.7 Corollary.** For a **unit** pure quaternion **u**, use (P) and V1 to show **u**² = −1. Write one sentence: "**u** behaves like the complex i", which is why cos(θ/2) + sin(θ/2)**u** looks like Euler's formula.
- **3.8 [SHOULD]** Use (P) and V2 to show **xy** − **yx** = 2(**x** × **y**). One sentence: non-commutativity is *exactly* the cross product. This is a strong Criterion E observation.

**Check:** put **x** = i, **y** = i into (P) to get −1 ✓; put **x** = i, **y** = j into (P) and compare with your table.
**Examiner questions:**
- (a) Why can't you write **x**b = b**x** when b is a quaternion rather than a real number?
- (b) What does (P) say when **x** ⟂ **y**? What about when **x** ∥ **y**?

### Task 4: conjugate, norm, inverse [MUST, 20 min]
**IA role:** the rotation formula uses q⁻¹. This task shows that for unit quaternions q⁻¹ is simply q̄.

- **4.1** Define q̄ = w − **v**.
- **4.2** Compute q q̄ using (G) with (a, **x**) = (w, **v**) and (b, **y**) = (w, −**v**). Simplify the scalar part, using **v**·**v** = |**v**|². Simplify the vector part, using V1. Result: q q̄ = w² + |**v**|², which is a **real** number.
- **4.3** Compute q̄ q the same way and show it gives the same value.
- **4.4** Define the norm |q| = √(q q̄). Define a **unit quaternion** as one with |q| = 1.
- **4.5** Deduce that for a unit q, q q̄ = q̄ q = 1, so q̄ = q⁻¹. (Definition of an inverse: the quaternion you multiply by, on either side, to get 1.)
- **4.6** Show that q = cos(θ/2) + sin(θ/2)**u** is a unit quaternion for every θ: compute w² + |**v**|², using |**u**| = 1 and the Pythagorean identity.
- **4.7 [SHOULD] Inverse of a product.** For unit p and q, show (pq)(q⁻¹p⁻¹) = 1 by regrouping with R1. Conclude (pq)⁻¹ = q⁻¹p⁻¹. Note that the **order reverses**. You need this in 5.1.

**Examiner question:** why is q q̄ always real, even though quaternion multiplication isn't commutative?

---

## 4. STEP 4: gimbal lock (Tasks 5–7)

### Task 5: the three turns and the first product [MUST, 40 min]
**IA role:** builds an Euler rotation as three turns in a row, the source of gimbal lock. Criterion E.

- **5.1 Why a product of quaternions means "one turn after another"** [MUST, but finish it after Task 11]. Suppose q₁ rotates first and q₂ second. Then the vector after both turns is q₂(q₁ **v** q₁⁻¹)q₂⁻¹. Use R1 and 4.7 to rewrite this as (q₂q₁)**v**(q₂q₁)⁻¹. Conclude: the combined rotation is q₂q₁, so the **rightmost factor acts first**. Hence q = q_z q_y q_x means x first, then y, then z.
- **5.2** Write the three quaternions and justify each from q = cos(θ/2) + sin(θ/2)**u**:
  - q_z = cos A + k sin A, with **u** = k (the z-axis) and A = α/2
  - q_y = cos(β/2) + j sin(β/2), with **u** = j
  - q_x = cos G + i sin G, with **u** = i and G = γ/2
- **5.3** Set β = 90°. Then β/2 = 45° and cos 45° = sin 45° = 1/√2 (exact values). Write q_y = (1 + j)/√2.
- **5.4** Write q_z q_y = (cos A + sin A k)·(1 + j)/√2. Move 1/√2 to the front (R3).
- **5.5** Expand (cos A + sin A k)(1 + j) into 4 terms in order: cos A·1, cos A·j, sin A·k, sin A·kj.
- **5.6** Replace kj using your table. Rewrite in the order real, i, j, k.

**Check:** q_z q_y = (1/√2)(cos A − sin A i + cos A j + sin A k).

### Task 6: finish the product [MUST, 45 min]
**IA role:** the central calculation of the exploration.

- **6.1** Write q = (1/√2)(cos A − sin A i + cos A j + sin A k)(cos G + sin G i).
- **6.2** Expand into **8** terms. Each of the 4 terms in the first bracket multiplies cos G and sin G i, **in that order** (the i always stays on the right). Write all 8 in a list before simplifying anything.
- **6.3** The unit products you'll need are i·i, j·i and k·i, all from your table. Replace them.
- **6.4** Collect four groups:
  - real part: 2 terms
  - i part: 2 terms
  - j part: 2 terms
  - k part: 2 terms

  Write each group as a bracket.
- **6.5** Recognise each bracket using a compound angle identity:
  - cos(A − G) = cos A cos G + sin A sin G
  - sin(A − G) = sin A cos G − cos A sin G

  If a bracket comes out as sin G cos A − cos G sin A, write it as sin(G − A) = −sin(A − G) and cite the reason (sin is odd).
- **6.6** Substitute δ = A − G = (α − γ)/2. Write the final q in the form (1/√2)[(…) + (…)i + (…)j + (…)k].
- **6.7 Check that it's a unit quaternion.** Compute w² + x² + y² + z² for your answer and show it equals 1 (Pythagorean identity). This catches sign and factor errors.

**Check:** every part depends only on δ. Send me your final line and I'll compare it with the answer key.
**Examiner questions:**
- (a) Why did the identities produce a *difference* A − G and not a sum?
- (b) Which single table entry would you change to make it a sum?

### Task 7: interpretation [MUST: 7A, 7B, 7C, 7F · SHOULD: 7D · OPTIONAL: 7E]
**IA role:** a proof only counts if you can say what it means. Criteria D and E.

- **7A.** Substitute (α, γ) = (30°, 30°), then (0°, 0°), into your Task 6 result. Show that both give the same q, and write that q out in numbers.
- **7B.** Find two **other** pairs (α, γ) that give the same q as (0°, 0°), and one pair that gives a different q. Explain the rule.
- **7C. Degrees of freedom** (5–8 sentences, your own words). Answer these:
  - How many numbers does a general orientation need?
  - At β = 90°, how many independent numbers does your formula actually depend on?
  - What happens to the cube if you increase α and γ by the same amount?
  - What does it mean that one degree of freedom is "lost"?
  - Is any orientation unreachable, or is it the *control* that's lost? (Think about what changing α alone or γ alone does.)
- **7D. Why it happens geometrically** [do after Task 10]. Use Rodrigues' formula to rotate the x-axis vector (1, 0, 0) by 90° about **u** = (0, 1, 0). Where does the x-axis end up? Explain in 3–4 sentences: after the middle 90° turn, the axis of the **first** turn has been carried onto the line of the **third** turn, so the first and third turns act about the same line and their angles combine. Say whether they add or subtract, and why (look at the sign of your answer).
- **7E. A second, shorter proof** [OPTIONAL, high Criterion E value, do after Task 13].
  - (i) Compute q_y i q̄_y with q_y = (1 + j)/√2, in the same way as Task 13. Compare with 7D.
  - (ii) Show q_y q_x q̄_y = cos G + sin G (q_y i q̄_y). Expand and use q_y q̄_y = 1.
  - (iii) Deduce q_y q_x = (q_y q_x q̄_y) q_y. Multiply on the right by q_y and use q̄_y q_y = 1.
  - (iv) So q = q_z (q_y q_x q̄_y) q_y. Both of the first two factors involve only 1 and k, so they multiply exactly like complex numbers e^(iA)·e^(−iG). Show they combine into cos δ + sin δ k.
  - (v) Expand (cos δ + sin δ k)(1 + j)/√2 and check that it matches Task 6.

  This shows the gimbal lock result is "two turns about the same axis merge into one".
- **7F. β = −90°.** Repeat 5.3 to 6.6 with β/2 = −45°, so cos(−45°) = 1/√2 and sin(−45°) = −1/√2. Show the result depends only on σ = (α + γ)/2. Which pairs (α, γ) now give the same q as (0°, 0°)? Explain why the sign flips, using the compound angle identity for cos(A + G).
- **7G [SHOULD, 2 lines].** Explain why β = 60° does **not** lock. Which step of Task 6 used cos(β/2) = sin(β/2)? (Code will check it numerically in Task 14.)

---

## 5. Task 8: one-page outline for Mr Jake [only if not sent yet, 20 min]
You write it, and I check it for gaps and for any matrices. Include:
- the RQ
- one line for each of the five steps
- the Step 4 result written out (final line of Task 6), with δ defined
- the planned technology checks (Python and Blender)
- the three limitations you expect

---

## 6. STEP 2: Rodrigues' formula (Tasks 9–10)

### Task 9: derive the formula [MUST, 60 min]
**IA role:** the HL centre of the IA, using only dot and cross products and trigonometry. Criterion E.

Setup: **u** is a unit vector (|**u**| = 1), **v** is any vector, and θ is the rotation angle, anticlockwise when viewed from the tip of **u** looking back towards the origin (right-hand rule). **Draw a labelled 3D diagram** showing **u**, **v**, **v**∥, **v**⊥, **u** × **v**⊥ and θ. This is a Criterion B requirement.

- **9.1** Define **v**∥ = (**u**·**v**)**u**. Explain why it's parallel to **u** (it's a real number times **u**).
- **9.2** Define **v**⊥ = **v** − **v**∥. **Prove** **v**⊥ ⟂ **u**: compute **u**·**v**⊥ = **u**·**v** − (**u**·**v**)(**u**·**u**) and use **u**·**u** = |**u**|² = 1.
- **9.3** Explain why the rotation leaves **v**∥ unchanged (it lies on the axis).
- **9.4 Build axes in the plane perpendicular to u.** Let **e₁** = **v**⊥ and **e₂** = **u** × **v**⊥.
  - (a) **e₂** ⟂ **u** and **e₂** ⟂ **e₁** (V3, the cross product is perpendicular to both).
  - (b) |**e₂**| = |**u**||**v**⊥| sin 90° = |**v**⊥| = |**e₁**|. Cite |**a** × **b**| = |**a**||**b**| sin θ, and the 90° from 9.2.
  - (c) **e₂** is **e₁** turned by +90° about **u** (right-hand rule).
- **9.5 Rotate within that plane.** In the plane spanned by **e₁** and **e₂**, the setup is exactly the complex plane of Task 0, with **e₁** playing the role of 1 and **e₂** playing the role of i. Rotating the point "1" by θ gives cos θ + i sin θ (Task 0). So the rotated **v**⊥ is **v**⊥ cos θ + (**u** × **v**⊥) sin θ. Write this as an explicit link back to section 2 of the IA. It's good for Criterion A (coherence).
- **9.6 Show u × v⊥ = u × v.** Write **u** × **v** = **u** × (**v**∥ + **v**⊥) and split it (the cross product is distributive). Then **u** × **v**∥ = (**u**·**v**)(**u** × **u**) = **0** by V1.
- **9.7 Assemble.** Write **v**′ = **v**∥ + (rotated **v**⊥). Substitute **v**⊥ = **v** − (**u**·**v**)**u** and **v**∥ = (**u**·**v**)**u**. Expand, then collect the terms in **v**, in **u** × **v** and in **u**(**u**·**v**).

**Check:** **v**′ = **v** cos θ + (**u** × **v**) sin θ + **u**(**u**·**v**)(1 − cos θ). Label this **(R)**.
**Examiner questions:**
- (a) Why must **u** be a unit vector? Where exactly did you use |**u**| = 1? (There are at least two places.)
- (b) What goes wrong in 9.4 if **v** ∥ **u**? Does the final formula still work?

### Task 10: sanity checks [SHOULD, 20 min]
- **10.1** **v** = (1, 0, 0), **u** = (0, 0, 1), θ = 90°. Compute **u**·**v**, **u** × **v** (component form), cos 90° and sin 90°, then substitute into (R). Target: (0, 1, 0).
- **10.2** **v** = **u**: show **v**′ = **u** for every θ. Use **u** × **u** = **0** and **u**·**u** = 1.
- **10.3** θ = 0 and θ = 2π: show **v**′ = **v**.
- **10.4** **v** ⟂ **u**: show (R) reduces to the 2D rotation from 9.5.
- **10.5** For 10.1, check |**v**′| = |**v**| (length is preserved).
- **10.6** Rotate (1, 0, 0) by 90° about (0, 1, 0). You need this for 7D.

**Reflection (D):** these checks test special cases. They support (R) but don't prove it. The proof is Task 9.

---

## 7. STEP 3: quaternion rotation (Tasks 11–13)

### Task 11: q v q̄ equals Rodrigues [MUST, 75 min]
**IA role:** proves that quaternions rotate vectors exactly as (R) says. This is the main link between the new tool and the HL result, and the most sophisticated proof in the IA. Criterion E.

Let q = c + s**u** with c = cos(θ/2), s = sin(θ/2) and |**u**| = 1, so q̄ = c − s**u** (Task 4). Let **v** be pure, i.e. (0, **v**).

- **11.1 First product p = q v.** Use (G) with (a, **x**) = (c, s**u**) and (b, **y**) = (0, **v**). Write the scalar part of p (call it P) and the vector part of p (call it **p**). Simplify each term. Something times 0 vanishes, and real numbers come out of dot and cross products.
- **11.2 Second product p q̄.** Use (G) again, with (a, **x**) = (P, **p**) and (b, **y**) = (c, −s**u**).
- **11.3 Scalar part = 0.** The scalar part is Pc − **p**·(−s**u**). Substitute P and **p** from 11.1 and expand. One term contains (**u** × **v**)·**u**, which is 0 by V3. Show the remaining two terms cancel. **Interpretation:** the result is pure, so it really is a vector, which is what a rotation of a vector must give.
- **11.4 Vector part.** The vector part is P(−s**u**) + c**p** + **p** × (−s**u**). Expand each of the three pieces separately, substituting **p** from 11.1. In the cross product piece you'll get two cross products. Use V2 to turn **v** × **u** into −(**u** × **v**). You'll also meet (**u** × **v**) × **u**.
- **11.5 The identity (u × v) × u = v − (u·v)u** for |**u**| = 1. Prove it. Choose one route:
  - **Route A (components, recommended).** Write **u** × **v** with 2.6. Compute only the **first** component of (**u** × **v**) × **u**, using 2.6 again. Expand it, then **add and subtract u₁²v₁**, and factor to get v₁(u₁² + u₂² + u₃²) − u₁(**u**·**v**). Use |**u**| = 1. Then argue that the second and third components follow by cyclically relabelling 1 → 2 → 3 → 1, which leaves the formulas in 2.6 unchanged.
  - **Route B (geometric, reuses Task 9).** (**u** × **v**) × **u** = (**u** × **v**⊥) × **u** (by 9.6), which is **e₂** × **u** = −(**u** × **e₂**). Turning **e₁** by +90° twice gives −**e₁**. So the result is **e₁** = **v**⊥ = **v** − (**u**·**v**)**u**. Every step needs a reason.
- **11.6 Collect.** Group the vector part into the coefficient of **v**, the coefficient of (**u** × **v**) and the coefficient of **u**(**u**·**v**). Each coefficient is a combination of c², s² and sc.
- **11.7 Double angle identities:** c² − s² = cos θ, 2sc = sin θ, 2s² = 1 − cos θ. Recognise each coefficient.
- **11.8 Conclude:** q**v**q̄ = (0, **v**′), where **v**′ is exactly (R). State the theorem in one sentence: "For a unit quaternion q = cos(θ/2) + sin(θ/2)**u**, the map **v** ↦ q**v**q̄ rotates **v** by θ about **u**."

**Examiner questions:**
- (a) Where did you use |**u**| = 1? Where did you use V3?
- (b) What would go wrong if you used q**v**q (no conjugate)? Test it with q = (1 + k)/√2 and **v** = i.

### Task 12: why θ/2, and why q and −q [MUST, 30 min]
- **12.1 Why θ/2.** In your own words, 4–5 sentences. Point to the exact line in 11.6–11.7 where c², s² and sc (angles of θ/2) turned into cos θ and sin θ. q acts **twice**, once on each side, and each side contributes half the turn. Explain why a formula with q = cos θ + sin θ **u** would rotate by 2θ.
- **12.2 q and −q.** Compute (−q)**v**(−q)‾. Use the definition of the conjugate to show (−q)‾ = −q̄, then R3 to show the two minus signs cancel. Conclude that −q gives the same rotation as q.
- **12.3** Show that −q = cos(θ/2 + π) + sin(θ/2 + π)**u**, using cos(x + π) = −cos x and sin(x + π) = −sin x. So −q is the quaternion for the angle θ + 2π. Explain why that's the same rotation.
- **12.4 θ = 2π.** Find q for a full turn. Compute q**v**q̄ and show it gives **v**. Note that q ≠ 1 even though the rotation does nothing.
- **12.5 Reflection (D).** Every rotation has exactly two quaternions, q and −q. Mention this as a limitation and say why it doesn't affect the gimbal lock argument. (Hint: in 7A you compared q's directly. Would ±q ever make two different Euler pairs *look* different when they're the same?)

### Task 13: a full numerical example [SHOULD, 30 min]
- **13.1** q = (1 + k)/√2, q̄ = (1 − k)/√2, **v** = i. First compute (1 + k)i, expanding with the table. Then multiply that result on the right by (1 − k), expanding into 4 terms. Finally divide by (√2)² = 2.
- **13.2** Compare with Task 10.1.
- **13.3 Twin (alone).** Rotate j by 90° about the x-axis using q = (1 + i)/√2. Then check it with (R).

---

## 8. Task 14: code verification [SHOULD, 60 min]
I write the scripts (you're allowed to receive them). You must be able to say **what each one proves and what it doesn't**. Questions you must answer in writing for each script:

- **quat.py** (your quaternion class, built on (G), no matrices)
  - Which formula from your IA does `__mul__` implement?
  - Why does `rotate` use the conjugate and not a general inverse?
- **verify_step1_3.py** (non-commutativity, and q**v**q̄ = (R) for 10+ random cases, tolerance 10⁻¹²)
  - Why is "true for 10 random cases" evidence but not proof?
  - Why a tolerance, and not exact equality?
- **verify_step4.py** (sympy: the symbolic product at β = ±90°, plus numerical checks of (30°, 30°) vs (0°, 0°) and of β = 60°)
  - What does sympy confirm that your hand calculation might have got wrong?
- **independent_check.py** (compares your class with scipy; for your confidence only, **not in the appendix**)
  - Why must it stay out of the appendix?
- **blender_demo.py** (builds the scene in Task 15 automatically)

---

## 9. Task 15: Blender demo [SHOULD, 60 min]
**IA role:** your personal engagement (Criterion C), linking the maths to what you see.

- **15.1** Add a **Monkey** (Shift+A → Mesh → Monkey), not a cube. A cube looks the same after some different rotations (it's symmetric), so "same orientation" would be ambiguous. Explain this choice in one sentence in the IA.
- **15.2** Press **N** → Item tab → Transform → Rotation, and set the Mode to **XYZ Euler**. Blender's XYZ applies X first, then Y, then Z, about fixed axes, which matches q_z q_y q_x. Note the mapping: **Blender X field = γ, Y field = β, Z field = α.**
- **15.3** Enter (X, Y, Z) = (0°, 90°, 0°) and screenshot it. Enter (30°, 90°, 30°) and screenshot it from the **same viewpoint**. Compare.
- **15.4** Enter (0°, 90°, 60°) and screenshot it. It should differ from 15.3. Link this to 7B.
- **15.5 Gimbal rings.** Choose the Rotate tool, and set Transform Orientation (top of the viewport) to **Gimbal**. Screenshot it at (0°, 0°, 0°), where three separate rings are visible, and at (0°, 90°, 0°), where two rings overlap. This is the picture of the lost degree of freedom. Also drag the X field and then the Z field at Y = 90°, and describe what happens.
- **15.6 Prediction test (strong Criterion C).** **Before** switching mode, use your Task 6 formula to predict (W, X, Y, Z) for (0°, 90°, 60°), i.e. γ = 0° and α = 60°, to 3 decimal places. Then switch the Mode to **Quaternion (WXYZ)** and read Blender's values. They should match, or match up to an overall sign (Task 12). Repeat for (30°, 90°, 30°).
- **15.7** In Quaternion mode, set the values for a 90° turn about **some other** axis, apply it on top, and show the model turns freely. One paragraph: four numbers, one axis, one angle, no sequence of turns.

---

## 10. STEP 5: the insight (Task 16) [MUST, 45 min]
Write **five bullet points** answering the RQ, then I attack them as an examiner would. Each bullet must cite the task number that supports it.

1. **What an Euler rotation is:** three turns about fixed axes in a fixed order (q = q_z q_y q_x, 5.1).
2. **Why lock happens:** at β = ±90° the result depends only on α ∓ γ (Task 6, 7F). Geometrically, the middle turn carries the first axis onto the third (7D).
3. **It's not the tool:** your Step 4 proof was done **in quaternions** and still showed lock. So the cause is describing a rotation as three successive turns, not the method of calculating.
4. **How axis-angle avoids it:** one quaternion stores one axis and one angle directly (4.6, Task 11). Any further small rotation about any axis is just r·q, with no special orientations where a control disappears (15.7).
5. **Honest limits:**
   - quaternions are hard to visualise
   - q and −q give the same rotation (Task 12)
   - quaternions use 4 numbers with the constraint |q| = 1, so there are still 3 degrees of freedom
   - **any** description of all rotations by just three numbers must have trouble spots somewhere. **State this and cite it** (e.g. Stuelpnagel, *SIAM Review*, 1964). You don't need to prove it.

Make sure each bullet says *exactly* what's claimed. Avoid "quaternions are better" with no qualifier.

---

## 11. Task 17: audit [SHOULD, 90 min, or 45 min Step-4-only if short on time]
- **17.1** On a blank page, with no notes, re-derive Task 11 (scalar part = 0 and the vector part = (R)). I time you and mark the gaps.
- **17.2** Same for Tasks 5–6 at β = 90°.
- **17.3** Answer 5 examiner questions that I pick at random from this workbook, out loud or in writing.
- **17.4** List the limitations for the reflection:
  - the "proved vs checked" distinction (code and Blender only check)
  - the ±q double cover
  - which part of Blender's convention you trusted without proof (the XYZ order)
  - floating-point tolerance in the code
  - the singularity theorem you cited but didn't prove

---

## 12. Optional extension: slerp vs Euler interpolation [CUT FIRST]
Only if everything above is done. Compare interpolating from (0°, 0°, 0°) to (0°, 90°, 90°) by linearly changing the Euler angles vs by slerp between the two quaternions. Show numerically that the Euler path doesn't follow a single fixed axis.

---

## 13. Definition of done (final checklist for 14 Dec, or your real deadline)
- [ ] Notation page (Section 2)
- [x] Task 0: i, j, k meaning (0A), rotation proof explained (0B), twin solved (0D)
- [ ] Task 0 fixes 0.1–0.4 and write-up 0.5–0.7 (Step 1)
- [ ] Tasks 1, 3, 4 written with a reason on every line
- [ ] Task 2 and the book test photos
- [ ] Tasks 5, 6, 7A–C, 7F: the Step 4 result, both signs
- [ ] 7D: the geometric reason
- [ ] Task 9: Rodrigues derived with a diagram · Task 10 checks
- [ ] Task 11: quaternion rotation proof · Task 12 (θ/2, ±q) · Task 13 example
- [ ] Task 14: scripts run, each with a sentence saying what it proves
- [ ] Task 15: Blender screenshots, including the prediction test
- [ ] Task 16: five bullets that survived my attack
- [ ] Task 17: limitations list
- [ ] Sources list complete: 3Blue1Brown & Ben Eater (eater.net/quaternions), a textbook (e.g. Kuipers, *Quaternions and Rotation Sequences*, 1999), a source for Hamilton 1843, Stuelpnagel 1964, the Blender manual (rotation modes)
- [ ] AI-use log in progress.md is up to date
