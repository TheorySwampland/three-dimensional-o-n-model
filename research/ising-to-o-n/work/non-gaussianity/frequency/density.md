# 任意接近一的下密度与全尺度平方根对数界

**研究推导，待复核。** 在[任意历史幂次的预算 (1)](budget.md)的条件下，三维周期磁化率端点，任意有限 $N\ge2$。不假设 W 或幂律。记
$$
        a_j=2^{4j} C_J(2^j),\qquad
        d_j=\log_+(1/a_j)
$$
其中对数用自然底，$C_J(n)=-E[j_0(0)j_0(ne_0)]$。有
$$
 \boxed{\begin{aligned}
      \#\{1\le j\le n:d_j>t\}&\le C n/t
                         &&(n\ge1,\ t>0),\\
      C_J(R)&\ge c R^{-4}\exp[-C\sqrt{\log(2R)}]
                         &&(R\ge1).
 \end{aligned}}                                                      \tag{1}
$$
因此对每个 $\epsilon>0$，取 $c_\epsilon=\exp(-C/\epsilon)$，法向流满足 $a_j\ge c_\epsilon$ 的二进尺度有至少 $1-\epsilon$ 的下密度。相同半径的横向谱 $2^j b(2^j)$ 有同阶下界，见[横向谱比较](bound.md#不要求历史上界的量)。均匀地，任何 $0<p<1$ 下 $n^{-1}\sum_{j\le n}d_j^p$ 有界。

这把[原先的正密度](../../ward/density.md)加强到任意接近一，并从[全尺度估计](../../ward/peak.md)指数的根号内去掉一个 $\log\log$。固定一个严格正的门槛时，这里没有推出密度恰为一。

## 两种向内斜率

置 $x_j=-\log g(2^j)$，$y_j=-\log a_j$，并写
$$
         b_j^* = x_j-x_{j-1}+(y_j-y_{j-1})_+,\qquad
         L_j=\max_{0\le i<j}\frac{\sum_{l=i+1}^j b_l^*}{j-i}.
$$
$x_j$ 不减，$y_j-y_{j-1}\ge-4\log 2$。由 $g(2^n)\gtrsim2^{-2n}$ 及[原全尺度下界](../../ward/peak.md)给的 $y_n\le Cn$，
$$
                      b_j^*\ge0,\qquad\sum_{j=1}^n b_j^*\le C n.    \tag{2}
$$
取 $\rho=\delta=1+L_j/\log 2$。在[预算 (1)](budget.md#任意幂次的磁端和法向流历史预算)中置 $R=2^j$。若两个最大值只在二进半径上取，则磁端最大值为一，角流最大值为 $a_j$。一般整数半径向下取到二次幂，用 $g,C_J$ 不增，至多另付 $2^\rho,2^{4+\delta}$。所以
$$
                       d_j\le C(1+L_j).                            \tag{3}
$$
这是同一个尺度的两个历史量，不需把两类纪录先同步选定。

对任意 $u>0$，取 $L_j>u$ 的最右指标及一个见证区间 $(i,j]$，删去区间内所有指标，再从余下最右指标继续。这样所取区间互不相交，总长度至少为被覆盖指标数。每段代价严格超过其长度乘 $u$。由 (2)、(3) 得 (1) 首式，分数阶矩由尾积分得到。

## 一个很小的值必须持续

若 $d_j=D$ 充分大，则
$d_{j+k}\ge D-4k\log 2$。在
$0\le k\le \lfloor D/(12\log2)\rfloor$
内都大于 $D/2$。用 (1) 首式到该段右端，得到
$D\lesssim (j+D)/D$，即 $D\lesssim1+\sqrt j$。整数半径向上取二次幂再用 $C_J$ 不增，得 (1) 次式。

这两项结论也可传给二荷下界。按[实标签移动](../twoplane/current.md#同一距离的比较)，有 $b_R^2\gtrsim C_J(R)$，故
$$
        b_R\gtrsim R^{-2}\exp[-C\sqrt{\log(2R)}],
        \qquad
        \#\{1\le j\le n: 2^{2j} b_{2^j}<e^{-t}\}\lesssim n/t .
$$
此处 $b_R$ 是二荷轴值平方根，与前面的流谱 $b(R)$ 不同。
