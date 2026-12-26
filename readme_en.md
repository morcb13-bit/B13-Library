# B13-Library

English | [日本語](README_ja.md)

Python code and animated figures that build arithmetic, modular arithmetic, roots, exp/log, trigonometry, shortest paths and more, starting from integer addition and comparison.

This repository holds the text, code and figures of the Zenn book *Nature Knows Only Addition: Addition-Only Mathematics in Animated Figures (B13 Library)*. The book text, the figures and most code comments are in Japanese.

- Book: [Zenn (morc_b13)](https://zenn.dev/morc_b13)
- License: [MIT](LICENSE)

## Quick start

You only need Python 3. There are no external packages to install.

```bash
git clone https://github.com/morcb13-bit/B13-Library.git
cd B13-Library/code
python3 b13_quickstart.py    # run this first; "PASS" at the end means everything works
python3 b13_repl.py          # interactive balanced base-13 calculator
```

```
b13> 2026 / 7
商   / quotient  : (+2,−4,+3)₁₃ = 289
余り / remainder : (+3)₁₃ = 3
検算 / check     : 289 × (7) + (3) = 2026
OK
```

Balanced base 13 uses the digits −6 to +6. For example, (+2,−4,+3)₁₃ means 2×169 − 4×13 + 3 = 289.

For installing git or downloading a ZIP instead, see [INSTALL_UBUNTU.md](INSTALL_UBUNTU.md) (日本語 / English / 简体中文 / 廣東話).

## How the calculations work

- Numbers are held as **integers**. Fractions are integers on a large scale, such as 10⁴⁰.
- Subtraction is "flip the sign and add"; multiplication is repeated addition.
- In some places, steps that can be built from addition are written with `*` or `//` for speed.
- Decimal output is only a reading for people to check.

Floating point is used only here:

| Code | Where |
|---|---|
| b13_wave.py, b13_wave_en.py | Laying out the floor, wall, slits and absorbing band; binning the screen |
| b13_search.py | Laying out the floor, walls, seeds and food |
| b13_quat.py | Comparing the size of Z[φ] numbers to sort them in the demo |

## Contents

| Folder | Contents |
|---|---|
| [`code/`](code/) | 21 Python files for the chapters, two entry points (`b13_quickstart.py`, `b13_repl.py`), and `b13_wave_en.py` in English |
| [`chaps/`](chaps/) | Book text in Japanese: introduction, Chapters 1–20, appendix, extras |
| [`HTML/`](HTML/) | 29 animated figures and browser calculators |
| [`plugin/b13-library/`](plugin/b13-library/) | Plugin for Claude |

Each chapter's code prints worked examples when run by itself:

```bash
cd code
python3 b13_arith.py
```

### Chapters, code and figures

| Ch. | Topic | Code | Figure |
|---|---|---|---|
| **Part 1** | **Writing numbers** | | |
| [1](chaps/ch01-balanced.md) | Balanced base 13 and base 5 | [b13_balanced.py](code/b13_balanced.py) | [Balanced dials](HTML/ch01_balanced_dials.html) |
| [2](chaps/ch02-phi.md) | Balanced base φ and Zeckendorf representation | [b13_phi.py](code/b13_phi.py) | [Carrying in base φ](HTML/ch02_phi_carry.html) |
| [3](chaps/ch03-phase.md) | Phase with BASE = 3120 | [b13_phase.py](code/b13_phase.py) | [Ring of 3120 addresses](HTML/ch03_phase_ring.html) |
| **Part 2** | **Operations** | | |
| [4](chaps/ch04-arith.md) | The four operations | [b13_arith.py](code/b13_arith.py) | [Long arithmetic in balanced base 13](HTML/ch04_long_arith.html) |
| [5](chaps/ch05-logic.md) | Half adder, 5-digit adder, slide rule | [b13_logic.py](code/b13_logic.py) | [Half adder](HTML/ch05_half_adder.html), [Slide rule of 13](HTML/ch05_slide_rule.html) |
| [6](chaps/ch06-modular.md) | Euclidean algorithm, remainders, inverses, modular powers | [b13_modular.py](code/b13_modular.py) | [Euclid's rectangle](HTML/ch06_euclid.html) |
| [7](chaps/ch07-residue.md) | Quadratic residues, Pisano periods, sieve | [b13_residue.py](code/b13_residue.py) | [Fibonacci ring](HTML/ch07_pisano_ring.html), [Sieve by jumps](HTML/ch07_sieve.html) |
| [8](chaps/ch08-zphi.md) | Z[φ]: norm, units, multiplication by φ | [b13_zphi.py](code/b13_zphi.py) | [Lattice jumping by φ](HTML/ch08_phi_lattice.html) |
| [9](chaps/ch09-roots.md) | Roots: √n, continued fractions, Pell's equation | [b13_roots.py](code/b13_roots.py) | [√n rectangle](HTML/ch09_sqrt_rect.html) |
| **Part 3** | **Functions** | | |
| [10](chaps/ch10-explog.md) | Exponentials and logarithms | [b13_explog.py](code/b13_explog.py) | [Compound interest and logs by squaring](HTML/ch10_exp_log.html) |
| [11](chaps/ch11-trig.md) | Trigonometry: rotation without imaginary numbers | [b13_trig.py](code/b13_trig.py) | [Circle turned by pairs](HTML/ch11_rotate.html) |
| [12](chaps/ch12-hyper.md) | Hyperbolic functions and hyperbolic rotation | [b13_hyper.py](code/b13_hyper.py) | [Rotation on a circle and a hyperbola](HTML/ch12_hyperbolic.html) |
| [13](chaps/ch13-constants.md) | π, e, φ, √5 and ln 2 expanded in base 3120 | [b13_constants.py](code/b13_constants.py) | [Constants on a 3120 scale](HTML/ch13_constants_3120.html) |
| **Part 4** | **Change and transforms** | | |
| [14](chaps/ch14-diffsum.md) | Differences and sums (derivatives and integrals) | [b13_diffsum.py](code/b13_diffsum.py) | [Differences and sums](HTML/ch14_diff_sum.html) |
| [15](chaps/ch15-recur.md) | Recurrences and convolution | [b13_recur.py](code/b13_recur.py) | [Sequences from the previous two terms](HTML/ch15_recur_conv.html) |
| [16](chaps/ch16-phintt.md) | φ-NTT and coneFFT | [b13_phintt.py](code/b13_phintt.py) | [Turning through ten addresses](HTML/ch16_phi_ntt.html) |
| **Part 5** | **Shapes, counting, searching** | | |
| [17](chaps/ch17-quat.md) | Quaternions and icosians | [b13_quat.py](code/b13_quat.py) | [120 quaternions](HTML/ch17_icosian.html) |
| [18](chaps/ch18-count.md) | Counting: Pascal's triangle, integer lots, permutation test | [b13_count.py](code/b13_count.py), [b13_wave_en.py](code/b13_wave_en.py) ([日本語](code/b13_wave.py)) | [Counting by lot](HTML/ch18_kuji.html), [Waves, not points](HTML/ch18_wave_slit.html) |
| [19](chaps/ch19-search.md) | Searching: bisection and shortest paths (amoeba) | [b13_search.py](code/b13_search.py) | [The amoeba searches](HTML/ch19_amoeba.html) |
| [20](chaps/ch20_chiral.md) | Asymmetric synthesis: left and right differ by one | [b13_chiral.py](code/b13_chiral.py) | [Product of the Soai reaction in 3D](HTML/ch20_chiral.html) |

[Introduction](chaps/intro.md) · [Appendix: function index](chaps/appendix.md) · [Extras](chaps/omake.md)

Each figure is a single HTML file. GitHub shows the source, so download the repository and open the files in a browser. Only the fonts are loaded from Google Fonts; offline, your local fonts are used instead.

### Extra figures

| Figure | File |
|---|---|
| Calabi–Yau on integer addresses | [calabi_yau_25.html](HTML/calabi_yau_25.html) |
| Checkerboard wave function | [checkerboard_wave.html](HTML/checkerboard_wave.html) |
| From a point to beyond the 600-cell | [dimension_ladder.html](HTML/dimension_ladder.html) |
| Hive-style delivery center | [hive_center.html](HTML/hive_center.html) |
| Integer Lorenz attractor | [lorenz_integer.html](HTML/lorenz_integer.html) |
| Quadric surfaces from integer shells | [quadric_shells.html](HTML/quadric_shells.html) |

### morc calculators

Browser calculators that use only addition and comparison. `0.1 + 0.2` gives 0.3.

- Scientific calculator: [English](HTML/morc_calc_en.html) / [日本語](HTML/morc_calc.html)
- morc mini: [English](HTML/morc_mini_en.html) / [日本語](HTML/morc_mini.html)

## Use as a Claude plugin

With the plugin installed, Claude can run the book's code and show the animated figures.

**Claude Code**

```bash
claude plugin marketplace add morcb13-bit/B13-Library
claude plugin install b13-library@morc-b13
```

To update:

```bash
claude plugin update b13-library@morc-b13
```

**Claude app (paid plans)**

Zip the `plugin/b13-library` folder and upload it as your own plugin from Customize → Plugins.

**Example requests**

- "Use the B13 library to compute 2026 ÷ 7 with addition only."
- "Write 100 in Zeckendorf form."
- "Find 2 to the power 2026 modulo 13, using addition only."
- "Show me the sieve figure from Chapter 7."

## License

[MIT License](LICENSE). You are free to use, modify and redistribute this work.
