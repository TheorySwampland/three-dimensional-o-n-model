# 任意角表射线的正测度与同序角导数

**研究推导，待复核。** 有限铁磁 XY 图，沿用[端角子集](sector.md)的记号。固定两张实表 $a,b$，令 $d=\operatorname{osc}a>0$。称它们同序，指 $(a_i-a_j)(b_i-b_j)\ge0$。同一张表总与自身同序。记
$$
      D(\alpha)=-\log[Z(\alpha)/Z(0)],\qquad
      T(b,a)=b^{\mathsf T}D''(0)a .
$$
这里 $D'$ 与 $D''$ 分别是角梯度和 Hessian。没有图的维数限制。

## 混合导数

若两表同序，则对 $0\le s d<\pi$，
$$
 \boxed{\qquad
    \frac{\sin(sd)}{d}\,T(b,a)
          \le b\cdot D'(s a)
          \le \frac{2\tan(sd/2)}d\,T(b,a).
      \qquad}                                                       \tag{1}
$$
在 $0\le sd\le\pi/2$ 还有
$$
           b^{\mathsf T} D''(s a)a\ge\cos(sd)\,T(b,a).                \tag{2}
$$
尤其将外角从低到高排序，$b$ 可取任一高端截段的指标，不要求该截段内各角相等。$T(b,a)$ 非负，因为它是对齐时各对标签的横向核乘两个角差的积之和。

令 $b=a$ 并积分。对 $0\le s d\le\pi$，
$$
           \boxed{\qquad
              \frac{1-\cos(sd)}{d^2}\,T(a,a)
                     \le D(s a)\le\frac{s^2}2 T(a,a).
             \qquad}                                                \tag{3}
$$
上界引自[任意实角](../../walsh/finite/opposite.md#任意相位)，不需要弧长限制。此处沿**任意**角表都得到闭半圆上的下界，不需要把角表压成两组。对有号角 $s$ 用同时反号即可。注意 (2) 的一个方向就是当前角表本身，而[子集曲率](sector.md#复源扇形)的两个方向均为同一子集的指标。

## 正测度

先取任意非零齐次实稳定多项式 $P$，系数非负，给定正实权 $x_i$。平移缩放后令 $0\le a_i\le1$，先要求 $\operatorname{osc}a<1$。用主支复幂，写
$$
    F(z)=\left.\partial_u
               \log P\big((x_i z^{a_i} e^{u b_i})_i\big)\right|_{u=0}
                 \qquad(z\notin(-\infty,0]).
$$
则有有限正测度 $\mu$ 使
$$
               F(z)=F(0+)+\int_0^\infty\frac{z}{z+r}\,d\mu(r).
                                                                        \tag{4}
$$
关键是 $F$ 把上半平面送入上闭半平面。确实可在同序排序后把 $b$ 写成一个常数加高端截段指标的非负组合，常数项只贡献实常数。对一个截段 $B$，取 $\arg z=\theta\in(0,\pi)$，把 $B$ 的变量再共同乘复数 $w$。所得一元多项式的非零根 $-r_l$ 满足
$$
  \theta\big(\min_{i\notin B}a_i-\max_{i\in B}a_i\big)
            \le \arg r_l\le
  \theta\big(\max_{i\notin B}a_i-\min_{i\in B}a_i\big)\le0 .
$$
事实上，若 $\arg r_l$ 在区间外，取 $w=-r_l$，两组的相位仍可共同放进一个开半圆。具体地 $B$ 内的相位先加 $\arg r_l$，若整体越过另一组的上端，便再减 $\pi$；若整体低于另一组的下端，便再加 $\pi$。每组原相位跨度小于 $\pi$，且两组原相位已按序排列，取主值 $-\pi<\arg r_l\le\pi$ 即得所述开半圆。由齐次性和稳定性不可能有根。于是相应的 $F(z)$ 为零根重数加上各 $1/(1+r_l)$，虚部非负。

再说明积分表示。$F$ 是实次幂有限和的商，在负实轴上侧和下侧都有连续边值，因为要求了严格小于一的振幅。它在零点和无穷远趋于实常数，误差分别为 $O(|z|^\epsilon)$ 和 $O(|z|^{-\epsilon})$，某个 $\epsilon>0$ 由相邻不同幂次之差给出。对 $(F(z)-F(0+))/z$ 在割平面上绕负实轴用 Cauchy 公式，大、小圆的贡献都趋零。由共轭对称得到 (4)，其中
$$
                  d\mu(r)=\frac{\Im F(-r+\mathrm i0)}{\pi r}\,dr .
$$

## 从实幂到端角

在 (4) 中令 $z=e^{\mathrm i s}$，$0\le s<\pi$。每一项在 $s=0$ 的对数变量导数为 $r/(1+r)^2$，而在 $s$ 处的虚部为
$$
        \frac{r\sin s}{1+2r\cos s+r^2}
       =\frac{r}{(1+r)^2}\,
                \frac{\sin s}{1-2r(1-\cos s)/(1+r)^2}.
$$
后一个因子介于 $\sin s$ 和 $2\tan(s/2)$ 之间，在 $[0,\pi/2]$ 的导数至少为 $\cos s$。因此 $\Im F(e^{\mathrm i s})$ 及其导数分别满足 (1)、(2) 中 $d=1$ 的界，其中 $T(b,a)$ 暂解为 $F'(1)$。令 $\operatorname{osc}a\uparrow1$，在每个固定 $s<\pi$ 内连续取极限，再恢复一般的 $d$ 和常数平移。

取 XY 的[实稳定源表](sector.md#代入真实外角)，所有外变量按各自端角赋相位。清分母固定单项式只给 $F$ 加实常数。$\Im F(e^{\mathrm i s})$ 是真实角配分的负对数沿 $b$ 的导数，因为角导数等于对数变量导数乘 $\mathrm i$。截断趋于无穷时有限图配分连同两阶导数收敛，真实外角配分严格为正，故得 (1)、(2)。端点 $sd=\pi$ 的 (3) 用连续性。直接钉扎有限图中多个点时，可将这些点同角钉扎场的强度送至无穷。
