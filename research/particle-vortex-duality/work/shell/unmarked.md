# 一根有限标准柱中按总条数抽取的真实贯穿

**条件推导，待复核。** 三维 $\beta_\chi$ 自由 XY，假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。取[有限柱和磁化半径](collar.md#结论)的 $R,s,a_r,b_r$。与[无限硬端](../../../ising-to-o-n/work/xy-cft/pressure/plate.md)的每单位面积不同，这里直接取有限柱，保留四块自由侧壁和全部拐角。两端标签为 $u,v$，$h=u+v$。写
$$
        \mu=\mu_{uv,h},\qquad T=T_R=\mu(1)=K_h(u,v),\qquad
                       \mathbb P=\mu/T .
$$
$\mu$ 是[一根真实横向路](../../../ising-to-o-n/work/xy-cft/arm/pairing.md)的未归一测度。$\mathbb P$ 只按总质量归一，不按中面访问次数、时间或簇大小加权。令
$$
    P=\{0\}\times[-4R,4R]^2,\quad S=\{0\}\times[-R,R]^2,\qquad
    D_B=\sum_{x\in B}T_x,\qquad N_B=\sum_{x\in B}\mathbf1_{\{T_x>0\}},
    \qquad L_r=r^2 b_r .
$$
$T_x$ 是该路在 $x$ 的实际时间。固定 $0<\alpha<D_2-2\Delta$，$\kappa=\alpha/(2+\alpha)$。

## 中央任一小方块

若 $B\subset S$ 是边长 $1\le r\le s$ 的任一格方块，则对 $1-\kappa<p<\infty$，
$$
 \boxed{\begin{aligned}
   \mathbb E (D_B/L_r)^p
       &\asymp_p \mathbb E (N_B/L_r)^p
                  \asymp_p \mathbb E\min(1,N_B/L_r)
                  \asymp_p \frac{b_s}{T b_r},\\
   \mathbb P\{c L_r\le D_B\le N_B\le C L_r\}
       &\asymp \frac{b_s}{T b_r}.
 \end{aligned}}                                                      \tag{1}
$$
常数不依赖方块位置。因此对单个孤立尺度，任取一枚边长 $s$ 的中央方块，就有**同阶双向式**
$$
                \mathbb P\{cL_s\le D_B\le N_B\le C L_s\}
                             \asymp 1/T .
$$
这是一根两端实色路的结论。[真 FK 簇判据](clip.md)取样的对象不同。这里只固定方块，未对访问该方块的事件再作条件化。

## 包含侧壁的整张中面

令 $\mathbb P^\#$ 按 $N_P$ 加权后归一。每条贯穿均有 $N_P\ge1$。有
$$
 \boxed{\begin{aligned}
    \int N_P\,d\mu &\asymp R^2 b_s,\qquad
     \mathbb E^\#(L_s/N_P)\asymp T (s/R)^2,\\
    \mathbb P^\#(D_P\le t L_s)&\lesssim t^\kappa &&(0<t\le1),\\
    \mathbb E^\#(L_s/N_P)^p&\le C_p &&(0<p<\kappa).
 \end{aligned}}                                                      \tag{2}
$$
于是对未再加权的 $\mathbb P$，
$$
         \mathbb E(N_P/L_s)\asymp (R/s)^2/T,\qquad
         \mathbb P\{N_P>tL_s\}\lesssim (R/s)^2 t^{\kappa-1}/T
                                               \quad(0<t\le1).
$$
若 $T(s/R)^2$ 发散，在 $\mathbb P$ 下整面访问数与 $L_s$ 之比趋于零，而在 $\mathbb P^\#$ 下它有统一的幂次下尾。式 (2) 的一次逆矩上界尚未证明。即使取得该上界，欲推出 $T=O(1)$ 还需 $s\gtrsim R$。

## 有限图上的上界和下界

对任一 $B\subset P$，先用[两端分配 (6)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#两端分配)及[中面二荷 (3)](collar.md#结论)，得
$$
    \int D_B\,d\mu\le\int N_B\,d\mu\lesssim |B| b_s,\qquad
            \int D_B\,d\mu\gtrsim |B| b_s\quad(B\subset S).
$$
这里每点 $\int T_x\,d\mu$ 在 $U_x/2$ 与 $U_x$ 之间，其中 $U_x=\langle z_x^2\rangle_h$。给定步列时，访问过的位置有条件平均时间的一致正下界。

若 $B$ 是边长 $r\le s$ 的方块，距侧壁外至少 $10r$，则
$$
 \begin{aligned}
        \int N_B^p\,d\mu &\lesssim_p (b_s/b_r)L_r^p &&(1\le p<\infty),\\
        \int N_B \mathbf1_{\{D_B\le tL_r\}}\,d\mu
                      &\lesssim (b_s/b_r)L_r t^\kappa &&(0<t\le1).
 \end{aligned}                                                       \tag{3}
$$
说明[小目标估计 (1)–(2)](../../../ising-to-o-n/work/xy-cft/pressure/visit.md#同一系数贯穿一次矩两侧)如何用于有限真图。先取全标签路 $\mu_{hh,h}$。其奇数切口后所剩的普通荷矩可以增边到两端未改动的无限薄层，切口前的路测度仍是原来的有限图。整层磁化不超过 $w$，故该引用中的 $U_*\le w^2 d_s\lesssim b_s$，$d_r=b_r/g_r$。在一张面中作同样的重访分格，得到首行。

下尾所需的测试点 $y$ 仍放在同一面，距 $B$ 约 $r$。[有限盒 (1)](collar.md#结论)及 Ginibre 给实际 $G_h(z,y)\gtrsim g_r$ 于 $z\in B$。对 $x,z\in B$ 相距 $l\vee1$ 量级且 $1\le l\le c_0r$，以 $G^q$ 记路后读数。沿用[损失及标点 (4)](../../../ising-to-o-n/work/xy-cft/pressure/visit.md#在小窗保留原半径的荷比)，
$$
 \begin{aligned}
   \int [G_h(z,y)-G^q(z,y)]\,d\mu_{hh,h}
                &\le2 C_h(z+y)\lesssim b_s/d_r,\\
   \int T_x G^q(z,y)\,d\mu_{hh,h}
                &\le2 C_h(2x+z-y)\lesssim b_s g_r d_r/d_l.
 \end{aligned}
$$
同点取 $l=1$。前一步是有限图恒等式和配对界，第二步才把完整磁矩增到无限薄层。若所取测试点及方块的总跨度超过 $s$，先把方块分成有界多个固定比例的小方块，各自取相应测试点，最后用包含关系及 $L$ 的固定倍数比较合并。

将 $B$ 按直径 $l$ 细分，各选一代表 $z$。若有代表满足 $G^q(z,y)\le c g_r$，$c$ 充分小，这些路的质量至多 $C(r/l)^2 b_s/b_r$。其余路每点的时间积分至多 $C b_s(l/r)^\alpha$。取 $l=\lceil r t^{1/(2+\alpha)}\rceil$ 即得
$$
         \int D_B\mathbf1_{\{D_B\le t L_r\}}\,d\mu_{hh,h}
                      \lesssim r^2 b_s (t^\kappa+r^{-\alpha}).
$$
若 $N_B\le t L_r$，必有 $D_B\le t L_r$，给定步列的时间均值下界把左侧换成 $N_B$ 及其相应事件。此时 $tL_r<1$ 没有贡献，故可删掉 $r^{-\alpha}$。又给定步列时任一已访点有 $\Pr(T_x\le u\mid\text{步列})\le C u$，见[固定标记](../../../ising-to-o-n/work/xy-cft/pressure/plate.md#固定标记)。在 $D_B\le tL_r$ 时至少半数已访点的时间至多 $2tL_r/N_B$。所以混合下尾由 $\int \min(N_B,tL_r)\,d\mu_{hh,h}$ 的常数倍控制。对 $N_B$ 作二进分档得 (3)，最后取子测度 $\mu$。

一次矩下界及 (3) 给 (1)。确实一次矩的至少半数来自所列事件，只需取 $c$ 小、$C$ 大。一次以下的上界用 (3) 的下尾分档，$p>1-\kappa$ 即可求和。

## 侧壁

将中面分成距横向外部至少 $32s$ 的内区，以及按距离 $d$ 分档的带区，$d$ 取二进幂，$d\le 32s$，各档距外部在 $[d,2d)$ 内。允许有界重叠。内区用 $O((R/s)^2)$ 枚 $s$ 方块覆盖。每个带区用 $O(R/d)$ 枚边长 $r\asymp d$、距外部至少 $10r$ 的小方块覆盖，取足够小的固定比例。有界 $d$ 单点处理，直接用时间条件分布及 $\int N_{\{x\}}d\mu\lesssim b_s$。在 $D_P\le tL_s$ 时每个方块上有 $D_B\le tL_s$。于是带区的总贡献至多
$$
              C R d b_s \min\{1,(t L_s/L_r)^\kappa\}.
$$
由正规变化取 $2-D_2<\nu<1$，有 $L_s/L_r\lesssim (s/r)^\nu$。按 $d$ 求和因 $1-\nu\kappa>0$，至多 $C R s b_s t^\kappa$。加上内区的 $C R^2 b_s t^\kappa$ 并除以 $\int N_Pd\mu$，即得 (2) 的下尾。其余各式由定义、一次矩与分档得出。
