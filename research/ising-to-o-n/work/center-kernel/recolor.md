# 单轴平方律的两个反向回路核

[单轴绝对值的重叠](../ising-ii/overlap.md)把一般 $N$ 的一个问题归到一份对参考单轴律绝对连续的概率。以下从[隐色路径](../continuity/magnitude.md#参考态的隐色路径)得到其密度必须满足的调和方程。去掉隐色中的一条回路，把失去的长度平方加到可见坐标。这个核的反向操作恰好只用可见坐标的条件 Ising 图。

## 一　假设与记号

三维零场最近邻单位球面铁磁，固定 $N\ge3,\ \beta>0$，假设 $m_*=0$，记唯一平移不变 Gibbs 态为 $\pi$。令
$$
     d=N-1,\quad X_i=s_i^1,\quad r_i=X_i^2,\quad u_i=1-r_i,\quad
     s_i=(\sqrt{r_i}\,\varepsilon_i,\sqrt{u_i}\,\omega_i)
$$
其中 $\varepsilon_i\in\{-1,1\}$，$\omega_i\in S^{d-1}$。$r_i$ 均落在开区间，忽略零集。另给一份内部正交不变 Gibbs 态 $\tau$。记 $P,T$ 为 $\pi,\tau$ 的全格 $r$ 律，假定 $T\ll P$，写 $D=dT/dP$。

在 $P$ 典型阵列上，给定 $r$ 后，符号 $\varepsilon$ 的耦合为 $\beta\sqrt{r_i r_j}$，对应 Ising 条件律唯一，记为 $\sigma_r$。这是[一维块的平稳替换](../ising-ii/quartet.md#一维块也可只取绝对值)。给定 $\omega$ 后仍用同一个符号核，故对 $\lambda=\pi,\tau$，给定 $r$ 的联合律都是
$$
                           \sigma_r\otimes\nu_r^\lambda .
$$
其中方向律 $\nu_r^\lambda$ 只在各自典型 $r$ 上要求定义，满足耦合 $\beta\sqrt{u_i u_j}$ 的球面 Gibbs 核。内部正交不变性及 $T\ll P$ 对每个基轴都给相同的符号唯一性。给定全部逐坐标绝对值后，各色符号因此独立，均取零场 Ising 的自由极限。这里的唯一性只用在未改动图上；有限组边削弱后，相应符号条件律可按有限权重更新，仍是自由极限。于是 $\nu_r^\lambda$ 在任意这样的削弱下，所有坐标单项式的未归一均值都非负。

给定单轴方向的[绝对连续部分](../ising-ii/overlap.md#绝对连续部分的对称性)非零时，按该部分限制并归一的旋转平均态满足上述假设。另一种应用是直接取一份内部不变的零场可逼近态，其单轴平方律对 $P$ 绝对连续。若能证明该密度恒为一，则由[单轴判据](../continuity/magnitude.md#一个共同的方向)可得 $\tau=\pi$。下文给出必要方程，未得到其一般唯一性。

## 二　两种削弱

给定方向数 $a$，在当前半径平方阵列 $v$ 上，把某个有限集合内的 $v$ 减为 $v'\le v$，其余不动。对相应方向概率 $\kappa$，记
$$
 \mathcal Z_\kappa(v',v)=
       \mathbb E_\kappa\exp\!\left[
            \sum_{jk}\beta(\sqrt{v'_j v'_k}-\sqrt{v_j v_k})\,
                                         \zeta_j\cdot\zeta_k\right],
$$
其中 $\zeta_i\in S^{a-1}$。$a=1$ 时点积就是两个符号的乘积。也允许有限组坐标变大，公式不变。记 $p_\lambda(v\mid r_{F^c})$ 为 $F$ 内单轴平方的条件密度，关于 Lebesgue 测度。由 Gibbs 更新后把内部方向积分掉，得严格正的连续版本，且在 $r_F$ 的内紧集光滑。若 $r'=r+t$，其中 $t$ 只在 $F$ 非零，$u'=u-t$，则
$$
 \frac{p_\lambda(r'_F\mid r_{F^c})}{p_\lambda(r_F\mid r_{F^c})}
    =\prod_{j\in F}\left(\frac{r'_j}{r_j}\right)^{-1/2}
                   \left(\frac{u'_j}{u_j}\right)^{d/2-1}
        \mathcal Z_{\sigma_r}(r',r)\,
        \mathcal Z_{\nu_r^\lambda}(u',u).                             \tag{1}
$$
确实先给定 $F$ 外部的全部自旋，再按给定 $r_{F^c}$ 后的外部律积分。外自旋所带有限区配分分母不随 $r_F$ 改变，故对两位置取比，只须在给定 $r$ 的方向律下插入边指数变化。先验给出两个幂，而符号与方向条件独立给出两个因子。这一计算还表明相应的条件核按同一指数变化重加权。特别
$\mathcal Z_{\sigma_r}(r',r)\mathcal Z_{\sigma_{r'}}(r,r')=1$
在上述条件核版本上成立。

因两份律的可见符号核相同，(1) 给出
$$
 D(r)\,\mathcal Z_{\nu_r^\tau}(u',u)
             =D(r')\,\mathcal Z_{\nu_r^\pi}(u',u) .                   \tag{2}
$$
在 $P$ 几乎处处的 $r$ 上，对任一预选有限集合内 Lebesgue 几乎处处的改动都成立。若 $D=0$，左侧取零，因为给定外部的正密度表明此时右侧也几乎处处为零。事实上 $D>0$ 在 $P$ 下概率一：这一事件由同一性状属于 $r$ 的尾域，$P$ 尾平凡且 $PD=1$。

## 三　只留一个闭路

取任一有限闭步行
$$
    \gamma=(i=i_0,i_1,\ldots,i_l=i),\qquad
    n_j=\#\{k:0\le k\le l,\ i_k=j\},\quad
    F_\gamma=\{j:n_j>0\}.
$$
允许 $l=0$，也允许多次访问起点。对只在 $F_\gamma$ 内各点严格正的增量表 $t$，写
$$
      dw_\gamma(t)=\beta^l
        \prod_{j\in F_\gamma}
                    \frac{t_j^{n_j-1}\,dt_j}{2^{n_j}(n_j-1)!}.
$$
记号 $0<t<v$ 仅限制 $F_\gamma$ 中的坐标。定义
$$
 \begin{aligned}
 A_i^\lambda(r,dr')&=
   \sum_{\gamma:i\to i}
       \int_{0<t<u} d\,
       \prod_{j\in F_\gamma}\left(\frac{u_j-t_j}{u_j}\right)^{d/2-1}
         \mathcal Z_{\nu_r^\lambda}(u-t,u)
                        \delta_{r+t}(dr')\,dw_\gamma(t),\\
 B_i(r,dr')&=
   \sum_{\gamma:i\to i}
       \int_{0<t<r}
       \prod_{j\in F_\gamma}\left(\frac{r_j-t_j}{r_j}\right)^{-1/2}
         \mathcal Z_{\sigma_r}(r-t,r)
                        \delta_{r-t}(dr')\,dw_\gamma(t).
 \end{aligned}                                                        \tag{3}
$$
第一式积分内单独的 $d$ 是分量数。下文 $A_i=A_i^\pi$。

说明 (3) 的幂次。取 $a$ 维方向核 $\kappa$，在点 $i$ 从
$v_i\sum_{b=1}^a(\zeta_i^b)^2=v_i$ 开始使用[逐步积分 (3)](../continuity/return.md#带标号的球面积分)。一枚活动标号从 $i$ 走到 $i$，在最后一次访问和另一枚标号配对。每次访问点 $j$ 时取一个参数 $p_{j,k}$，把现有半径乘以它。原始半径因子乘上起始的 $v_i$ 正好给 $\prod_j v_j^{n_j}$。在点 $j$ 的第 $k$ 次访问，参数 $p_{j,k}$ 的总幂次为
$$
                         a-1+2(n_j-k).
$$
中途访问起点时多一枚待配标号，但后面还未使用的相接半边相应少一条，故仍是这个数。令 $q=\prod_{k=1}^{n_j}p_{j,k}^2$，则各次幂权乘积推到 $q$ 后为
$$
           \frac{q^{a/2-1}(1-q)^{n_j-1}}{2^{n_j}(n_j-1)!}\,dq .
$$
例如对任一非负整数 $m$ 检验 $q^m$，两边积分都是
$2^{-n_j}\prod_{k=0}^{n_j-1}(a/2+m+k)^{-1}$。将 $t_j=v_j(1-q)$ 代入，消去 $v_j^{n_j}$，再乘颜色数 $a$ 及剩余配分比，即得 (3)。这也解释为什么 $n_j$ 计入末点。

## 四　反向恒等式与调和性

记 $P(dr) A_i(r,dr')$ 为先按 $P$ 取 $r$、再用未归一核的联合测度。有
$$
 \boxed{\begin{aligned}
      P(dr) A_i(r,dr')&=d\,P(dr')B_i(r',dr),\\
      T(dr) A_i^\tau(r,dr')&=d\,T(dr')B_i(r',dr),\\
      A_i1&=1-r_i,\qquad B_i1=r_i,\qquad A_i^\tau 1=1-r_i,\\
      A_iD&=(1-r_i)D .
 \end{aligned}}                                                       \tag{4}
$$
前两式逐条闭路成立。确实先对 $F_\gamma$ 外的坐标取条件，代入 (1)，用可见符号两次反向重权的乘积为一见
$$
 \begin{aligned}
 &p_\lambda(r_F\mid r_{F^c})
   \prod_{j\in F}(u'_j/u_j)^{d/2-1}\mathcal Z_{\nu_r^\lambda}(u',u)\\
 &\qquad=p_\lambda(r'_F\mid r_{F^c})
      \prod_{j\in F}(r_j/r'_j)^{-1/2}\mathcal Z_{\sigma_{r'}}(r,r'),
       \qquad F=F_\gamma .
 \end{aligned}
$$
$w_\gamma(t)$ 两边一样，$r'=r+t$ 的平移保持体积，得到反向恒等式。

由有限步的非负余项，$A_i^\lambda1\le u_i$，$B_i1\le r_i$。后者为等号，因为在 $P$ 典型的阵列上，零场 Ising 自由态与正边界态相同，故其 FK 图没有无限簇。在固定阵列上对 Ising 自由盒使用[参考态的完成证明](../continuity/return.md#参考态的质量无损)，带两枚同色同点标号不改变符号权，沿正重数边的路只能在起始点的 FK 簇中，有限盒中的边重数均有统一一阶矩上界。固定盒先取极限，再放大盒并放开步数，得到无质量逃逸。也可直接在全格自由态的电流表示中使用同一簇包含关系。由于 $T\ll P$，相同结论对 $T$ 成立。

两份律各自有 $\mathbb E r_i=1/N$。故由前两式，每个 $A_i^\lambda$ 行和的平均值已经是 $d/N$，等于 $u_i$ 的平均值，行和上界几乎处处取等。最后 (2) 逐条给
$$
              D(r) A_i^\tau(r,dr')=D(r')A_i(r,dr').
$$
取行和即得最后一式。所有涉及 $P$ 零集的等式在用 $A_i$ 改动有限个坐标以后仍可使用，这是反向式的直接结果。

## 五　仅由一个符号系统给出的方程

在任何有界可测实函数 $g$ 上，(4) 等价地给
$$
       \int(1-r_i)g(r)\,dT(r)=d\int B_i g(r)\,dT(r).                   \tag{5}
$$
右侧只用可见的 Ising 核。更准确地，已知 $P$ 的前两种核及其反向式时，若 $\widetilde T\ll P$，则 $\widetilde T$ 对所有 $g,i$ 满足 (5) 当且仅当其密度对全部 $A_i/(1-r_i)$ 调和。若 $g$ 递增，(5) 给出如下带有非负增量的等式：
$$
       N\operatorname{Cov}_T(r_i,g)
          =d\,\int T(dr)\int B_i(r,dr')\,[g(r)-g(r')]\ge0 .
                                                                         \tag{6}
$$
同样对 $P$ 成立。这只涉及一个线性坐标与一般递增读数，未断言任意两项递增读数的正关联。

例如对 $0<t<1$，由 (4) 及 Jensen，
$$
       A_i(D^t)\le(1-r_i)D^t,\qquad
       \int(N r_i-1)D^t\,dP\le0.                                      \tag{7}
$$
若左侧每个位置的积分都为零，则第一式在每个位置均几乎处处取等。严格凹性迫使 $D$ 在每个核的一次变更前后相同。零步闭路在 $r'_i\in(r_i,1)$ 上有严格正密度，其它点不动，所以 $D$ 对每个单点的改变都不敏感。给定任意有限集合外的坐标后，集合内律与乘积先验等价，逐点合并即得 $D$ 尾可测。于是 $D=1$。对一般有界凸或凹变换也可相应应用 Jensen。即使密度本身具有全部单点期望 $1/N$，也还没有证明它的凹幂归一后仍有这项性质。
