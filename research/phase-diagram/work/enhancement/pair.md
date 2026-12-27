# 冻结平面加易轴后的零场两点负矩

研究推导，待复核。沿用[无易轴抽取平面](frozen.md#结论)的记号。取三维最近邻 $N=4$，$\beta\in\mathcal D_4$ 且 $m_*(\beta)=0$。在 $P,Q$ 两张坐标平面上分别用 $\beta,\beta-q$ 的真普通键，$0<q<\beta$，无场、无单点势，抽取第一块半径平方 $a$。在固定这张表后另用第一块圆周，加 $u X_i^2$，$u>0$ 任意固定，$X_i=\sqrt{a_i}\cos\theta_i$。令
$$
       G_{D,a}^{u}(x,y)=\langle X_xX_y\rangle_{D,a,u,0}
$$
为自由图的零场纵向两点。记 $\lambda_q$ 为抽表律的任意偶周期局部聚点。

## 结论

有 $d>0$ 和 $A<\infty$，使
$$
     \boxed{\quad
      \sup_{0<|y|_1\le n}
        \lambda_q\big[(G^{u}_{Q_{\lceil n^A\rceil},a}(0,y))^{-d}\big]
                                      \le n^{o(1)} .
           \quad}                                                    \tag{1}
$$
这里右端的含义是任意固定正幂的上界对充分大 $n$ 都成立。因而对 $\lambda_q$ 几乎所有表，零场自由全格核在每个固定中心的盒和至少为 $n^{3-o(1)}$。对平均的负矩用 Markov 在二进半径取界，再用 Jensen 及单调性即可。也可把 $d$ 改小，令同一 $A,d$ 适用于所有 $q,u$ 处于固定正紧区间的情形，要求 $q$ 区间上端小于 $\beta$。

仍未得到正的无限远两点下界。两张普通键在抽表时有固定差，读图时还施加了任意小但固定的易轴。本页不对原各向同性真实邻温作断言。

## 两种角势与有场读数

只须取 $u\le1$。先用参数 $q_1=q/2$ 的周期律，记 $D$ 为边长 $R=\lceil h^{-3}\rceil$ 的立方体，$0<h\ll1$。周期在固定 $h$ 后取得充分大。在 $D$ 的自由角图考虑
$$
       \sum_{ij\subset D}(\gamma X_iX_j+\beta Y_iY_j)
         +\sum_{i\in D}(t X_i^2+v c_i^2+h X_i),\quad
              c_i=|\cos\theta_i|,\quad Y_i=\sqrt{a_i}\sin\theta_i .
$$
暂取 $\gamma=\beta,\ t=u/4$，$v$ 在 $[v_*,2v_*]$ 独立均匀抽取，$0<v_*<1/4$ 待定。表律始终不读 $h,t,v$。给定 $a$ 后，分别在齐场 $h$ 和零场取 $c',c$，使 $c'\ge c$；两符号配分给格条件，增加第一轴场时的配分比递增。令
$$
        r_i'=\sqrt{a_i}c_i',\qquad r_i=\sqrt{a_i}c_i .
$$
在表 $r'$ 上用 $\beta$ 和场 $h r_i'$ 的符号磁化记作 $M_i'$。

验证[两表桥的假设 (3)](bridge.md#子幂磁化转为零场二点)。对 $v$ 求导，有场和零场的对数配分差的导数为各点 $c_i^2$ 均值增量之和，差本身在零与 $h|D|$ 之间。因而
$$
      \mathbb E\sum_i (r_i'-r_i)^2
                 \le\mathbb E\sum_i((c_i')^2-c_i^2)\le h|D|/v_* .
$$
每点 $r_i$ 的任意固定 $0<\tau<1$ 阶负矩有界，因为 $a_i$ 单坐标密度同均匀分布可比，给定 $a$ 的角密度同均匀角可比。

对每个中心半盒点 $i$，记 $g_i(a)$ 为 $v=0$ 时这座 $D$ 的 $X_i$ 有场均值。由[冻结小场 (2)、(3)](frozen.md#先证平均下界)对 $q_1/2$ 作平均下界，再用[正矩转负矩 (1)](negative.md#结论)，有某个 $0<d_1\le1$ 满足
$$
                   \lambda^\Lambda_{0,q_1}(g_i^{-d_1})\le h^{-o(1)} .
$$
截断时将该点的半径 $\lfloor R/5\rfloor$ 中心盒放进 $D$，用增图。现在对每一份 $a$ 用[角内的正负矩 (1)](sector.md#结论)，取 $v_0=0,v_2=v$，测试为 $c_i'$ 乘条件符号均值，场和键取当前作用的数值。取固定 $0<d_2\le1$ 足够小，得
$$
        \mathbb E[(M_i')^{-d_2}\mid a,v]
             \le \mathbb E[(c_i'M_i')^{-d_2}\mid a,v]
             \le g_i(a)^{-1} .
$$
确实原角律下 $d_2$ 次正矩至少为一次矩，补 $\sqrt{a_i}$ 只会更小。故 $\mathbb E[(M_i')^{-d_1d_2}]\le h^{-o(1)}$，即得全部假设。这里的 $v c_i^2$ 为单位角项，保证该次比较对任意小 $a_i$ 有统一常数。

## 用旧表上的符号图

令 $b>0$ 固定且小，$\gamma$ 在 $[\beta,\beta+b]$ 均匀独立取样。在 $r$ 上改用 $\gamma$ 的自由零场 Ising。按[两表桥 (4)](bridge.md#子幂磁化转为零场二点)，有固定 $\kappa>0$，当 $1\le |z|_1\le h^{-\kappa}$ 时，
$$
              \frac1{|I|}\sum_{x\in I}\mathbb E[r_x r_{x+z} S^\gamma_{x,x+z}]
                                    \ge h^{o(1)},                  \tag{2}
$$
$I$ 为中心四分之一盒。此处抽取 $r$ 时用 $\beta$ 的原角图，读 $S$ 时已撤场。

固定 $a$。在无场角律中把 $X$ 键从 $\beta$ 加至 $\gamma$，改写 $c$ 律的密度比随 $c$ 递增。因给定 $c$ 后 (2) 的测试也随 $c$ 递增，故在该角图上直接读 $X_x X_{x+z}$，所得均值更大。以下把两种新参数 $\gamma-\beta,v$ 都归还到给定的 $u$ 中。

## 归还两个增量

令 $F=X_x X_y$，写 $T(\gamma,t,v)$ 为零场 $\langle F\rangle$ 对给定 $a$ 的读数，$\overline T$ 另对 $\lambda^\Lambda_{0,q_1}$ 平均。在 $\beta\le\gamma\le\beta+1$，$t,v\in[0,1]$，
$$
     0\le \partial_\gamma T\le C_1\partial_v T,
         \qquad 0\le\partial_v\overline T\le C_2\partial_t\overline T.
                                                                       \tag{3}
$$
第一个上界是[标量比较 (2)、(3) 及其符号版本](../axis/comparison.md#标量比较)的加权版。具体每条纵边在单位角中的底参数为 $p_{ij}=\gamma\sqrt{a_i a_j}$。所引 (3) 不丢弃 $p_{ij}$，因此给
$$
  p_{ij}\operatorname{Cov}(F,c_i c_j\sigma_i\sigma_j)
                 \le C\operatorname{Cov}(F,c_i^2).
$$
确实，给定 $c_i=w$ 后其余角振幅相对于 $c_i=w/2$ 的密度比较，只取该边的导数时保留 $p_{ij}$。把 $w$ 减半的局部可比性只要求 $p_{ij}$ 有上界。带符号的条件协方差也直接在 $[w/2,w]$ 对 $ij$ 的一项积分，所得项已含 $p_{ij}$。最后两端的显式 $\sqrt a$ 只作常数因子。这就给第一式。其余正号也由 Ginibre。

第二式逐点用[补回一处半径 (5)](../disorder/four.md#一组局部代价)。对 $D_i=\operatorname{Cov}(F,c_i^2)$，乘配分平方后关于各半径有非负系数，因为 $\gamma\ge\beta$，差角、和角、二倍角的系数均非负，$F$ 为非负系数余弦和。增加 $a_i$ 时 $v c_i^2$ 的系数不变，故仍有
$\lambda_{0,q_1}^\Lambda D_i\le C\lambda_{0,q_1}^\Lambda(a_iD_i)$。这里必须在抽表律上做这一次平均。

取 $v_*,b$ 足够小使 $2v_*+C_1 b<1$ 且 $u/4+C_2(2v_*+C_1 b)\le u$。先下降 $\gamma$ 同时按速度 $C_1$ 提高 $v$，再降 $v$ 同时按速度 $C_2$ 提高 $t$。由 (3)，最后直接取 $t=u$ 后的平均读数上估 (2) 中原读数。再以每个 $x$ 为中心增图到 $x+Q_R$，用平移不变性，得
$$
          \lambda^\Lambda_{0,q_1} G^u_{Q_R,a}(0,z)\ge h^{o(1)} .
$$
取 $h=n^{-1/\kappa}$，$A>3/\kappa$。对这个自由核再用[正矩转负矩 (1)](negative.md#结论)，将 $q_1$ 增到 $q$，并用 $G^d\ge G$ 对 $d\le1$。最后固定每个 $n$ 送周期至无穷，对负矩先有界截断即可，得到 (1)。
