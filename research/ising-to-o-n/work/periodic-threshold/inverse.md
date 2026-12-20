# 跨温度的磁化率平方倒数

## 统一估计

取三维最近邻单位球面模型，固定 $N\ge3$，逆温度在任意正紧区间 $I$ 中。边长 $L\ge4$ 为偶数，$h\in[0,1]$ 是无量纲均匀同轴场。用 $K(x)$ 表示任一共同横向轴的二点，$M_L(h)$ 为根磁化，记
$$
       S_L=\sum_x K(x)
       =\begin{cases}M_L(h)/h & (h>0),\\ \chi_L/N &(h=0).\end{cases}
$$
$\chi_L$ 为零场点积磁化率。则有 $C=C_{N,I}$ 使
$$
 \boxed{\qquad
      |\partial_\beta S_L|\le C S_L^3,\qquad
      |\partial_\beta (S_L^{-2})|\le 2C .
 \qquad}                                                             \tag{1}
$$
令 $\chi$ 为零场周期极限的点积磁化率，$M(h)$ 为正场体磁化。于是在 $I$ 内
$$
 \left|\frac1{\chi(\alpha)^2}-\frac1{\chi(\beta)^2}\right|
 \le C'|\beta-\alpha|,\qquad
 \left|\frac{h^2}{M_\alpha(h)^2}-\frac{h^2}{M_\beta(h)^2}\right|
 \le C'|\beta-\alpha|\quad(0<h\le1),                                 \tag{2}
$$
以 $1/\infty=0$ 计算。特别在任一 $\chi(\beta_0)=\infty$ 的点旁，
$$
 \chi(\beta)\ge c\,|\beta-\beta_0|^{-1/2},\qquad
 \frac{M_\beta(h)}h\ge
           \frac c{\sqrt{|\beta-\beta_0|+h}}\quad(0<h\le1).          \tag{3}
$$
在 $N=3,4$ 时[逐键的倾斜轴比较](../phase-diagram/reciprocal.md)已有一次倒数的更强结论。这里不需要两块振幅的格条件。

## 证明

[横向核在磁化率尺度的指数尾](interior.md#横向核在磁化率尺度的指数尾)给出
$$
                 \sum_x e^{c d(0,x)/S_L} K(x)\le2 S_L .             \tag{4}
$$
用最短周期图距离 $d$。$S_L\ge K(0)\ge c_0>0$ 由单点条件密度比可得，故该文的对数指数率可换成 $c/S_L$。先在 $h>0$ 证明 (4)，固定有限图按连续性得到 $h=0$ 的同式。由 Cauchy–Schwarz 及三维体积增长，
$$
           \sum_x \sqrt{K(x)}
 \le \left(\sum_x e^{-c d(0,x)/S_L}\right)^{1/2}\sqrt{2 S_L}
 \le C S_L^2.                                                        \tag{5}
$$

对无向边 $e=kl$，记 $A_e(i)=K(i-k)+K(i-l)$。由[边响应 (3)](triangle.md#四边响应)，
$$
 \begin{aligned}
 |\partial_\beta K(x)|
 &\le C\sqrt{K(x)}\sum_e\sqrt{A_e(0) A_e(x)}\\
 &\le 6 C S_L\sqrt{K(x)} .
 \end{aligned}
$$
第二行用每点恰为六条无向边的端点。对 $x$ 求和并用 (5)，得到 (1)。特别保留第一行而展开两个平方根时，导数由闭三角的三条 $\sqrt K$ 卷积和控制，其中至多有一条边的读数移动一步。

在有限图上积分 (1)，对 $h>0$ 用[正场体极限](../ising-ii/positive.md)，在 $h=0$ 用周期磁化率收敛。后者在体二点不可和时用非负性和逐点收敛，可和时由[切面收缩](../continuity/cut.md#切面)给出一致尾。得 (2)。最后在 $\beta_0$ 用[盒涨落下界](field.md#不可和时的积分下界)，或直接用[一致的场下界 (7)](interior.md#不可和一侧)得 $h^2/M_{\beta_0}(h)^2\le C h$。代入 (2) 即得 (3)。固定 $\beta_0$ 时，在 (3) 第二式分母中还可把 $h$ 换成 $o_{\beta_0}(h)$。

这给出从任一不可和点接近可和区的速度限制。它允许倒数在一个区间内恒为零，也不排除倒数只在内点接触零。
