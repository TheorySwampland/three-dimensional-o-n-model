# 弱壳把每个剩余半径保留到对数尺度

研究推导，待复核。把[连续半径的极小化](soft.md)用在一个磁窗上。所需的磁窗衰减仍与[删点版](window.md)一致。这里可以要求在整个格上**每个**平方半径至少有对数的负幂。证明在极小点作局部替换，保留一层固定正耦合的厚壳，利用小耦合使壳两侧的影响指数下降。

## 磁窗

三维最近邻 XY，$\beta_\chi<\beta<\beta_c$，以 $G$ 表示其全格零场自由点积。取 $0<a<1$，写
$$
  R=2^n,\qquad d_n=R^{-2}\sum_{Q_R}G,\qquad
  \phi(s)=\frac{s^{-a}-1}{a},\qquad
  w_v=\frac{R^2}{(R+|v|_\infty)^2}.
$$
对逐点 $0<s_v\le1$，用 $G^s$ 表示键强 $\beta\sqrt{s_v s_w}$ 的零场自由点积，写
$$
        U_R(s)=\sum_{v,w\in Q_R}\sqrt{s_v s_w}\,G^s_{vw}.
$$
沿无界 $n$ 列，存在只在有限点偏离一的 $s$ 满足
$$
 \boxed{\begin{aligned}
       U_R(s)&\le C d_n^{1/16} U_R(\mathbf 1),\\
       \sum_v w_v\phi(s_v)&\le C R^2 d_n^{3/4},\\
       \inf_v s_v&\ge c(1+\log R)^{-3/a}.
 \end{aligned}}                                                       \tag{1}
$$
第一式也可把左边的两个 $\sqrt{s}$ 都去掉，仍用相同的右边加 $O(R^4 d_n^{3/4})$。因 $R^{1/2}d_n\to\infty$，增加项为 $o(d_n^{1/16}U_R(\mathbf1))$。

## 极小化与磁窗收缩

先在包含 $Q_R$ 的有限自由立方盒内工作，$G^s,U_R$ 用有限盒，$d_n$ 始终用全格。取
$$
        \epsilon=d_n^{1/4},\qquad \lambda=\epsilon R^3,
\qquad s\in\mathop{\mathrm{argmin}}\big\{U_R(s)+\lambda\sum_v w_v\phi(s_v)\big\}.
$$
极小解存在，第二式由与全一比较而得。[严格幂次](../xy/endpoint.md#结论)给 $d_n\le C2^{-\delta n}$，某个 $\delta>0$。以下用到盒外很远处有限的代价。对任意 $v\notin Q_R$，
$$
  s_v\partial_{s_v}U_R(s)
     \le C\left(\sum_{x\in Q_R}G(x-v)\right)^2
     \le C\frac{R^6}{|v|_\infty^{2+2\delta}}
             \qquad(|v|_\infty\ge 3R).
$$
第一步用[两腿配对的局部上界](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)，移动一格用全格三角乘积。第二步的 $\delta$ 可以缩小。极小条件在 $s_v<1$ 时给出该导数至少 $\lambda w_v$。故 $s_v<1$ 只能在 $Q_{R^C}$ 内，$C$ 取充分大的常数，与有限盒大小无关。

对 $j\in Q_R$ 令 $X_j=\sum_{v\in Q_R}\sqrt{s_j s_v}G^s_{jv}$。将[连续价格式 (2)](soft.md#有限图)中的场只作用在 $Q_R$，对每个点使用其自己的价格 $\lambda w_v$，得
$$
        X_j^2\le\frac{2\lambda}{1-a}s_j
                    \sum_v w_v s_v^{-a}(G^s_{jv})^2 .
$$
证明仍然用闭迹命中后的剩余平方比例在 $[0,1]$ 上均匀。对 $v\ne j$，在 $v$ 分部的单步上界给
$G^s_{jv}\le C\sqrt{s_v}G(j-v)$。在 $v=j$ 保留 $s_j^{1-a}\le1$。由[磁窗的分壳估计](window.md#位置价格和盒内价格)
$$
  X_j^2\le C\lambda \sum_v w_v G(j-v)^2
          \le C\lambda R a_n^2,\qquad
  a_n=\left(\sum_{k\le n}2^{k-n}d_k^2\right)^{1/2},\quad k\ge0 .
$$
取 $2^{8n/15}d_n$ 的向上纪录指标，沿用[删点版的求和](window.md#删点数和选列)，有 $a_n^2\le C d_n^{15/8}$，因而 $U_R(s)\le C R^5 d_n^{1+1/16}$。这是所需的第一式。若去掉两个 $\sqrt s$，增量至多
$C R^2\sum_{Q_R}(1-s_v)$，只用 $G^s\le G$ 与红外界。由于 $w_v\ge1/4$ 于 $Q_R$，得前述误差。

## 局部替换

先说明远处的极小条件怎样用于壳。固定 $v$，令 $X_i^P=\sum_{x\in Q_R}\sqrt{s_x}G^s_{ix}$，此处不乘 $\sqrt{s_i}$。对任意半径表，
$$
       X_i^P\le C R^2,\qquad
       X_i^P\le C R^3/|v|_\infty
          \quad (|v|_\infty\ge 4R,\ |i-v|_\infty\le R).
$$
前者用 $G(z)\le C/(1+|z|_\infty)$，后者同理。取 $K=\lceil C_0\log(2R)\rceil\ge6$，以下只考虑 $K<R/4$。先把
$0<|i-v|_\infty\le K$ 内的 $s_i$ 降到 $s_i\wedge p$，其中 $p>0$ 固定充分小，使 $6\beta p\le1/2$。仅降半径使 $U_R$ 不增，壳的价格增加至多
$$
                         C\lambda w_v K^3 ,
$$
因为 $w_i\le4w_v$，每处最多新增 $\phi(p)$。随后把 $s_v$ 单独升至一，保持壳不变。

在升高 $s_v$ 的整个过程中，令 $f_i=\sqrt{s_i}\mathbf1_{i\in Q_R}$，$u_i=(G^s f)_i$。对 $i=v$ 及其所有邻点，有
$$
                  u_i\le
                  \begin{cases}
                    C,& |v|_\infty<4R,\\
                    C R/|v|_\infty,&|v|_\infty\ge4R .
                  \end{cases}                                      \tag{2}
$$
为证此式，令 $H=\lfloor K/2\rfloor$。在 $|y-v|_\infty=H$ 上先估 $G^s_{iy}$，用
$$
             G^s_{iy}\le\sum_{z\sim y}\beta\sqrt{s_y s_z}\,G^s_{iz}
                          \qquad(y\ne i)
$$
迭代 $H-2$ 次。每步两端都在壳上，故 $G^s_{iy}\le 2^{2-H}$。同样，若 $2\le |x-v|_\infty\le H$，迭代 $|x-v|_\infty-2$ 次给 $G^s_{ix}\le 2^{2-|x-v|_\infty}$，故这一内区对 $u_i$ 贡献有界，远处情形内区无贡献。对 $\lvert x-v\rvert_\infty>H$，用[穿界比较](../../../ising-to-o-n/work/infrared/scale.md)从 $x$ 所在外区切到内区，
$$
     G^s_{ix}\le\sum_{y\sim z\colon\ |y-v|_\infty=H,\ |z-v|_\infty=H+1}
                            G^s_{iy}\,\beta\sqrt{s_y s_z}\,G^s_{zx}.
$$
若外区的核是先在外区算的，仍可用 Ginibre 放大。乘 $f_x$ 求和，右端至多
$C K^2 2^{-H} R^2$，远处可换成 $C K^2 2^{-H} R^3/|v|_\infty$。取 $C_0$ 充分大即得 (2)。有限盒截断壳时只会减少上述各个非负上界的项数。

对 $r_v=\sqrt{s_v}$ 的导数，[两腿配对式](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)给
$$
       0\le\partial_{r_v}U_R
       \le 2\mathbf1_{v\in Q_R}u_v
               +\beta\sum_{i\sim v}\sqrt{s_i}\,u_i u_v\le C w_v .
$$
所以恢复中心最多多付 $C w_v$。极小性于是给
$\lambda w_v\phi(s_v)\le C(\lambda K^3+1)w_v$，即 (1) 末式。对固定 $R$，受损点只在前述统一的有限盒内，故可同时取极限。对任意固定磁窗，有限支撑改动后的自由点积也由有限支撑重权的连续性收敛。

(1) 在每个 $R$ 上给出一致于空间的强度下界，随 $R$ 仍可趋零。此处没有同时要求[删点版 (2)](window.md#结论)中小盒内的占用数控制。

## 同时限制每个小盒的受损点数

还可以把 (1) 和删点版的局部稀疏性放在同一组半径上。设
$$
        S_R=\{v:s_v<1\}.
$$
可选取仍满足 (1) 的 $s$，使 $S_R$ 有限，并有
$$
 \boxed{\begin{aligned}
     \sum_{v\in S_R} w_v&\le C R^2 d_n^{3/4}, \\
     \sup_{|z|_\infty\le C_2R,\ L\ge R^\alpha}
          \frac{|S_R\cap(z+Q_L)|}{L^2}&\longrightarrow0
           \qquad(C_2<\infty,\ \alpha>0).
 \end{aligned}}                                                      \tag{3}
$$
以下另作一次极小化。仍取上文的 $K,\lambda,\epsilon$，设
$$
     P(s)=\phi(s)+\mathbf1_{s<1},\quad
     P_D(s)=\min\{D,P(s)\},\quad D=C_3 K^3 .
$$
$C_3$ 为固定充分大的常数。对 $L=2^l$，令
$$
   W_l=L^2 a_l,\quad c_l=(1+l)^{-2},\quad
   q_{lz}(v)=e^{-|v-z|_\infty/L},\quad
   H_{lz}(s)=\frac{c}{D W_l}\sum_v q_{lz}(v)P_D(s_v).
$$
在同样的有限盒 $V$ 内最小化 $U_R(s)+\lambda\Psi(s)$，其中
$$
    \Psi(s)=\sum_{v\in V} w_v P(s_v)
       +\sum_{l:\ K\le2^l\le\epsilon R}
           \frac{c_l W_l}{2^{3l}}\sum_{z\in\mathbb Z^3}
                    w_z(e^{H_{lz}(s)}-1).
$$
在 $V$ 外取 $s=1$。指数中的截断使有限盒时各项求和有限。下半连续性给出极小解。直接与全一比较得 $\Psi(s)\le C R^2 d_n/\epsilon$，故有 (1) 第二式和 (3) 第一式。远处只用恢复单点，原价格至少下降 $w_vP(s_v)$，其余价格不增。前文的远处导数上界用于 $r_v=\sqrt{s_v}$ 也成立，仍只用两腿上界。故必有 $S_R\subset Q_{R^C}$。后文所有常数不依赖有限盒。

最小半径的证明不变，需检查替换后的指数价格。若 $P(s_v)\ge D$，则恢复中心时在每个 $H_{lz}$ 的加权和中节省 $D q_{lz}(v)$。弱壳上每点新付至多 $P(p)$，各自的权至多 $e q_{lz}(v)$，因为 $L\ge K$。取 $C_3$ 足够大，储下的价格超过壳的开销，故逐个 $H_{lz}$ 不增。直接价格也至少下降 $D w_v/2$。这与 (2) 后面的恢复代价及极小性矛盾，因此 $P(s_v)<D$，即 (1) 末式。

### 闭迹平均

在任意当前图 $s$ 上从 $j$ 取零场闭迹，访问集合记 $A$。有
$$
    \mathbb E_j\left[
       \exp\left(\frac c{W_l}\sum_{v\in A}q_{lz}(v)\right)-1
                \right]
      \le \frac C{W_l}\sum_v q_{lz}(v) (G^s_{jv})^2 .                 \tag{4}
$$
这由[保留根的指数矩](window.md#一个保留根的指数矩)推出。以边长 $L$ 的立方块 $B$ 铺砌格点，令 $q_B=\sup_B q_{lz}$，则 $\sum_Bq_B\le C$ 且 $q_B\le e q_{lz}(v)$ 对 $v\in B$ 成立。按 $q_B/\sum q_B$ 使用凸性，只需逐块估计 $\exp(c'|A\cap B|/W_l)-1$，其中 $c'\le C c$。取 $c$ 充分小，所引证明适用于当前图的核，因 $G^s\le G$。

令 $t$ 是闭迹留下的平方比例。由 $P_D(s_v t_v)-P_D(s_v)\le D\mathbf1_{v\in A}$，指数价格的期望上升可用 (4) 控制。直接价格另用命中后的均匀律。按与本页首节相同的极小性比较，对 $j\in Q_R$ 得
$$
  X_j^2\le C\lambda\left[
     s_j\sum_v s_v^{-a}w_v(G^s_{jv})^2+
     \sum_l \frac{c_l}{L^3}\sum_z w_z e^{H_{lz}(s)}
                         \sum_v q_{lz}(v)G(j-v)^2\right].
$$
第一项及指数换成一的部分都由 $C R a_n^2$ 控制，后一部分用
$\sum_z w_z q_{lz}(v)\le C L^3 w_v$，这是 $w_z/w_v\le (1+|v-z|_\infty/R)^2$ 的直接推论。

余项先在 $j\in Q_R$ 求和。由 $\sup_v\sum_{j\in Q_R}G(j-v)^2\le C R a_n^2$、$\sum_v q_{lz}(v)\le C L^3$ 及
$$
    \sum_l c_l\sum_z w_z(e^{H_{lz}(s)}-1)
       \le \max_{l:\ K\le2^l\le\epsilon R}\frac{2^l}{a_l}\,\Psi(s)
       \le \frac{C\epsilon R}{a_n}\,\frac{R^2d_n}{\epsilon}
       \le C R^3 ,
$$
仍有 $\sum_{j\in Q_R} X_j^2\le C\lambda R^4 a_n^2$。用 Cauchy 后磁窗结论不变。

### 逐盒价格与极限

对 $|z|_\infty\le C_2R$ 和价格中出现的 $L=2^l$，只保留以 $z$ 为中心的一项，取对数给
$$
       |S_R\cap(z+Q_L)|\le C_{C_2} D W_l(1+\log R).
$$
确实这些点有 $P_D(s_v)\ge1$ 和 $q_{lz}(v)\ge e^{-1}$，且 $W_l\ge1$。由 $d_l\le C2^{-\delta l}$ 可取缩小的 $0<\delta<1/2$ 使 $a_l\le C2^{-\delta l}$。故 $L\ge R^\alpha$ 时得到所需小量，可以用稍大的二进盒。$L\ge\epsilon R/2$ 时直接用 (3) 第一式，所得比例至多
$C_{C_2}\,d_n^{3/4}(1+L/R)^2 R^2/L^2\le C_{C_2} d_n^{1/4}$。最后按固定 $R$ 取极小解的收敛子列。极限的受损指示受原指示的下极限控制，因而 (1)、(3) 都成立。

这些上界显示即使要求所有键的强度至少为对数负幂，且把每个略有降低的点都算作受损，假设温带仍会产生足以压低磁窗的稀薄配置。尚未证明这样的配置不可能。
