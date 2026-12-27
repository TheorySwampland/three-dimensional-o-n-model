# 在共同片上以低于二阶的变差消去全部非磁位移

**研究推导，待复核。** 用[非磁三次激发的低层读法](excitation.md)、[基点作用](base.md)及[真实表方程 (2)](flow.md#结论)。以下 $Z=Z_t^0$ 是实际表，$x=\int v(t)\,dt$ 是控制的位移，$Y_t$ 另表示物理磁场律。各式允许绝对长度 $\int|v|$ 无共同上界。固定 $1<p<2$，变差半范数及积分估计用[比例检验](../packing/young.md)。表的变差在 $X_\eta$ 中取，$\eta>0$ 固定充分小，所有用于有限输出的全纯函数都可在此空间的同一小球上取值，各留固定正间距。

## 整份控制由有限坐标读取

可选一份有限全纯坐标
$$
            b(Z)=(b_{\rm m}(Z),b_{\rm bot}(Z))
                   \in S_{\rm mag}\oplus S_{\rm bot}=S_{\rm act},
$$
一份有界全纯矩阵 $L(Z):S_{\rm act}\to S$，使
$$
 \boxed{\quad
           dx=L(Z)\,d b(Z)+O(a^2)dt,\qquad
         b_{\rm bot}(\Pi Z)=0,\qquad
             P_{\rm x}L(\Pi Z)|_{S_{\rm mag}}=0 .
     \quad}                                                           \tag{1}
$$
$P_{\rm x}$ 在此指所有非磁三次方向。$b_{\rm m}$ 只用固定互离磁点词，$b_{\rm bot}$ 只用一枚非磁三次正底点配固定互离磁词，两组都使用当前真表的统一定标。在任一子段 $I$ 有
$$
         [x]_{p,I}\le C(1+[Z]_{p,I})[b(Z)]_{p,I}
                              +C\int_I a^2 dt .                    \tag{2}
$$
这个读法不需要激发上的球孔商有左逆。

确实对磁首层的点读数，除以同份表上固定单位距磁二点的正平方根，按每个词的腿数作相应次幂。在 $Z_P$ 处对 $u\in S_{\rm mag}$ 的[基点变分 (1)](base.md#公式)中，$K_\Delta$ 是纯量，全部首层接触经此单位相除精确消去，留下互离二点单位的磁响应。由[磁方向单射](../modulus/detect.md)及[互离磁矩的读法](coordinate.md#磁与非磁的一次坐标可以分开定标)，可以取有限个这样的读数后施线性变换，使 $D b_{\rm m}(Z_P)\mathcal U(Z_P)$ 在磁部分为一。非磁方向不能进入这些读数。再用[任何非磁槽的商 (3)](base.md#非磁槽的商)及[正底态商单射](../witness/injective.md#结论)，取有限个商后施固定线性变换，使 $D b_{\rm bot}(Z_P)\mathcal U(Z_P)$ 在 $S_{\rm bot}$ 上为一，磁方向亦无贡献。选择这些有限点组时统一留好标号球。空的一组不取坐标。

记 $N(Z)=1+\mathfrak E(Z):S_{\rm act}\to S$ 为[激发的实际图 (2)](excitation.md#结论)的嵌入。由
$$
             B(Z)=D b(Z)\,\mathcal V(Z) N(Z),\qquad B(Z_P)=1
$$
可取 $L(Z)=N(Z)B(Z)^{-1}$。实际表方程给 $db=B(Z)P_{\rm act}\,dx+O(a^2)dt$，再乘 $L$ 即 (1)。在中性表上，$N$ 是自然嵌入，$\mathcal V$ 将磁方向送到中性表、非磁方向送到正交余部，见[荷分解](flow.md#中性分解)。$b_{\rm bot}$ 在中性片恒零，$b_{\rm m}$ 只在中性坐标读，故 $B$ 及其逆在中性片分块对角。最后 (2) 是[变差积分 (5)](../packing/young.md#使用的积分估计)及全纯矩阵的局部 Lipschitz 性。

## 只须有限坐标的变差

将 $\eta'<\eta$ 取到足够近，仍留出[折回场](flow.md#不改原表的另一种时间读法)从 $X_{\eta'}$ 到 $X_\eta$ 的固定间距。真实表在更强的一层 $X_{\eta_0}$ 有共同界，$0<\eta_0<\eta'$。按表的指数权插值，$\mathcal V$ 沿实表在 $X_\eta$ 上有 $\theta=(\eta'-\eta_0)/(\eta-\eta_0)$ 阶 Hölder 界，取 $p<1+\theta$。允许先缩小所有矩阵上盖门槛，再选 $\nu$。写 $z=[Z]_{p,I}$、$d=[b(Z)]_{p,I}$、$e=\int_I a^2\,dt$。则
$$
        z\le C(1+z^\theta)[x]_{p,I}+C e
             \le C'(1+z^\theta)\big((1+z)d+e\big) .
$$
第一步在表方程中用[积分引理](../packing/young.md#使用的积分估计)，$\mathcal V(Z)$ 用 $p/\theta$ 变差。若 $d+e$ 充分小，先在从左端走到 $z=1$ 的第一段用此式产生矛盾。真实曲线在各固定有限段内绝对连续，变差对时间端点连续，故所有子段均有 $z<1$。因而
$$
       \boxed{\qquad
          [Z]_{p,I}+[x]_{p,I}\le C([b(Z)]_{p,I}+e)
                 \qquad(d+e\le c).
              \qquad}                                                 \tag{3}
$$
反向 $d\le C z$ 直接由有限读数给出。若只知 $d+e$ 有共同上盖，则按每段 $d+e$ 首次达到 $c$ 分割。第一项的 $p$ 次幂和第二项在不交子段上均可由整段的相应费用控制，故段数也有共同上盖。用三角不等式拼接，$[Z]_p+[x]_p$ 同样有共同上盖。这里并未要求全部表变量在同一范数上满足 Lipschitz 微分方程。

## 共同不动片上的消元

在 $P$ 的固定小邻域内取一列晚期实际访问段，删去固定构造之外的两端各趋于无穷的时间，所得内段记 $I_j$。要求其上任意时刻列的极限都在[共同能窗和群像片](stationary.md)内。按[全部磁聚点不动](../equator/global.md#结论)，从整个聚点集的非空相对开片再缩到闭包仍在所选片内，即可这样使用。由 E43 和全轴平方可积，
$$
      \sup_{I_j}\|(1-\Pi)Z\|_\eta\to0,\qquad
                           \int_{I_j}a^2\,dt\to0 .
$$
若 $[b(Z)]_{p,I_j}$ 有共同上盖（特别若 $[Z]_{p,I_j}$ 或 $[(x,Z)]_{p,I_j}$ 有共同上盖），则
$$
 \boxed{\begin{aligned}
        [P_{\rm hi}x]_{p,I_j}&\longrightarrow0,\\
        [P_{\rm x}x]_{q,I_j}&\longrightarrow0
                                        \quad(p<q<2),\\
    \left[\, Z-\int\mathcal V(Z)P_{\rm m}\,dx\,\right]_{q,I_j}
                               &\longrightarrow0
                      \quad\left(p<q<2,\ \frac1q+\frac\theta p>1\right).
 \end{aligned}}                                                       \tag{4}
$$
$P_{\rm m}$ 这里也指三次磁槽。最后一式还可将 $\mathcal V(Z)$ 换成 $\mathcal V(\Pi Z)$。

先由 (3) 及分割得到 $[Z]_p+[x]_p$ 有界。按[激发式 (2)](excitation.md#结论)，$P_{\rm hi}\,dx=\mathfrak E(Z)P_{\rm act}\,dx+O(a^2)dt$。矩阵 $\mathfrak E(Z)$ 的上确界趋零，$p$ 变差有界，故其 $s$ 变差对每个 $s>p$ 都趋零。取 $1/s+1/p>1$，积分引理给 (4) 首行。第二行在 (1) 中分两份处理。$P_{\rm x}L(Z)|_{S_{\rm mag}}$ 的上确界和 $s$ 变差同样趋零，所以乘 $db_{\rm m}$ 的积分甚至在 $p$ 变差中趋零。另一份因 $b_{\rm bot}$ 自身的上确界趋零，$q$ 变差趋零，故乘有界 $p$ 变差系数的积分在 $q$ 变差中趋零。最后对 $\mathcal V(Z)$ 使用 $p/\theta$ 变差，用第二行积分即得末式。两份场之差在 $X_\eta$ 范数的上确界也趋零，且 $p/\theta$ 变差有界，故可在稍大阶的变差中用它消去差值。

特别当 $S_{\rm mag}=0$，在同一小片上不可能出现有上述有限变差上盖且有两个不同聚点的实段。因此即使真实速度包含低底荷的三次激发，有限控制的极限位移仍没有任何非磁部分。此处的变差上盖是条件，未由平方可积得到它。
