# 按支集读出高于一次的球谐，截断每个点的整行费用

**研究推导，待复核。** 直接用[去第一步](sparseharmonic.md#任意阶数去第一步)、[右半平面上的源微分](../sign/wedge.md#一条右半平面曲线)与三维[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)。保留 $N\ge2$、有限零场铁磁球面图及局部上界。

## 一个支集的截断

$E$ 为不同位置组成的非空集合，$m=|E|$。取真自旋联合密度 $f_E$ 相对独立均匀球面。记
$$
        H_E=\left\|\left(\bigotimes_{i\in E}P_{\ge2}^{(i)}\right)f_E
                                                             \right\|_2 ,
       \qquad b_i(E)=\sum_{j\in E\setminus\{i\}}G_{ij},
$$
其中 $P_{\ge2}$ 在单球面去掉常数和一次谐波。则
$$
 \boxed{\qquad
           H_E\le C^m\prod_{i\in E}\min\{1,b_i(E)\}.
         \qquad}                                                    \tag{1}
$$
此处允许整张表的非对角二点阵有任意大的范数。对任意独立单点报告，若其每一中心化测试的条件均值都与一次谐波正交，则该表密度中**恰有**支集 $E$ 的部分有二阶范数至多 $H_E$。确实从独立球面到独立报告的密度映射是条件平均的张量积，它逐点保常数、把一次谐波送到零，并逐点为二阶压缩。

设 $z_i=(1,\mathrm i u_i)$ 为各点选取的零向量，$c_{ij}=z_i\cdot z_j$，$Z_i(s)=z_i\cdot s$。按[去第一步 (3)](sparseharmonic.md#任意阶数去第一步)考虑
$$
     H_i=\sum_j J_{ij} Z_i(s_j),\qquad
                  M(t)=\mu\exp\Big(\sum_{i\in E} t_i H_i\Big).
$$
此处 $H_i$ 是线性源。任意实非负 $t$ 有
$$
         0\le\partial_i\log M(t)
                   \le\sum_{j\in E}t_j\mu[H_i H_j]
                   \le C\sum_{j\in E\setminus\{i\}}t_j G_{ij}.       \tag{2}
$$
首个不等式由系数非负。为证第二个，$z\mapsto\partial_i\log M(z t)$ 在右半平面全纯且实部非负。在所有格点加小的正纵向场后，给 $H_i$ 另加实部为正的系数仍满足[球面锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。沿这个系数取稳定逼近多项式在零处的对数导数，实部非负，因为全部根在闭左半平面。先撤逼近再撤小场，Hurwitz 用实 $z>0$ 处 $M(zt)\ge1$。于是该曲线在正轴上实非负，除以 $z$ 后不增，由 Schwarz–Pick 的微分式即可。零点处一阶系数正是 (2) 的中项。末步用 $\mu[H_iH_j]=c_{ij}(JGJ)_{ij}/N$ 和邻点移动。

取 $L$ 为只读局部参数和 $N$ 的固定大常数。令
$$
                       r_i=L/\sqrt{\min(1,b_i(E))}.
$$
行全零的点可用 $r_i\uparrow\infty$。先把 $b_i(E)\ge1$ 的各点设成 $L$，其余点设成零，则 $M$ 的对数至多 $C Lm$，直接取线性源绝对值。再沿直线同时加到其余各点的 $r_i$。据 (2)，增量的上界只须计至少一端满足 $b_i(E)<1$ 的 $G_{ij}r_i r_j$。两端都小用 $2r_i r_j\le r_i^2+r_j^2$，一端小时在小端支付 $r_i L b_i(E)$，合计至多 $C L^2m$。去第一步的另一因子 $\exp(\sum_{i<j}J_{ij}c_{ij}r_i r_j)$ 也有此界，小端仍用 $J_{ij}\le C G_{ij}$，大端之间用局部总强度上界。

因此对每点次数 $l_i\ge2$ 的实归一基函数 $h_i$，沿用去第一步的张量比较及系数提取，
$$
             |\mu\prod_i h_i(s_i)|
                   \le e^{C_L m}\prod_i (C/r_i)^{l_i}.
$$
选 $L$ 大到吸收各阶维数，逐点对 $l_i\ge2$ 求和便得 (1)。保留 $M$ 在大端的原始值避免对那一部分也用二次型上界。

## 随机排序

现取三维最近邻的零磁化平移不变参考态，或在固定有限点集上已具同一逐点上界的偶周期。$S$ 为任意 $n$ 个格点，$1\le m\le n$。有
$$
 \boxed{\qquad
          \sum_{E\subset S,\ |E|=m} H_E^2
                    \le \left[C\left(\sqrt{n/m}+m n^{1/3}\right)\right]^m .
         \qquad}                                                    \tag{3}
$$
只用 $G_{ij}\le C/(1+|i-j|_\infty)$。给定 $E$ 作均匀随机排序，令 $X_i$ 为 $i$ 到它前面各点的 $G_{ij}$ 之和，$Y_i$ 为相应最大值，无前点则均为零。置
$$
                b=\max\big\{(m/n)^{1/4},\ m n^{-1/3}\big\}.
$$
有
$$
       \prod_{i\in E}(b_i(E)/b)^2
           \le E_{\rm 排序}\prod_{i\in E}
                       [1+(C Y_i/b)^4+(C X_i/b)^{8/3}].            \tag{4}
$$
按 Jensen，只要证每点右边括号对数的期望至少为 $2\log(b_i(E)/b)$。若某一项 $G_{ij}\ge b_i(E)/512$，该项以一半概率在前面，用 $Y_i$ 即可。否则给每点独立均匀时刻作排序，给定 $i$ 时刻 $t\ge1/8$，$X_i$ 条件均值为 $t b_i(E)$，条件方差至多 $t b_i(E)^2/512$。所以 $X_i\ge b_i(E)/16$ 至少有 $3/4$ 的无条件概率，用指数 $8/3$ 足够。零行时直接成立。

固定一段已排好的位置表 $D$，$|D|<m$。对下一点 $i$ 的所有选取，
$$
       \sum_i Y_i^4\le\sum_{j\in D}\sum_i G_{ij}^4\le C m,\qquad
       \sum_i X_i^{8/3}\le C m^{8/3} n^{1/9}.
$$
后一项用 Minkowski 及每列的 $8/3$ 次幂在 $n$ 点求和至多 $C n^{1/9}$。故 (4) 右边的单个因子对下一点求和至多 $Cn$。对所有有序表从末项往前积，再除以 $m!$，得
$$
         \sum_{|E|=m}\prod_{i\in E} b_i(E)^2
                     \le (Cn b^2)^m/m! .
$$
结合 (1) 即为 (3)。近邻点对只付 $\sqrt{n/m}$ 一项，许多远点共同起作用时才用后一项。
