# 任意分量与任意长度的无迹二次词都可按无自环的积和式控制

**研究推导，待复核。** 对固定有限 $N\ge3$，用[同一纵轴的不同横向零向量](../insert/phase.md#同一纵轴和多种横向零向量)和[积和式的容量下界](../discovery/charge.md#取出每个变量的一次系数)。以下允许奇圈，不需两块振幅的格条件。

## 有限图

取任一零场铁磁单位球面图。给定 $k$ 枚中心 $x_i$，允许位置重合。$T_i$ 是实对称无迹矩阵，算子范数至多一。用 $z=s^1+\mathrm i s^2$，构造按**中心编号**删去对角的非负矩阵
$$
         B_{ij}=\mathbf1_{i\ne j}\,\mathbb E[z_{x_i}\bar z_{x_j}].
$$
则
$$
     \boxed{\qquad
         \left|\mathbb E\prod_{i=1}^k
                    (s_{x_i}^{\mathsf T} T_i s_{x_i})\right|
                     \le C_N^k\operatorname{per} B .
            \qquad}                                                 \tag{1}
$$
这里 $\operatorname{per}$ 为对全部置换的积和，因对角为零只计无不动点的置换。$C_N$ 不依赖图、温度或次数。在固定 $k$ 时允许任意有限图局部极限。

### 先统一所有二次型

记 $D=e_1 e_1^{\mathsf T}-I/N$。在[实色配对 (6)](../../os/vector/cluster.md#振幅单调差与正链权)中，每个配对有一个与外腿色无关的非负系数。此性质来自各点球面矩的正配对展开，适用于任意 $N$。连上每枚张量的两腿后，每个圈给出沿路各张量乘积的迹，单枚圈的迹为零。长度 $l\ge2$ 时迹的模至多 $N$，而
$$
        \operatorname{tr}(D^l)
         =\left(\frac{N-1}N\right)^l
                     \left(1+\frac{(-1)^l}{(N-1)^{l-1}}\right)
                    \ge\tfrac34\left(\frac{N-1}N\right)^l .
$$
因此只需估计全部取 $D$ 的词，代价至多 $C_N^k$。这一步保留了三枚及更长的奇圈。

### 每个中心各取一种零向量

写 $s=(X,V)$，$V$ 有 $N-1$ 根轴。对其单位向量 $u$ 记 $Z_u=X+\mathrm i u\cdot V$。$u$ 在横向球面上均匀时，
$$
          s^{\mathsf T}D s=\frac{N-1}{N}\mathbb E_u Z_u^2 .
$$
将各中心的方向独立平均。因此只需对任意一表方向 $u_i$，上控 $\mathbb E\prod Z_{u_i}(x_i)^2$。简记 $Z_i=Z_{u_i}(x_i)$。任意重数的 $Z_i$ 的乘积矩均为实非负，因为两腿方向的双线性内积是 $1-u_i\cdot u_j\ge0$。且 $0\le\mathbb E Z_i Z_j\le B_{ij}$，同一编号的二次矩正好为零。

对任意 $r_i>0$，$M(t)=\mathbb E\exp(t\sum_i r_i Z_i)$ 为偶整函数，有限图上阶至多一，$M(0)=1$。它在开右半平面无零点。确实在每个格点先加任意小的正纵向场，利用[球面锥管 (1)](../../continuity/cone-source.md#实铁磁图)，再用 Hurwitz 撤去该场。于是所有零点都在虚轴，按正负配对的 Hadamard 乘积给
$$
             M(1)\le\exp\left(\tfrac12 M''(0)\right)
                              \le \exp\left(\tfrac12 r^\mathsf T B r\right).
$$
右边的二阶系数不含自环。左侧仅保留每个编号恰两次的项，得
$$
         \mathbb E\prod Z_i^2
                 \le 2^k\exp\left(\tfrac12 r^\mathsf T B r\right)
                                                   \prod_i r_i^{-2}.
                                                                    \tag{2}
$$

### 两次同号给对称缩放

先以 $B+\epsilon\mathbf1\mathbf1^{\mathsf T}$ 替代 (2) 右侧的 $B$，暂记为 $A$。取 $t_i=\log r_i$，令
$$
                  \tfrac12 r^\mathsf T A r-\sum_i t_i
$$
达到最小。正对角保证存在，因各项至少由 $\sum_i (\epsilon e^{2t_i}/2-t_i)$ 下控。于是 $r_i(Ar)_i=1$，所以 $r^\mathsf T A r=k$ 且 $\operatorname{diag}(r)A\operatorname{diag}(r)$ 双随机。其积和式至少 $k!/k^k$。也可由[一次系数下界](../discovery/charge.md#取出每个变量的一次系数)直接得到，双随机阵各行线性式乘积的容量为一，由加权几何平均即可。因此
$$
          \prod_i r_i^{-2}\le \frac{k^k}{k!}\operatorname{per} A .
$$
送 $\epsilon\downarrow0$，(2) 的界至多 $2^k e^{k/2}e^k\operatorname{per}B$。这就给 (1)。只在上界取正对角逼近，原词中并未增加自配对。

## 确定点表

取三维最近邻在偶周期磁化率端点的同温度周期极限。取 $L$ 个不同位置的表 $S$，置
$$
       W_{uv}=\frac{\mathbf1_{u\ne v}}{1+|u-v|_\infty},\qquad
                           a=\|W\|_{\rm HS}.
$$
每处给出任意上述无迹二次型 $q_u$。由[磁二点上界](../../continuity/prediction.md#逐点的尺度比较)，每条边代价至多 $C W_{uv}$。对任意 $1\le k\le L$，
$$
     \boxed{\qquad
       \sum_{E\subset S,\ |E|=k}
             \left|\mathbb E\prod_{u\in E}q_u\right|
                                      \le (C_N a)^k .
             \qquad}                                                \tag{3}
$$
确实将位置改为有序表除以 $k!$，每个固定置换先放宽不同位置的限制，再逐圈求和。长 $l\ge2$ 的圈费用至多 $\operatorname{tr}W^l\le a^l$，置换数至多 $k!$。若表的点间距至少 $m$，每行平方和由堆积至多 $C L^{1/3}/m^2$，故 $a\lesssim L^{2/3}/m$。

(3) 还允许每处用两份独立原图的和或差 $U_u,V_u$。先展开，对固定 $k_1+k_2=k$，放宽两份所用集合不能重合的限制，再分别求和，$k+1$ 种可能只改变指数常数。即使每处选择和或差的规则随整份位置表改变，先取展开系数的绝对值仍给同一估计。
