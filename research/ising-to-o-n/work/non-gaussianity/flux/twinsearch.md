# 近平方根深度的自适应查签仍遗漏必要的大值

**研究推导，待复核。** 在[双空孔](twinsparse.md)的同一张确定位置表上加强[对数深度](twintree.md)。取 $N=3,4$，偶周期磁化率端点的原温度周期极限，W 和 $K_0=0$，$\rho=1+\eta$ 的二荷纪录，$0<\eta\le1/100$。这个结论不限制原报告律下选取的符号总数。

## 结论

用[原检验](twinsparse.md#必须检出的异常量)的 $t,r,Q=Q^{\mathcal O}_{ij}$ 及 $E=\{Q>t^{-1+27\eta}\}$。每对分别固定一棵深度至多 $R^{1/2-3\eta}$ 的决策树，每步从全部允许的符号中按目前所见到的值选择要查的一个位置。在每个叶子允许输出其余所有符号的任意实多项式，总次数至多预先固定的 $d$。在每对的**实际签律**内投影到该树的读数空间，记为 $\Pi$。则
$$
     \boxed{\begin{aligned}
          \|\Pi Q\|_2^2 &\lesssim_{d,\eta,\theta} t^{-\eta}
                                           \qquad(\text{逐对}),\\
          \mathcal A_{t,r}((Q-\Pi Q)\mathbf1_E)
                                    &\gtrsim_{\eta,\theta}\tau^{-1}t^{6\eta},\\
          \mathcal A_{t,r}((Q-\Pi Q)^2)
                                    &\gtrsim_{\eta,\theta}\tau^{-1}t^{-1+33\eta}.
          \end{aligned}}                                            \tag{1}
$$
若每个叶子只输出常数，甚至有 $\|\Pi Q-\mathbb E Q\|_\infty\lesssim_\eta R^{-\eta/2}$。这允许任意一棵固定树，或事先抽取独立种子后固定。未对所有不同树的输出再取线性张成。

## 证明

设一叶事件为 $A$，这条分支上实际查了 $k$ 枚不同符号。任取叶上的多项式 $f$。因为 $m^3\ge Y$ 对充分慢的 $\tau\downarrow0$ 成立，且挖孔及两端互距保证全部符号和两端的间隔至少 $m$，可用[逐份赋值 (1)](twinleaf.md#结论)。第一步和每一步自选的符号位置都已由这片叶子确定，故
$$
   \begin{aligned}
         2^k\mathbb E[\mathbf1_A f^2]&=(1+O_{d,\eta}(R^{-\eta/2}))
                                                  \mathbb E f^2,\\
         2^k\mathbb E[Q\mathbf1_A f^2]&\le \mathbb E[Q f^2]
                                      +C_{d,\eta}R^{-\eta/2}\mathbb E f^2.
   \end{aligned}
$$
$f$ 在右边按该叶选定的系数固定后使用，但不对已查符号条件化。横距 $x_{ij}\in[r,2r)$ 与[逐份赋值](twinleaf.md)的总距离可比，若大于一则只付固定倍数。对右边用[远对加权的平方](twinpoly.md#结论)，$\epsilon=\eta$，由 $r\ge t^{8\eta}/2$ 得 $\mathbb E[Q f^2]\lesssim_{d,\eta}t^{-\eta}\mathbb E f^2$。故对全部叶子求和，总输出 $F$ 满足
$$
               \mathbb E[Q F^2]\lesssim_{d,\eta}t^{-\eta}\mathbb E F^2 .
$$
应用于 $F=\Pi Q$，按 $Q$ 加权的 Cauchy 及 $\mathbb E Q\lesssim1$ 即得 (1) 首行。叶上常数的情形直接由逐份赋值的两个等式相除得到。

最后 $\Pr(E)\lesssim t^{1-27\eta}$，故每一对的 $\mathbb E[|\Pi Q|\mathbf1_E]\lesssim t^{1/2-14\eta}$。这比 $t^{6\eta}$ 小一正幂。扣去这份费用，再从 $\mathcal A_{t,r}(Q^2)$ 中扣投影平方，按[双空孔下界](twinsparse.md#必须检出的异常量)得到其余两行。
