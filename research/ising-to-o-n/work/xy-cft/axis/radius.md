# 所有更远方向共用的有效半径

**研究推导，待复核。** 三维零场自由 XY，取 $\beta_\chi$。记 $G$ 为点积二点，$g(t)$ 为第一坐标轴上正转移给出的 Laplace 插值。用最大范数 $|\cdot|$，欧氏模长记为 $|\cdot|_2$。设
$$
   m(t)=-(\log g)'(t),\qquad
      D(t)=\min\{t,\,1/m(t/2)\},\qquad t\ge1.
$$
由于 $\log g$ 凸，$m$ 非增，故 $D$ 非减。由轴向对数凸及[临界下界](../../infrared/scale.md)，
$$
        m(t/2)\le \frac4t\log\frac{g(t/4)}{g(t/2)}
                              \lesssim \frac{\log(2+t)}t.
$$
这比按[相对差分](../../large-charge/relativegradient.md)直接取得的 $t/\log^2 t$ 更大，且无需把未来各壳的损失向前平滑。

## 格点上两条估计

取 $t=|x|$。有
$$
 \boxed{\begin{aligned}
   |\log G(y)-\log G(z)| &\lesssim |y-z|/D(t)
                      &&(y,z\in x+Q_{t/4}),\\
   P(x)+\sqrt{K(x)} &\lesssim G(x)/\Theta_{\max(1,D(t))}
                      &&
 \end{aligned}}                                                       \tag{1}
$$
其中 $P,K,\Theta$ 为[定向两端](../virial/ratio.md)的一访、二荷二点及单调荷比，仍可取任意固定 $3/2<\rho<3$。此外第二式对 $x+Q_{cD(t)}$ 内每点同时成立，右端保留 $x$，其中 $c>0$ 为充分小的固定常数。

由[格点旋转误差 (1)](../kelvin/aperture.md)，每个 $w\in x+Q_{t/4}$ 有
$$
                   G(w)=g(|w|_2)+O(t^{-5/2}).
$$
主项与实际值均至少为 $c t^{-3/2}$，由[严格逐点下界](strict.md)和轴单调性。故取对数后误差 $O(1/t)$。在所取区域内，$\log g(|w|_2)$ 沿任意线段的斜率绝对值至多 $m(t/2)$ 乘欧氏速度，而不同格点的距离至少为一。这证明第一行。

在[定向两端 (2)–(5)](../virial/ratio.md#定向两端)的证明取 $T=c_1D(t)$，$c_1$ 足够小。该段的三次反射、递推及内尺度选择只使用 $T\le t/100$ 与
$G(x+v)\asymp G(x)$ 对 $|v|\le T$ 成立。第一行已给出这两项。特别反射后小位移的读数直接可比，未先用 $D(|x+v|)$。所以该段的一访和二荷最大值递推照用，得第二行。对同邻域各点可取共同的 $T/2$ 作起始半径，再用[荷比的固定倍数比较 (1)](../virial/ratio.md)。

## 对任意远端的推论

若 $g(\lfloor dR\rfloor)\gtrsim a_R=X_R/R^3$，固定 $d>0$，则对任意固定 $c>0$ 有
$$
              D(t)\gtrsim_{c,d} R\qquad(t\ge cR).
$$
确实 $g(cR/4)\lesssim_c a_R$，$g(cR/2)\gtrsim_{c,d} a_R$，最后一式在必要时用轴对数凸外推。再用 $m$ 的割线估计。特别每个[非高斯联合纪录](../virial/slope.md) $R=2^j,\ j\in\mathcal E$ 均有此性质。

故以下各页中的 $T(p)\ge cR$ 都可换成 **$|p|\ge cR$**，无需另选 $\mathcal E_*$，也不要求 $|p|/R$ 有上界。证明中只需把远腿的相对差分和一访上界换成 (1)。

* [同号点裂 (2)](scale.md)的两枚远点可取任意方向与距离。
* [单臂换端 (1)](exchange.md)和[外段独立 (1)](suffix.md)的远端无需方向条件。后一页仍取有限 $p$，并相应选取外段截断半径。
* [时间标记双臂 (1)](palm.md)的两枚可换远端也无须方向条件，含无穷远。
