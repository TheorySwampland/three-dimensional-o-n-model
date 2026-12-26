# 贴边亏损在全部高度的单向比较

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。设 $d=\Delta-1/2\in(0,1/4)$。对内部磁词截锥或外楔交，分别取对应的[解析向量](../atlas/causal.md#有方向的嵌入) $\mathfrak u$。记
$$
    \ell(Y)=1-\|\mathfrak u(iY)\|^2,\qquad b(t)=1-\|\mathfrak u(t+i)\|^2 .
$$
$b$ 在内部是[质量导数乘子](../atlas/lower.md#结论)，在外部是[外楔交的质量差](../atlas/causal.md#质量差与零半径)。记所选半径的单高斯亏损为 $\delta$，则 $\delta\asymp_d\ell(1)$ 由[实轮廓比较](profile.md)得到。

## 结论

有只依赖 $d$ 的常数 $C_d<\infty,\ c_d>0$，使
$$
 \boxed{\begin{aligned}
         \sup_{1\le Y\le L}\ell(Y)&\le C_d\,\ell(L)
                                                &&(L\ge1),\\
         b(t)&\ge \frac{c_d}{1+|t|}
                  \sup_{1\le Y\le 1+|t|}\ell(Y)
                   \ \ge\ \frac{c'_d\delta}{1+|t|}
                                                &&(t\in\mathbb R).
 \end{aligned}}                                                      \tag{1}
$$
因此以 $\ell_\infty$ 为[无限高度的极限](../atlas/limit.md#不必选择子列)，有
$\sup_{Y\ge1}\ell(Y)\le C_d\ell_\infty$。这里没有断言 $\ell$ 逐点递增。与[整锥一阶矩决定的锐高频下界](../atlas/lower.md)相比，(1) 的常数只用 $d$，允许在任何有限频率使用，但未追求无穷端的最佳系数。

以下沿用[同一枚角测试](angular.md)的 $A_1,D_L,P_L,f_L,N$。只需证明第一行。第二行用 Schwarz–Pick 即得，具体地对 $z=t+i$、$w=iL$，向 $\mathfrak u(z)$ 的单位方向投影，由标量 Schwarz–Pick 或[竖直比较的同一计算](../atlas/lower.md#从固定复角到高度一)，
$$
   1-\|\mathfrak u(z)\|^2
       \ge \tfrac1{16}\left(1-
                   \left|\frac{z-w}{z-\bar w}\right|^2\right)
                                  (1-\|\mathfrak u(w)\|^2).
$$
若 $\mathfrak u(z)=0$ 则直接成立。括号为 $4L/(t^2+(1+L)^2)$，取 $L=1+|t|$ 即得。

## 只在当前最大值处逼近指数窗

固定 $n=64$。对 $0<\epsilon<1/2$ 令
$$
      g_\epsilon(p)=\frac1{1/2-ip}
                       \left(\frac{-ip}{\epsilon/2-ip}\right)^n .
$$
这是[第一类动量窗](angular.md#测试空间)。按 $k_g$ 的归一，有
$$
          \frac{k_{g_\epsilon}(2x)}{\sqrt\pi}
                   =e^{-x}+\epsilon\,v_\epsilon(\epsilon x)
                                      \qquad(x>0),                 \tag{2}
$$
其中 $\sup_{\epsilon<1/2} N(v_\epsilon)<\infty$。确实由二项式展开及指数卷积，右侧第二项是 $e^{-x}$ 与 $\epsilon v(\epsilon x)$ 在半轴的卷积，
$$
            v(t)=\sum_{j=1}^n(-1)^j\binom nj
                                   \frac{e^{-t}t^{j-1}}{(j-1)!}.
$$
所以 $v_\epsilon$ 是 $v$ 与概率核 $\epsilon^{-1}e^{-t/\epsilon}\mathbf1_{t>0}$ 的卷积。把 $v$ 以零延拓，分布导数的总变差为 $\|v'\|_1+|v(0+)|$，给出 (2) 的一致界。

给定 $L\ge1$，取 $Y\in[1,L]$ 使 $\ell(Y)$ 达到该段的最大值。若 $\epsilon Y\ge1$，由[尺度化误差 (1)](angular.md) 和
$$
        D_Y\big(\epsilon v_\epsilon(\epsilon\,\cdot)\big)
                      =\sqrt\epsilon\,D_{\epsilon Y}v_\epsilon
$$
可得
$$
       \|A_1 D_Y(\epsilon v_\epsilon(\epsilon\,\cdot))\|
             \le \sqrt{\epsilon\ell(Y)/2}\,N(v_\epsilon).
$$
选定与 $L,Y$ 无关的 $\epsilon$，使右侧至多为 $\tfrac14\sqrt{\ell(Y)/2}$。这一步保留了小频端修正的实际宽度。仅按未伸缩的 $N$ 估计时，修正的一阶绝对积分未必小。

## 向后续截面传递

取一枚实光滑紧支角窗 $h$，远离 $q=0$ 且 $h(0,1)=1/\sqrt{2\pi}$，用 (2) 的固定 $g_\epsilon$ 制备[测试 (4)](angular.md#测试空间)的 $\zeta$。由[一致收敛 (11)](angular.md#轮廓的一致控制)，存在只依赖这些固定选择和 $d$ 的 $Y_0\ge1/\epsilon$ 及 $(0,1)$ 的一片固定邻域，使对全部 $Y\ge Y_0$ 及此邻域中的 $(y,q)$ 有
$$
       N\left(f_Y(y,q,\cdot)-\frac{k_{g_\epsilon}(2\,\cdot)}
                                             {\sqrt\pi}\right)<1/4 .
$$
若当前最大值达到的高度 $Y\ge Y_0$，则前一节及指数窗的精确范数给
$$
                 \|A_1D_Y f_Y(y,q,\cdot)\|\ge\tfrac12\sqrt{\ell(Y)/2} .
$$
由[实投影的积分式及单向比较 (2)–(3)](angular.md#结论)，
$$
        c_d\ell(Y)\le\|P_Y\iota\zeta\|^2
                        \le\|P_L\iota\zeta\|^2\le C_d\ell(L).
$$
若 $Y<Y_0$，在此紧段用竖直 Schwarz–Pick 得 $\ell(Y)\le4Y_0\ell(1)$。此时用[固定高度的全备逼近](dense.md#结论所需的轮廓)已有 $\ell(1)\le C_d\ell(L)$。两种情形均得到 (1) 第一行。

本页未把 $\ell_\infty$ 或 $\delta$ 证为零，也未将内外半径的损失认成相同。
