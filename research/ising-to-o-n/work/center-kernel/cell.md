# 分组转移中邻跳与跨级跳跃的比较

下面给出[首次到达构造](arrival.md)的定量版本。它允许非零的长程转移，最近邻的归一化强度也可随截面增长而趋零。结论用于[球面乘积核](orbit.md)。本页的状态 $0,\ldots,L$ 是层构形的分组编号，不是空间坐标。

## 判据

在计数内积下，$J$ 为严格逐项正、对称半正定的 $(L+1)$ 阶矩阵，$b$ 为严格正向量。两者都允许依赖 $L$。整体缩放两者不改变所用路径律和 $q_n$。设对充分大 $L$，
$$
 \begin{aligned}
    d_i=J_{ii}&=(i+1)^{-p}\qquad(0\le i\le L),\\
    1\ge J_{i-1,i}/\sqrt{d_{i-1}d_i}&\ge\rho\qquad(1\le i\le L),\\
    J_{ij}&\le\exp[-(|i-j|-1)(\log L)^{5/2}]\qquad(|i-j|\ge2),\\
    b_L=1,\qquad b_i&\le \exp[-c(L-i)\log^2 L]\qquad(i<L).
 \end{aligned}                                                       \tag{1}
$$
其中 $c>0$ 固定，$p=p_L\to\infty$，$p+\log(1/\rho)=O(\log\log L)$。定义绝对常数
$$
   \theta=\sup_{k\ge1}
   \frac{(k!(k+1)!)^{1/(2k)}}{\lceil k/2\rceil+1}<1 .
$$
确实分子是 $\sqrt{i(i+1)}$、$1\le i\le k$ 的几何平均，严格小于 $k/2+1$，而整个商随 $k\to\infty$ 趋于 $2/e$。只须再要求
$$
                       \theta^p/\rho\longrightarrow0 .               \tag{2}
$$
例如若 $\rho\ge(\log L)^{-C}$，可取 $p=P\log\log L$，固定 $P$ 充分大。

令 $X_0,\ldots,X_{2L}$ 的权正比于两端 $b$ 和各步 $J$ 的乘积。则
$$
 \boxed{\qquad
        \Pr(X_L=0)\longrightarrow1,\qquad
        \Pr(X_{L-1}=0)\longrightarrow0 .
 \qquad}                                                            \tag{3}
$$
还满足[端部对数配分](../ising-ii/center.md)的同阶上界，
$$
 \boxed{\quad
   q_0=O(L\log L\log\log L),\qquad q_{2L}=o(1),\qquad
   q_n\le C L^2\log^2(2n)/n\quad(n\ge2).
 \quad}                                                             \tag{4}
$$
这里 $q_n=\log[\langle b,J^n b\rangle/(\lambda^n\langle b,\Omega\rangle^2)]$，$\lambda,\Omega$ 为首特征值和单位正首向量。

## 一　只保留邻跳

把 $J$ 去掉 $|i-j|\ge2$ 的项得 $M$，写 $w_i=J_{i-1,i}$，$B_L=\prod_{i=1}^L w_i$。只有一条长 $L$ 的邻跳路径从 $L$ 到 $0$。有
$$
       (M^L e_L)_0=B_L,\quad (M^{L-1}e_L)_0=0,\qquad
                   \|M^L e_L-B_Le_0\|=o(B_L).                      \tag{5}
$$
证明最后一项。对终点 $k\ge1$，取 $m=\lceil k/2\rceil$。如[额外步数计数](arrival.md#二多走的步数)，路径不进入 $m$ 左侧，必经的左跳权为 $\prod_{i=k+1}^L w_i$，额外 $k$ 步由停留和成对跳跃组成。给定各位置向右与停留次数，至多有 $9^k$ 个顺序。因此除去必经左跳权后的总权至多
$$
        9^k [z^k]\prod_{i=m}^L(1-zd_i)^{-1}
                     \prod_{i=m}^{L-1}(1-z^2 w_{i+1}^2)^{-1}.
$$
用 $z=(m+1)^p/2$，$w_{i+1}\le d_i$，$p\ge2$，整个乘积至多 $e^{Ck}$，因为 $\sum_{i=m}^\infty ((m+1)/(i+1))^2\le m+2$。故有
$$
   \frac{(M^L e_L)_k}{B_L}
     \le (C_0/\rho)^k
           \left(\frac{\sqrt{k!(k+1)!}}{(m+1)^k}\right)^p
     \le (C_0\theta^p/\rho)^k .
$$
$C_0$ 是绝对常数。由 (2) 求平方和即得 (5)。

## 二　把跨级跳跃补成更长的路

置 $w_*=\rho d_L$，则 $w_i\ge w_*$，且 $\log(1/w_*)=O(\log L\log\log L)$。用邻跳补齐一段长度差 $d=|i-j|\ge2$ 的跳跃，原权除以补齐后的权至多
$$
        \exp[-(d-1)(\log L)^{5/2}]\,w_*^{-d}
                              \le \epsilon_L^{d-1}
$$
其中 $\epsilon_L=\exp(-c'\log^2 L)$，固定 $0<c'<c$。同样，若起点是 $i<L$，先从 $L$ 补 $L-i$ 步走到 $i$，原端权除以这一串邻跳权至多 $\epsilon_L^{L-i}$。这些界是相对于沿路径实际补入的权，避免把微小的矩阵元和更小的 $B_L$ 直接比较。

对 $j=L,L-1$，考虑 $J^j b$ 的路径展开。固定起点缺额 $r=L-i$，并记全部跨级跳跃补入的步数为 $h=\sum (d-1)_+$。所得 $M$ 路径长 $j+r+h$，给定补后路径、$r$ 及各步补数，可至多恢复一条原路，因只需依次切段。各步补数有 $\binom{j+h-1}h$ 种分配。除 $r=h=0$ 的项外均有 $j+r+h\ge L$，因此由逐点支配及三角不等式，
$$
 \begin{aligned}
 \|J^j b-M^j e_L\|
    &\le\sum_{r+h\ge1}\epsilon_L^{r+h}\binom{j+h-1}h
                                     \|M^{j+r+h}e_L\|\\
    &\le \|M^L e_L\|\left[(1-3\epsilon_L)^{-j-1}-1\right]=o(B_L).
 \end{aligned}                                                       \tag{6}
$$
最后用 $\|M\|\le3$ 和 (5)，并在求和时放宽 $r\le L$。这一步同时处理提前起步和跳过中间状态。

由 (5)、(6)，$J^L b=B_L(e_0+o(1))$ 在二范数下成立，且 $(J^{L-1}b)_0=o(B_L)$。首式的平方归一给 (3) 第一项。$\|J\|\le4$ 对充分大 $L$ 成立，所以
$$
       \Pr(X_{L-1}=0)=
       \frac{(J^{L-1}b)_0(J^{L+1}b)_0}{\|J^L b\|^2}
                       \le4\frac{(J^{L-1}b)_0}{\|J^L b\|}\to0.
$$

## 三　端部量

由 (1) 和 $p\to\infty$，$J$ 与 $e_0 e_0^{\mathsf T}$ 之差的范数趋零。确实去掉零行列后的行和至多 $3d_1+o(1)$，零行的非对角和至多 $\sqrt{d_1}+o(1)$。故 $\lambda\to1,\ \Omega\to e_0$，其它特征值与首值之比至多 $1/2$。于是
$$
      \lambda^L\langle b,\Omega\rangle
             =\langle J^L b,\Omega\rangle\sim B_L,\qquad
      e^{q_{2L}}=\frac{\|J^L b\|^2}{\langle J^L b,\Omega\rangle^2}
                            \longrightarrow1 .
$$
结合 $\|b\|\le2$ 与 $B_L\ge w_*^L$，得到 (4) 前两式。对 $n\le2L$ 用 $q_n\le q_0$，对 $n>2L$ 用
$$
                e^{q_n}-1\le2^{-(n-2L)}(e^{q_{2L}}-1)
$$
即得全长界。此处只需在含端向量的约化子空间内有谱隙，若用于更大的矩阵，须确认首向量在该子空间中。
