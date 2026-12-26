# B13 ライブラリー

[English](README.md) | 日本語

整数の足し算と大小の比較を土台に、四則から三角関数、最短路までを組んだ Python のコードと、動く図です。
Zenn の本『Nature Knows Only Addition ― 動く図で読む足し算だけの数学 ―　B13ライブラリー』の本文・コード・図を、ここにまとめています。

- 本：[Zenn（morc_b13）](https://zenn.dev/morc_b13)
- ライセンス：[MIT](LICENSE)

## すぐ試す

必要なのは Python 3 だけです。

```bash
git clone https://github.com/morcb13-bit/B13-Library.git
cd B13-Library/code
python3 b13_quickstart.py    # 最初の一本。最後に「合格 / PASS」と出れば正しく動いています
python3 b13_repl.py          # 平衡13進の対話電卓
```

```
b13> 2026 / 7
商   / quotient  : (+2,−4,+3)₁₃ = 289
余り / remainder : (+3)₁₃ = 3
検算 / check     : 289 × (7) + (3) = 2026
OK
```

平衡13進は、一桁に −6 から +6 までを使う13進数です。(+2,−4,+3)₁₃ は 2×169 − 4×13 + 3 = 289 と読みます。

git の入れ方や、ZIP で受け取る方法は [INSTALL_UBUNTU.md](INSTALL_UBUNTU.md)（11言語）にあります。

## 計算の決まり

- 数は**整数**で持ちます。小数は、大きな目盛り（10⁴⁰ など）を付けた整数で表します。
- 引き算は「符号を裏返して足す」、掛け算は「足すのを繰り返す」で組みます。
- 足し算で組めるものを、速さのために `*` や `//` で書いた所があります。
- 10進の表示は、人が確かめるための読みです。

浮動小数を使うのは、次の所だけです。

| コード | 使う所 |
|---|---|
| b13_wave.py | 床の番地の置き場所、壁・スリット・縁の帯の位置決め、幕の組分け |
| b13_search.py | 床の番地の置き場所、壁・種・餌の位置決め |
| b13_quat.py | 実行例で、Z[φ] の数の大小を比べて並べる所 |

## 中身

| フォルダ | 内容 |
|---|---|
| [`code/`](code/) | 各章の Python コード21本と、入口の2本（`b13_quickstart.py`、`b13_repl.py`）、英語版の `b13_wave_en.py` |
| [`chaps/`](chaps/) | 本の本文（序章、第1〜20章、付録、おまけ） |
| [`HTML/`](HTML/) | 動く図29枚と、ブラウザで動く電卓 |
| [`plugin/b13-library/`](plugin/b13-library/) | Claude 用のプラグイン |

各章のコードは、単独で走らせると実行例を出します。

```bash
cd code
python3 b13_arith.py
```

### 章・コード・動く図

| 章 | 主題 | コード | 動く図 |
|---|---|---|---|
| **第1部** | **数を書く** | | |
| [1](chaps/ch01-balanced.md) | 平衡13進と平衡5進 | [b13_balanced.py](code/b13_balanced.py) | [平衡の文字盤](HTML/ch01_balanced_dials.html) |
| [2](chaps/ch02-phi.md) | 平衡φ進と Zeckendorf | [b13_phi.py](code/b13_phi.py) | [φの繰り上がり](HTML/ch02_phi_carry.html) |
| [3](chaps/ch03-phase.md) | BASE=3120 の位相 | [b13_phase.py](code/b13_phase.py) | [3120番地の輪](HTML/ch03_phase_ring.html) |
| **第2部** | **演算** | | |
| [4](chaps/ch04-arith.md) | 四則 | [b13_arith.py](code/b13_arith.py) | [平衡13進の筆算](HTML/ch04_long_arith.html) |
| [5](chaps/ch05-logic.md) | 半加算器・5桁の加算器・計算尺 | [b13_logic.py](code/b13_logic.py) | [振幅の半加算器](HTML/ch05_half_adder.html)、[13の計算尺](HTML/ch05_slide_rule.html) |
| [6](chaps/ch06-modular.md) | 互除法・剰余・逆元・べき乗の剰余 | [b13_modular.py](code/b13_modular.py) | [互除法の長方形](HTML/ch06_euclid.html) |
| [7](chaps/ch07-residue.md) | 平方剰余・ピサノ周期・篩 | [b13_residue.py](code/b13_residue.py) | [フィボナッチの輪](HTML/ch07_pisano_ring.html)、[跳んで印をつける篩](HTML/ch07_sieve.html) |
| [8](chaps/ch08-zphi.md) | Z[φ]：ノルム・単数・φ倍 | [b13_zphi.py](code/b13_zphi.py) | [φ倍で跳ぶ格子](HTML/ch08_phi_lattice.html) |
| [9](chaps/ch09-roots.md) | 根：√n・連分数・ペル方程式 | [b13_roots.py](code/b13_roots.py) | [√nの長方形](HTML/ch09_sqrt_rect.html) |
| **第3部** | **関数** | | |
| [10](chaps/ch10-explog.md) | 指数と対数 | [b13_explog.py](code/b13_explog.py) | [複利と二乗の対数](HTML/ch10_exp_log.html) |
| [11](chaps/ch11-trig.md) | 三角関数：虚数を使わない回転 | [b13_trig.py](code/b13_trig.py) | [組で回す円](HTML/ch11_rotate.html) |
| [12](chaps/ch12-hyper.md) | 双曲関数と双曲回転 | [b13_hyper.py](code/b13_hyper.py) | [円と双曲線の回転](HTML/ch12_hyperbolic.html) |
| [13](chaps/ch13-constants.md) | 定数 π・e・φ・√5・ln2 を3120で展開 | [b13_constants.py](code/b13_constants.py) | [3120の目盛りで読む定数](HTML/ch13_constants_3120.html) |
| **第4部** | **変化と変換** | | |
| [14](chaps/ch14-diffsum.md) | 差分と和（微分と積分） | [b13_diffsum.py](code/b13_diffsum.py) | [差分と和](HTML/ch14_diff_sum.html) |
| [15](chaps/ch15-recur.md) | 漸化式と畳み込み | [b13_recur.py](code/b13_recur.py) | [二つ前から作る列](HTML/ch15_recur_conv.html) |
| [16](chaps/ch16-phintt.md) | φ-NTT と coneFFT | [b13_phintt.py](code/b13_phintt.py) | [十の番地で回す](HTML/ch16_phi_ntt.html) |
| **第5部** | **形・数える・探す** | | |
| [17](chaps/ch17-quat.md) | 四元数とイコシアン | [b13_quat.py](code/b13_quat.py) | [120 個の四元数](HTML/ch17_icosian.html) |
| [18](chaps/ch18-count.md) | 数える：パスカルの三角形・整数のくじ・並べ替えの判定 | [b13_count.py](code/b13_count.py)、[b13_wave.py](code/b13_wave.py)（[English](code/b13_wave_en.py)） | [くじで数える](HTML/ch18_kuji.html)、[点ではなく波で](HTML/ch18_wave_slit.html) |
| [19](chaps/ch19-search.md) | 探す：二分法と最短路（アメーバ） | [b13_search.py](code/b13_search.py) | [アメーバは探す](HTML/ch19_amoeba.html) |
| [20](chaps/ch20_chiral.md) | 不斉合成：右と左の一個差 | [b13_chiral.py](code/b13_chiral.py) | [硤合反応の生成物の立体](HTML/ch20_chiral.html) |

[序章](chaps/intro.md)・[付録（関数の索引と在処の表）](chaps/appendix.md)・[おまけ](chaps/omake.md)

動く図は HTML 一枚です。GitHub 上ではソースが表示されるので、リポジトリを手元に置いてブラウザで開いてください。文字の書体だけは Google Fonts から読み込みます（つながっていなければ、手元の書体で表示されます）。

### 別冊付録の動く図

| 図 | ファイル |
|---|---|
| 整数番地のカラビ・ヤウ | [calabi_yau_25.html](HTML/calabi_yau_25.html) |
| 市松の波動関数 | [checkerboard_wave.html](HTML/checkerboard_wave.html) |
| 点から600胞体の先へ | [dimension_ladder.html](HTML/dimension_ladder.html) |
| ハチ型配送センター | [hive_center.html](HTML/hive_center.html) |
| 整数のローレンツ・アトラクタ | [lorenz_integer.html](HTML/lorenz_integer.html) |
| 整数殻の二次曲面 | [quadric_shells.html](HTML/quadric_shells.html) |

### morc 電卓

ブラウザで動く、足し算と大小の比較だけの電卓です。`0.1 + 0.2` は 0.3 になります。

- 関数電卓：[日本語](HTML/morc_calc.html) / [English](HTML/morc_calc_en.html)
- 答え一発 morc ミニ：[日本語](HTML/morc_mini.html) / [English](HTML/morc_mini_en.html)

## Claude のプラグインとして使う

入れると、Claude が本のコードを走らせて計算し、動く図を出せるようになります。

**Claude Code**

```bash
claude plugin marketplace add morcb13-bit/B13-Library
claude plugin install b13-library@morc-b13
```

新しい版を受け取るとき：

```bash
claude plugin update b13-library@morc-b13
```

**Claude のアプリ（有料プラン）**

`plugin/b13-library` フォルダを zip にまとめ、Customize → Plugins から自作のプラグインとしてアップロードします。

**頼み方の例**

- 「B13ライブラリで 2026 ÷ 7 を足し算だけで計算して」
- 「100 を Zeckendorf で表して」
- 「2 の 2026 乗を 13 で割った余りを、足し算だけで」
- 「第7章の篩の動く図を出して」

## ライセンス

[MIT License](LICENSE)。自由に使い、改変し、配ることができます。
