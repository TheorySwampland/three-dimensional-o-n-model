# 用纵向响应分摊任意多个分支

**研究推导，待复核。** 将[原边权的树比较](tree.md)加强到**不限制顶点度数**，测试取非负表。允许同一范围的单点外接图。也就是说，各条受测树边的权是 $e^{J s_i\cdot s_j}$，$N\ge3,\ m=N-1$，并假设
$$
                    0\le J\le J_*\le 2m/5 .
$$
各点有任意非负同轴场，单点外接图内部及接到树上的铁磁边无须满足这个强度上界。只在树上取 $v_i\ge0$。用[该页的 $A,B$](tree.md#范围)，则
$$
            \boxed{\quad
                   \operatorname{Var}(A+B)
                           \le C_N\operatorname{Var}(A-B).
                  \quad}                                           \tag{1}
$$
特别地，$4N/15\le 2m/5$。本页不再对每一顶点处的分支数取最坏上界，代之以沿这几条边送来的纵向角配分的对数导数。这个导数在零场消失，需要同时处理趋于零的情况。

## 传递一阶导数

用[树上的条件律及条件均值](tree.md#一维条件律)。把子点 $i$ 至父点的边记为 $e$，积分子树得到的父点角配分为 $w_e(x)$，只计这一支。$f_e(x)$ 和 $C_e(x)$ 是这一支送给父点的两个系数。置
$$
       l_i=(\log w_i)',\quad a_i=l_i(1),\qquad
       l_e=(\log w_e)',\quad a_e=l_e(1).
$$
由[两源角因子](heat.md#一条边的消息)，这些对数导数非负递减。当 $a_i\le1/4$ 时，
$$
                  a_i\le l_i(y)\le 2a_i                            \tag{2}
$$
且同样适用于边和单点外接图。确实，将极限前的各因子在一归一成 $1-p+p y$，每个 $p$ 至多为全部 $p$ 之和，分母下界趋于不小于 $1-2a_i$。以下先取树上严格正的场和边强。

对任意正的光滑函数 $w_i$，把
$\int e^{J s\cdot t}w_i(t_X)\,d\sigma(t)$ 对 $s_X=x$ 求导，有
$$
                    l_e(x)=J E_{\mu_x}[q_y k(s_0)l_i(y)],
           \qquad s_0=J^2 q_x q_y,\quad k=2z_m'/z_m .              \tag{3}
$$
其中 $s$ 暂表父点自旋。具体地保持相对角核不变，改转纵轴。由 $x$ 的增量产生的 $t_X$ 导数为 $t\cdot n/\sqrt{q_x}$，$n$ 是父点横向分量的单位方向。给定 $y$ 时，$t\cdot n$ 的条件均值是 $J\sqrt{q_x}\,q_y k(s_0)$，故得 (3)。端点取连续延拓。

定义
$$
            S_i=\sup_y |f_i'(y)|/\sqrt{l_i(y)},\qquad
            S_e=\sup_x |f_e'(x)|/\sqrt{l_e(x)}.
$$
由[条件律的 (2)](tree.md#一维条件律)和对 $K_{xy}$ 的界，
$$
 \begin{aligned}
   |\partial_x E_{\mu_x} f_i|^2
       &\le\operatorname{Var}_{\mu_x}(f_i)
                          \operatorname{Var}_{\mu_x}(K_x)\\
       &\le\frac{S_i^2}{m}E_{\mu_x}[q_y l_i(y)]
                          \frac{J^2}{m}(1+4J^2/m^2).
 \end{aligned}
$$
由 $k(s_0)\ge1/(m+J^2/(m+2))$ 及 (3)，
$$
          \frac{|\partial_x E_{\mu_x} f_i|}{\sqrt{l_e(x)}}
                       \le\theta S_i,\qquad
 \theta^2=\frac{J_*}m
             \left(1+\frac{J_*^2}{m(m+2)}\right)(1+4J_*^2/m^2)<1 .
                                                                    \tag{4}
$$
这一项是父点 $f_e$ 中由子点 $f_i$ 传来的部分。

## 一枚二次读数的角配分

控制另一项需要分母较小时 $C_i$ 不随角度显著振动。先有一个下界
$$
       a_e\ge c J\min(a_i,1),\qquad
       c=\frac1{N+(J_*+1)^2/(N+2)} .                               \tag{5}
$$
确实在 $x=1$ 时，$a_e=E_{\mu_1}K_x(1,y)$，而
$K_x(1,y)=Jy-J^2q_y/m$ 关于 $y$ 递增。将 $w_i(y)$ 换成 $\exp(\min(a_i,1)y)$ 只使期望减小，因为原权与新权之比递增。对新权直接积分得
$J\min(a_i,1) f_N((J+\min(a_i,1))^2)$，即得 (5)。

置 $U_i=w_i C_i$，$U_e=w_e C_e$。各 $C$ 都非负，由[单边积分](tree.md#条件均值的两个系数)及 $v_i\ge0$ 即得。若下方有正权则 $C$ 严格正，其余项可以略去。将该积分中的 $c_m(s_0)$ 写成
$z_{m+4}(s_0)/(m(m+2)z_m(s_0))$，得到
$$
       U_e(x)=\mathrm{const}\cdot
          \int_{-1}^1 q_y^{(m+2)/2} e^{Jxy}
                               z_{m+4}(s_0) U_i(y)\,dy .           \tag{6}
$$
这就是把角配分传递的球面维数从 $N$ 增加到 $N+4$。因而 $U_e$ 在 $U_i$ 递增时也递增，由 (3) 即得。汇合时 $U_i$ 是本点 $v_i w_i$ 和各子边 $U_e$ 乘 $w_i/w_e$ 的和，这些额外因子都递增。置 $M_i=\sup_y(\log U_i)'(y)$，对边同记 $M_e$。由 (6) 先后对核求导及用增维后的 (3)，有
$$
      M_e\le J+J^2/(m+4),\qquad M_e\le J M_i/(m+4).                \tag{7}
$$

存在统一常数 $H=H(N)$，使
$$
       M_e\le H\sqrt{a_e},\qquad
       M_i\le 2a_i+H\sqrt{a_i}\quad(a_i\le 1/4).
                                                                    \tag{8}
$$
为证此式，从叶端向上归纳。汇合时各来源的 $a$ 相加。若 $a_i\le1/4$，用 (2) 控制额外因子，再对和的对数导数取各项上界的最大值，得到 (8) 的顶点式。沿边若 $a_i>1/4$，用 (7) 第一式及 (5) 即可。若 $a_i\le1/4$，用第二式得
$$
      M_e\le\frac{J(1+H)\sqrt{a_i}}{m+4}
         \le\frac{\sqrt{J_*/c}}{m+4}(1+H)\sqrt{a_e} .
$$
最后的系数 $\sqrt{J_*/c}/(m+4)$ 严格小于一。例如
$J_*+1\le 0.6 N$，故 $1/c\le1.36N$。因此固定足够大的 $H$ 便同时满足两种情形。

## 小纵场时的抵消

沿用整树边缘上的 $D_i^2=E[q_{X_i}^2 C_i(X_i)^2]$。有
$$
       \left|\partial_x E_{\mu_x}[q_y k(s_0) C_i(y)]\right|
                  \le C_N J\min(1,\sqrt{a_i}) D_i .                \tag{9}
$$
当 $a_i>1/4$ 时，直接用[原边读数](tree.md#条件均值的两个系数)中 (4) 第二项的导数估计，保留系数 $J$ 即可。以下取 $a_i\le1/4$。用积分比写该项，分母与分子分别为
$$
 \begin{aligned}
    &\int q_y^{(m-2)/2} e^{Jxy} z_m(s_0) w_i(y)\,dy ,\\
    &\int q_y^{m/2} e^{Jxy} z_{m+2}(s_0) U_i(y)\,dy/m .
 \end{aligned}
$$
若把 $w_i,U_i$ 各用一个常数代替，这两个积分分别与 $x$ 无关，因为是两个维数中均匀球面的一点配分函数。由 (2)、(8)，在整个区间上 $w_i(y)/w_i(0)=1+O_N(a_i)$ 和 $U_i(y)/U_i(0)=1+O_N(\sqrt{a_i})$，且各比值另有正的统一下界。积分核的 $x$ 导数绝对值至多为 $C_N J$ 乘原核。因此分别减去常数权后求导，整个比值的导数绝对值至多为 $C_N J\sqrt{a_i}\,C_i(0)$。给定任何父坐标时 $q_y^2$ 的条件均值有正的统一下界，因为 $w_i$ 的比值及边权均有上下界。再用 $C_i(y)\ge c_N C_i(0)$ 即得 (9)。

## 汇合与总方差

由 (4)、(5)、(9) 及 $l_e(x)\ge a_e$ 得
$$
                 S_e\le\theta S_i+C_N D_i .
$$
在顶点 $i$，$f_i'$ 是各子边对应导数之和，而 $l_i$ 至少是各子边的对数导数之和。加权 Cauchy 后才取上确界，故
$S_i^2\le\sum_{e\text{ 子边}} S_e^2$。每个非根顶点只给一条父边传值，于是
$$
             \Big(\sum_i S_i^2\Big)^{1/2}
              \le\theta\Big(\sum_i S_i^2\Big)^{1/2}
                            +C_N\Big(\sum_i D_i^2\Big)^{1/2}.
$$

最后在[总方差的分拆](tree.md#方差分拆)中只需改迹的估计。给定父点，(2) 型的一维方差界给
$\operatorname{Var}_{\mu_x} f_i\le S_i^2 E_{\mu_x}[q_y l_i]/m$。对 $q_y\mu_x$ 的密度分部积分得
$$
                E_{\mu_x} q_y l_i=m E_{\mu_x}y-E_{\mu_x}q_y K_y
                                   \le m+J_*+J_*^2/m .
$$
根处令 $K_y=0$。于是迹的方差至多为 $C_N\sum_i(S_i^2+D_i^2)$，再用[树的 (7)](tree.md#方差分拆)即得 (1)。各个有限图上的零场和零强度可由连续性取到。

本页没有用到树以外各单点附图的内部结构，关键限制是每块外图只接一处。若它连接了两支，给定父点后的方差分拆不再有这里的独立性。
