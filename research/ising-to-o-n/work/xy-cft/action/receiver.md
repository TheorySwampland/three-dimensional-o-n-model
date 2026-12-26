# 小量子块与整个远处的角动量记录

**原格定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$。在远处读出逐格[整数角动量](flow.md)，同时准许远方保留若干完整量子自旋，和全部记录作联合测试。[开迹换向](iterate.md#对全部矩阵元作换向)在每条矩阵副对角线上给一致估计。由此可把远处已测量点的体积因子完全去掉，包括无穷远端，不用压强条件。

## 结论

取有限不交的平面点集 $A,J$，$A$ 非空。取任意第三组 $B$，可以无穷。保留 $A,J$ 的完整量子因子，在 $B$ 作角动量测量，记结果为 $n_B$。令
$$
  m=|A|+|J|,\qquad
  \operatorname{dist}_\infty(A,B\cup J)\ge R\ge 2.
$$
$B$ 与 $J$ 之间不需间隔。$0<\eta<1/2$ 取[严格磁幂](../../large-charge/magneticpower.md)中的指数。对任意 $0<\epsilon<1$，有
$$
 \boxed{\qquad
 \|\rho_{A J n_B}-\rho_A\otimes\rho_{J n_B}\|_1+ I(A:J n_B)
         \le e^{C_\epsilon m}\,R^{-2\eta(1-\epsilon)} .
       \qquad}                                                       \tag{1}
$$
无穷记录按相应概率空间上的经典和量子联合态理解。特别 $m=o(\log R)$ 时仍有幂次小量。若在 $B=B_1\sqcup B_2$ 中先读任意一部，则 $I(A:J n_{B_2}\mid n_{B_1})$ 由 (1) 上盖。要让两个量子端都任意大，(1) 还不够。

## 单个副对角

以下先取有限平面表，可以在其余点另给任意角动量记录 $g$，条件态写为 $\omega_g$，$k_{ij}=\omega_g(z_i\bar z_j)$，$k_{ii}=1$。记
$$
         h_j=\sum_{i\in A} k_{ij},\quad
         H=\sum_{j\in J} h_j,\quad
         t_j=\sum_{l\in J} k_{jl}.
$$
$\rho$ 暂指给定 $g$ 后的联合密度，令 $M=\rho_{A J B}$，$P=\rho_A\otimes\rho_{J B}$。此处尚未在 $B$ 测量。按 $A,J,B$ 的次序排每个指标表。对任意整数位移 $u=(u_A,u_J,0)$，置
$$
               e_u=\sum_v |(M-P)_{v,v+u}|.
$$
则有完全不含 $u$ 各项大小的界
$$
 \boxed{\qquad
 e_u\le
 \begin{cases}
 H,&\displaystyle\sum_{i\in A}u_i\ne0,\\[1mm]
 C\left[H^2+\displaystyle\sum_{j\in B} h_j (h_j+ H t_j)\right],
                         &\displaystyle\sum_{i\in A}u_i=0.
 \end{cases}
      \qquad}                                                      \tag{2}
$$
当全表总和非零，左边为零。上述和可以在给定 $g$ 后先算，不要求这些记录与 $A,J,B$ 留间隙。

### 一次有指定终点组的换向

记 $C(q)=\omega_g(z^q)$，其中 $q$ 是未测物理点上的整数荷表。$C(q)$ 以给定 $g$ 的[上下图](flow.md#同一张图上的和差定向)配分为分母，在未测点合并之后插入，故 $0\le C(q)\le 1$，且 $C(-q)=C(q)$。上界用乘法酉范数即可。

若 $q$ 支在两组不交点 $U,V$ 上，并在 $U$ 的总和正，则
$$
             C(q)\le\sum_{i\in U,j\in V}
                             k_{ij} C(q-\mathbf1_i+\mathbf1_j).      \tag{3}
$$
取 $C(q)$ 和 $C(0)$ 两份物理图，给定的背景相同。按[和差定向](../../switch/identity.md)在差方向除 $U,V$ 外处处均匀配对，特别包括已经指定角动量的上下两个点，因为两图在此散度相同。$U,V$ 处完全不配对。记从 $U$ 到 $V$ 的开迹数为 $p$，反向数为 $p'$，则 $p-p'\ge1$。在 $p$ 条中等概率选一条反向。给定其两端及输出，可能的原像至多 $p'+1\le p$，权 $1/p$ 足够。求和得到 (3)。采用相反的荷约定时将 $q$ 反号即可。这一步无需按 $|q_i|$ 拆出所有带号的标签。

在 $\sum_A u_i=\sum_J u_j=0$ 时，对 $i\in A,j\in B\cup J$ 及 $\sigma=\pm1$ 有
$$
   C(u+\sigma(\mathbf1_i-\mathbf1_j))
      \le
         \begin{cases}
             H,& j\in J,\\
             h_j+H t_j,& j\in B.
         \end{cases}                                                 \tag{4}
$$
第一种用 (3) 于 $A,J$。第二种先在 $j$ 和 $A\cup J$ 之间用 (3)，涉及 $A$ 的项只付 $h_j$。若另一端在 $J$，则余下的荷表在 $j$ 处消失，且 $A$ 内的总和不变。再对 $A,J$ 用一次 (3) 即得。

### 比较两张表

若 $u$ 在 $A$ 的总和非零，则 $P$ 在该副对角为零，$e_u=C(u)$，一次 (3) 即得第一行。余下取 $u$ 在两端分别中性。

用[全部矩阵元的换向](iterate.md#对全部矩阵元作换向)，第一张图上、下标 $v,v+u$，第二张上、下标 $x,x$ 并对 $x$ 求和。没有跨越 $A$ 和 $B\cup J$ 的开迹时，交换 $A$ 的读数给一份 $P$ 的子表，且反向也成立。故 $e_u$ 由两侧各自跨片事件的质量之和控制。对两侧都按无向编号选第一条跨片迹反向。指定 $i,j$、端点在上或下及方向后，放开选取限制。

* $M$ 侧对 $v,x$ 求和，得到 $k_{ij} C(u+\sigma(\mathbf1_i-\mathbf1_j))$。
* $P$ 侧在换向前，第一图保留 $J,B$ 上的位移，第二图保留 $A$ 上的位移。两图的另一些标号虽已交换，仍各自独立求和。换向后得到
$$
       C(u_J+\sigma(\mathbf1_i-\mathbf1_j))
         C(u_A-\sigma(\mathbf1_i-\mathbf1_j)).
$$
这里 $u_A,u_J$ 都在本组以外补零。第二份只在 $A$ 和单点 $j$ 之间用 (3)，上界为 $h_j$。

每对 $i,j$ 的端点选择至多八种。再对 $i$ 求和时，第二种表的第一份单独使用 (4) 会多付 $|A|$。为去掉该因子，对第一份先在 $i$ 和 $J\cup\{j\}$ 之间用 (3)，到 $j$ 的项上界为 $k_{ij}$，到 $l\in J\setminus\{j\}$ 的项上界为 $k_{il}$ 乘 $C(u_J+\sigma(\mathbf1_l-\mathbf1_j))$。在 $j\in B$ 时，最后一项再按 $j$ 与 $J$ 分组，给 $t_j$。于是对 $i$ 求和后，$j\in B$ 至多为 $h_j+H t_j$，$j\in J$ 至多为 $H$。合并两种表即得 (2)。

## 从副对角到联合量子读数

先不用额外记录 $g$，此时 $k_{ij}=G(i,j)$。按严格磁幂和二维格点求和，
$$
     H\le C m^2 R^{-1-\eta},\qquad
     \sum_{j\in B} h_j^2\le C m^2 R^{-2\eta},\qquad
     \sum_{j\in B} t_j^2\le C m^2 .
$$
代入 (2) 给 $e_u\le C(1+m)^5 R^{-2\eta}$。

另有
$$
                        e_u\le 2e^{C m-c\|u\|_1}.                    \tag{5}
$$
事实上在 $A\cup J$ 取角动量表 $n$，对真空及两边缘的积均有
$\mathbb E e^{\|n\|_1}\le e^{Cm}$。在对角配分里，$\|n\|_1$ 不超过上半图中所有与这些点相接的边的总重数之两倍。把相应边强乘 $e^2$，余下只是铁磁配分的比，直接在真实角度上逐边比较得 $e^{Cm}$。对正矩阵 $Q=M,P$，用
$|Q_{v,v+u}|\le\sqrt{Q_{v,v}Q_{v+u,v+u}}$
及 $\|u\|_1\le\|v_{AJ}\|_1+\|(v+u)_{AJ}\|_1$ 后作 Cauchy 即得 (5)。

在 $B$ 测量角动量等于只保留这里的各条副对角。每条是对角矩阵乘一份平移酉，故迹范数恰为 $e_u$。用 (5) 的任意小正幂与前述统一界插值，得
$$
  \sum_u e_u\le e^{C_\tau m}R^{-2\eta(1-\tau)},\qquad 0<\tau<1.         \tag{6}
$$
所有副对角重合成矩阵时按迹范数绝对收敛。

## 信息

在每个 $B$ 记录上，取 $A,J$ 条件联合态 $\sigma$ 和比较态 $\theta=\rho_A\otimes \rho^b_J$。两个待比较的经典和量子态具有同一份 $B$ 记录概率。按熵分解，
$$
             I(A:J n_B)=\mathbb E_b[S(\theta)-S(\sigma)] .
$$
任一态的本征值平方根和不超过角动量对角概率的平方根和，由平方根的凹性。平均后再用凹性及上面的 $\mathbb E e^{\|n\|_1}$，得到
$$
  \mathbb E_b\big[\operatorname{Tr}\sqrt\sigma+
                   \operatorname{Tr}\sqrt\theta\big]\le e^{Cm}.
$$
例如对平均对角表 $q(n)$，按 $e^{\|n\|_1}$ 加权作 Cauchy 即可。由[本征值的 Hölder 估计](open.md#熵与无限体积)，任一 $0<\tau<1$ 有
$$
   |S(\theta)-S(\sigma)|
    \le C_\tau\big[\operatorname{Tr}\sqrt\sigma+
                   \operatorname{Tr}\sqrt\theta\big]^\tau
                           \|\theta-\sigma\|_1^{1-\tau}.
$$
因此取平均，按 (6) 并取 $(1-\tau)^2\ge1-\epsilon$，即得 (1)。

有限表用[平面穷竭](flow.md#真平面)传至真自由态。$B$ 无穷时，联合的条件密度矩阵沿记录增加按鞅定理收敛，有限秩近似及迹一给出几乎处处的迹范数收敛。再用相对熵下半连续性即可。由于 (6) 计费的只是 $A,J$ 的量子位移，整个证明不需对 $B$ 的角动量尾或记录个数取上界。
