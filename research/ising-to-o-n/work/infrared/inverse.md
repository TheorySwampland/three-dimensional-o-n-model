# 净流穿割与二点函数的倒数和

## 结论

三维最近邻铁磁圆自旋取零场无限体积自由态。设 $G_\beta(x)=\langle s_0\cdot s_x\rangle_\beta$，$g_\beta(r)=G_\beta(r e_1)$，$\beta_\chi$ 为自由磁化率发散阈值。任取有限 $b>\beta_\chi$。下文证明，对 $\beta_\chi<\beta\le b$，

$$
\boxed{\quad
\sum_{k\ge0}\frac{1}{2^{3k}g_\beta(2^k)^2}
\le \frac{C_b}{\beta-\beta_\chi} .
\quad}                                                                       \tag{1}
$$

特别地，对所有这样的 $\beta$，沿**全部**半径有 $r^{3/2}g_\beta(r)\to\infty$。另有逐点下界和平方泡图下界

$$
G_\beta(x)\ge c_b\sqrt{\beta-\beta_\chi}(1+|x|_\infty)^{-3/2},\qquad
\frac{1}{(\log R)^2}\sum_{|x|_\infty\le R}G_\beta(x)^2\ \longrightarrow\infty . \tag{2}
$$

在假设的中间相中，(1) 与[温度上界](../os/temperature.md)合用给出

$$
\sum_{k\ge0}\left(a_k+\frac{2^{-k}}{a_k^2}\right)
\le C_b\left(1+\frac1{\beta_m-\beta}+\frac1{\beta-\beta_\chi}\right),
\qquad a_k=2^k g_\beta(2^k).
$$

这两个条件目前可以共存，故不能据此排除中间相。论证未在 $\beta=\beta_\chi$ 得出 (1)，也不要求磁化阈值和磁化率阈值相等。

## 有限割

固定 $m\ge0$，$R=2^m$，$y=4R e_1$。对 $1\le r<2R$，记 $\mathcal C_r$ 为从 $Q_r=[-r,r]^3\cap\mathbb Z^3$ 走向外侧的有向最近邻割。先在容纳全部割和两端的大自由盒中工作。用[单位流的定向方差](sharpness/flow.md)和[边访问等式](sharpness/edge.md)，有

$$
\begin{aligned}
\mathbb E_{0y}\sum_{c\in\mathcal C_r}j_c^2
&=\frac{\beta}{G_{0y}}
  \sum_{e=\{u,v\}\in\mathcal C_r}
  \operatorname{Cov}(\cos(\theta_0-\theta_y),\cos(\theta_u-\theta_v)),\\
\mathbb E_{0y}\sum_{c\in\mathcal C_r}p_c
&=\frac{\beta}{2G_{0y}}\sum_{(u,v)\in\mathcal C_r}
(G_{0u}G_{yv}+G_{0v}G_{yu}).
\end{aligned}                                                                 \tag{3}
$$

左侧按随机重数将各底边的带标号副本 $c$ 计入。对于给定无向重图，$j_c$ 是条件定向均值，$p_c$ 是配对产生的指定开迹使用该副本的条件概率。每个割上定向的净通量等于一。由[条件定向偏差界](../os/direction.md) $|j_c|\le p_c^2$，故

$$
1\le \mathbb E_{0y}\sum_{c\in\mathcal C_r}|j_c|
\le \left(\mathbb E_{0y}\sum_{c\in\mathcal C_r}j_c^2\right)^{1/3}
     \left(\mathbb E_{0y}\sum_{c\in\mathcal C_r}p_c\right)^{2/3}.               \tag{4}
$$

(3) 的两行右侧都是有限个自旋读数，故可把 (4) 直接带到无限自由态。以下省略温度下标。

若某温度上

$$
g(R)/g(4R)\le K ,                                                            \tag{5}
$$

则 (3) 的第二行至多为 $C_b K r^2g(r)$。事实上，到原点的距离至少 $r$，到 $y$ 的距离至少 $2R$，均取无穷范数，故只用[位置比较](scale.md)。因此第一行至少是 $c_b K^{-2}r^{-4}g(r)^{-2}$。

各割互不共边，Ginibre 保证其余边的导数贡献非负。对每个固定 $m$，先在有限盒对 $\log G_{0y}$ 在任意温度区间积分，留下这些有限割，再用 Fatou 和 Lebesgue 微分。因此几乎处处 $d\log g(4R)/d\beta$ 至少为 (3) 第一行的自由极限在所有割上的和。这里选取割时不依赖 (5)，故可在微分以后再限制到满足 (5) 的温度。对 $r\in[2^j,2^{j+1})$ 求和并用 $g(r)\le g(2^j)$，得几乎处处在 (5) 成立时

$$
\frac{d}{d\beta}\log g(4R)
\ge c_b K^{-2}\sum_{j=0}^m A_j,\qquad
A_j=\frac{1}{2^{3j}g(2^j)^2}.                                                \tag{6}
$$

## 对不规则尺度取最大值

由[首次越界判据](scale.md)及位置比较，在整个 $[\beta_\chi,b]$ 上有 $g(r)\ge c_b r^{-2}$。置

$$
P_m=\frac{1}{2^{3m}g(2^m)g(2^{m+2})},\qquad
M_k=\max_{m\ge k}2^{-2(m-k)} P_m .
$$

每个固定 $k$ 的最大值只需比较有限项，且项数可以与温度无关。确实 $P_m\le C_b 2^m$，而 $P_k\ge 2^{-3k}$。显然 $M_k\ge P_k\ge A_k$。所有这些量都随 $\beta$ 单调不增。

令 $m=m(k,\beta)$ 为**最小**最大点。与 $m+2$ 的候选项比较，得

$$
2^{-6}\frac{g(2^m)}{g(2^{m+4})}
=\frac{P_{m+2}}{P_m}\le 16.
$$

于是 (5) 以 $K=1024$ 一致成立，且 $P_m\le K A_m$。所有单调函数有共同满测度的可微集合。在该集合中，任一最大项与 $M_k$ 导数相同，因为两者的差有局部极小值。由 (6) 有

$$
-M_k'\ge c_b M_k \sum_{i=0}^{m(k,\beta)} A_i .                               \tag{7}
$$

若 $j\le k$，则 $m(j,\beta)\le m(k,\beta)$。这是因为在 $[k,\infty)$ 上两次最大化的目标只差同一常数倍。将 $0\le j\le k$ 按其最大点 $i$ 分组，用 $P_i\le K A_i$ 和等比求和，有

$$
\sum_{j=0}^k M_j
\le K\sum_{i=0}^{m(k,\beta)} A_i\sum_{j=0}^{i}2^{-2(i-j)}
\le \tfrac43 K\sum_{i=0}^{m(k,\beta)} A_i .                                   \tag{8}
$$

故 $S_n=\sum_{k=0}^n M_k$ 满足 $-S_n'\ge c_b S_n^2$ 几乎处处。单调函数 $1/S_n$ 的总增量至少是其导数积分，得

$$
S_n(\beta)^{-1}\ge S_n(\beta_\chi)^{-1}+c_b(\beta-\beta_\chi).
$$

令 $n\to\infty$ 即得 (1)。这个最大值步骤免去了先证明全尺度上的固定倍数二点比值下界。

## 泡图与维数

由 $g(|x|_1)\le G(x)$ 及轴向单调性，(1) 直接给出 (2) 第一个下界及 $r^{3/2}g(r)\to\infty$。二进壳求和给 $B_{2^N}\ge c\sum_{k=3}^N A_k^{-1}$。在 $[N/2,N]$ 上用 Cauchy–Schwarz，$B_{2^N}/N^2\gtrsim(\sum_{N/2\le k\le N}A_k)^{-1}\to\infty$。这也给出非二进半径的第二个结论。

一般 $\mathbb Z^d$ 上同样的论证把 $3$ 换成 $2d-3$。这是因为割有 $O(r^{d-1})$ 条边，(4) 后的二进壳给 $r^{1-2(d-1)}g(r)^{-2}$。首次越界给 $g(r)\ge c_b r^{1-d}$，故 $P_m\le C_b2^m$ 仍成立。由此得到的倒数和及点态下界在 $d=3$ 时恰与平方泡图的临界衰减相配。泡图的第二个结论使用 $2d-3=d$，未向高维外推。
