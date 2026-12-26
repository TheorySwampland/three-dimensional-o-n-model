# 擦去的真键与完全避开骨架的圈

研究推导，待复核。有限零场铁磁图，全部整数 $N\ge2$，$\alpha=N/2$。沿用[两条路的联合权](avoid.md)及[依次擦圈](../inequality/erase.md)。用 $G_{pq}/\Gamma$ 选有序端点 $p,q$，再取真实配对开迹，从 $p$ 向 $q$ 依次擦圈，保留的自避路记为 $P$，点集 $D=V(P)$。对每条无向真键 $e=ij$ 记
$$
       m_e=\mathbb E[\text{完整路经过 }e\text{ 的步数}],\qquad
       l_e=\Pr(e\in P).
$$
记 $m=\sum_e m_e,\ l=\sum_e l_e$。这里 $l$ 只计边，$m$ 含每次回访，不再用 $m$ 表示活动分量数。

## 两个读数

有
$$
 \boxed{\quad
    m_e=\frac{N J_e}{4\Gamma} n_{ij},\qquad
    l_e=\frac{2J_e}{N\Gamma}\sum_{p,q}L_{ip;jq}.
           \quad}                                                   \tag{1}
$$
若 $J_e\ge b>0$，两端的度数和入射强度和有固定上界，则存在只依赖这些界和 $N$ 的 $c>0$，使
$$
       \boxed{\quad l_e\le(1-c)m_e,\qquad
        \frac c8 n_{ij}\le
          \mathcal A_{ij}[\eta\text{ 碰到 }\sigma\text{ 的擦圈路}]
                            \le\frac18 n_{ij}.\quad}                \tag{2}
$$
最后一式用[正交标签](access.md)中的 $m=N$ 情形。这里标记的 $e$ 不必是磁路端点的邻边。

第一式在完整路的一步 $i\to j$ 切开，所得两段分别用 $X,Y$ 两根轴，给 $J_e\langle X_i X_p Y_jY_q\rangle$。这是可逆操作，选择一步的因子抵消原边阶乘的变化。两个方向相等，点积归一另乘 $N$，再用[四阶的第二个缩并](access.md#从矩阵到边数和行数)，得到 $m_e$。第二式在自避路上作同一切开，剩下两条不交路，保留两者并集的 $W$，一步权 $J_e/N$，得到 $l_e$。

证明严格界时，先按所有已标记的 $e$ 步取样。记 $d_i,d_j$ 为原图两端的配对次数，包括标签。紧接这一标记步，插入沿 $e$ 返回并再次往前的两步，原标记不动。若标记到达时已经擦去这一条步，它必不在最后保留的路中。否则所插入的第一步会立即擦掉它。由标记和方向可唯一删去接下来的两步，恢复原配对。分配两枚新的副本号并抵消阶乘后，新旧质量比是
$$
                    \frac{J_e^2}{(N+2d_i)(N+2d_j)} .
$$
在原标记律下 $d_i+d_j$ 的均值有一致上界。事实上切开后，边数表服从 $n_{ij}$ 的展开权，取任一 $p,q$ 只涉及四枚复角标签，切开的一步另付固定常数。按[有限荷下的局部度数](../disorder/charge.md#有限荷下的局部度数)所用的[固定余荷占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)，给定前两轴半径后把这两点的入射强度放大固定倍数，圆周带荷配分至多放大固定倍数。余块没有标签，点积有界即可，$N=2$ 时没有余块。这里 $p,q$ 可以在不同位置或与 $i,j$ 重合，总角荷绝对值有同一上界。故上式平均有一致严格正下界，证得第一项 (2)。第二项用[没有预先指定触点的式 (3)](avoid.md#真实温度的等式)。

## 给定骨架后的独立抽圈

给任意点集 $D$，在普通无源配对闭圈律上乘
$$
     \frac1{W(D)}(1+1/\alpha)^{b_D}
                         \prod_{i\in D}\frac{\alpha}{\alpha+d_i},
$$
其中 $b_D$ 为碰到 $D$ 的圈数，$d_i$ 为该图在 $i$ 的配对次数。这是概率律，见[末次积分的实维数 (2)](../inequality/duration.md#末次积分的实维数)。称其为 $D$ 上的升维律，记 $E_e(D)$ 为它里面**完全避开 $D$** 的圈在 $e$ 上的平均总步数，$E(D)=\sum_e E_e(D)$。特别 $E_e(\varnothing)=J_e G_{ij}$。

给定已留下的 $P$，用该升维律取圈。每个碰到 $D$ 的圈独立以概率 $1/(\alpha+1)$ 选中，不选择其余圈。则
$$
 \boxed{\quad
    \big(\text{完整路在 }e\text{ 上被擦去的步数}\big)_e
         \ \stackrel{\rm law}{=}\
      \big(\text{所选圈在 }e\text{ 上的步数和}\big)_e .
          \quad}                                                    \tag{3}
$$
这是给定 $P$ 的全部真键的联合律，未给定具体的擦除次序或原闭圈。把所选圈的条件平均步数记为 $b_e(D)$，并记 $b(D)=\sum_e b_e(D)$，下标与前面的圈数 $b_D$ 区分。

确实，在[主子式变换](../inequality/erase.md#主子式的变换)里用 $B=J/2,\ M=\operatorname{diag}(t)-B$，给各键一枚变量 $0\le x_e\le1$，把 $B$ 的两方向同时乘 $x_e$ 后得到 $B_x$。给定 $P$ 的完整路擦除部分的联合生成函数，先不归一，去掉 $P$ 本身的边权，变换为
$$
          \det M^{-\alpha}
        \frac{\det(\operatorname{diag}(t)-B_x)_{V\setminus D,V\setminus D}}
             {\det(\operatorname{diag}(t)-B_x)} .
$$
这是因为擦除部分给 $\Delta_D$，只有这一因子用 $B_x$。将对数行列式按闭游走展开。第一份对所有圈给 $\alpha$，第二份另对碰到 $D$ 的圈给一并保留 $x$，且另有 $\prod_{i\in D}t_i^{-1}$。在 $x=\mathbf1$ 取逆变换即上述升维律的权乘公共质量。具体地，按无向边副本编号，闭游走的循环起点数抵消对数展开的长度分母，两种方向把 $\alpha$ 换为 $N$，$B$ 的二分之一因子进入球面分母。二步圈同样按编号区分步，基本变换即[径向卷积](../doubling/dimension.md#径向卷积)。因多出的 $t_i^{-1}$，$D$ 上的每个上升阶乘从 $\alpha$ 改为 $\alpha+1$。每个碰到 $D$ 的圈把 $\alpha+\prod_{e\in C}x_e$ 除以 $\alpha+1$，正是 (3) 的独立选择，乘积按重数取。

## 真实变温

对任意 $D$，有
$$
 \begin{aligned}
        J_e\partial_{J_e}\log W(D)
           &=(\alpha+1)b_e(D)+E_e(D)-E_e(\varnothing),\\
        E_e(D)&=
            J_e\!\!\sum_{\substack{R:i\to j\text{ 自避}\\V(R)\cap D=\varnothing}}
                    w(R)\frac{W(D\cup V(R))}{W(D)} .
 \end{aligned}                                                       \tag{4}
$$
第一行是升维律的全步数与真空的差，(3) 给碰到 $D$ 的部分。第二行可在变换 $\det M^{-\alpha}\Delta_D$ 中只对完全避开的圈标记一步。它给出的附加乘数为 $J_e\alpha R^{\setminus D}_{ij}$，这里 $R^{\setminus D}$ 暂指删点后的 $M$ 的逆。再用[不交路的同一主子式](avoid.md#一条路擦圈另一条避开它)处理这一步切出的开迹，便是所示求和。

若各键按 $\beta$ 成比例变化，则在任意有限图上
$$
  \boxed{\quad
     \beta\partial_\beta\log\Gamma
              =(\alpha+1)m-\alpha l+
                    \mathbb E[E(D)-E(\varnothing)] .
       \quad}                                                       \tag{5}
$$
事实上用[自避路式 (5)](../inequality/polygon.md#简单圈气体)直接微分，先得到 $l+\mathbb E[\beta\partial_\beta\log W(D)]$，并有 $\mathbb E b(D)=m-l$。亦可把 (4) 保留到单键上。

在三维最近邻偶周期、逆温取正紧区间时，$m\le C_N\beta\chi_L$ 由 (1) 及[两枚均匀端点](../doubling/charge.md#均匀两枚端点标签)立即得到。因此一次倒数的正向粗界只需
$$
                \mathbb E E(D)\le E(\varnothing)+O(\chi_L).
$$
这里比较的是避开骨架的闭圈**总长**，插入骨架后碰到它的所有圈已经在 (5) 中精确计入。若要 $\beta\chi_L$ 递增，反方向则要求损失 $E(\varnothing)-\mathbb E E(D)$ 不超过 $1+(\alpha+1)m-\alpha l$。两方向都还未由独立抽圈推出。
