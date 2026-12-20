# 第二格配对与可移动的横向切面

取固定 $N\ge2$、竖键强度 $v>0$、层内键强度绝对值至多 $b$，横层为正方格的有限矩形 $\Lambda$。物理转移 $T=U C U/\lambda$ 按首值归一，$U$ 是层内权的平方根。取实的局部乘法多项式 $F$，以
$$
 \psi=\frac{T^L U1}{\|T^L U1\|},\qquad
 f(z)=\langle T^{\bar z}\psi,F T^{-z}\psi\rangle,\qquad
 \|T^{-1}\psi\|\le e^M,\qquad M\ge1,\quad L\ge3
$$
为记号。内积对第一变量共轭线性。自由柱各边同阶时可取 $M=C\log^2(2L)$，见[端部对数配分](../ising-ii/center.md#结论)。本页研究 $\Re z=-2$，另一侧由共轭反射得到。推导待复核。

## 可选的内外分解

在横层中任选方块 $I$，边长 $r\le L$，含 $F$ 的支撑及其距离二内的全部点。内外各自的自由转移记为 $P,Q$，均按各自的首值归一。下文把它们都张上另一边的恒等算子，省略张量积号。若没有外部则 $Q=1$。设
$$
 D=P Q,\qquad V^2=\exp\left(\sum_{i\in I,\,j\notin I} J_{ij} x_i\cdot x_j\right),
 \qquad
 T=V D V/\rho,\qquad G=D^{1/2}V^2D^{1/2}/\rho .
$$
和式中只含跨边。$\rho=\|V D V\|$，故 $\|V^{\pm1}\|,\rho^{\pm1}\le e^{C r}$。$G$ 与 $T$ 酉等价。这里 $G$ 是在**内外各自的整层转移**之间切半步，与从单点竖向核切半步不同。

首先有完全不含 $M$ 的局部逆步界
$$
                 \boxed{\quad
           \|P^{-1}V^{-1}\psi\|\le \exp(C r\log(2r)).
                 \quad}                                             \tag{1}
$$
事实上同一估计适用于任意非负非零起始向量，只要先走至少 $r+1$ 步。若 $L=r$ 仍取上述自由端。

用 $I_l,J_j$ 表示 $-\log P,-\log Q$ 的单位谱带投影，下端分别是非负整数 $l,j$，采用左闭右开区间。置 $m=\lceil 8M\rceil$，对实 $y$ 写
$$
 \begin{aligned}
  A_y&=G^{-iy},\\
  R_I(y)&=\max_{\substack{0\le l,j,u,k\le m\\ k-j>u}}
         \left\{e^{(k-j-u)/2}\|I_l J_j A_y I_u J_k\|\right\}.
 \end{aligned}
$$
空最大值取零。第二格的实际配对满足
$$
 \boxed{\qquad
 |f(-2+iy)|\le
    \exp\!\left(C_F\left[r\log(2r)+\frac{M}{\log(2+M)}\right]\right)
                       (1+R_I(y)).
 \qquad}                                                            \tag{2}
$$
特别是对每个 $y$ 可取各个 $I$ 的上界的下确界。

设 $M\to\infty$，$r\log(2r)=o(M)$。若 $|f(-2+iy)|\ge e^{\delta M}$，其中 $\delta>0$ 固定，则在**每个**这样的切面，充分大时都有 $l,j,u,k\le m$ 使
$$
 \boxed{\quad
 \begin{aligned}
 k-j&>u+\delta M,\qquad
  2u+\delta M<l<2(k-j)-\delta M,\\
 \|I_lJ_j A_y I_uJ_k\|
    &>\exp\left[-(k-j-u)/2+\delta M/2\right].
 \end{aligned}
 \quad}                                                             \tag{3}
$$
同一结论对 $r\le r_{\max}$ 一致，只需 $r_{\max}\log(2r_{\max})=o(M)$。各个切面上的能带允许不同。这把第二格在 $M$ 尺度上的增长限定在从外部向内部转入能量的一组矩阵元上。下文没有排除这些矩阵元同时出现。

## 真端点的内区能量

记 $b_0=U1$，$w_t=V T^t b_0$，故
$$
                   w_{t+1}=\rho^{-1}V^2 P Q w_t .
$$
对非负整数 $s$ 和正整数 $a$，记
$$
 p_{t,s}(a)=\log\|Q^s w_t\|-\log\|P^a Q^s w_t\|.
$$
作为 $a$ 的函数，它在零处为零，非负、非减、凹。这由 $P$ 的正谱及 Hölder 不等式得到。因为 $P,Q$ 的整数幂保持正性，$e^{-Cr}\le V^2\le e^{Cr}$ 给出
$$
 \begin{aligned}
 p_{t+1,s}(a)
   &\le p_{t,s+1}(a+1)-p_{t,s+1}(1)+Cr\\
   &\le \frac{a}{a+1}p_{t,s+1}(a+1)+Cr .                            \tag{4}
 \end{aligned}
$$
在第一行比较的两个范数里各有一次 $V^2$，常数已合并。这里允许 $s$ 随迭代增加，因而不必在每次积分以后固定或重新选择外部路径。

对任意 $t,s,a$ 有粗界 $p_{t,s}(a)\le C r^2$。确实 $P$ 的正核在固定第二个输入时，第一个输入任意改变，其比值至多 $e^{Cr^2}$。于是对 $t\ge1$，$w_t$ 在任一固定外部构形下，内部变量改变时也有这一比值界。$w_0=V U1$ 同样有，作用 $Q^s$ 保持该比值界。$P$ 的正单位首向量 $\Omega$ 也满足此界。因内部先验为概率，在每个固定外部构形上，
$$
        \langle\Omega,Q^s w_t\rangle_I
                   \ge e^{-Cr^2}\|Q^s w_t\|_{L^2(I)} .
$$
对 $P^a Q^s w_t$ 取该方向投影，再对外部积分，得到所需粗界。

从 $a=1,t=L-1,s=1$ 处反复使用 (4) 除以 $a$ 后的式子。走 $n=\min(r,L-1)$ 步，得
$$
     p_{L-1,1}(1)
       \le \frac{C r^2}{n+1}+Cr\sum_{a=1}^n\frac1a
       \le C' r\log(2r).
$$
由 $V^{-1}\psi=P Qw_{L-1}/\|V P Qw_{L-1}\|$ 即得 (1)。一般非负初态只需不在 $t=0$ 使用粗界。该证明对形状任意的内区也适用，将 $r^2$ 换成点数、$r$ 在每步所付的代价换成跨边强度绝对值之和即可。

## 在内区取一次配对

置
$$
       \xi_y=T^{-iy}\psi,\qquad
       g_y=V^{-1}\xi_y,\qquad h_y=V\xi_y .
$$
沿用[一格共轭](frame.md#一个完整格距)，
$$
           A=T^{-1}F T=P^{-1} F P
$$
只支在测试及其紧邻，因而与 $V$ 及 $Q$ 对易。在这里 $P^{-1}FP$ 是该文定义的有限阶局部算子。于是有
$$
 \begin{aligned}
   f(-2+iy)
       &=\langle T^{-1}\xi_y,A\, T\xi_y\rangle\\
       &=\langle D^{-1} g_y,A\,D h_y\rangle
        =\langle P^{-1}g_y,A\,P h_y\rangle .                          \tag{5}
 \end{aligned}
$$
第二行的负幂均有实际定义，因 $D^{-1}g_y=\rho^{-1}V T^{-1}\xi_y$，而 $P^{-1}g_y=Q D^{-1}g_y$。最后一步只将外部 $Q$ 移到左端。我们不会把 (5) 写成 $P^{-2}F P^2 h_y$ 作为向量的一次作用，这可能遇到[两横点的值域障碍](second.md#两横点的真实反例)。

令 $b_l=1+l/\log(2+l)$。按[一格半配对 (2)](pairing.md#结论)，对任意 $l\ge0$，
$$
                 \|I_l P^{-1} A P\|\le e^{l/2+C_F b_l}.              \tag{6}
$$
确实对输入带 $I_a$、$a\le l$，用该文的矩阵元界，得到 $C_F\exp[(l-a)/2+C'_F b_l]$。对 $a>l$ 只用 $\|F\|$ 得 $C_F e^{-2(a-l)}$。将这些界相加即可，常数不依赖内区大小。该式中的左端先作输出限能，定义为有界延拓。

由 $\|h_y\|\le e^{Cr}$ 和 $\|P^{-1}g_y\|\le e^{M+Cr}$，在 (5) 中把 $g_y$ 的内区能量按 $l$ 拆开，超过 $m$ 的部分由 (6) 至多为
$$
               e^{M+Cr}\sum_{l>m} e^{-l/2+C_F b_l}
                         \le C_F e^{-M+Cr} .
$$
在 $0\le l\le m$ 内用 (6) 和 Cauchy，记 $I_{\le m}=\sum_{l=0}^m I_l$，则
$$
 |f(-2+iy)|\le
       e^{Cr+C_F b_m}\left(1+\|I_{\le m}P^{-1/2}g_y\|\right).
                                                                         \tag{7}
$$
固定次多项式因子都可并入 $e^{C_F b_m}$。到此只在内区需要负半步的界。

## 改从外部看负半步

对 $V D^{1/2}/\sqrt\rho$ 作极分解，或用其与 $G,T$ 的交织，得
$$
         g_y=D^{1/2}A_y D^{-1/2}g_0 .
$$
因 $\|D^{-1}g_0\|\le e^{M+Cr}$，该式在实际输入上成立。从而
$$
         P^{-1/2}g_y= Q^{1/2} A_y D^{-1/2}g_0
                     = Q^{1/2} A_y Q^{-1/2} P^{1/2}(P^{-1}g_0).
                                                                         \tag{8}
$$
(8) 仅在右端所列向量上使用。若按 $D^{-1/2}g_0$ 的联合谱带 $I_u J_k$ 分拆，$u>m$ 或 $k>m$ 部分的范数至多 $e^{-m/2+M+Cr}$。因 $Q^{1/2} A_y$ 是收缩，可把这一尾项直接去掉并计入 (7) 的误差。

留下的带上，对 $0\le l,j\le m$，
$$
 \| I_l J_j Q^{1/2} A_y Q^{-1/2}P^{1/2} I_u J_k\|
        \le e^{(k-j-u+1)/2}\|I_l J_j A_y I_u J_k\| .
$$
$k-j\le u$ 时右边至多为 $e^{1/2}$，否则由 $R_I(y)$ 控制。输出 $j>m$ 的全部带只需一次性用 $\|\mathbf1_{-\log Q\ge m+1} Q^{1/2}\|\le e^{-(m+1)/2}$，对每个 $u,k$ 仍至多为一。将有限多个带相加，用 (1) 及 (7) 即得 (2)。

最后 $G$ 与 $D$ 有 $e^{\pm Cr}$ 的二次型比较，故 $D^{1/2} A_y D^{-1/2}$ 及 $D^{-1/2} A_y D^{1/2}$ 都有 $e^{Cr}$ 的有界延拓。也可以从 $D^{1/2} A_y D^{-1/2}=V^{-1} T^{-iy}V$ 及其在 $-y$ 的伴随直接看出。于是
$$
              \|I_l J_j A_y I_u J_k\|
                  \le e^{Cr-|l+j-u-k|/2}.                             \tag{9}
$$
若有 (3) 前的增长，在 $R_I(y)$ 中取极大的带，(2) 使
$$
     \frac{k-j-u}{2}+\log\|I_l J_j A_y I_u J_k\|
                       \ge \delta M-o(M).
$$
用酉性先得 $k-j>u+\delta M$，再用 (9) 及
$$
       k-j-u-|l+j-u-k|=\min\{l-2u,\ 2(k-j)-l\}
$$
即得 (3)。

## 适用范围

在 $y=0$ 时，所有 $k\ne j$ 的块都为零。小的非零 $y$ 下，(9) 仍容许 $l-u$ 接近 $k-j$ 的跨面变化，这时对总能量差的估计没有实质衰减。式 (2) 指明了若要把第二格的增长降至 $e^{o(M)}$，可以只控制外部能量下降的实时间转移，并且可在一族切面中选取一个。它没有给出远处整格旁所需的[短线段估计](../ising-ii/prism/comb.md)。
