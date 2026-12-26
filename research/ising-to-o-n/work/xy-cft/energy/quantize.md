# 近似交换的正算子的齐次函数

**研究推导，待复核。** 下面的估计用于能量动量的多方向选择。算子均可在无限维 Hilbert 空间上，每次只取有界算子，不要求有共同的算子范数上界。关键是用各正算子之和控制交换子。

## 结论

给定有限组正算子 $T_1,\ldots,T_n$，$S=\sum_i T_i$。设 $\kappa\ge1$，
$$
       \pm i[T_i,T_j]\le C\kappa (S+\kappa I).                       \tag{1}
$$
对固定实线性映射 $z:\mathbb R^n\to\mathbb R^d$，$Z=z(T)$ 逐坐标计算。给定固定大小的 Hermitian 矩阵值实线性函数 $A(x)$ 和矩阵值正齐次一次函数 $F(y)$；这里正齐次指 $F(a y)=a F(y)$ 对 $a>0$，不要求 $F$ 取正值。假设 $F$ 在原点外光滑，且
$$
                    A(x)+F(z(x))\ge0
                                     \quad(x_i\ge0).                \tag{2}
$$
对每个 $\epsilon>0$，有只依赖上述固定数据及 $\epsilon$ 的常数 $C_\epsilon$，使
$$
        \boxed{\quad
       A(T)+\mathcal Q_F(Z)\ge
                   -\epsilon I\otimes S-C_\epsilon\kappa I .
                      \quad}                                       \tag{3}
$$
矩阵值线性函数直接与 $T_i$ 作张量积求和。下文的 $\mathcal Q_F$ 只依赖 $Z$，无需另取 $S$ 的谱函数；这一点使得同一修正能在两侧分别实现。

## 同一份函数演算

取实光滑非负环窗 $\rho$ 支在 $1/2<|y|<2$，使 $\sum_{j\in\mathbb Z}\rho(2^{-j}y)=1$ 于 $y\ne0$。写 $f=\rho F$，
$$
 \begin{split}
       f(y)&=\int_{\mathbb R^d}\check f(u)e^{iu\cdot y}\,du ,\\
       \mathcal Q_F(Z)
          &=\sum_{j\ge0}2^j
               \int\check f(u)\otimes e^{i2^{-j}u\cdot Z}\,du .
 \end{split}                                                        \tag{4}
$$
每项自伴，$\check f$ 是 Schwartz 函数。因 $f(0)=0,\ \nabla f(0)=0$，指数可减去常数及一次项，故级数在算子范数下收敛，且
$$
   \|\mathcal Q_F(Z)\|\lesssim 1+\max_a\|Z_a\|.
$$
确实，对 $2^j\ge N=1+\max_a\|Z_a\|$ 用 $C2^{-j}N^2$，其余用 $C2^j$。若 $\max_a\|Z_a\|\le C_0 R$，只保留 $2^j\le R^3$ 和 $|u|\le b\,2^j$，其中 $b>0$ 任意固定，误差为 $O_b(1)$。第一种尾用二阶界，第二种尾用 Schwartz 衰减。这个截断保持线性和自伴性。

## 总权的频带

置 $D=S+M I$，其中 $M\ge\kappa$。以下常数先与 $M,\kappa$ 无关。记 $P_L=\mathbf1_{L\le D<2L}$，$L=2^k M,\ k\ge0$。每个 $T_i$ 及其任意固定有界实线性组合 $T$ 有
$$
      \|P_N T P_L\|\le C\sqrt{NL},\qquad
      \|P_N T P_L\|\le C\kappa\sqrt{L/N}\quad(N\ge4L).                \tag{5}
$$
首式由型支配，次式对 $P_N[D,T]P_L$ 用 (1)，再除以两个谱带的距离。后一步可对 $u\ge0$ 积分
$e^{-uD}P_N[D,T]P_L e^{uD}$，两侧指数合计衰减率至少 $N/2$。$L\ge4N$ 时取伴随。由 (5) 的带间几何级数，
$$
   \|T D^{-1}\|\le C,\qquad
   \|D^\theta T P_L\|\le C_\theta L^{1+\theta}
                                  \quad(0<\theta<1/2).
$$
第一式对 $T D^{-1}$ 作分块行列求和，高输出一侧用 $\kappa/L\le1$。由于 $T^2\le C^2 D^2$，取幂 $\theta$ 保序，故
$$
                    \||T|^{1+\theta}P_L\|
                              \le C_\theta L^{1+\theta}.
$$
幂保序亦可由 $x^\theta$ 为 $x/(x+t)$ 关于 $c_\theta t^{\theta-1}dt$ 的正积分得到。

记 $Q_j$ 为 (4) 第 $j$ 项。指数余项用 $|e^{ix}-1-ix|\le C_\theta |x|^{1+\theta}$，于是
$$
        \|Q_j P_L\|\le C_\theta
                 \min\{2^j,\,L(L/2^j)^\theta\}.                      \tag{6}
$$
这就给出 $\|\mathcal Q_F(Z)P_L\|\le C L$，$A(T)$ 亦然。记 $B=A(T)+\mathcal Q_F(Z)$。由自伴性及 (6)，
$$
       \|P_N D^{-1/2} B D^{-1/2}P_L\|
                        \le C\,2^{-|\log_2(N/L)|/2}.               \tag{7}
$$
张量因子上的恒等略去。

## 固定倍率的区间

对任一固定 $b\ge2$，令 $P=\mathbf1_{L\le D\le bL}$，$L\ge M$。在 $M/\kappa\to\infty$ 时有
$$
                          P B P\ge -o_b(1)L P .                    \tag{8}
$$
取实光滑紧支窗 $\chi_0,\chi$，$0\le\chi_0,\chi\le1$，$\chi_0$ 在 $[1,b]$ 为一，$\chi$ 在 $\operatorname{supp}\chi_0$ 的邻域为一。下文记同名算子为作用于 $D/L$ 后的谱函数。对上述 $T$ 有
$$
          \|[T,\chi]\|+\|[T,\chi_0]\|\le C_b\kappa .                \tag{9}
$$

在 $D\le C_b L$ 内，用窗的 Fourier 展开，对每个指数用一次 Duhamel 公式，在两端用 $\|[D,T]\|_{D\le C_b L}\le C_b\kappa L$ 的压缩界即可。较高端同窗支撑留下固定倍率空隙，用 (5) 的高端几何级数，得 (9)。$L$ 非整倍二幂时可扩大到相邻频带。

取 $T'_i=\chi T_i\chi/L$。这些算子有统一界且非负，由 (1)、(9)，
$$
                      \|[T'_i,T'_k]\|\le C_b\kappa/L .
$$
例如展开中以 $\chi[T_i,T_k]\chi^3$ 为主项，将中间 $\chi^2$ 移到右侧的误差只用 $\|\chi T_i\|=O_b(L)$ 和 (9)。对 $Z'=z(T')$，有
$$
   \|(u\cdot Z/L)\chi_0-\chi_0(u\cdot Z')\|
                             \le C_b |u|\kappa/L.
$$
事实上 $(1-\chi) T\chi_0$ 也由 (9) 控制。因而在 (4) 的每项两端夹 $P$ 后，可把 $Z$ 换成 $LZ'$，每项代价至多 $C_b\kappa$，这是用 Duhamel 公式把 $\chi_0$ 从指数的一侧换到另一侧。

只在 $2^{-N}\le 2^j/L\le 2^N$ 的固定多项使用此替换。两头其余项除以 $L$ 后由 (6) 及 $\|Z'_a\|\le C_b$ 控制，代价 $O_b(2^{-\theta N})$。若 (8) 失败，沿失效列取算子范数超积，$T'_i$ 给出两两交换的非负元 $T_i^\infty$。以 $\ell=\lfloor\log_2 L\rfloor$ 写 $j=\ell+k$，令 $2^\ell/L$ 的超极限为 $d\in[1/2,1]$。任意固定 $k$ 时 $j$ 最终非负，该项除以 $L$ 在替换后就是
$$
                   d 2^k f\big(z(T^\infty)/(d2^k)\big)
$$
的普通共同谱演算。因积分核绝对可积，指数对统一有界的算子在每个紧参数集连续，故可直接把有限求积取到极限。移去固定两头的截取后，对所有整数 $k$ 求和等于 $F(z(T^\infty))$。而 $P A(T)P/L=P A(T')P$。在超积中由 (2)，共同谱函数的压缩非负，矛盾。得 (8)。

## 全部频带

对 $D^{-1/2} B D^{-1/2}$，把每 $N$ 个相邻二进带当成一组，删掉各组之间的非对角块。对组界的 $N$ 种平移取平均，最初一组允许不足 $N$ 个。相隔 $l$ 带的块被删的比例为 $\min(1,l/N)$，故由 (7)，平均后算子与原算子的范数误差为 $O(1/N)$。

先取 $N$ 固定充分大，再取 $M=C'_\epsilon\kappa$ 使 (8) 对 $b=2^N$ 的误差充分小。每一种分组后的算子都不小于 $-\epsilon I/2$，故 $D^{-1/2} B D^{-1/2}\ge-\epsilon I$，即得 (3)。本证明不要求实际算子组能在范数上由同维数的交换算子组逼近。
