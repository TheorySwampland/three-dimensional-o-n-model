# 两个稀有事件隔离时，迹有界的剩余投影也必须按幂分离

**研究推导，待复核。** 用[高斯预备记录](omit.md)、[五分量起的终端比较](uncouple.md#终端的统一输运)和[原表有向距离](hinge.md)。这里直接保留两事件各自的概率。这样在高斯重叠的指数上得到的是原表费用的正幂，不只是能量小给出的对数。

## 结论

三维最近邻零磁化点，$N\ge5$，两正交平面 $P,Q$，余轴为 $u$。在任一充分大偶周期上，固定 $S$ 的大小 $n$，$0<\delta\le1$。两个只读 $P$ 平面对数长度的事件 $A,B$ 满足
$$
        p=\Pr(A)\ge e^{-D},\qquad q=\Pr(B)\ge e^{-D},\qquad
             c_\delta(a,b)\ge L \quad(a\in A,\ b\in B).
$$
设 $2\le L\le n$，$\log^2 L\ge C\log(en)(1+\log(1/\delta))$。取[预备记录 (1)](omit.md#结论)中的两份读数为 $\mathbf1_A,\mathbf1_B$，于是给定预备记录 $\mathcal A$ 后仍有相同的 $p,q$。写剩余精度为 $R=R(\mathcal A)$，取原耦合的通常补对角，则
$$
                           \operatorname{tr}R\le24\beta .
$$
存在只读 $N,\beta$ 的 $a>0$ 使，若 $D\le L^a$，则在原分布中先取 $\mathcal A$，再给定它将 $A,B$ 两份条件自旋作**任意耦合**，记两端余轴为 $u^+,u^-$，均有
$$
  \boxed{\quad
    \Pr\!\left\{(u^+-u^-)^{\mathsf T}R(u^+-u^-)\le L^a\right\}
                                        \le e^{-L^a}.
    \quad}                                                         \tag{1}
$$
$a$ 可缩小。特别若 $L=n^\kappa$、$D=n^{o(1)}$、$\delta$ 固定，(1) 中的两个门槛都用 $n$ 的同一正幂。

## 后验相交概率

补齐一次 $Z=R^{1/2}u+\zeta$，$\zeta$ 为独立标准高斯。令 $\mathcal T=(\mathcal A,Z)$，给出 $\mathcal T$ 后两事件的概率记为 $p_\mathcal T,q_\mathcal T$。由[终端统一输运](uncouple.md#终端的统一输运)，有 $a_0>0$ 使
$$
                  E[p_\mathcal T q_\mathcal T]\le e^{-L^{a_0}} .   \tag{2}
$$
具体地，用[距离的两个反向阈值](hinge.md#反向事件同时发生)，以稍小的 $\delta,L$ 及固定门槛，将两事件包含于同一单调测试的相隔水平集。除了终端报告概率指数小的部分，其中一端概率指数小。全报告边缘确实是普通高斯观测的边缘，见[补齐后的边缘 (2)](omit.md#结论)。尽管此前使用了自适应选择，给定 $\mathcal T$ 后的自旋律仍只读该完整高斯场，故可原样使用该项。

设 $\rho_A,\rho_B$ 为两条件事件下的 $\mathcal T$ 边缘。相对原报告边缘的密度为 $p_\mathcal T/p,\ q_\mathcal T/q$。因此从 (2) 得
$$
          \int\sqrt{d\rho_A\,d\rho_B}
                  \le (pq)^{-1/2}\sqrt{E[p_\mathcal T q_\mathcal T]}
                          \le e^{D-L^{a_0}/2}.                    \tag{3}
$$

## 任一条件耦合上的下界

两边的 $\mathcal A$ 边缘恰好相同。给定它，后一步 $Z$ 在每边都是平移标准高斯的混合，平移量为 $R^{1/2}u$。对任一份如上耦合，按该共同混合参数作 Cauchy，得到
$$
  \int\sqrt{d\rho_A\,d\rho_B}
        \ge E\exp\!\left(-\tfrac18
                    (u^+-u^-)^{\mathsf T}R(u^+-u^-)\right).
$$
确实对固定的 $Z$，各两份平移密度乘积的平方根之均值至多是两边均值乘积的平方根，再积掉 $Z$ 即给两高斯的重叠。与 (3) 合并，取 $a<a_0$ 充分小，必要时提高 $C$，得 (1)。

## 可从预备记录挑出一个方向

取两端条件独立。写
$$
       B_{\mathcal A}=E[(u^+-u^-)(u^+-u^-)^{\mathsf T}
                                                      \mid\mathcal A].
$$
从 (1) 对 $\mathcal A$ 作 Markov，可知除概率至多 $2e^{-L^a}$ 的预备记录外，
$$
       \operatorname{tr}(R B_{\mathcal A})\ge L^a/2 .
$$
因此若 $\beta>0$，在 $R$ 的某根正本征值的单位本征向量 $v$ 上，必有
$$
                    E[|v\cdot(u^+-u^-)|^2\mid\mathcal A]
                                                \ge L^a/(48\beta).
$$
该方向允许读预备记录。结论只在方差加均值差平方的总量上，未将均值差换成单侧条件方差。

还可在预先给定的行分区中实施相同证明。此时 (1) 仍是各组的剩余二次型之和，最后的方向下界相应除以分组数。这里的方向可以随记录变化，直接套用原零场对确定方向的二点上界不足以消去这一项。
