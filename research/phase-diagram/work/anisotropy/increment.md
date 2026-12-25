# 二次谐波对任意可见实场的响应与近处记录

**研究推导，待复核。** 先在有限图上一根可见场中计算，再估计三维[斜轴记录](oblique.md)的局部增量。对后者设 $T=(X-Y)/\sqrt2$，$U=(X+Y)/\sqrt2$，$W$ 是第三根正交轴。$N\ge3$，正场 $h X$，$g=h/\sqrt2$，$M=\langle X_i\rangle$ 为未记录时的均值。按密度 $p$ 独立抽样，用固定充分大噪声的高斯记录 $U$。全记录记为 $\mathcal R$，删去离 $i$ 至多 $R$ 的观测后为 $\mathcal R_i^{\rm far}$。写
$$
                 Q_i=T_i U_i,\qquad
          \widehat Q_i=\mathbb E[Q_i\mid\mathcal R],
       \qquad \widehat Q_i^{\rm far}=\mathbb E[Q_i\mid\mathcal R_i^{\rm far}] .
$$
当 $p\le M^{12}$、$1\le R\le p^{-1/2}$ 时，
$$
 \boxed{\qquad
   \mathbb E|\widehat Q_i-\widehat Q_i^{\rm far}|^2
           \le C M^2\sqrt p\,\log^2(2/p)+o_V(1).
      \qquad}                                                       \tag{1}
$$
余项先固定 $p,h>0$ 送体积趋于无穷。这里也可取任意确定的邻域子集作为删去位置。上式只控制来自近处的增量。对远处记录的预测本身，[频率分解 (2)](oblique.md#两种角度及一个后验量)在此参数范围内仍只给 $O(M\sqrt p)+o_V(1)$ 的方差。

## 隐平面的局部比较

给定当前记录，尖括号表示相应后验。下面的有限图计算允许任意非负场 $g_i T_i$，任意实场 $v_i U_i$，任意 $-c_i U_i^2$，$c_i\ge0$，普通键为各向同性铁磁。令
$$
   m_i=\langle T_i\rangle,\quad
   A_i=\langle T_i^2-W_i^2\rangle,\quad
   K_{ij}=\langle W_i W_j\rangle,\quad
   H_{ij}=\langle T_i W_i W_j\rangle,\quad D_i=m_i^2-A_i .
$$
给定隐平面外的全表后，角模型有同向场，故 $A_i\ge0$，$H_{ij}\ge0$ 也由非负轴的符号或配对得到。把 $W$ 作为实锥的时间轴，有 $D_i\ge0$。对任一垂直于 $W$ 的方向 $B$，仅取导数点处的权如上，则
$$
  \boxed{\qquad
   |\operatorname{Cov}(T_i^2-W_i^2,B_j)|
                       \le 2 H_{ij}\le4m_i K_{ij},\qquad
                 \sum_j g_j H_{ij}=A_i .
   \qquad}                                                         \tag{2}
$$
$B_j$ 表示该单位方向的自旋分量。特别可以对记录信号 $U_j$ 作微分。这个比较与[同向场的两种导数](../thermal/contact.md#两种三阶导数)有关。

写 $C=\operatorname{Cov}(T_i,B_j)$，$L=\operatorname{Cov}(T_i^2-W_i^2,B_j)$。在[实锥三阶界](row.md#锥中的单调性)中两枚 $i$ 插入均取 $W_i+\mathrm i T_i$，在 $j$ 取 $W_j\pm\mathrm i B_j$。展开并使用 $W$ 的反号对称，得
$$
        \left|2(H_{ij}-m_i K_{ij})\mp(L-2m_i C)\right|
                    \le 2\sqrt{D_i}\,(K_{ij}\mp C).
$$
两种号的下界一起给出
$$
         |L-2(m_i-\sqrt{D_i})C|
                \le 2H_{ij}-2(m_i-\sqrt{D_i})K_{ij}.
$$
因 $0\le\sqrt{D_i}\le m_i$ 且 $|C|\le K_{ij}$，得到第一项。两种号的上界相加即得 $H_{ij}\le2m_i K_{ij}$。最后一式是 $T,W$ 平面的共同转动。所有估计都保留未观测的 $W$ 轴。

## 单独读一个位置

对给定过去记录，在尚未读出的 $j$ 点，增加一个 $U_j$ 的噪声记录。记相应的新条件平均为上标 $+$。则
$$
              \mathbb E[(A_i^+-A_i)^2\mid\text{过去}]
                        \le C_\sigma m_i^2 K_{ij}^2 .              \tag{3}
$$
为此，先将当前单点高斯记录写成 $\sqrt t\,U_j+\xi$，$t$ 从零到 $\sigma^{-2}$。过去的值固定。对任意有界读数 $F$，给定新记录后的均值二次矩对 $t$ 的导数是
$\mathbb E[\operatorname{Cov}_t(F,U_j)^2\mid\text{过去}]$。可直接把记录换成 $x=tU_j+\sqrt t\,\xi$，设
$$
    a(x,t)=\langle e^{xU_j-tU_j^2/2}\rangle,\qquad
    b(x,t)=\langle F e^{xU_j-tU_j^2/2}\rangle .
$$
记录密度是方差 $t$ 的高斯密度乘 $a$，两个函数都满足 $\partial_t=-\partial_x^2/2$ 的方程。因此对 $b^2/a$ 的高斯平均求导得到 $a(\partial_x (b/a))^2$ 的高斯平均。取 $F=T_i^2-W_i^2$，可在每个中间值用 (2)。

在新记录的单点实权下，$K_{ik}^+\le C K_{ik}$ 对所有 $k$ 成立，常数甚至对记录值和 $t$ 一致。给出说明以覆盖 $N=3$。固定过去和新增位置以外的所有绝对值及除 $W$ 外所需坐标，按 $W$ 符号求和。新位置给定 $U_j$，其余模长至多一。先删掉接触 $j$ 的边，在外部 $W$ 符号图作开边展开。给定外部开闭边后，触及 $j$ 的开边条件律相对于独立开边只差有界倍，因邻点数有界。原有接触边在未给定 $U_j$ 时还原，外部开闭表的边缘相对删点图也只差有界倍。若某连接可能，选择一条简单路，在 $j$ 至多使用两条边。将 $|W_j|$ 限于常数正下界时可以保留开率的固定比例，涉及 $j$ 的外腿同理。未给定 $U_j$ 时这部分有一致正概率，因为原场有界且 $j$ 尚无记录。比较的其它作用只在 $j$ 上，变化有界，新增单点记录权按其先验积分归一，故逐项得到所述上界。这是[补充一枚记录](../center/reveal.md#两点以内的补充记录)中一根符号轴的证明。再用 $m_i=\sum_k g_k K_{ik}$ 将 $m_i^+$ 同样控制。应用 (2) 并积分即得 (3)。

## 由远至近的揭示

回到所述偶环面。先揭示全部远处记录，再按任意确定次序，依次在近处揭示入选情况及入选时的记录值。记 $m_i^{(q)}$ 为第 $q$ 步的条件磁化，$A_i^{(q)}$ 为条件二次谐波。两者都是鞅，$0\le A_i^{(q)}\le (m_i^{(q)})^2$。到 $m_i^{(q)}>2M$ 时停止，初始已经超过亦停止。每个尚未停止的近处位置 $j$ 的二次矩增量至多
$$
                   C p M^2\,\mathbb E K_{ij}^2 ,
$$
右边可取最终完整记录的 $K$，因为未读本点时入选与过去独立，过去的条件二点可由条件 Jensen 放大。由[短距离平方和 (2)](spectral.md#结论)以及平移不变性，加总至多 $C M^2 pR\log^2(2R)+o_V(1)$。

停止以后的剩余鞅增量只须付 $C p\log^2(2/p)+o_V(1)$。事实上[一次记录的后验尾](oblique.md#两种角度及一个后验量)同一证明给最终点 $m_i^*$ 的
$$
    \Pr(|m_i^*-M/\sqrt2|>l)
             \le C p l^{-4}\log(2/p)+o_V(1)
                         \qquad(M/4\le l\le1).
$$
具体地取边长 $\lceil C l^{-2}\log(2/p)\rceil$，对块差用[高频估计 (3)](../center/probe.md#记录)，块平均用单行梯度高斯支配的次高斯尾，零模方差在体积极限消失。对该范围的尾积分，再在 $|m_i^*-M/\sqrt2|\le M/4$ 上按二阶矩上界 $C\sqrt p$ 估计会损失一个幂。可改成对所有 $l\ge C p^{1/4}\sqrt{\log(2/p)}$ 用同一块长及尾界，更小一段直接以一估计。因此
$$
              \mathbb E|m_i^*-M/\sqrt2|^4
                         \le C p\log^2(2/p)+o_V(1).                \tag{4}
$$
停止事件的概率由四阶鞅最大值界至多为该量乘 $C M^{-4}$。在此事件上对最终 $A_i$ 的平方用 $(m_i^*)^4$，结合 (4) 即得所述费用。故对 $A_i$ 的近处增量有
$$
   \mathbb E|A_i^*-A_i^{\rm far}|^2
       \le C\big[M^2 p R \log^2(2R)+p\log^2(2/p)\big]+o_V(1).      \tag{5}
$$

## 恢复斜轴乘积

在最终记录上用帽号表示条件平均。设
$$
    D_X=\widehat{W^2}-\operatorname{Var}(X\mid\mathcal R),\qquad
    D_Y=\widehat{W^2}-\operatorname{Var}(Y\mid\mathcal R)
$$
均在点 $i$。由[实场矩阵比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，以 $D_X,D_Y$ 作对角、以 $-\operatorname{Cov}(X,Y\mid\mathcal R)$ 为非对角的矩阵半正定。故
$$
         D_X\le C(D_Y+D_T)\le C(D_Y+(m_i^*)^2),
         \qquad |\widehat{XY}|^2\le 2\widehat X^2\widehat Y^2+2D_XD_Y .
$$
第一步因 $X=\sqrt2 T+Y$，第二步因 $A_i^*\ge0$。预测 $\widehat X,\widehat Y$ 各自的中心化四次矩都满足 (4) 的上界。又有
$$
    \mathbb E|\widehat{Y^2-W^2}|^2\le C p^{2/3}+o_V(1).
$$
这里两根真空轴的平方差协方差由四倍空轴混合二点控制，至多 $4\mu(W_iW_j)^2$，故[斜轴频率估计](oblique.md#两种角度及一个后验量)中低频只付 $Cr^2$，取 $r=p^{1/3}$，高频仍付 $Cp/r$。所需单点梯度高斯支配与零模方差同该文。于是 $\mathbb E D_Y=\mathbb E\widehat Y^2\le C\sqrt p+o_V(1)$，$\mathbb E D_Y^2\le C[p^{2/3}+p\log^2(2/p)]+o_V(1)$，从而
$$
              \mathbb E|\widehat{XY}|^2
                \le C [M^2\sqrt p+p^{2/3}+p\log^2(2/p)]+o_V(1).
$$
最后 $TU=T^2-W^2-(Y^2-W^2)+XY$，后三个读数按此线性关系处理。对 $T^2-W^2$ 用 (5)，另两项用以上全记录的二阶矩控制增量。$p^{2/3}\le M^2\sqrt p$ 由 $p\le M^{12}$，证得 (1)。

由此，在 $p\le M^{12}$ 时，要把[斜轴方差](oblique.md#一次撤点)中 $M\sqrt p$ 一项降为 $M^2\sqrt p$ 乘对数，只剩控制 $\widehat Q_i^{\rm far}$ 的方差。这里的远处是整个立方块的外部。如果只从距 $R$ 的一个半空间读数，按反射正性对全部该半空间条件化，平方代价由镜像点的协方差控制，在 $R\asymp p^{-1/2}$ 已有上述大小。多个半空间给出的联合观测仍需处理。
