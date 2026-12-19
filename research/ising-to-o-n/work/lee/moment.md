# 正场开路的加权访问矩

采用[整段历史](history.md)的记号，$A=1+\chi m$，$J=\lceil1/m\rceil$。本页对[按球估计开路](../large-charge/occupation.md)给出无对数的矩方法。它还适用于任意有限区域的权函数。模型是三维最近邻自由 $XY$，$\beta=\beta_\chi$，$0<h\le1$，$h$ 沿第一分量。所有开路只在有限自由大盒实际运行。

## 任意区域的估计

在[逐步吸收过程](../large-charge/absorption.md)中，记 $z_n$ 为第 $n$ 次访问位置，$p^n$ 为决定是否停止之前的参数，$\mathcal F_n$ 为此时的资料。每次求和只计实际访问，包括立即停止的末次。记
$$
 \ell_n=\frac{m_{p^n}(z_n)}{M}\in(0,1].
$$
给定有限支撑 $0\le f\le1$，置
$$
 L_f=\sum_n \ell_n f(z_n),\qquad
 N_f=\sum_n f(z_n),\qquad
 D_f=\max_{x\in\operatorname{supp} f}\sum_y G(x-y)f(y).
$$
令 $q\ge1$ 为整数。则
$$
 \boxed{\qquad
 \mathbb E L_f^q\le q! (C D_f)^{q-1}\mathbb E N_f .
 \qquad}                                                            \tag{1}
$$
还可在任一存活停时处起算，右侧也取相应的条件期望。这里不对将来要到达何处作条件化。

当 $z_n\in\operatorname{supp} f$，由[球内访问 (3)](../large-charge/occupation.md)同一论证有
$$
 \mathbb E\left[\sum_{j\ge n} f(z_j)\mid\mathcal F_n\right]
 \le(1+6\beta\chi)\Pr_f(n)
 \le C D_f/\ell_n,\quad
 \Pr_f(n)=\mathbb E[f(Z)\mid\mathcal F_n],
$$
其中 $Z$ 为终点。首式逐次用立即停止的概率下界，次式用
$\Pr_f(n)=h\sum_y p^n_y K_{p^n}(z_n,y)f(y)/m_{p^n}(z_n)$ 及 $2K_{p^n}(z_n,y)\le G(z_n-y)$。展开 $L_f^q$，把时间排成非减次序，代价至多 $q!$，最后一项舍去 $\ell_{n_q}$。给定 $\mathcal F_{n_{q-1}}$，对所有 $n_q\ge n_{q-1}$ 求和得到 $CD_f/\ell_{n_{q-1}}$，恰与上一步的 $\ell_{n_{q-1}}$ 抵消。重复直到剩下 $N_f$，即得 (1)。允许相邻时刻相同，故无对角修正。

## 随机中心的估计

固定 $h$，取[首达层](history.md#首达和不同深度的访问总量) $t$，终点第一坐标全空间尾概率为 $H(t)$。记 $E$ 为首达 $t$ 且首达点 $i$ 在预先指定的内盒的事件，保证 $\Pr(E)\ge H(t)/2$。写 $\tau$ 为首达时刻，$1\le r\le J$。则
$$
 \boxed{\quad
 \mathbb E\left[\left(\sum_{n<\tau,\,|z_n-i|_\infty\le r}
                      \ell_n\right)^q\biggm| E\right]^{1/q}
 \le C q X_{2r}^{1-1/q}(A r)^{1/q}.
 \quad}                                                             \tag{2}
$$
确实，把 $t-r\le x_1<t$ 按横向边长 $r$ 的互不交格点正方形分为盒 $B$。任意首达点的相关区域至多与固定常数个 $B$ 相交。由 (1)，
$$
 \mathbb E\max_B L_{\mathbf1_B}^q
 \le\sum_B\mathbb E L_{\mathbf1_B}^q
 \le q!(C X_{2r})^{q-1}\sum_B\mathbb E N_{\mathbf1_B}
 \le q!(C X_{2r})^{q-1} C A r H(t).
$$
最后使用[每层访问数](history.md)式 (5)。这是**无条件**估计，故可除以 $\Pr(E)$ 得 (2)。不必逐个猜测中心或磁化阈值。取 $q=1$ 或取 $q$ 接近 $1+\log_+(A r/X_{2r})$ 还给出条件均值的上界
$$
 C \min\{A r,\ X_{2r}[1+\log_+(A r/X_{2r})]\}.                         \tag{3}
$$

## 轴向有幂次上界时

假设常数 $1/2<\alpha<1$，$D\ge1$ 满足
$$
 g(r)\le D(1+r)^{-2+\alpha}\qquad (r\ge0).
$$
则对所有足够小的正场有
$$
 \boxed{\qquad
 \sum_{x_1=0}K_h(x)
 \le C_\alpha D^{1/\alpha} A^{3-1/\alpha},\qquad
 Y_R\le C_\alpha D^{1/\alpha} A^{3-1/\alpha}
                   + C R^2M^2 \quad(R\ge1).
 \qquad}                                                            \tag{4}
$$
这里常数 $C_\alpha$ 不依赖 $D$，在 $\alpha$ 的紧子区间有界。不需要显式条件 $mA^{1/\alpha}\ll1$。先说明如何消去远层代价中的对数。

若 $D\ge A$，由[全平面估计 (2)](history.md)和 $S_J\le C_\alpha D$ 即够。以下令 $D<A$，置 $b=(A/D)^{1/\alpha}\ge1$。若 $J\le A^{1/\alpha+\varepsilon}$，由[正场尾 (3)](history.md)，取横向半径 $P=\lceil 4 J\log(2+\chi)\rceil$，得
$$
 \sum_{x_1=0}K_h(x)\le C_\alpha D P^\alpha+1
 \le C_{\alpha,\varepsilon} D A^{1+\alpha\varepsilon}
                                     \log^\alpha(2+A).
$$
这里 $\chi\le A J$。选 $\varepsilon=(2-1/\alpha)/(2\alpha)>0$，就有 (4)。以下只需考虑 $J>A^{1/\alpha+\varepsilon}$，故 $b\le JA^{-\varepsilon}$。

将 $E$ 按[整段历史 (6)](history.md)稀释到 $\Pr(E)=H(t)/2$，仍保留 (2)。令
$$
 W=\sum_{n<\tau}\ell_n G(i-z_n).
$$
取 $q$ 充分大使 $e=2\alpha-1-\alpha/q>0$。对距离不超过 $b$ 的点使用 (2)，并用 $X_{2r}\le C_\alpha D r^{1+\alpha}$。按二进球壳，$W$ 的这一部分的条件均值至多
$$
 C_{\alpha,q} D^{2-1/q}A^{1/q}
        \sum_{r\le2b,\,r\ {\rm dyadic}} r^{2\alpha-1-\alpha/q}
 \le C'_\alpha D^2 b^{2\alpha-1}.
$$
可设 $2b\le J$，因 $A\to\infty$。若距离大于 $b$ 且 $1\le t-(z_n)_1\le J$，按[每层估计 (5)](history.md)总和至多
$$
 C D A\sum_{k\le J}\max\{b,k\}^{-2+\alpha}
 \le C_\alpha D A b^{\alpha-1}=C_\alpha D^2 b^{2\alpha-1}.
$$
对 $t-(z_n)_1\ge J$，从 $U=J$ 起按二倍递增，由[整段历史 (6)](history.md)得到
$$
 C D\sum_U U^{-2+\alpha}\chi [mU+\log(2+A)]
 \le C_\alpha D A J^{\alpha-1}\log(2+A)
 \le C'_\alpha D A b^{\alpha-1}.
$$
最后用 $b/J\le A^{-\varepsilon}$。因此
$$
 \mathbb E[W\mid E]\le C_\alpha D^{1/\alpha} A^{2-1/\alpha}.
$$

由[条件终点概率的鞅最大不等式](../large-charge/repeated.md#对条件终点概率取最大值)，在 $E$ 中能选到一条记录，$W$ 至多为上述均值的四倍，且所有步骤都有 $\Pr(Z_1=t\mid\mathcal F_n)\le C m$。于是到首达时刻为止，未削弱层 $t$ 上的任一贴片 $S$ 满足
$$
 \sum_{y\in S}K_{p^n}(z_n,y)
 \le \chi\ell_n\Pr(Z_1=t\mid\mathcal F_n)\le C A\ell_n.
$$
用[单点删减 (3)](../large-charge/deletion.md)望远镜，初始完整图上的 $\sum_{y\in S}K_{\mathbf1}(i,y)$ 至多为 $C A(1+W)$。对以 $i$ 为心的任一固定半径，先按[首达层的选择](history.md)保证 $i$ 在固定内盒，再送外盒趋于全空间，有限个候选中心同时收敛。上界与贴片无关，可以再让半径趋于无穷。由 $G\le2K_h+M^2$ 得 (4)。

## 条件推论

若另有 $Y_R\ge c R^\alpha$，在 (4) 取 $R=\lfloor c_0 M^{-2/(2-\alpha)}\rfloor$ 并选充分小的 $c_0$，得
$$
 \boxed{\displaystyle
 \chi m\gtrsim M^{-\frac{2\alpha^2}{(2-\alpha)(3\alpha-1)}} .}           \tag{5}
$$
同样的推论只需沿这组场强对应的半径有给定下界。特别地，若 $g(r)\asymp r^{-2+\alpha}$，$1/2<\alpha<1$，则恒有 $\chi m\gtrsim M^{-16/25}$，最弱幂次发生在 $\alpha=4/7$。这里用到了双边纯幂律，不能直接当作无条件下界。只用 $Y_R\gtrsim\sqrt R$ 时，(4) 给 $\chi m\gtrsim M^{-2/[3(3-1/\alpha)]}$。若进一步有[正场体积有界](volume.md)，从 $\chi/(1+\xi)\lesssim\sum_{x_1=0}K_h(x)$ 和 $\xi\lesssim(\chi/M^2)^{1/3}$ 还得到
$$
 \chi m\gtrsim(\chi M)^{2/[3(3-1/\alpha)]}.
$$
这些结论尚不包含端点 $\alpha=1/2$。

## 端点的对数

若 $g(r)\le C(1+r)^{-3/2}$，可在上述近壳改用 (3)，从而
$$
 \sum_{x_1=0}K_h(x)\lesssim A\log^2(2+A),
 \qquad
 \boxed{\quad\chi m\gtrsim M^{-2/3}/\log^2(2/M).\quad}                \tag{6}
$$
确实，若 $J\le4A^2$，前述 $P$ 截断已给首式。否则取 $b=A^2$。由 $X_{2r}\lesssim r^{3/2}$，(3) 在 $1\le r\le2b$ 给 $C r^{3/2}\log(2+A)$，乘以球壳因子 $C r^{-3/2}$ 后，每壳至多为 $C\log(2+A)$。其余层仍按上文估计，$A b^{-1/2}=1$，$A J^{-1/2}\log(2+A)\le C\log(2+A)$，得 (6) 首式。由[临界平面和下界](../large-charge/slide.md)在 $R=\lfloor c_0 M^{-4/3}\rfloor$ 吸收 $C R^2 M^2$，得 $A\log^2(2+A)\gtrsim M^{-2/3}$。若 $A\ge M^{-2/3}$ 已够，否则对数可换为 $C\log(2/M)$。这一结论未用正场体积有界。相应的带 $\chi M$ 的推论在有该额外输入时为 $\chi m\gtrsim(\chi M)^{2/3}/\log^2(2+\chi M)$。
