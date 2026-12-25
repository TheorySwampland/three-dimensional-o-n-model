# 停时后只看净流过截面的条件概率

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。沿用[自适应容量记录](../radial/tilt.md#看过部分记录以后)和[停下时的外部多项式](../radial/port.md#把对角项认作自由流的事件)。这里不限制停下时总出容量。即使外部未知的总次数很高，也可以只看全部外点净流和都为零的条件概率。另可选少量外点，在这些点上逐个排除两列的差别，也可以只排除在给定集合上的总差非零。

## 记录和检验

记 $\eta$ 为任意 Gibbs 态，$\pi$ 为平移不变自由态，$L_\eta(R)$ 为[删点配分比](flow.md#结论)。每份有限停止历史 $h$ 给出已读的点集 $R$、触边容量和 $R$ 上的次数。$F$ 为 $R$ 的外邻。写
$$
    d_j=\sum_{i\sim j,\ i\in R} q_{ij},\qquad j\in F ,
$$
采用从 $i$ 向 $j$ 计正的净流 $q$。只在 $\pi$ 下作此净流解读。令 $B$ 表示所有 $d_j=0$。对任意 $T\subseteq F$ 令 $B_T$ 表示所有 $j\in T$ 有 $d_j=0$，故 $B_F=B$ 及 $B_\varnothing$ 为全事件。按停止历史作条件化，写
$$
        b=\Pr_\pi(B\mid h),\qquad
        c_T=\Pr_\pi(B_T\mid h).
$$
取 $\rho=\exp(-12\beta)$。有
$$
 \boxed{\qquad
    \mathbb E_\pi \left[\mathbf1_{\{\text{有限时停}\}} L_\eta(R)
            \max_{T\subseteq F}\rho^{|T|} (2b-c_T)_+ \right]\le1 .
         \qquad}                                                     \tag{1}
$$
其中也允许 $T$ 为空，此时 $c_T=1$。与[只留相同外次幂](../radial/port.md#结论)不同，(1) 没有按总出容量付费。若给定 $h$ 后净流过界的机会小于一半，就已有不用任何外点的严格正系数。也允许只需排除在少量外点出现的差别，剩下的干扰质量就比 $b$ 小的情形。

## 证明

固定一份停止历史。作出到达它为止的确定选择，得到外多项式 $P(w)=\sum_a u_a w^a$，其中 $u_a\ge0$，所有 $a$ 齐次。对于 $\mu=\pi,\eta$ 记
$$
   D_\mu(R)=\mu\exp\left(-\beta\sum_{e\cap R\ne\varnothing} C_e\right),
$$
用 $\mu'$ 表示作该删边重权后剩余图的自旋律。由[停止历史的正交投影](../radial/port.md#把对角项认作自由流的事件)，
$$
    \Pr_\mu(h)=D_\mu(R)\,\mu'(|P|^2).
$$
若有额外独立随机数，可先将它们全部固定。写 $Z=\pi'(|P|^2)>0$。两列在外点的次幂为 $a,a'$ 时，其差正是上面的 $d$，统一改符号也不影响以下条件。因此
$$
    b Z=\sum_a u_a^2,\qquad
    c_T Z=\sum_{a_T=a'_T}
              u_a u_{a'}\,\pi'(w^{a-a'}).
$$
在有限自由图中可逐边还原净流后核实，再对固定历史取极限。$\pi'$ 是删点图的自由态。

将 $T$ 上各位置作独立均匀转动，记平均为 $U_T$。对于每个这样的转动，$\eta'$ 在这些点的原始 Gibbs 条件密度之比不小于 $\rho^{|T|}$。这只是每条受影响边在指数中最多改变 $2\beta$。故
$$
       \eta'(|P|^2)\ge \rho^{|T|}\eta'(U_T |P|^2).
$$
被积式中只有 $a_T=a'_T$ 的项留下。由[局部削弱后仍有逐荷比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)及取零半径的极限，
$|\eta'(w^d)|\le \pi'(w^d)$。保留相同次幂的全部正项，其余按绝对值扣除，就得
$$
         \eta'(U_T |P|^2)\ge b Z-(c_T-b)Z .
$$
与零下界合用，逐历史取最优，再将互斥历史的概率相加即得 (1)。

## 转动一片的费用

还可使若干外点同时转动。给出一张有限支撑的实角表 $\psi$，只定义在 $R$ 外，令
$$
   E(\psi)=\beta\sum_{ij:\ i\sim j,\ i,j\notin R}(\psi_i-\psi_j)^2
$$
每边计一次。定义
$$
    f(\psi)=\eta'(|P((e^{\mathrm i\psi_j}w_j)_j)|^2)/Z .
$$
逐荷比较给出 $0\le f(\psi)\le1$。对整数 $m\ge2$，
$$
         f(0)\ge f(\psi)^{m/(m-1)}
                                   \exp[-m E(\psi)/2] .             \tag{2}
$$
确实记将 $\psi$ 转回时的 Gibbs 密度增量为 $e^{V_\psi}$，由变量替换有
$$
       f(\psi)=\eta'(|P|^2 e^{V_\psi})/Z .
$$
逐边对余弦差使用二阶导数下界，得 $m V_\psi\le V_{m\psi}+m(m-1)E(\psi)/2$。对测度 $|P|^2d\eta'/Z$ 用 Hölder，最后用 $f(m\psi)\le1$ 即得 (2)。

例如可在看过 $h$ 后挑选一族有限支撑的整数表 $\phi^1,\ldots,\phi^s$，令
$$
   c_\phi=\Pr_\pi\big(\langle d,\phi^a\rangle=0
                             \text{ 对全部 }1\le a\le s\mid h\big),
    \qquad
   E_*=\max_{\theta\in[-\pi,\pi]^s} E\Big(\sum_a\theta_a\phi^a\Big).
$$
内积只在 $F$ 上求和。按 $\theta$ 作均匀平均，和上一节一样有 $\mathbb E_\theta f(\sum_a\theta_a\phi^a)\ge 2b-c_\phi$。因而 (1) 中的最大值还可同时和
$$
                   e^{-m E_*/2}(2b-c_\phi)_+^{m/(m-1)}
$$
比较取大。若只用一个有限集的指示表，$E_*$ 正比于该集在删点图中的割边数，所需检查的是净流进入该集的代数和。允许割边之外任意多的内部点。这里所说的净流进入只算从 $R$ 发来的部分。

## 两种使用方式

单点 $x$ 起步时，若有一列试验几乎必然有限时停且 $\Pr_\pi(B)\to1$，则 $L_\eta(\{x\})=1$。因为在 (1) 取 $T$ 为空，$\mathbb E_\pi(2b-1)_+\to1$，再用删点比单调性即可。此时由[单键严格性](../../../ising-to-o-n/work/ising-ii/prism/strict.md)得到唯一性。这个判据允许试验在仍有出容量时就停，不能用潜在净流直接作停止决定。

更一般地，若 $\eta\ne\pi$，要求停下时包含 $Q_r$。按[删盒增长的反射改进](../radial/growth.md#由反射进一步提高指数)，(1) 右边除以 $L_\eta(Q_r)$ 后是 $o_\eta(r^{-2p})$，其中 $p>1$ 是普通二点严格幂的指数。特别地，对任意 $\epsilon>0$ 和整数 $m\ge0$，
$$
   \Pr_\pi\left(\text{有限时停且有 }T,\quad
            |T|\le m,\quad c_T\le 2b-\epsilon\right)
                   \le \epsilon^{-1} e^{12\beta m}\,o_\eta(r^{-2p}).
$$
这里只用 $\pi$ 及确定的算法。还没有给出使这些检验成功的读点策略。
