# 棋盘矩只留每一腿都去掉局部多项式的部分

**条件推导，待复核。** 用[低频截断](clip.md)的几何、模型、取态及权空间。令 $Q=I-P_C$，$p=\dim\mathcal U_C$ 有固定上界。可取 $\mathcal U_C$ 为盒上任意固定次数以下的坐标多项式，故 $Q$ 可逐腿消去任意预定阶数的空间矩。

## 判据

使用 $U_C^-=\prod_{D'\ {\rm 子盒}} U_{D'}$，即保留全部后代截断，去掉本层的一次。令
$$
        B_C^-(V)=\sup_{u\in\mathcal U_C}
                    B_C(U_C^-e^{\mathrm i u\cdot q_C} V).
$$
则[严格四点亏损](board.md#只问零场的矩)的一个充分条件为
$$
       \boxed{\quad
               B_C^-\big(Q^{\otimes h}A_h^C\big)
                        \le C_H W_j^h\qquad(1\le h\le K)
              \quad}                                                \tag{1}
$$
在每座选中盒上成立。$Q$ 是确定的正交投影。$h=1$ 时，棋盘的两份原图在一盒只耦合
$$
          \langle Q q_C,Q q_C'\rangle ,
$$
另乘上相反的相位和两份后代截断。$h\ge2$ 时还要保留原图的 Appell 扣除。目前未证 (1)。

## 收缩到已知方向

先说明一个确定系数的估计。令 $\kappa_l$ 为原图在 $C$ 上的 $l$ 阶累积量张量。设 $l\ge2$，将至少一腿用单位向量 $v$ 收掉。则
$$
                 \|\kappa_l(v,\cdot,\ldots,\cdot)\|
                                      \le C_l W_j^l .                \tag{2}
$$
右侧用全部自由指标的 Hilbert 范数。在任一循环上，将 $v$ 所占位置视为第一组，所有其余位置放第二组并用单位张量测试。由[跨因子收缩](../flux/appell.md#一份跨因子收缩)即得。其它位置若继续用单位向量收缩或作用 $Q$，费用不变。

令 $\mathcal A_C(t)$ 为该盒的 Appell 生成函数，$K_C(t)=\log\mu e^{t\cdot q_C}$，取 $v\in\mathcal U_C,\ w\perp\mathcal U_C$。则
$$
       \mathcal A_C(v+w)=\mathcal A_C(w)
             \exp\{v\cdot q_C-[K_C(v+w)-K_C(w)]\}.                 \tag{3}
$$
对 $k$ 枚位置，逐腿展开 $P_C+Q$，用 $\mathcal U_C$ 的标准正交基读出每个 $P_C$ 方向。右端方括号的每个非零 Taylor 项至少含一枚这种指标，由 (2) 控制全部其余指标的平方和。每个线性项 $v\cdot q_C$ 则保留至下一步。

## 本层截断的用法

令 $z=P_C q_C/(H w_j)$。对次数至多 $K$ 的单项式 $z^\alpha$，函数 $\chi(z)z^\alpha$ 有一个总变差至多 $C_K$ 的傅里叶积分。因而
$$
       B_C^*( (P_C q_C)^\alpha V )
              \le C_K (H w_j)^{|\alpha|} B_C^-(V).                 \tag{4}
$$
确实在每个棋盘格只多一份 $\mathcal U_C$ 内的确定相位，随后如[子盒乘积](clip.md#子盒乘积)使用各格独立频率的棋盘不等式。这里的幂按正交基读数取。

现在在 (3) 的 $k$ 阶系数中，若 $\mathcal A_C(w)$ 给出 $h$ 阶，线性项给出 $l$ 枚低频因子，花费至多
$$
       C_{K,H}\, B_C^-(Q^{\otimes h}A_h^C)
                              \,w_j^l\, W_j^{k-h-l}.
$$
乘入任意确定张量只付它的 Hilbert 范数，置换与对称化不多付。$h=0$ 时首个半范数至多一。由 $w_j\le W_j$ 及 (1)，合并所有选法给出[截断后的低阶界 (1)](clip.md#允许的截断)，即得结论。
