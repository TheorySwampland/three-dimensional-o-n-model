# 多层分离面与端场的线性预测

沿用[自由柱交比](../center.md#两面加场和自由端的交比)的四图记号，$n$ 为两个原端面的间距，$m$ 为可有可无的自由延伸长度。横截面面积记为 $A$。取固定 $N\ge5,\beta>0$。本页给出一种精确中心平移的充分条件，只涉及有限图，允许在分离面上用完整条件期望作基准。

直观地说，选定一个端场的横向读数，在若干离端距离与 $n$ 同阶的层上作预测。如果单层自旋的非负线性组合可以捕捉到完整条件预测的固定比例，则可依次减小端场的影响。不需要线性预测误差趋于零。以下没有证明这个比例下界。

## 同一个内场用于全部端场

固定正整数 $k$。按向内的次序从左端选 $k$ 个水平层 $S_1,\ldots,S_k$，从右端选 $k$ 个水平层 $V_1,\ldots,V_k$。按竖直方向依次为
$$
 S,\ S_1,\ldots,S_k,\ V_k,\ldots,V_1,\ V ,
$$
其中 $S,V$ 是原左、右端面。可将间隔取成 $n/(2k+1)$ 向相邻整数取整，以下假定 $n$ 足够大，每两层间距至少 $n/(4k+2)$。令
$$
 D=A/n,\quad \ell=n^{-2},\quad M=(1+\beta)n^2,\quad b=\log(M/\ell).
$$
用 $\omega$ 表示四种图选择及端场 $t,s$。给图选择均匀权重，独立地给 $(t,s)$ 一半概率置于 $(0,0)$，另一半在 $[\ell,M]^2$ 取概率 $dt\,ds/(b^2ts)$。记外层平均为 $\mathbb E$，图内 Gibbs 期望为 $\langle\cdot\rangle_\omega$。设
$$
 L=t\mathbf1_S,\qquad R=s\mathbf1_V.
$$
在 $S_j,V_j$ 上分别加非负场 $w_j,u_j$，记它们的总和为 $W$。所有这些向量都对全部 $\omega$ 取同一值。所有场均在自旋 $X$ 轴，总场为 $H=L+R+W$。记横向轴为 $Y$，核为 $K_{ij}=\langle Y_iY_j\rangle_\omega$，纵向均值为 $m_i=\langle X_i\rangle_\omega$，与延伸长度的记号由下标区分。则 $K\ge0$ 逐项且 $m=KH$（此式中的 $m$ 表均值向量），前者由给定其余分量后的符号 Ising，后者由共同旋转得到。

在任意给定的 $\omega$ 下，对任意两组不同层上的场 $a,b'$，各自取为 $L,R,w_j,u_j$ 中的一项，有
$$
 0\le a^{\mathsf T}K b'\le C_{\beta,k}D.                                 \tag{1}
$$
下面还要用到其加强。对这两组所在的层分别记为 $B_a,B_{b'}$，对任一其他上述指定层 $B\ne B_a$，定义
$$
 \Phi_{a,B}=\langle a\cdot Y\mid s_B\rangle_\omega .
$$
条件里给定 $B$ 上所有自旋。则
$$
 \langle \Phi_{a,B}^2\rangle_\omega\le C_{\beta,k}D.                     \tag{2}
$$

取格点权 $f$，在 $B_a$ 上为一，其余所有指定层上为零，层间线性，最外层之外保持常值。写 $D_f$ 为在 $X,Y$ 平面作角速度 $f_i$ 的逐点微分，取 $D_fY_i=f_iX_i$。若 $P$ 为未归一化的 Gibbs 密度，设 $J_f=-D_f\log P$。分部积分给
$$
 \langle J_f F\rangle_\omega=\langle D_f F\rangle_\omega,\qquad
 \langle J_f\mid s_B\rangle_\omega=0 .
$$
再微分一次，得
$$
 \begin{aligned}
 \langle (a\cdot Y-J_f)^2\rangle_\omega
 &=a^{\mathsf T}Ka-a^{\mathsf T}m+
 \sum_{ij\text{ 边}}J_{ij}(f_i-f_j)^2
       \langle X_iX_j+Y_iY_j\rangle_\omega\\
 &\le -a^{\mathsf T}K(H-a)+ C_{\beta,k}D.
 \end{aligned}
$$
这里 $J_{ij}$ 是边耦合，每条无向边只计一次。左端非负给 (1)，条件投影不增二阶范数给 (2)。估计只按场所在层之间的距离计费，与各场高度无关。

## 障碍场的存在和总压强代价

给定 $T\ge1$，可同时选 $w_j,u_j$ 满足
$$
 \begin{aligned}
 &\mathbb E[K(w_j-TL)]_i\ge0,\qquad
 (w_j)_i\mathbb E[K(w_j-TL)]_i=0 &&(i\in S_j),\\
 &\mathbb E[K(u_j-TR)]_i\ge0,\qquad
 (u_j)_i\mathbb E[K(u_j-TR)]_i=0 &&(i\in V_j).
 \end{aligned}                                                         \tag{3}
$$
这些不等式的核是加上全部内场之后的核。尤其
$$
 \mathbb E\, w_j^{\mathsf T}K w_j=T\mathbb E\, w_j^{\mathsf T}K L,       \tag{4}
$$
右端层同理。

确实，对固定有限图和 $M$，在由各内场坐标组成的闭立方体 $[0,B]^{2kA}$ 上，把场向量减去 (3) 中的不等式左端向量，再逐坐标投影到这个立方体。该连续映射有 Brouwer 不动点。$B$ 足够大时任何上端面处相应左端严格正。以 $(w_j)_i=B$ 为例，给定其余自旋时单点相对于带 $B$ 场的先验有统一密度比上下界，故 $m_i\to1$，$K_{ii}\to0$，对其余场一致。对其它每一个指定层的场 $a$，用 (2) 及 Cauchy 得
$$
 0\le (Ka)_i\le\sqrt{C_{\beta,k}D K_{ii}}.
$$
所以 $(K w_j)_i\to1$，$(KL)_i\to0$。$D,T$ 在这个极限中固定。因此不动点不在上端面，等价于 (3)。

由 (1)、(4) 和 $KH=m$，
$$
 \mathbb E\,W^{\mathsf T}m\le C_{\beta,k}(1+T)D.
$$
对任一原图，在零端场下加入 $W$ 的对数配分增量非负，且由凸性至多为加入后的 $W^{\mathsf T}m$。因 $\omega$ 给四个零场原子各 $1/8$ 质量，且所有被平均项非负，
$$
 0\le P_{ab}(W)-P_{ab}(0)\le C_{\beta,k}(1+T)D
                  \qquad (a,b\in\{0,1\}).                             \tag{5}
$$
$P_{ab}$ 表示各原图在所示总场下的对数配分。此处并未假定对其它轴场的单调性。

记
$$
 \Gamma=\mathbb E\, L^{\mathsf T} K R.
$$
那么自由端交比满足
$$
 0\le\log\frac{Z_nZ_{n+2m}}{Z_{n+m}^2}
 \le C_{N,\beta,k}\big[(1+T)D+\log^2(2n)\,\Gamma\big].                 \tag{6}
$$
先用 (5) 在四图中加入同一 $W$，再在各图把两端场从 $0$ 增至 $M$。含有任一端场 $M$ 的角点在四图交替和中的代价为 $O(A/\sqrt M)$，因 $W$ 避开两个端面，且固定该端后其外自由延伸的贡献与另一端选择无关。混合导数的绝对值由[同轴比较](../lorentz.md#任意分量数的协方差支配)至多为 $\sum_{i\in S,j\in V}K_{ij}$。在 $[\ell,M]^2$ 内积分并对四图求和，得 $8 b^2\Gamma$。未计的条形区由 $\min(A/t,A/s)$ 控制，积分至多 $2A\ell(1+b)$。这证明 (6)，同一 $W$ 的选择避免了对随端场改变的权取微分。

## 预测中的非负线性部分

现在对给定 $W$ 把各图概率空间按 $\omega$ 混合，用
$\|F\|^2=\mathbb E\langle F^2\rangle_\omega$。条件预测 $\Phi_{a,B}$ 使用 $\omega$ 和该层自旋。定义
$$
 p_{a,B}=
 \sup_{\substack{v\ge0,\ \mathrm{supp}(v)\subset B\\
                     \|v\cdot Y\|>0}}
 \frac{\mathbb E\, v^{\mathsf T}K a}{\|v\cdot Y\|}.
$$
这里 $v$ 必须不依赖 $\omega$。由条件期望及 Cauchy，$0\le p_{a,B}\le\|\Phi_{a,B}\|$。对 $(a,B)=(L,S_j)$ 或 $(R,V_j)$，设
$$
 p_{a,B}\ge\delta\|\Phi_{a,B}\|                                        \tag{7}
$$
以某个 $0<\delta\le1$ 同时成立。则
$$
 \boxed{\quad
 \Gamma\le C_{\beta,k}D
   \left(\frac{1}{\delta^2 T}\right)^{2-2^{1-k}} .
 \quad}                                                                \tag{8}
$$

证明只需迭代各分离层上的同一个估计。令 $x_j=\|\Phi_{L,S_j}\|/\sqrt D$。用 (3) 的不等式对每个容许的 $v$ 求值，得到
$$
 \delta\sqrt D\, x_j\le p_{L,S_j}\le \|w_j\cdot Y\|/T.
$$
当 $j=1$，由 (4) 和 (1) 有 $\|w_j\cdot Y\|^2\le C_{\beta,k} T D$。当 $j\ge2$，在每张图和每种端场下，给定 $S_{j-1}$ 的整层自旋，左端与 $S_j$ 条件独立。因此
$$
 \begin{aligned}
 \|w_j\cdot Y\|^2
 &= T\mathbb E\, w_j^{\mathsf T} K L\\
 &\le T\|\Phi_{L,S_{j-1}}\|\|\Phi_{w_j,S_{j-1}}\|
 \le C_{\beta,k}T D x_{j-1},
 \end{aligned}
$$
末步用 (2)。所以令 $x_0=1$，有
$$
 x_j^2\le\frac{C_{\beta,k}}{\delta^2 T}x_{j-1},
 \qquad x_k\le C'_{\beta,k}(\delta^2 T)^{-(1-2^{-k})}.
$$
右侧有相同迭代。按两张最内层 $S_k,V_k$ 的 Markov 性，
$$
 \Gamma=\mathbb E\langle\Phi_{L,S_k}\Phi_{R,V_k}\rangle_\omega
          \le\|\Phi_{L,S_k}\|\|\Phi_{R,V_k}\|,
$$
得 (8)。

## 对精确中心的后果

例如取 $k=2$，$T=\log^{3/4}(2n)$。若对所有充分大的 $n$ 和任意大延伸长度 $m$，可在 (3) 的解中找到一个满足 (7) 且 $\delta$ 一致严格正的解，则令 $m\to\infty$，由 (6)、(8) 得
$$
 q_n\le C\frac A n\log^{7/8}(2n).
$$
于是三维各边同阶的自由柱用[半步采样](sampling.md#临界常数)即可得到精确中心沿柱方向的平移不变性。在三个方向都适用时，[平移不变态分类](../../continuity/sphere.md)识别出完整极限，特别适用于 $\beta_{\rm ord}$。

更一般地，对任意固定 $0\le a<1/4$，允许 (7) 只以 $\delta=c\log^{-a}(2n)$ 成立。取固定 $k$ 充分大使 $2a+1/(2-2^{1-k})<1$，再取 $T=\log^b(2n)$，指数 $b$ 严格介于上述左端与一之间。由相同计算，$q_n=o((A/n)\log n)$。

这里 (7) 是待证条件。它只要求能在一次线性预测中得到一定比例的二阶范数，不要求精确线性回归或协方差矩阵的逆有指定符号。但完整预测可能包含高次自旋函数，且若各图分别拟合的系数相差过大，也不能直接代替这里的同一个 $v$。
