# 三维临界 XY 的红外振幅为零

在 $\mathbb Z^3$ 取零场最近邻铁磁 XY，边权 $\exp(\beta\cos(\theta_u-\theta_v))$，$z_x=e^{i\theta_x}$。先取自由盒热力学极限，固定 $\beta=\beta_\chi$ 为此态的磁化率首次发散点。记
$$
 G(x)=\langle z_x\bar z_0\rangle,\qquad K(x)=\langle z_x^2\bar z_0^2\rangle,\qquad
 X_R=\sum_{x\in Q_R}G(x),\quad Y_R=\sum_{x\in Q_R}K(x),\quad
 Q_R=[-R,R]^3\cap\mathbb Z^3 .
$$

**结论。** 采用下文逐处列出的格点研究稿输入，有
$$
 \boxed{\qquad X_R=o(R^2),\qquad G(x)=o(|x|^{-1}) .\qquad}           \tag{1}
$$
这里不假设任何指数存在。还有一个更强的二择一。令 $F$ 为[可和侧的轴向点积谱极限](exponent.md#轴向谱的单步降幅)，$S_j=2(1-\cos(2^{-j}))F(2^{-j})$。则或者存在无穷多个 $j$ 使 $S_{j+1}\le(1-c)S_j$，其中 $c>0$ 固定，或者
$$
 \boxed{\qquad
 \forall A>0,\qquad X_R\,Y_R^A=o(R^2),\qquad
 G(x)=o\!\left(\frac1{|x|\,(\log |x|)^A}\right).
 \qquad}                                                             \tag{2}
$$
后一结论适用于 $S_{j+1}/S_j\to1$ 的全部情形。证明的关键在于把相遇量在不同尺度上的相对代价累加。只要证明 (1)，下文所用的高阶增益还可省掉。

## 两条相反的格点估计

[自由态两尺度估计](../infrared/scale.md)和[轴向谱比较](exponent.md)给出 $S_j>0$ 不增，$S_j\asymp X_{2^j}/2^{2j}$，$G(x)\le C X_r/r^3$，其中 $r=|x|_\infty$。若第一种情形发生，直接有 $S_j\to0$，从而有 (1)。以下只考虑全列
$$
 S_{j+1}/S_j\longrightarrow1.                                       \tag{3}
$$
由[平坦磁谱 (4)](projectionlimit.md)与[荷二慢变化 (3)](whitenoise.md)，置 $y_j=Y_{2^j}$，$w_j=2^{3j}K(2^j e_1)$，有
$$
 y_j/(1+j)\to\infty,\qquad y_{j+1}/y_j\to1,\qquad
 \alpha_j:=w_j/y_j\to0 .                                             \tag{4}
$$
这些输入在 $\beta_\chi$ 使用了高温可和逼近、临界磁化率发散、单步平坦时的自由场极限以及[荷二增长判据](chargecriterion.md)。一般有序相不能代入。

取 $\delta=1/16$，定义
$$
 W_j=\sum_{i\ge0}2^{-\delta|i-j|}w_i,\quad
 p_j=\sum_{x\in Q_{2^j}}\langle M_{2^j}^2\bar z_x^2\rangle^2,\quad
 M_R=\frac{\sum_{x\in Q_R}z_x}{\langle|\sum_{x\in Q_R}z_x|^2\rangle^{1/2}} .
$$
由[相遇量的谱降幅上界 (2)](harmoniccost.md)，一致有
$$
 \sum_{j\le N}p_j/W_j\le C(1+\log(S_0/S_{N+1})).                     \tag{5}
$$
这里 $j$ 从零开始。该估计用[两套反射的弦不等式](spectralsum.md)使 $\Delta$ 磁窗的反射平方范数可和，再用混合三点在外域的调和性。证明仅假设 (3)。

反方向，固定 $B\ge1$，在任一满足
$$
 j\to\infty,\qquad w_j\to\infty,\qquad W_j\le B w_j                  \tag{6}
$$
的序列上有
$$
 p_{j+5} y_j/w_j^2\ge c_B>0,\qquad
 p_{j+5} y_j/w_j^2\longrightarrow\infty .                            \tag{7}
$$
第一式来自[分离协方差估计 (6)](contactfree.md)，第二式来自[界面条件偶矩 (1)](polemoment.md)，另有[定量版本](hermitegain.md)。说明这些研究稿中尺度选取对 (6) 的适用性。令 $R=2^j,k(l)=K(le_1), b^2=k(2R)$。原选取的纪录条件只用于保证 $w_j\to\infty$ 及 $w_i\le 2^{|i-j|/4}w_j$。此处 $w_i\le B2^{\delta|i-j|}w_j$。于是 $k(R/2)\le C_B k(R)$，轴向对数凸给 $k(2R)\asymp_B k(R)$，并且
$$
 k(d)\le C_B b^2 (R/d)^{13/4}\quad (1\le d\le R),\qquad
 \sum_{i=0}^{2j}2^{-|i-j|/2}w_i\asymp_B w_j .
$$
前者控制分离协方差和居中紧对的求和，后者给[三点消失 (2)](projectionlimit.md)在 $b$ 定标下的结论及[界面磁矩](signcut.md#确定逃向小概率集合的比例)。余下所需 $\alpha_j\to0,\ \alpha_j^{-1}=R^{o(1)}$ 由 (4)、(6) 得到。故两篇证明的所有比较均保留，常数可依赖 $B$。若只用第一式，所需界面荷二条件矩至多为二次，毋需白噪声混沌的论证。

## 筛出足够多的尺度

由 $k(|x|_1)\le K(x)\le k(|x|_\infty)$ 和 $k$ 不增，
$$
 t_j:=1+\sum_{i=0}^j w_i\asymp y_j.
$$
上界可在互不交的 $2^{i-1}<|x|_1\le2^i$ 内求和，反向用最大范数环带。于是
$$
 \sum_{j=0}^N \alpha_j\asymp\log y_N                                 \tag{8}
$$
对充分大的 $N$ 成立。确实 $w_j/t_j\to0$，因而最终 $\log(t_j/t_{j-1})\asymp w_j/t_j$。

平滑分母不会使主要质量逃走。具体地，
$$
 \sum_{j=0}^N W_j/y_j\le C_1\left(1+\sum_{i=0}^N\alpha_i\right).
$$
交换两重求和，用 $y_i/y_j\le C 2^{\delta |i-j|/2}$，由 (4) 逐步相乘可得。对 $i\le N$ 只需几何求和，对 $i>N$ 用 $\sup_i\alpha_i<\infty$ 和跨越 $N$ 的双重几何和。取 $B>4C_1$，则 $W_j>Bw_j$ 的指标至多贡献 (8) 总和的三分之一。

同时可要求 $w_j\to\infty$。例如取
$$
 L_j=\sqrt{y_j/(1+j)}\to\infty .
$$
所有 $w_j<L_j$ 的指标至多贡献
$$
 \sum_{j=0}^N L_j/y_j=o(\log(2+N))=o(\log y_N),
$$
因为各项是 $o(1/(1+j))$。因此固定集合
$$
 I=\{j: W_j\le B w_j,\ w_j\ge L_j\}
$$
对全部充分大的 $N$ 满足
$$
 \sum_{j\in I,\ j\le N}\alpha_j\ge c\log y_N .                       \tag{9}
$$
这一步允许相隔很远的荷二峰，未把无穷多个纪录当作正密度纪录。

## 求和

在 $I$ 上 $W_{j+5}\le2^{5\delta}B w_j$。故
$$
 \frac{p_{j+5}}{W_{j+5}}\ge
 \frac{\alpha_j}{2^{5\delta} B}\,\frac{p_{j+5}y_j}{w_j^2}.
$$
由 (5)、(7) 第一式及 (9)，有 $1+\log(S_0/S_{N+6})\ge c\log y_N$，已得 $S_j\to0$，证明 (1)。再用 (7) 第二式，在 $I$ 上删去任意有限个指标不影响 (9) 的量级，故
$$
 \frac{\log(S_0/S_{N+6})}{\log y_N}\longrightarrow\infty .
$$
由 (3) 可去掉固定偏移六。因此对每个固定 $A>0$ 有 $S_N y_N^A\to0$。在相邻二进半径之间用 $X_R,Y_R$ 单调，最后用 (4) 和位置上界即得 (2)。

## 结论的范围

(1) 排除了格点自旋按 $R^{-5/2}$ 求和时非零的无质量自由场极限。方差归一化还要乘一个量级为 $S_j^{-1/2}$ 的因子。即使 (2) 成立，仍可能有 $S_{j+1}/S_j\to1$，所以尚未证明该归一化下的非高斯性，也未证明自由侧壁柱的扭转曲率一致有界。
