# 对数次数的完全分离回路

**研究推导，待复核。** 由[局部幂下降](propagate.md)把[互离格点](hole.md)中的距离提高到只损对数的半径。此处要求两两互离，允许删去整条回路所有标号附近的报告。次数随格距变，但只使用去掉近点后的回路总量的相应次方根，并在时间上取一次积分。

## 结论

三维最近邻零场单位球面，$N=3,4$，先在 $\beta_*$ 取偶周期热力学极限，任一 $1<\rho<3/2$ 的二荷纪录。用[实心盒的试验](innovation.md#试验和结论)，$Y_*=R^3 b_R^2$、$Q=q/\sqrt{Y_*}$，$C_s$ 为实际确定剂量 $s$ 后 $Q$ 的协方差，$D$ 为磁亏损，$\delta=D(1+\log_+(8/D))$。可始终取 $\alpha=0$。若有[对齐边界的幂 (1)](propagate.md#结论)，也可用其中 $0<\alpha<1/2$。

给固定 $\tau>0$。取
$$
        p=\lceil\log(2R)\rceil,\qquad
        1\le d,\qquad d^{3-2\alpha}
                         \le c\,Y_*\,p^{-2-2\alpha}
                                                                    \tag{1}
$$
其中 $c>0$ 固定充分小。对 $p$ 个标号取[同一张表的空盒](hole.md#结论) $B_{\mathbf i}=\bigcup_j (i_j+Q_d)$，令
$$
       T_p(s,d)=\sum_{\min_{j\ne l}|i_j-i_l|_\infty>4d}
         \mathbb E\prod_{j=1}^p
            \operatorname{Cov}(Q_{i_j},Q_{i_{j+1}}
                          \mid Y_{s,I\setminus B_{\mathbf i}}),
                \qquad i_{p+1}=i_1.
$$
在同一条回路上共用报告，乘积取完再平均。若沿这些格距磁亏损趋零，则
$$
       \boxed{\qquad
                 \int_0^\tau T_p(s,d)^{1/p}\,ds\longrightarrow\infty .
              \qquad}                                              \tag{2}
$$
更精确地，若 $2 C_0\delta\le a\le\min(a_0,\tau)$、$a>0$，则对充分大的 $R$ 有
$$
           1+\int_0^a T_p(s,d)^{1/p}ds
                            \ \ge\ c_1\log\log(1/a).
                                                                    \tag{3}
$$
因此任意固定剂量范围内的统一一次积分上界即足够推出严格正亏损。即使只沿退到零的剂量检验，也可用 (3) 的增长率。尚无所需的回路上界。

## 先用算子范数的对数阶

令
$$
       L(a)=\int_0^a\big(\mathbb E\|C_s\|_{\rm op}^p\big)^{1/p}ds .
$$
由 Minkowski，$\int_0^a\|C_s\|_{\rm op}ds$ 超过 $b=e^{20}(1+L(a))$ 的概率至多 $e^{-20p}$。在[保留一份矩阵](threshold.md#从后验选择一份矩阵)中取 $B_s^0=C_s$ 直至上述积分达到 $b$，以后取零。相应转移的算子范数至多 $e^b$。该页 (4) 在 $t\in[a/2,a]$ 给
$$
      c_2\sqrt{\log(1/t)}
        \le e^b\left(\sqrt{t V'(t)}
                        +\sqrt t\int_0^t\mathbb E[w_s^\top c_s]ds\right).
$$
仍按该页取有界的递增目标。这里 $w_s$ 是 $(C_s-B_s^0)^\top$ 各列的长度，$c_s$ 是目标与各信号的协方差。$w_s$ 只有在已越界时才可能非零。因 $Y_*\gtrsim1$ 和维数 $O(R^3)$，逐路径 $|w_s|\lesssim R^3$、$|c_s|\lesssim R^{3/2}$。故括号内第二项一致有界，第一项用 $V$ 的有界性可选一点使之有界。取对数即得
$$
                   1+L(a)\ge c_3\log\log(1/a).                     \tag{4}
$$

## 对高概率事件所需的精度

以下各步的报告剂量表均预先固定，不超过 $\tau$，常数对这类表一致。可把例外概率取成 $e^{-100p^2}$，并同时有[极端预测 (2)](propagate.md#结论)直至
$$
                      l^{3-2\alpha}\le c' Y_*/p^2 .                \tag{5}
$$
确实该文共同停止时每只盒的失败概率至多
$2\exp(-c'_\tau Y_*/l^{3-2\alpha})$，先固定初始均值的常数，再选 $c'$ 足够小，所有盒只付格距的固定幂。故同一事件上[逐档矩 (3)](propagate.md#结论)可用到任意有限偶数阶，常数只线性依赖阶数。$\alpha=0$ 时不用这些步骤，直接用振幅范围即可。

特别在该事件上，任意含于边长 $32d$ 格胞内的协方差主子阵都有
$$
              \|C_{S,S}\|_{\rm op}
                           \le C d^{3-2\alpha}/Y_*
                           \le C c p^{-2-2\alpha}=:h .             \tag{6}
$$
在 (1) 选 $c$ 时已经为 (5) 和固定倍数留余量。

## 两枚标号靠近的费用

设 $C$ 为任意半正定、逐项非负的实矩阵，$P$ 是某组坐标的正交投影。对 $1\le l<p$ 有
$$
       \operatorname{tr}(P C^l P C^{p-l})
             \le\operatorname{tr}(P C P C^{p-1})
             \le\|P C P\|_{\rm op}\operatorname{tr}(P C^{p-1}) .
                                                                    \tag{7}
$$
第一步在 $C$ 的本征基中为 $\sum_{ij}\lambda_i^l\lambda_j^{p-l}|P_{ij}|^2$，在区间 $[1,p-1]$ 关于 $l$ 凸且两端相等。第二步用 $P C P\preceq\|P C P\|_{\rm op}P$。这里没有用 $p$ 为偶数。

用有限张平移的边长 $16d$ 的分格覆盖所有相距至多 $4d$ 的点对，即每对在某张格中同胞。各坐标取零及 $8d$ 两种偏移即可。在 $\operatorname{tr} C_s^p$ 的展开中限制两枚相隔 $l$ 步的标号同胞，由逐项非负及 (7)，在 (6) 的事件上至多付 $C' h\operatorname{tr} C_s^{p-1}$。任意两枚靠近合计至多 $C' p^2 h\operatorname{tr} C_s^{p-1}$。对于 $x\ge0$，
$$
           C'p^2 h\, x^{p-1}\le \tfrac12 x^p+(2C'p^2 h)^p .
$$
按 (1) 取 $c$ 足够小，末项乘维数后小于 $e^{-2p}$。在例外事件上用 $O(R^3)$ 的算子界，取 $p$ 次幂仍付得起。因此以 $T_p^{\rm all}(s,d)$ 记只限两两互离、还没有删报告的相同和，
$$
              \mathbb E\operatorname{tr} C_s^p
                           \le 2 T_p^{\rm all}(s,d)+C e^{-2p}.
                                                                    \tag{8}
$$

## 所有标号一起停报

对每张互离表，按[先删再补](remove.md#补报的乘积)把 $S=B_{\mathbf i}\cap I$ 上的报告留到最后。其点数 $m\le C p d^3$。对补报过程中的任一固定时刻，应用 (5) 的事件。每对正在使用的协方差 $C_{ij}\ge e^{-20p^2}$ 时，两点标记在单份后验上的密度至多 $e^{21p^2}$。按[均值增量 (2)](remove.md#两点标记后的均值增量)的证明，若 $K_{ijk}$ 为当前后验三阶累积量，则
$$
      \sum_{k\in S}|K_{ijk}|^2
            \le C C_{ij}^2\,
                  \frac{(C' p d^3)^{1-2\alpha/3}p^{8\alpha/3}}{Y_*}
            \le \frac{C''}{p} C_{ij}^2 .                           \tag{9}
$$
具体地在 (5) 允许的逐档矩中取偶数阶 $q\asymp p^2$，Hölder 付密度的 $1/q$ 次幂。在 $m\ge q^2$ 时取半径可比于 $(m/q^2)^{1/3}$，没有超过 (5) 的范围，所得矩至多
$C m^{1/2-\alpha/3}q^{2\alpha/3}$。在 $m<q^2$ 时用 $\sqrt m$ 即可。平方后除以 $Y_*$ 并使用 (1)，因为
$1-2\alpha/3+8\alpha/3-(2+2\alpha)=-1$，得到 (9)。$\alpha=0$ 可直接用逐点界。

因而 $p$ 个协方差乘积的期望 $F(v)$ 关于补报时间 $v$ 满足
$$
                      F'(v)\le C p F(v)+e^{-15p^2}.
$$
确实单份漂移非正，交叉项至多 $p^2$ 份，用 (9)。若某份协方差更小，所有交叉项用 $|K_{ijk}|\le 2 C_{ij}/\sqrt{Y_*}$，总费用至多 $e^{-20p^2}$ 乘 $p^2$、位置数和固定常数的 $p$ 次幂。例外事件同理。这里逐时刻取均值，不要求所有补报次序同时有好事件。积分后对全部表求和，表数至多 $(C R^3)^p$。于是
$$
        T_p^{\rm all}(s,d)\le e^{C_\tau p} T_p(s,d)+e^{-5p^2}.
$$
与 (8) 合用，因 $C_s$ 半正定，
$$
          \big(\mathbb E\|C_s\|_{\rm op}^p\big)^{1/p}
                        \le C_\tau\left(1+T_p(s,d)^{1/p}\right).
$$
积分再用 (4) 即得 (3)。在亏损趋零列取 $a\downarrow0$ 且 $a\ge2C_0\delta$，由非负性得 (2)。
