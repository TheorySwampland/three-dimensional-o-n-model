# 荷二增长迫使磁谱下降，荷三磁化率有限

**研究稿，待复核。** 取三维零场最近邻铁磁 XY，单点 Haar 概率，边权 $\exp[\beta\cos(\theta_x-\theta_y)]$，$z_x=e^{\mathrm i\theta_x}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。在 $\beta_\chi$ 先作自由盒穷竭。置
$$
 G_p(x)=\langle z_x^p\bar z_0^p\rangle,\quad G=G_1,\quad K=G_2,\qquad
 X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 \mathcal K_R=\sum_{Q_R}K .
$$
将两个已有研究稿的有限尺度结论用在同一批二进半径上。无需四点 Wick 假设或临界指数存在性。

## 结论

存在只依赖模型的 $0<\tau<1/4$ 及 $C<\infty$，使
$$
 \boxed{\quad
             \mathcal K_R\le C R^{1-2\tau},\qquad
             K(x)\le C(1+|x|_\infty)^{-2-2\tau} .
 \quad}                                                               \tag{1}
$$
且
$$
 \boxed{\qquad
     \sup_{p\in\mathbb Z,\ |p|\ge3}
              \sum_{x\in\mathbb Z^3}(1+|x|_\infty)^{2\tau}G_p(x)<\infty .
 \qquad}                                                              \tag{2}
$$
同一上界对所有有限自由子图及任意逐边削弱成立。因而在自由侧壁无限长柱上，取任一横向点 $o$，也有
$$
 \sup_{R,\ |p|\ge3,\ o\in B_R}
 \sum_{n\ge0} (1+n)^{2\tau}
       \left\langle z_{(0,o)}^p\bar z_{(n,o)}^p\right\rangle_{\mathbb Z\times B_R}
 <\infty .                                                            \tag{3}
$$

## 两个有限尺度输入

设 $j\ge0$，$Y_j=\mathcal K_{2^j}$，$B_j=\mathcal B_{2^j}$，固定 $0<\gamma<1$。定义
$$
              U_j=\max_{0\le l\le j}2^{-\gamma l}Y_l .
$$
由[轴向位置比较](pointmirror.md)，$Y_{j+1}\le C Y_j$。外壳各点值至多 $K(2^j e_1)$，内球的一范数子球各点值至少是这个量。以下称 $U_j>U_{j-1}$ 的指标为纪录。

1. 每个纪录在 $R=2^j$ 满足 $\mathcal K_s\le 2^\gamma(s/R)^\gamma\mathcal K_R$ 对所有整数 $1\le s\le R$，只须将 $s$ 向上取整至二次幂。由[荷二增长判据 (2)–(3)](chargecriterion.md)，对所有充分大的纪录，
$$
 d_R=1-\tfrac12\langle |M_R|^4\rangle\ge c_\gamma>0,\qquad
 M_R=\sum_{x\in Q_R}z_x\bigg/\sqrt{\Big\langle\Big|\sum_{x\in Q_R}z_x\Big|^2\Big\rangle}.
$$
这里用到了该判据对全部内尺度的要求。单看当前壳的增长率不足以作此引用。
2. 在[磁谱单步降幅 (3)–(4)](exponent.md)中固定高温侧的一个轴向谱极限 $F$。写
$$
        S_j=2(1-\cos(2^{-j}))F(2^{-j})\asymp 2^{-2j}X_{2^j}.
$$
$S_j$ 正且不增。沿任意 $j\to\infty$ 满足 $S_{j+1}/S_j\to1$ 的列，[同文的单步平坦极限](exponent.md#一步几乎不降就见到高斯自由场)给出规范磁场的任一收敛子列为无质量高斯自由场，光滑测试的四阶亏损趋零。由紧性可抽这样的子列。

两者在同一列不相容。确实，取固定非负光滑紧支撑窗，在单位立方体至少为一。复 Wick 上界给未定标的亏损 $2\langle |M|^2\rangle^2-\langle |M|^4\rangle$ 对窗权逐项系数非负，故放大窗权只会增加。两个窗方差均与 $R^3 X_R$ 可比。等权窗有正亏损下界即迫使光滑窗也有正下界。因此存在 $\lambda_\gamma>0$，所有充分大的纪录上
$$
                     S_{j+1}\le e^{-\lambda_\gamma}S_j .              \tag{4}
$$
整个推论在 $\beta_\chi$ 用到高温侧可和逼近、单步平坦推出的场极限及荷二增长判据的临界格点输入。

## 同时控制两个增长量

存在 $a=a(\gamma)>0$，使任意 $0\le i\le j$ 有
$$
 \boxed{\qquad
  \frac{X_{2^j}}{X_{2^i}}\left(\frac{U_j}{U_i}\right)^a\le C_\gamma 2^{2(j-i)},
 \qquad
  \frac{B_j}{B_i}\left(\frac{U_j}{U_i}\right)^{2a}\le C_\gamma 2^{j-i}.
 \qquad}                                                              \tag{5}
$$
事实上 $1\le U_l/U_{l-1}\le C_*$，取 $C_*>1$。令 $a$ 足够小使 $a\log C_*\le\lambda_\gamma$ 及 $C_*^{2a}<2$。在纪录处用 (4)，其余处用单调性，得 $S_{l+1}U_l^a\le S_l U_{l-1}^a$，只有有限个例外。相乘并将末端的 $U_{j-1}$ 换到 $U_j$，付一次 $C_*^a$ 即得首式。

按[普通二点分壳](bubblecomparison.md)，$B_j\asymp\sum_{l=0}^j 2^l S_l^2$。$l\le i$ 的部分乘上 $(U_j/U_i)^{2a}$ 后至多为 $C2^{j-i}B_i$。由首式，
$$
 \sum_{i<l\le j}2^l S_l^2 (U_j/U_i)^{2a}
 \lesssim S_i^2\sum_{i<l\le j}2^l C_*^{2a(j-l)}
 \lesssim 2^j S_i^2\lesssim 2^{j-i} B_i .
$$
这给出第二式。特别地，$i=0$ 及 $U_j\ge 2^{-\gamma j}Y_j$ 给
$$
 \mathcal B_R\left(1+R^{-\gamma}\mathcal K_R\right)^{2a}
                       \lesssim_\gamma R                              \tag{6}
$$
于全部整数半径，用下一个二进半径及单调性即可。取 $\gamma=1/2$。由 $K\le G^2$，有 $\mathcal K_R^{1+2a}\lesssim R^{1+a}$。取 $2\tau=a/(1+2a)>0$，得 (1) 首式。再用一范数内球下界及 $K(x)\le K(|x|_\infty e_1)$，得第二式。

## 较高整数荷

对任意有限自由图的两点 $x,y$，令 $c_p=\langle z_x^p\bar z_y^p\rangle$。有 $c_0=1$，$c_{-p}=c_p\ge0$，且 $c_p^2\ge c_{p+1}c_{p-1}$。为说明这不需要转移极限，按[两份流的差方向计数](../embedding/charge.md#双流的折返阻断)，在 $c_p^2$ 和 $c_{p+1}c_{p-1}$ 中固定编号边重数、和方向与差方向在两端以外的无向配对。和方向源相同，差方向两端之间的线数为偶数 $2k$，闭圈和同端返回线贡献相同。两种所需定向数分别为 $\binom{2k}k$ 与 $\binom{2k}{k+1}$，前者较大。对固定图求和即得。若不连通正荷二点均为零，连通情形可取对数。

于是 $K\le G^2$，并且 $G_p(x)\le K(x)^{|p|/2}\le K(x)^{3/2}$ 对 $|p|\ge3$ 成立。由 (1)，后者至多 $C(1+|x|_\infty)^{-3-3\tau}$，分壳即得 (2)。有限图先用 Ginibre 放大到全格，固定截面后取自由柱长度穷竭亦然，得 (3)。

(3) 控制的是指定单点插入所见的谱权。它没有给出该插入在扇区最低态上的一致投影下界，故不能从可和性直接推出 $R E_p(R)/p$ 的大荷增益。式 (6) 为普通平方泡图给出新的上界，仍未达到 $\mathcal B_R\lesssim X_R^2/R^3$。
