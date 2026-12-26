# 实际两份半图中圈方向的方差和均值

**研究推导，待复核。** [两份角图的配对](dual.md)在独立单点振幅时给全部方向提供等重的反读法。回到三维铁磁单位球面，保留全部内部耦合并令两份内部振幅各自按原律抽取。此时圈方向不再等重。下面只对计数协方差中的**方向方差部分**证明高矩算子估计。另一份方向均值的乘积也有真实无场 Ising 表示，允许有符号的边强。可见预测的响应实际只读后一部分。

## 给出两张表的无向数据

用[中心计数阵](planeop.md#有限图的计数阵)的记号，先取有限连通半图。给定面可见坐标 $v$ 和面整数表 $q$，取独立两份左半图样本，保留开侧可见坐标 $V^1,V^2$ 和全部角有向边副本。写 $r_i^u=\sqrt{1-|V_i^u|^2}$，$u=1,2$，两份在面上相同。角半径全正的情形有满测度。对某条面内有向边 $e$，两份计数为 $L_e^1,L_e^2$，差为 $D_e=L_e^1-L_e^2$。于是
$$
              2C_{ef}(q)=\mathbb E[D_eD_f\mid v,q].
$$

合并每条无向边上的副本，保留总数并给副本编号。仍取[两套方向](dual.md#内点的配对)，$\gamma$ 保留原来的全部方向，$\alpha$ 在第二份反向，故 $\alpha$ 在全部顶点都配平。$\gamma$ 在开侧配平、在面上留下 $2q$。逐点取均匀的 $\alpha$ 入出配对，先只给出其无向接合及 $\gamma$。用 $\mathcal H$ 表示这些资料连同全部可见坐标、总重数和面记录。所有 $\alpha$ 圈 $\ell$ 各先选一参考方向。对每个副本 $a$，记 $\tau_a$ 在参考方向与 $\gamma$ 同向时为一，反之为负一。

令 $\epsilon_\ell$ 为实际的 $\alpha$ 方向相对参考方向的符号，置
$$
       H_\ell=\frac12\sum_{a=ij\in\ell}\tau_a
                      \log\frac{r_i^1r_j^1}{r_i^2 r_j^2},\qquad
       u_{e\ell}=\sum_{\substack{a\in\ell\\ \gamma(a)=e}}\tau_a .
$$
副本 $a$ 的两套方向同向时归第一份，反向时归第二份，故位置 $ij$ 在两种情形下的角权比正是对数内的比值。合并后每条无向边除以总数的阶乘，各点配对分母只看总度数。给定 $\mathcal H$ 后，各 $\epsilon_\ell$ 独立，符号概率正比于 $e^{\epsilon_\ell H_\ell}$，且
$$
           D_e=\sum_\ell u_{e\ell}\epsilon_\ell,\qquad
           d_e^*=\mathbb E[D_e\mid\mathcal H]
                       =\sum_\ell u_{e\ell}\tanh H_\ell .
$$
因此有两个半正定阵
$$
 \boxed{\quad
       2C=C^{(0)}+C^{(1)},\qquad
       C^{(0)}=\mathbb E\!\left[\sum_\ell
                        \frac{u_\ell u_\ell^\top}{\cosh^2 H_\ell}
                                    \,\middle|\,v,q\right],
       \qquad C^{(1)}=\mathbb E[d^*(d^*)^\top\mid v,q] .
       \quad}                                                       \tag{1}
$$
$F$ 只读一份可见坐标时，
$$
             2\operatorname{Cov}(L_e,F\mid v,q)
                   =\mathbb E[(F^1-F^2)d_e^*\mid v,q] .
                                                                    \tag{2}
$$
特别，对于任意开侧窗，此处都没有 $C^{(0)}$ 对应的条件协方差贡献。

## 保留方向方差后切圈

以 $2n_i$ 记总度数，$N_{\ell i}$ 记圈在 $i$ 的接合数。置
$$
          K_{ij}=\sum_\ell
               \frac{N_{\ell i} N_{\ell j}}
                    {(1+n_i)(1+n_j)\cosh^2 H_\ell}.
$$
它是半正定阵，对角至多为一。

取互异的 $2m$ 个面点 $\{i_b,j_b:1\le b\le m\}=E$。用实际内部可见耦合给出的 $\psi$ 和相应的 $J_q(d)=\psi(q+d)\psi(q-d)/\psi(q)^2$。则
$$
    \boxed{\quad
       \mathbb E\!\left[\prod_{b=1}^m K_{i_bj_b}
                                     \,\middle|\,v,q\right]
        \le 2^m\!\!\sum_{\substack{\sigma\in\{\pm1\}^{E}\\
                                               \sum\sigma_x=0}}
                     J_q\left(\sum_{x\in E}\sigma_x\delta_x\right).
       \quad}                                                       \tag{3}
$$
确实先展开左边，在每对所选位置上各标出同一圈的一份接合。每条被选中的圈都有偶数处标记。设一条圈 $\ell$ 被用了 $k\ge1$ 对。取所有副本两个角权的几何平均为底，原来两个方向的和再除以 $\cosh^{2k} H_\ell$，所得因子为
$$
                         2\cosh^{1-2k}H_\ell\le2 .
$$
拆开该圈的各处标记，在每处给两枚同号单位外腿，沿圈交替符号。两种相反的交替选法都有合法的有向段，且所有 $\alpha$ 方向恰好互反，$\gamma$ 不动。即使原来每一份的内部半径都不同，**两个新方向权的乘积仍等于几何平均权的平方**。所以两项之和至少为二倍底权。不动所有可见坐标，实色作用全程不改。各处外腿带来的配对分母比正好是 $1/(1+n_i)$。去掉外腿、重新接合后，恢复所有圈和标记，因此计数按[面点切开](dual.md#在面点切开)给 (3)，其中 $2^m$ 是可放宽的常数。

## 方片上的算子

取三维零场最近邻单位球面，整数 $N\ge3$ 固定，在[偶周期点积磁化率端点](../../continuity/endpoint.md)先取相应的[周期热力学极限](../../continuity/sphere.md)，用[中心计数阵](planeop.md#中心的算子估计)中同一极限次序和 $p$ 的记号。假定 $p<2$。真面记录律为 $P=\psi^2d\lambda$。在主镜面边长 $O(R)$ 的方片 $\mathcal B$ 上取所有有向格边。存在 $\delta>0$，对任意固定 $b\ge1$ 有
$$
          \boxed{\qquad
             \big\|\,\||C^{(0)}_{\mathcal B}|\|_{\rm op}\,
                                 \big\|_{L^b(P)}
                         \lesssim_b R^{1-\delta}.
          \qquad}                                                  \tag{4}
$$
矩阵的绝对值按逐项取，$\delta$ 不依赖 $b$。这里不假设 W。

证明用 (3) 及[多处矩的分离求和](dual.md#有高矩输入时的算子增益)。该处的 (3) 由真实球面图的二荷逐腿界得到，可用任一 $1<\beta<\min(2,3-p)$。取 $a=1/5$、$\epsilon>0$ 充分小。该证明实际上先在 $K$ 上给出
$$
         \left\|\sum_{\substack{i,j\in\mathcal B\\|i-j|\ge R^a}}
                          K_{ij}\right\|_{L^b}
                    \lesssim_b R^{2-\epsilon},
$$
这里同时平均面和两份内部样本及配对。以 $N_*$ 表该片上 $1+n_i$ 的最大值。$N_*$ 在每个固定阶范数中至多为 $C_b\log(2+R)$。确实两份样本在平均后等同于真镜面两侧的角计数，对侧反向即可。原图固定星的次数有一致指数尾。

对首点分别为 $i,j$ 的 $e,f$，给定 $\mathcal H$ 后有 $|u_{e\ell}|\le2N_{\ell i}$，所以 (1) 的方向方差在条件平均以前，其绝对值至多 $4N_*^2 K_{ij}$。近于 $R^a$ 的项每行合计至多 $C R^{2a}N_*^2$，远项的 Hilbert–Schmidt 范数至多
$$
                     C N_*^2\left(\sum_{\rm 远}K_{ij}\right)^{1/2},
$$
因为 $K_{ij}\le1$。用 Hölder 后再作条件 Jensen 即得 (4)。同理，把方向方差中的 $1/\cosh^2 H_\ell$ 换成 $\mathbf1_{\{|H_\ell|\le c\log R\}}$，只要 $c$ 充分小仍有严格幂增益。这不包括不同圈的交叉项。

## 条件交换符号

给定 $\mathcal H$ 中的一切，但每个内部点的两个可见坐标只给无序对。在每点先定一个顺序，记
$$
    V_i^1=\bar V_i+\eta_i w_i,\qquad
    V_i^2=\bar V_i-\eta_i w_i,\qquad
    c_i=\frac12\log\frac{r_i^+}{r_i^-}.
$$
这里 $r_i^\pm$ 是 $\bar V_i\pm w_i$ 对应的半径，$\eta_i=\pm1$。面上 $w_i=0,c_i=0$。圈的参考方向只由已经给出的资料决定。将 $\epsilon_\ell$ 与 $\eta_i$ 同时视为未知后，它们的条件律是无场的 Ising 律，作用为
$$
       2\sum_{ij}J_{ij}(w_i\cdot w_j)\eta_i\eta_j
           +\sum_{i,\ell}
                c_i\Big(\sum_{\substack{a\in\ell\\a\ni i}}\tau_a\Big)
                                                  \eta_i\epsilon_\ell .
                                                                    \tag{5}
$$
第一和取每条内边一次。确实交换前实色作用的两份之和给第一项和常数，角半径的几何平均与交换无关，两方向之比给第二项。无序对在先验下的两个顺序等权。

例如取 $F=\sum_x a_x\cdot V_x$，在 (5) 中以 $\langle\cdot\rangle_{\rm I}$ 记条件均值，精确地
$$
    \operatorname{Cov}(L_e,F\mid v,q)
      =\mathbb E\!\left[\sum_{x,\ell}
                (a_x\cdot w_x)u_{e\ell}
                  \langle\eta_x\epsilon_\ell\rangle_{\rm I}
                                       \,\middle|\,v,q\right].      \tag{6}
$$
(5) 的边强可正可负。若希望只看连通性，给定符号以后，每条强度 $K$ 的边在两端符号乘积等于 $\operatorname{sgn}K$ 时以概率 $1-e^{-2|K|}$ 保留，否则不保留。各边独立。这样给定保留图以后，各连通分支可独立公平地整体反号，由逐边展开 $e^{K\sigma\sigma'}$ 即得。故 (6) 内的两点是带符号的连通概率。只有当读数位置与经过指定面边的圈在同一分支时，才有贡献。尚未从这份条件图取得足以控制 (6) 的估计。
