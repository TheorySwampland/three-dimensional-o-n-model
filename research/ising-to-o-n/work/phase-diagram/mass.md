# Q1　大分量重入窗口与局部能量的首项

考虑三维最近邻单位球面零场铁磁模型。记 $g(x)$ 为偶周期极限的点积二点，$u=g(e_1)$，$m_*$ 为平移不变 Gibbs 态最大磁化长度。写
$$
 G_0=\int\frac{dp}{\lambda(p)},\qquad
 \lambda(p)=2\sum_{i=1}^3(1-\cos p_i),\qquad
 b=\beta/N,\quad \delta=N-6\beta(1-u),\quad L=\log(2N).
$$
积分取对偶环面的概率 Haar 测度。以下为研究证明，尚待独立复核。

## 一　结论

存在绝对常数 $C$，对每个有限整数 $N\ge3$，只要 $\beta\le NG_0$ 且 $g$ 不可和，就有
$$
 \boxed{\qquad
      0\le NG_0-\beta\le C N^{1/4} L,\qquad
      m_*^2\le C N^{-3/4} L .
      \qquad}                                                        \tag{1}
$$
在同一条件下，令 $h(p)=1/\lambda(p)$，有统一首项
$$
 \boxed{\quad
       \delta=2-2b\int\frac{h(p)}{(h*h)(p)}\,dp
                   +O(N^{-1/2} L^2).
       \quad}                                                        \tag{2}
$$
星号是动量卷积。特别地，若 $\alpha<\theta$ 满足 $m_*(\alpha)>0=m_*(\theta)$，则
$$
       NG_0-C N^{1/4}L\le\alpha<\theta<(N-1/10)G_0,\qquad
       m_*(\alpha)^2\le C N^{-3/4}L .
$$
这里右端用[严格红外界](normal.md)，左端用有序必不可和。相比[原窗口](window.md)的 $O(\sqrt N)$，宽度少了一个幂次。没有从这些估计推出任何固定 $N$ 的区间连通性。

证明只需处理充分大的 $N$，余下的有限范围可增大常数。用[窗口式 (1)、(5)](window.md)，有
$$
       0\le\delta\le2,\qquad
       |\beta\mathcal Lg(x)|\le 2g(x)\ (x\ne0),\qquad
       b=G_0+O(N^{-1/2}),\qquad m_*^2\le C N^{-1/2}.
$$
关于 $b$ 的下界也可直接取 $t=2/\beta$，关于磁化的界取 $t=4/\beta$，此处 $\beta\ge N/6$。记 $G=(b\mathcal L)^{-1}$ 的核。红外界给出的非零频谱密度至多 $\widehat G$，零频原子为 $m_*^2$。积分非负密度差即
$$
      \|g-G\|_\infty\le m_*^2+G_0/b-1+m_*^2\le C/\sqrt N ,
      \qquad g(x)\le C\big((1+|x|)^{-1}+N^{-1/2}\big).               \tag{3}
$$

## 二　远端附近的相对变化

对 $a\ne0$，置 $\rho=\min(|a|_\infty,\sqrt N)$。用 $Q_R=Q_R(0)$ 表示最大范数盒。有绝对常数 $\gamma>0$，当 $\rho$ 充分大时，
$$
       \left|\frac{g(a-k)}{g(a)}-1\right|
                     \le C|k|/\rho\qquad(k\in Q_{\gamma\rho}).     \tag{4}
$$
这里的除法无需预先给 $g(a)$ 的下界。原点以外 $g$ 若有零，由 $\mathcal Lg$ 的界传至原点，矛盾。

给出局部估计的细节。全格上 $(\mathcal L+2/\beta)g\ge0$。故 $e^{-t\mathcal L}g\le e^{2t/\beta}g$。取 $t=r^2,\ 1\le r\le\sqrt N$，由[热核的球内下界](diagonal.md#三修正截断造成的系数误差)，
$$
          \sum_{z\in Q_r(x)} g(z)\le C r^3 g(x).
$$
取 $r$ 为 $\rho$ 的小固定比例，$x$ 在 $a$ 的 $\rho/4$ 邻域。取等于一于 $Q_{r/2}(x)$、支撑在 $Q_r(x)$ 的光滑截断 $\xi$，一、二差分界为 $C/r,C/r^2$。从
$\xi g=\mathcal L^{-1}\mathcal L(\xi g)$ 在 $x$ 取一阶差分。写 $K(z)$ 为所用格林核一阶差分，$|K(z)|\le C(1+|z-x|)^{-2}$。主项
$\sum_z K(z)\xi(z)\mathcal L g(z)$
按二进环带和上式控制在 $Cr g(x)/N$。交换子项把 $\mathcal L$ 移给 $K$，使 $g$ 的系数为
$\xi\mathcal L K-\mathcal L(\xi K)$，支撑在截断环带，绝对值至多 $C/r^4$，用到格林核二阶差分界。故总差分至多 $Cg(x)/\rho$。沿最短格路累乘即得 (4)。

## 三　用可再微分的局部方程迭代

对所有满足 $g(a)\ge N^{-20}$、$\rho\ge C_0 L^2$ 的远点，证明
$$
 \left|\frac{\beta\mathcal Lg(a)}{g(a)}
                    -(2-\delta-D_0^*)\right|
                    \le C L^2/\rho,\qquad
 \widehat{D^*}(p)=\frac{2b h(p)}{(h*h)(p)} .                         \tag{5}
$$
这里 $D^*$ 与[对角测试](diagonal.md)同一个。固定 $N,a$，先取充分大的偶周期盒，使 (3)、(4) 中所用有限窗的初始读数均满足相同界（放宽常数，(4) 允许右端再加 $C/\rho$），初始 $g_{0a}\ge N^{-21}$，初始 $|\delta|\le3$。这是逐个 $N,a$ 的局部逼近。以下估计一致于随后增大的体积。

取 $M=\lceil 3L\rceil$，$r=\lfloor c_1\rho/L^2\rfloor$，常数 $c_1$ 充分小，再取 $C_0$ 充分大使 $r\ge4$。允许在 $Q_{\gamma\rho}$ 内增加任意非负边，总强度至多 $M\sqrt N$。沿用[归一化能量](leg.md)的 $w_j,R_{jk},D_j$。由该文第四节及初始界，
$$
  |R_{jk}|+|D_j|\le C,\qquad
  |w_k-1|\le C\left((1+|k|)/\rho+L/\sqrt N\right),\qquad
  |g_{jk}-G(j-k)|\le CL/\sqrt N .
$$
$D$ 的位置预留一圈近邻。重要的是 $G$ 与 $D^*$ 不随附加边变化。

令 $d_n$ 为 $|D_z-D_z^*|$ 的上确界，限制 $z\in Q_{\gamma\rho-2-n(r+2)}$，附加边总预算 $(M-n)\sqrt N$，$0\le n\le M$。这些盒始终含原点，因为 $M(r+2)<\gamma\rho/2$（增大 $C_0$ 并减小 $c_1$）。有 $d_0\le C$。求 $d_{n+1}$ 时，对每个 $z$ 取 $Q_r(z)$ 中的 $j,k$。前一轮的预算和位置允许在 $jk$ 再加一段长度 $c_0\sqrt N$ 的边强。由[长键导数式 (5)](leg.md)，
$$
       |\partial_{J_{jk}}D_j|
            \le C L^2(d_n+N^{-10})/\sqrt N .
$$
因此[局部方程式 (2)](leg.md)中换用 $G$ 后得到
$$
 b\mathcal L_j R_{jk}=\mathbf1_{j=0}w_k-D_jG(j-k)+E_{jk},\qquad
 |E_{jk}|\le C\left[
 \frac{L^2}{\sqrt N}(d_n+N^{-10})
 +\frac{L}{\sqrt N}|D_j|
 +\frac{1+|\delta_j|+t_j}{N}\right].                               \tag{6}
$$

**同时控制附加边造成的局部能量变化。** 若只用 $|\delta_j|\le C\sqrt N L$，末项会损失一整个半径。以下对无远端插入的二点也用一次相同的对角测试。写
$$
      K_r(j)=\mathbf1_{Q_r}(j)(1+|j|)^{-2},\qquad M_j'=|\delta_j|/N.
$$
在整个有限环面上都有
$$
                \|K_r*M'\|_\infty\le C L/\sqrt N .                   \tag{7}
$$
这里卷积是格点求和。为证明它，记 $g^0$ 为未扰动的同一环面二点。对任意 $j,k$ 由[带半径的钉点方程](../continuity/many-gap.md#一带半径的矩阵方程)的第一步，或直接用[窗口式 (4)](window.md)对非均匀边求和，
$$
 b\mathcal L_j g_{jk}=\mathbf1_{j=k}-(\delta_j/N)g_{jk}
          +e_{jk}+\sum_l(t_{jl}/N)(g_{lk}-g_{jl}g_{jk}),\qquad
                          0\le e_{jk}\le 2g_{jk}/N .
$$
此式在对角取 $e_{jj}=0$，其余点用钉住 $j$ 后的 $K-H$ 及 $|H|\le K$。令 $A=g-g^0$ 表示两个矩阵之差。$A$ 对称、零对角且 $\|A\|_\infty\le CL/\sqrt N$，由[四腿式 (1)](leg.md)直接积分。原图平移不变，故选盒充分大就有 $|g_{jk}-G(j-k)|\le CL/\sqrt N$ 对整个环面内距离不超过 $2r+2$ 的点对成立。相减给
$$
 b\mathcal L_j A_{jk}=-(\delta_j/N)G(j-k)
          +O\left(\frac{L}{\sqrt N}M'_j+
               \frac{G(j-k)+L/\sqrt N}{N}+\frac{t_j}{N}\right).
$$
在每个中心 $z$ 用[紧支撑测试式 (1)–(2)](diagonal.md)。除了行和界，还使用
$$
             \sum_{jk}|T_{jk}|G(j-k)\le C\log(2r) .
$$
它由该页 (5) 逐二进环带求和得到，每带贡献至多常数，(6) 中的修正项也至多常数。于是
$$
 M'_z\le C\left(\frac L{r\sqrt N}+\frac L N\right)
       +\frac{CL}{\sqrt N}(K_r*M')_z+C(K_r*t)_z/N.
$$
再卷积一次 $K_r$。由 $\|K_r\|_1\le Cr,\ \|K_r*K_r\|_\infty\le\|K_r\|_2^2\le C$ 和 $\sum_j t_j\le2M\sqrt N$，最后一项贡献至多 $CL/\sqrt N$。中间项的系数 $Cr L/\sqrt N$ 可吸收，得到 (7)。

**闭合。** 将[紧支撑测试式 (3)](diagonal.md)用于 (6)。由 (7) 及附加边总预算，最后一个误差仅花费 $CL/\sqrt N$。由 $|D^*_j|\le C(1+|j|)^{-2}$ 和两份平方可和序列的 Cauchy 不等式，
$$
             \sum_{jk}|T_{jk}|\,|D_j|\le C(1+r d_n).
$$
第零行如在支撑内，则 $|k|\le C r$，由 (4) 和扰动估计，$|w_k-1|\le C((1+|k|)/\rho+L/\sqrt N)$。这里还要用 $k$ 的一阶矩。该页 (5)–(6) 给
$$
        \sup_{r,z}\ \sum_k(1+|k|)|T_{0k}|\le C .
$$
确实以 $1+\max(|z|,|k-z|)$ 分环带，半径 $s$ 的带上 $|k|\le Cs$，未乘权的行和为 $O(s^{-2})$，修正项有 $O(r^{-2})$ 的行和。故
$$
          d_{n+1}\le C/r+C r\frac{L^2}{\sqrt N}d_n .
$$
取 $c_1$ 使最后系数至多 $1/2$。由 $2^{-M}=O(1/r)$ 得 $d_M\le C/r$。现在没有附加边，取 $z=0$，用[归一化能量式 (4)](leg.md)并取体积极限，得到 (5)。

## 四　消去远距离的常数项

记 $\kappa=2-\delta-D_0^*$，$\varepsilon=L^2/\sqrt N$。证明 $|\kappa|\le C\varepsilon$。这里处理 (5) 中可能遗漏的极小二点，避免在这种点作除法。

设 $X_R=\sum_{Q_R}g$。由[切面式 (8)](../continuity/cut.md)和不可和性，$cR\le X_R\le C R^3$，常数绝对，因为 $b$ 有界。可在 $N^2\le R\le N^6/2$ 选一个尺度满足 $X_{2R}\le 64 X_R$。否则以 $N^2$ 为起点连续倍增，下界增长至多项式次数超过十八，与上界矛盾。

取 $f$ 在 $Q_R$ 上为一，在 $Q_{2R}$ 外为零，$0\le f\le1$，$|\mathcal Lf|\le C/R^2$，且 Laplace 项也支撑在 $Q_{2R}$（在外层内侧提前截断）。则
$$
        \left|\sum_a f(a)\beta\mathcal Lg(a)\right|
                   \le C N X_{2R}/R^2 .
$$
用 (5) 比较左侧和 $\kappa\sum_a f(a)g(a)$。$|a|_\infty\ge\sqrt N$ 且 $g(a)\ge N^{-20}$ 处总误差至多 $C\varepsilon X_{2R}$。二点更小的非原点处由 $|\beta\mathcal Lg|\le2g$ 和 $|\kappa|\le C$ 给总误差 $C R^3 N^{-20}$。内盒由 (3) 得 $X_{\lceil\sqrt N\rceil}\le CN$，原点单独用 $\beta\mathcal L g(0)=N-\delta$，故总共再付 $CN$。除以 $X_R\ge cR$ 得所需结论，即 (2)。

## 五　返回零频

取 $\mu=C_3\varepsilon$，$C_3$ 充分大。由 (5) 和第四节，对所有点同时有
$$
 (\beta\mathcal L+\mu)g
    \ \ge\ (N-2)\mathbf1_0 -
     C L^2\,\mathbf1_{\{0<|x|_\infty\le\sqrt N\}}\,
                  \frac{g(x)}{1+|x|} -C N^{-20} .
$$
半径 $C_0 L^2$ 内直接用 $|\beta\mathcal Lg|\le2g$。作用 $(\mathcal L+t)^{-1}$，$t=2\mu/\beta$，取原点。格林核至多 $C/(1+|x|)$，由 (3) 可见内盒误差总计 $O(L^3)$，常量误差至多 $C N^{-20}/t$。以 $G_0(t)=\int(\lambda+t)^{-1}$ 记有质量的格林值，得到
$$
 \begin{aligned}
 \beta&\ge (N-2)G_0(t)
       +(\beta t-\mu)((\mathcal L+t)^{-1}g)(0)-C L^3\\
      &\ge NG_0-C N\sqrt t+\tfrac12\beta m_*^2-C' L^3 .
 \end{aligned}
$$
末步用零动量的 $m_*^2$ 原子及 $G_0-G_0(t)\le C\sqrt t$。因 $N\sqrt t\le C N^{1/4} L$，$\beta\le NG_0$，得 (1)。

这里主要剩余误差来自半径 $r$ 的测试截断和再微分所能吸收的半径上限。式 (2) 控制了近邻能量的首项，尚未确定候选窗口内磁化消失的方向。
