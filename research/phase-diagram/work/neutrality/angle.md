# 对称两端的二荷差与可见角核

**研究推导，待复核。** 将[二荷增速](bisector.md)中的端点比较用于任意距离和对称的磁窗。在三维均匀图上得到只依赖 $N$ 和最近邻点积的显式下界。

## 交换两端的不变窗

有限零场球面铁磁图，固定两点 $i,j$，有交换两点的自同构。取非负表 $f$ 在该自同构下不变，$W=\sum f_l s_l$。写 $x=s_i\cdot s_j$ 以及
$$
    P_i=\frac{N(W\cdot s_i)^2-|W|^2}{N-1},\qquad
    P_{ij}=\frac{N(W\cdot s_i)(W\cdot s_j)-x|W|^2}{N-1}.
$$
以下公式也适用于 $f$ 只在自由鬼点为一。置 $g=\langle x\rangle$，
$$
      u=\frac{\langle x(1-x^2)(1+x)\rangle}
              {\langle(1-x^2)(1+x)\rangle},\qquad
      v=1-\frac{(N-1)(1-g)}{N-g^2}.
$$
有
$$
       \boxed{\quad
           N\langle P_{ij}-P_i\rangle
              \ge \frac{2}{1+u}\langle P_{ij}-x P_i\rangle
              \ge \frac{2}{1+v}\langle P_{ij}-x P_i\rangle
              \ge0 .
        \quad}                                                       \tag{1}
$$

沿用[固定边 (3)](bisector.md#固定一条边的两端)，把 $a,b,d$ 分别定义为 $W$ 在和轴、差轴和任一剩余轴上平方的条件均值。两种比较仍成立。确实，给鬼点加荷的操作改成沿非负表 $f$ 微分，固定点本身的确定贡献可把 $F$ 的生成函数另乘 $\exp(t f_i(1+z))$。也可把固定点先接两条任意强的复制边，在复制点上使用标签再取极限。单空轴比较时和差变量在 $W$ 的线性组合里使用相同权，差轴均值仍为零。此处 $a+b+(N-2)d$ 是给定两端后 $|W|^2$ 的条件均值，不必是一。

于是[两式 (4)](bisector.md#相邻二荷与单点二荷)仍成立。以 $a-b=(1+x)Q(x)$ 代入并略去 $d-b\ge0$ 的项，第一步只需按 $1-x^2$、$1+x$ 与 $Q$ 的积重权后，$x$ 均值不超过 $u$。这正由 $Q$ 不增给出，包括对有界截断取极限。若 $Q$ 恒零则第一步直接成立。

为界 $u$，先只乘 $1+x$。按[夹角核分解](../interface/spare.md#一条坐标线)，包含直接边的密度也是正数乘 $e^{J_{ij}x}$ 及若干 $1+a_l x$ 的乘积，$a_l\in[0,1)$。在再乘 $1+x$ 后，给定 $|x|$ 时 $x$ 的均值非负并随绝对值不减。故再乘 $1-x^2$ 只能使均值下降。由[实际磁化的单端比](../inequality/ratio.md#有限图)固定一端可得
$$
            \operatorname{Var} x\le
                             \frac{(1-g^2)^2}{N-g^2}.
$$
确实原式给 $(N-1)\operatorname{Var} x\le(1-g^2)(1-g^2-\operatorname{Var} x)$。因此 $u\le g+\operatorname{Var} x/(1+g)\le v$，证明 (1)。

## 真实场中的最近邻系数

在[原周期图](bisector.md#结论)上，$C=C_2$，$A$ 为近邻同号二荷，$T=\langle X_iY_i^2\rangle$。鬼点取为 $W$，由根的分部及 (1)，
$$
   \boxed{\quad \lambda_h-3\beta
       =3\beta\left(\frac AC-1\right)
       \ge \frac1{1+v}\left(1-\frac{hT}C\right) .\quad}             \tag{2}
$$
这在任意翻转不变的最近邻平移图上有相同的逐方向推导，立方对称性只用在合并六条边时。

特别地，若周期趋于无穷、齐次场趋零、逆温度趋向某个零磁化点，且 $M/h\to\infty$，则 $hT/C\to0$。$g$ 的上极限至多 $.3406$，由[唯一平移不变态](../../input/README.md#哪些温度必须分清)和[球形界](../erosion/spherical.md)。于是有
$$
    \liminf(\lambda_h-3\beta)
        \ge \left(2-\frac{.6594(N-1)}{N-.3406^2}\right)^{-1}.
$$
例如 $N=3$ 时超过 $.648$，随 $N$ 增大其下界趋于 $1/1.3406$。同一系数的上界见[固定荷严格上界](../doubling/upper.md)。这些是同一温度的两种标记之比，尚未比较两种温度下的磁化。
