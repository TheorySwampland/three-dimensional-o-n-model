# 许多分离盒的补偿与同一条桥的远处预测

**研究推导，待复核。** 采用[上一批的周期端点、态和单位](../decay/README.md#模型和量词)。固定有限 $N\ge3$，在[可积二荷纪录 (1)](../decay/fast.md#结果)选出的无穷子列、端窗、分离盒 $I$ 上讨论。特别是 $p>3/2$ 时有这样的选择。这里没有证明该增长条件，也没有假设 W。固定 $R$ 后选依赖 $R$ 的充分大偶周期体积。

上一批的单个稀有事件能拆成许多**同时发生**的局部稀有事件。各盒的互信息之和至少按亏损的负幂增长。要使全体访问集合的互信息比这个和小很多，单桥必须能从远处的访问集合预测本盒内很细的读数。以下给出两条桥均须有此性质的同一批盒。

## 事件与结论

取[固定四枚端窗腿](../decay/fast.md#定量信息及给定第一条桥的版本)的 $D$、$Q$、$\mu$、$P=\mu\otimes\mu$，分别为较大窗标准化四阶亏损、同图两条指定桥的归一律、原图单桥律及两条独立桥的律。写 $X,Y$ 为两条桥分别在 $RI$ 的访问集合。以下小量均指 $D\to0$。可用[单窗替换](../decay/one.md#一个预先固定的体窗即可)把上界参数 $D$ 改为端窗亏损的平方根乘足够大的常数。设
$$
 \begin{gathered}
  \rho<\lambda<3/2,\qquad \alpha=3-2\lambda,\qquad
  h=\lceil (D+R^{-1})^{1/16}\rceil_{\rm dyad},\quad L=\log(1/h),\\
  H=\lceil h^\theta\rceil_{\rm dyad},\qquad 0<\theta<\gamma/8 .
 \end{gathered}
$$
其中 $\rho>1$ 是纪录指数，$0<\gamma\le1/2$ 为[独立相遇 (3)](../meeting/sets.md#把停留时间换成访问指示)的指数。取整向上到二进数。因 $D\gtrsim R^{-12}$，$L\asymp\log(1/D)$。令 $U$ 跑遍 $I$ 内的 $H$ 盒，$X_U,Y_U$ 为两份集合限制在 $RU$ 的读数。写 $S_{h,U},S_U,Z_{h,U}$ 为[盒平均、逐格相遇及截去极近对的盒平均](../decay/fast.md#截去一小部分近对以后)在 $U$ 内的贡献。沿用全域的分母，故分别求和得到 $S_h,S,Z_h$。

有固定 $a,c>0$，令
$$
  E_U=\{S_{h,U}-S_U>aH^3\},\qquad
  \mathcal A=\{S_h-S>c,\ \#\{U:E_U\}\ge cH^{-\alpha}\}.
$$
则
$$
 \boxed{\begin{gathered}
     Q(\mathcal A)\ge c,\qquad
     \sum_U P(E_U)\lesssim h^{2\gamma}H^{-6},\\
     \sum_U I_Q(X_U;Y_U)\gtrsim H^{-\alpha} L .
 \end{gathered}}                                                     \tag{1}
$$
在 $\mathcal A$ 中去掉 $o(1)$ 的 $Q$ 质量后，每座发生 $E_U$ 的盒都满足
$$
   \log\frac{Q_{X_U,Y_U}(X_U,Y_U)}
                 {Q_{X_U}(X_U)Q_{Y_U}(Y_U)}
                        \ge \tfrac12\gamma L .                       \tag{2}
$$
还有一批第一条完整桥 $\omega$，同时满足[旧桥结论 (10)](../decay/fast.md#定量信息及给定第一条桥的版本)，其 $\mu$ 概率和 $Q$ 第一边缘概率均有正底。给定每条这样的旧桥，记 $Q_\omega$ 为同图第二桥律，$\mu_U$ 为原单桥在 $RU$ 的访问集合律。则
$$
 \boxed{\quad
    Q_\omega(\mathcal A_\omega)\ge c',\qquad
    \sum_U\mu_U((E_U)_\omega)\le h^\gamma,\qquad
    \sum_U D_{\rm KL}((Q_\omega)_{Y_U}\Vert\mu_U)
                         \gtrsim H^{-\alpha}L .
       \quad}                                                       \tag{3}
$$

## 截去极近对后的局部二阶矩

在[相遇上界 (8)](../decay/fast.md#截去一小部分近对以后)中对两座 $h$ 盒另要求同属于一个 $U$，得
$$
               \sum_U\mathbb E_Q Z_{h,U}^2\lesssim H^\alpha .       \tag{4}
$$
确实，中心距离超过 $16h$ 的档只须求到 $C H$，因而求和为
$\sum_{16h<r/R\le CH}(r/R)^{3-2\lambda}\lesssim H^\alpha$，$r$ 按二进档取值。例外位置表的总费用至多
$C h^{-6-4\rho}D\le C h^{10-4\rho}\lesssim H^\alpha$。对中心距离至多 $16h$ 的两座盒，取 $0<\epsilon<\lambda-\rho$，在原证明的好集上，每座盒 $C$ 的贡献至多
$h^{-3}h^{2(3-\rho-\epsilon)}=h^{3-2\rho-2\epsilon}\le h^\alpha$。邻居数有界，总贡献的一阶矩有界，故近档二阶求和为 $O(h^\alpha)$。坏集仍用任意高次幂小的概率和总量高矩。归一化只付常数。

由该文 (9)，$\mathbb E_Q(Z_h-S)\ge4c_0$，$\mathbb E_Q Z_h^2\lesssim 1$。所以 $\{Z_h-S\ge 2c_0\}$ 有正概率下界。由 (4) 及 Markov 可在其中保留固定正概率使 $\sum_U Z_{h,U}^2\le C H^\alpha$。取 $a|I|\le c_0$。没有发生 $E_U$ 的盒贡献 $Z_{h,U}-S_U\le aH^3$，其余盒的 $Z_{h,U}$ 之和至少为 $c_0$。故由 Cauchy 至少 $c H^{-\alpha}$ 座盒发生 $E_U$。

在独立律下，令 $F,F'$ 为[两份访问密度](../meeting/sets.md#把停留时间换成访问指示)，$T=1-P_h$ 为扣除 $h$ 盒均值的投影。$T$ 与乘 $\mathbf1_U$ 交换。因此
$$
    S_U-S_{h,U}=\langle\mathbf1_U TF,TF'\rangle,\qquad
    \sum_U\mathbb E_P(S_U-S_{h,U})^2
       \le\mathbb E_P(S-S_h)^2\lesssim h^{2\gamma}.
$$
中间的不等式因为右端展开后的任意交叉项为 $\mathbb E_P[TF(x)TF(y)]$ 的平方在 $U\times U'$ 上的积分，非负。Chebyshev 得 (1) 的概率和。

## 局部信息与同一批旧桥

两份 $Q$ 边缘距 $\mu$ 的变差均为 $O(\sqrt D)$。于是置 $P_U^*=Q_{X_U}\otimes Q_{Y_U}$，有
$$
    \sum_U P_U^*(E_U)\lesssim h^{2\gamma}H^{-6}+H^{-3}h^8
                   =o(h^\gamma).
$$
在 $E_U$ 上违反 (2) 的 $Q$ 概率至多 $h^{-\gamma/2} P_U^*(E_U)$，可同时去掉。为避免累加负的对数似然，用相对熵变分式的检验 $\gamma L\,\mathbf1_{E_U}$，得
$$
   I_Q(X_U;Y_U)\ge \gamma L Q(E_U)-h^{-\gamma} P_U^*(E_U).
$$
求和即证 (1)。

取 $B=\{Z_h-S\ge 2c_0,\ \sum_U Z_{h,U}^2\le C H^\alpha\}\subset\mathcal A$，具有正下界。为同时保留给定第一桥后的正均值，可按如下顺序选常数。先由 (9) 及条件 Jensen 取第一边缘概率有正底的一批 $\omega$，在其上
$\mathbb E_{Q_\omega}(Z_h-S)\ge 3c_0$ 且 $\mathbb E_{Q_\omega} Z_h^2\le C_1$。再由 (4) 放大 $C_2$，仍在一批正概率旧桥上有 $\sum_U\mathbb E_{Q_\omega} Z_{h,U}^2\le C_2 H^\alpha$。对条件分布重复上面的 Cauchy 和 Markov，取 $C$ 充分大，使 $Q_\omega(B_\omega)$ 有正底。由于 $\sum_U P(E_U)=o(h^\gamma)$，对 $\mu$ 用 Markov 可同时保证 (3) 中的概率和，再用变差换回 $Q$ 边缘。对这些旧桥逐个用检验 $\gamma L\mathbf1_{(E_U)_\omega}$ 并求和，得 (3) 末式。剩下的[旧桥证明 (11) 以后](../decay/fast.md#定量信息及给定第一条桥的版本)只再去掉趋零的例外及超过足够大常数倍期望的总量，故同一批可满足该处的 (10)，常数允许减小。

## 能否把这些信息量加起来

下面给出一种精确的障碍。固定 $0<\epsilon<\alpha/3$，按 $H$ 盒的三个格坐标分别模 $\lceil 2H^{-\epsilon}\rceil$ 分色，颜色数至多 $C H^{-3\epsilon}$，同色不同盒的距离至少 $H^{1-\epsilon}$。每色内部任取预定次序，允许各尺度不同。记 $U^-$ 为同色已排在 $U$ 前面的盒族。对单桥报告 $X$ 写
$$
    J_U(X)=\log
       \frac{\mu(X_U\mid X_{U^-})}{\mu_U(X_U)} .
$$
这是在实际取值上的概率比，全用**原图单桥律**，没有用另一条桥。对于 $Q$ 读到的两份报告也照此式分别计算，因为 $Q\ll P$。记整份集合报告的对数似然为
$$
    \ell=\log\frac{Q_{X,Y}(X,Y)}{\mu_X(X)\mu_Y(Y)}
$$
其中 $\mu_X,\mu_Y$ 均为原单桥在 $RI$ 的报告律。

在 $\mathcal A$ 中除去 $o(1)$ 的 $Q$ 质量后，有固定常数 $c_1,c_2>0$ 使下列两项至少一项成立。
$$
 \boxed{\begin{aligned}
    &\ell\ \ge c_1 H^{-\alpha+3\epsilon} L ,\\
    &\text{或}\quad
       \#\{U:E_U,\ \min(J_U(X),J_U(Y))\ge\gamma L/4\}
                         \ge c_2 H^{-\alpha} .
 \end{aligned}}                                                     \tag{5}
$$
首项的分母可换成两个 $Q$ 边缘的乘积，减小 $c_1$。也可在 (5) 的证明中仅把 (1) 的事件 $\mathcal A$ 换成任何保证同样多座盒发生 $E_U$ 的事件。

为证，先固定第一份报告 $X$。由 (1) 可以去掉 $o(1)$ 的 $Q$ 质量使
$\sum_U\mu_U((E_U)_X)\le h^\gamma$。固定一个颜色，先在独立参考律下逐盒读 $Y_U$。给定此前同色报告，若
$$
           E_U\ \text{发生且}\ J_U(Y)<\gamma L/4 ,
$$
则在这部分取值上单桥条件律不超过其无条件律乘 $h^{-\gamma/4}$。因此当前事件的条件概率至多为 $h^{-\gamma/4}\mu_U((E_U)_X)$。令 $n$ 为该色满足上述条件的盒数，迭代条件指数矩得
$$
        \mathbb E_P\!\left[e^{(\gamma L/4)n}\mid X\right]
            \le \exp\left(h^{-\gamma/2}\sum_U\mu_U((E_U)_X)\right)
            \le \exp(h^{\gamma/2}).
$$
若各色的此类盒合计至少 $cH^{-\alpha}/4$，至少一色的 $n$ 达到 $c' H^{-\alpha+3\epsilon}$。并上颜色，再交换两份报告，各自保留第一步的好集。于是 $\mathcal A$ 中 (5) 后项失败且两份报告都好的部分，其 $P$ 概率至多
$$
                  \exp[-c'' H^{-\alpha+3\epsilon}L].
$$
这里取 $c_2=c/2$。在 $\ell<c_1 H^{-\alpha+3\epsilon} L$ 上，$Q$ 概率至多多出 $\exp(c_1 H^{-\alpha+3\epsilon}L)$ 倍，选 $c_1<c''$ 即可。由于两个 $Q$ 边缘距原单桥变差趋零，两项边缘对数似然均依 $Q$ 概率趋零，得分母替换。

因此作为**单桥充分条件**，若有
$$
    \mu\{\#\{U:J_U(X)\ge\gamma L/4\}\ge c_2 H^{-\alpha}\}=o(1),
                                                                    \tag{6}
$$
则 $I_Q(X;Y)\gtrsim H^{-\alpha+3\epsilon} L$。确实 (5) 首项以正概率成立，而对数似然负部的平均至多 $1/e$。相同理由在只考虑 $\mathcal A$ 的子事件时也适用。特别地，此时在同一批正概率样本上，[给定两份集合之后的重数报告和配分差](../scales/bit.md#先给定两份完整访问集合)可把原来的 $\log(1/D)$ 费用提高到 $c H^{-\alpha+3\epsilon}L$ 的量级。具体可取事件 $\{\ell\ge c_1 H^{-\alpha+3\epsilon}L\}\cap\mathcal A$，其 $P$ 概率至多 $\exp[-c_1 H^{-\alpha+3\epsilon} L]$，在所引的事件版配分差中代入即可。

(6) 可以由真正的单桥远处信息估计推出。例如若某个固定 $A<\infty$ 给出
$$
      \sup_U\mathbb E_\mu e^{s J_U(X)}\lesssim H^{-A}
                 \qquad(s>0\text{ 固定}),
$$
且允许先固定 $s,A$ 再取充分小的 $\theta$，则并界的费用至多 $C H^{-3-A} h^{s\gamma/4}=o(1)$。只控制每个固定阶数的时间矩尚不提供这样的报告密度界。本文没有证明 (6)，也没有把 (1) 中局部信息量的和当作完整互信息的无条件下界。

## 只用单桥在远处条件化后的二阶核

另有比报告密度更直接的充分条件。仍取上述分色及预定次序。在原单桥律下，给定同色前序各盒的访问集合，用 $F$ 表这条桥的访问密度，$T=1-P_h$。在 $L^2(U)$ 中令
$$
      M_U(X)=
       \mathbb E_\mu[(\mathbf1_U T F)\otimes(\mathbf1_U T F)
                                                     \mid X_{U^-}].
$$
它是条件二阶原点矩，未减条件均值。若
$$
        \boxed{\qquad \sum_U \mathbb E_\mu\|M_U(X)\|_{\rm HS}^2
                                =o(H^{10-\alpha}),\qquad}            \tag{7}
$$
则仍有 $I_Q(X;Y)\gtrsim H^{-\alpha+3\epsilon}L$，并有 (5) 首项的正概率检验。无条件二阶核满足
$\sum_U\|\mathbb E_\mu M_U(X)\|_{\rm HS}^2\lesssim h^{2\gamma}=o(H^{10-\alpha})$，由 (1) 证明中的独立二阶和式。因此 (7) 中只须补条件二阶核的涨落上界。若能先取得一致的任一正幂 $O(h^\delta)$，可再选充分小的 $\theta$。此处需要上界对于随 $\theta$ 改变的分色和先读盒仍有效。

为证，在每个颜色内同时读两条桥。在 $P$ 下，给定两份同色前序报告，此时 $E_U$ 的条件概率记为 $q_U$。条件独立、Chebyshev 和算子 Cauchy 给出
$$
   a^2 H^6 q_U
      \le \operatorname{tr}\big(M_U(X)M_U(Y)\big)
      \le \tfrac12\left(\|M_U(X)\|_{\rm HS}^2+\|M_U(Y)\|_{\rm HS}^2\right).
                                                                    \tag{8}
$$
这些条件概率作为历史的函数也能在 $Q$ 样本上计算。按 (5) 的证明，只计发生 $E_U$ 且 $q_U<H^4$ 的盒。对单色内这样的盒数 $n$，因每步条件概率至多 $H^4$，有
$\mathbb E_P\exp(n\log(1/H))\le \exp(C H^{-3}H^3)\le C'$。
因此除 $o(1)$ 的 $Q$ 例外外，凡 $\mathcal A$ 发生且 (5) 首项失败，至少 $cH^{-\alpha}/2$ 座盒同时有 $E_U$ 及 $q_U\ge H^4$。这里可再次减小 $c_1$，因为 $\log(1/H)\asymp_\theta L$。代入 (8)，至少一条桥的报告满足
$$
                 \sum_U\|M_U(X)\|_{\rm HS}^2\ge c' H^{10-\alpha}
$$
或 $Y$ 的对应式。若 (7) 成立，Markov 及单桥边缘的变差比较排除了这项。无需对条件二阶核在 $Q$ 下直接估计期望。

等价地，(7) 左侧逐盒可用原单桥律先读一份前序报告，再给定此报告独立延续两份本盒报告，取 $S_U-S_{h,U}$ 的平方期望，最后对 $U$ 求和。此处的两份报告共享外部资料，正是与已证独立二阶和式之间的差别。本文未证明 (7)。
