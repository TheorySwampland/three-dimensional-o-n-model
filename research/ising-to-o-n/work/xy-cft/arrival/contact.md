# 在任一有限驻定弧上辨认移动表的极限

**研究推导，待复核。** 取无非磁三次正底的聚点 $Q$，[同一份报告及检测柱](../transport/order.md#用柱归一磁响应)。$x$ 以基点字母柱为零，$F=F_Q$ 为形式漂移。用[解析厚化的磁表](../transport/thick.md) $Z^\circ(x)$，以 $\mathbf Z(x)$ 表它的图分量取成[整个周期](../analytic/cycle.md)上的常数，仍按每腿自己的单位读图。记 $\mathbf T_s(y)$ 为实际移动的原始周期表，$\mathbf Y_s(y)$ 为[修正表](../analytic/drive.md#结论)，$f_s(y)$ 为[实际字母漂移](../analytic/whitney.md)。$y$ 是相对于实际基时刻 $s$ 的字母柱增量。

## 结论

取实或复形式弧 $a(t)$，$a(0)=0$，$F(a)=0\bmod t^m$，$m\ge1$。沿任一磁律趋于 $Q$ 的晚期列，逐次有
$$
 \boxed{\quad
   \lim_s\mathbf T_s(a)=\lim_s\mathbf Y_s(a)=\mathbf Z(a)
                                  \pmod {t^m}
              \quad\text{在 }\mathbf X_\eta .
       \quad}                                                       \tag{1}
$$
$\eta$ 在[移动整表](../analytic/magjet.md#定义与结论)和修正中保留足够余量。已知[字母系数的极限](../analytic/shift.md#固定位置的系数)给 $f_s\to F$，故 $\mathbf Y_s-\mathbf T_s$ 沿弧各个所需次数趋零。余下只需证明原始表的等式。此处的弧只用于证明有限个系数的等式，不要求沿弧有一族概率。

## 先固定图复杂度

取复杂度 $\Lambda\le A$。在[有限深度的图 (1)](../analytic/armjet.md#有限深度的估计)取深度 $J$，先令 $s$ 充分大，再令 $J\to\infty$。深度从 $J_s$ 减少到 $J$，只损失 $C_{A,m}e^{-c_m J}$。该说法用于依次取极限时也成立，若沿某些 $J$ 不成立，就再选充分晚的 $s$，产生 $J\to\infty$、$J=o(K_s)$ 的反例列。各有界相位同用此界，零次可由[普通词 (2)](../analytic/wordjet.md#定义及细化误差)还原。

在每个切开的普通磁词中撤去末环预测。所需的单环等式是[形式塔式 (2)](../analytic/wedge.md#环链及无插入段)。现在词长只依赖 $A$，可将每腿恢复到原始标记后再计算，所付至多 $e^{C_{A,m}J}$ 被任意幂的分隔误差吸收。每撤一处，其它标记及各自的预测都在该环外部。归一参考开方的逆及各次也只付指数，用[相邻校准](../analytic/exchange.md)即可。于是在每个位置只需第 $-J$ 层的
$$
         \frac{\mathcal Q^s_{-J}(a)\big(\prod_i\tau_{v_i}m^{a_i}\big)}
         {\prod_i(\mathcal Q^s_{-J}(a)(m^1\tau_{\rho_i}m^1))^{1/2}} .
                                                                    \tag{2}
$$
$v_i,\rho_i$ 按词的实际位置和单位选取。这里 $m^c$ 为一枚标记。

固定 $J$ 后只涉及有限多组格位。由[固定位置的极限 (1)](../analytic/shift.md#固定位置的系数)，
$$
     \lim_s\mathcal Q^s_{-J}(a)
       =\mathcal Q\big((\mathrm{id}+F)^{-J}(a)\big)
       =\mathcal Q(a)=q^\#_{Z^\circ(a)}\pmod {t^m}.
$$
由[驻定字母恢复](../leaf/return.md)或[厚化 (1)](../transport/thick.md#结论)得最后一步。每个分母在极限的实零次非零，$J$ 固定时可同时取极限。再令 $J\to\infty$，对每枚原始标记应用[第一磁腿替换 (5)](../leaf/slot.md#第一磁腿的标量)。其首项为同一标记系数乘自身单位下的磁点和尺度幂，在二点开方时相消。实零次系数有[正的一荷下界](../analytic/gain.md)，正阶只需在有限代数内求商。超过磁带的余项及有限阶的对数因子给 $C_{A,m} e^{-c J}$。各腿的保留半径在此处都大于一个只依赖 $A$ 的正数。由[形式点核在互离紧集的连续性](../weakform/smooth.md)可去掉位置取整。所得正是 $\mathbf Z(a)$ 的各张普通磁矩，按[有限弧上的伸缩律](../leaf/formal.md#结论)与相位无关。这个极限一致于同一有界复杂度的所有图和相位，切口、模板积分及逆矩阵只含有界个数及有界总变差的运算。

最后用较强的正参数 $\eta'<\eta$ 在[整表系数 (1)](../analytic/magjet.md#定义与结论)及 $\mathbf Z$ 上舍去 $\Lambda>A$，代价 $C_m e^{-(\eta-\eta')A}$。放开 $A$ 即得 (1)。
