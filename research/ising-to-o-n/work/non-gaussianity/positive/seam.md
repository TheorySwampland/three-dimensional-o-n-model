# 用固定未来表撤去终止处的活动指标

**研究推导，待复核。** 在[按间隙升级的递进](ladder.md)中，可以用未接触活动面的 $B_j$ 代替终止条件里的 $B_{j+1}$。只在最末阶允许把当前面也包括在内，此时 $R$ 至多是次数的一个固定幂。处理方法是在一次鞅估计中把不同时段的未来表放在相互正交的空间里。

## 终止条件

沿用[权和阶数](ladder.md#权和阶数)及该页的全部记号。保留[初值 (2)](ladder.md#起点和终止处的输入)。对 $j=L,\ldots,J$ 定义
$$
 \begin{aligned}
      g_j&=R j^{-A-1}\quad(j<J),\qquad g_J=0,\\
      \mathcal X_j(s)&=\{x:x\text{ 是信号位置},\
                                   x\ge t(s)+g_j/2\},\\
      Q_j(I)^2&=\sup_{0\le s\le\sigma}
            \sum_{\mathbf x\in\mathcal X_j(s)^j}
                 \rho_j(\mathbf x)\mathbf1_{\{x_1\in I\}}
                                |B_j(s;\mathbf x)|^2 .
 \end{aligned}
$$
位置的不等式仍只比第一坐标。相邻两面交界时，按前面的那一张面计算，零时刻用第一张。实际可用的位置都在 $Q$ 的标签表上，记号 $Q_j(I)$ 只在本页表示范数。

假定至外部停时 $\sigma$ 有
$$
       \boxed{\qquad
          Q_j(I)\le a_j\, j^{-A-10} n^{-h/8} w(I)^\delta
                      \quad(L\le j\le J,\ I\in\mathcal I).
              \qquad}                                             \tag{1}
$$
则仍有[递进的结论 (4)](ladder.md#起点和终止处的输入)，即给定合格初始资料后，除概率至多 $C_p n^{-p\gamma}$ 以外，在 (1) 成立的轨迹上有其全部结论。无需另加该页 (3)。例如若对最上面各级的 $Q_j(I)$ 有 $w(I)^\delta j^{j/3}$ 的界，$n$ 充分大时就满足 (1)。

## 切时间段

$j<J$ 时有 $g_j>1$。把各张面分成法向跨度至多 $g_j/2$ 的连续段，每段采用固定的标签集
$$
                   D_b=\{x:x\ge t_b+g_j/2\},
$$
$t_b$ 为该段最后的法向坐标。可以按宽 $g_j/2$ 的半开区间分配面，故段数至多 $Cj^{A+1}$。在本段的每个时刻 $s$，$D_b\subset\mathcal X_j(s)$。凡在此段出现的[终止组合](ladder.md#权和阶数)，其余 $j$ 枚标签都属于 $D_b$。$j=J$ 时每张面各作一段，取 $D_b=\{x:x\ge t_b\}$，此时段数仍至多 $Cj^{A+1}$。

给 $D_b$ 上的每张表写
$$
              p_{\mathbf x}=\rho_j(\mathbf x)\mathbf1_{\{x_1\in I\}} .
$$
在[随机终点](phase.md#每一份表自己的终点)的 Hilbert 空间上再对段编号取正交直和。具体地，第 $(b,\mathbf x,r)$ 个分量采用 $B_j(s;\mathbf x)$ 的鞅部分仅在该段内至 $r\wedge\tau$ 为止的增量，乘 $p_{\mathbf x}^{1/2}$，以 $\nu_{\mathbf x}$ 积分 $r$。令 $N$ 为这个大鞅，从零开始。它的总二次变差等于
$$
        \sum_b \int_{\text{段 }b,\ s\le\tau}
          \sum_{i\in J_s}\lambda_i
          \sum_{\mathbf x\in D_b^j}p_{\mathbf x} w_{\mathbf x}(s)
              |B_{j+1}(s;i,\mathbf x)-C_j(s;i,\mathbf x)|^2\,ds ,
                                                                    \tag{2}
$$
其中 $C_j$ 是[校正式 (1)](transport.md#只除去前三阶)中 $U_{3,i}G_1$ 的相应导数。

令 $R_j^{\rm noise}(I)$ 为将 (2) 的差换为 $C_j$、去掉各段的 $D_b$ 限制后的平方根；$R_j^{\rm drift}(I)$ 用[逐项漂移总量 (3)](phase.md#每一份表自己的终点)乘 $p_{\mathbf x}^{1/2}$ 再对全表取平方和开根。它们正是[带标号收缩](ladder.md#一个带标号的收缩)已经逐项估计的量。于是
$$
             \|E_j(I)\|_p\le \|R_j^{\rm noise}(I)\|_p
                                +C_p\|\,\|N_M\|\,\|_p .
$$
这里先用三角，再用 Hilbert 空间鞅平方函数的反向估计。下面从 $N_M$ 中扣除漂移，改用 $B_j$ 的增量。

漂移增量的 Hilbert 空间范数至多为 $R_j^{\rm drift}(I)$。事实上对每个标号表及 $r$，各段上的总量之平方和至多为整段绝对积分的平方。取 $\nu_{\mathbf x}$ 的二阶范数后用 Minkowski，正是该页的漂移估计。因此在两项 $R$ 上都没有面数或段数的损失。

对 $B_j$ 的增量本身，$j<J$ 时，$D_b$ 内的全部槽在该段都未开始，故其 $r$ 不会切断该段。每段用两个端点的范数，至多付 $2Q_j(I)$。若 $\tau$ 位于段内，右端即取 $\tau$，在 $\tau$ 后才开始的段不计。$j=J$ 时，段长为一，且 $r$ 在段的内部可能有密度，但至多为 $j$。其余质量只须用一次固定终点。故这一段仍只付 $2\sqrt{j+1}\,Q_j(I)$。以上估计中 $Q_j(I)$ 都可取到 $\tau$ 为止。合计
$$
       \|E_j(I)\|_p\le C_p
          \left(j^{(A+2)/2}\|Q_j(I)\|_p
                 +\|R_j^{\rm noise}(I)\|_p
                      +\|R_j^{\rm drift}(I)\|_p\right).
                                                                    \tag{3}
$$

## 在公共停时上检验

用[原有停止](ladder.md#终点和公共停止)，仅改两处。

* 在 (1) 任一左端首次达到右端两倍时停止。若初始即超过，(1) 已不可能成立。右边的允许位置随时刻只会缩小，故不会因换面而向上跳过门槛。
* 关于 $E_j(I)$ 的门槛改为
  $$
         \mathfrak E(I):=
           \| (E_j(I)/a_j:L\le j\le J)\|_{\ell^p}
                      \le n^{-h/16}w(I)^{\delta/2}.
  $$

仍记停时为 $\tau$，(3) 中 $Q_j(I)$ 截在 $\tau$。现在[该页 (6)](ladder.md#终点和公共停止)第一式应写为
$$
                    V(I)\le \mathfrak E(I)+C u U(I).
$$
第二式即 $\mathcal B(I)\le Cw(I)^{\delta/2}$ 仍成立，因此[收缩上界 (7)](ladder.md#对选择数求和)原样适用。对 (3) 各级除以 $a_j$ 再作 $\ell^p$ 和，得到
$$
         \|\mathfrak E(I)\|_p
             \le C_p(n^{-h/8}+L^3u^{-6}n^{-h}\mathcal B_*)w(I)^\delta .
$$
这里已经用 (1) 的停止门槛。上式代入 $V(I)$ 即得[吸收](ladder.md#吸收)中同样的 (8) 和 (9)，故 $\mathcal B_*$ 有界。$\mathfrak E(I)$ 自身触及新门槛的总概率至多 $C_p n^{-ph/16}$，因 $\sum_I w(I)^{p\delta/2}<\infty$。其余停止条件照原证明处理即得结论。

本页没有得到 (1) 本身。它只用每一时刻的静态张量，最小的法向间隙可按次数下降，且最后需要允许一张当前面。
