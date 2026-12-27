# 任意纵向正系数作用与一根较强的轴

研究推导，待复核。直接使用[剥腿](peel.md)、[多项式整星](powers.md)、[多星比较](sleeve.md)和[森林上的纵向字](lace.md)。这里允许整张图上加入纵轴的多点作用。横向各轴仍须等价，不引入第二组方向不同的场。

取三、四分量单位球面，有限图作用为
$$
           \mathcal H=\sum_{ij} J_{ij}s_i\cdot s_j+
                         \sum_\alpha t_\alpha \prod_j X_j^{p_{\alpha j}},
           \qquad J,t\ge0,\quad p_{\alpha j}\in\mathbb Z_{\ge0}.
$$
有限个多项式项中包含单点场和势。例如每条边允许单独取 $J^X_{ij}\ge J^\perp_{ij}\ge0$，差额放在第二组。设 $F$ 为任意非负系数纵坐标多项式，$Y$ 为一根横轴，记
$$
        d_i=\operatorname{Cov}(F,X_i^2+Y_i^2),\quad
        U_\alpha=\prod_j X_j^{p_{\alpha j}} .
$$
只在所考察的点 $i$ 限制下列局部数据。相接的正强度普通边及非零纵向项的总数至多 $\Delta$，强度之和至多 $B$，每个相接纵向项的**总次**至多 $l$。对 $F$ 只要求关于 $X_i$ 的次数至多 $m$。则
$$
 \boxed{\begin{aligned}
       E[X_i\partial_{X_i}F]
        &+\sum_{\alpha:p_{\alpha i}>0}p_{\alpha i}t_\alpha
                      \operatorname{Cov}(F,U_\alpha)\\
        &+\sum_j J_{ij}\operatorname{Cov}(F,X_iX_j-(N-1)Y_iY_j)
                   \le C_{B,\Delta,l,m} d_i .
 \end{aligned}}                                                     \tag{1}
$$
左边各项带所列符号均非负。下面的条件协方差和重复标记的估计本身不要求局部度数或相邻位置的作用有界。

## 纵向项的平方可以支付每个位置

本模型中，给定单处 $a=X_j^2$ 后，任意两个纵向非负系数多项式的条件协方差非负，各自条件均值非负不减。按[钉两号的证明](peel.md#任意实坐标字的条件协方差与剥腿)，每个新增作用都在第一块的非负类中，增加 $a$ 时本点外因子也只会增大，而且所有作用仍有共同横向转动对称。于是该页 (2) 和[逐点剥尽 (2)](lace.md#先把每处次数降到零或一)的第一步仍成立。其中若只剥一对，单项费用就是 $\operatorname{Cov}(F,X_j^2)$。

反向地，记 $W=\prod_j X_j^{n_j}$，$d=\sum_j n_j$。对任一 $n_j>0$ 有
$$
           \operatorname{Cov}(F,W^2)
                    \ge N^{1-d}\operatorname{Cov}(F,X_j^2).         \tag{2}
$$
确实给定 $a=X_j^2$，写 $g(a)=E[F\mid a]$，$w(a)=E[\prod_{k\ne j} X_k^{2n_k}\mid a]$。条件协方差非负，只须比较 $\operatorname{Cov}(g,a^{n_j} w)$ 与 $\operatorname{Cov}(g,a)$。若 $a>b$，则
$$
     a^{n_j}w(a)-b^{n_j}w(b)\ge (a-b)a^{n_j-1} w(a).
$$
对两份独立边缘 $\nu$，函数
$$
            u(a)=\int_{b<a}(g(a)-g(b))(a-b)\,d\nu(b)
$$
不减且非负。将上式与 $g(a)-g(b)$ 相乘积分后，用 $u$ 和 $a^{n_j-1}w$ 的正关联，即得到至少 $\nu(a^{n_j-1}w)\operatorname{Cov}(g,a)$。这一均值至少为 $N^{1-d}$，因为 $E X_k^2\ge1/N$ 且实坐标偶次乘积有正关联。单点下界可在同一普通图上从无纵向附加作用时的 $1/N$ 出发，按双副本正性加入全部纵向项。

## 删点后按作用的种类剥去重复对

用[双长度](peel.md#先到含场轴再只补很短的横向长度)的 $u,v,G,Z$，本点 $X_i=\sigma\sqrt u$，另一块长度 $\sqrt v$。$Z^2\partial_uG,-Z^2\partial_vG$ 的幂系数仍非负，因为每个新项是第一块非负类，只在 $2u\partial_u$ 时额外乘其在 $i$ 处的次数。

在 $v=0$ 时所有本点作用之和恰为
$$
           \sum_{\alpha=1}^D c_\alpha(\sigma\sqrt u)^{r_\alpha}W_\alpha ,
$$
其中含普通键贡献，$D\le\Delta$，$\sum c_\alpha\le B$，$1\le r_\alpha\le l$，$W_\alpha$ 为其余点的纵向单项式，次数至多 $l$，可为一。这里可先放大 $l$ 至二。写 $F=\sum_{r=0}^m X_i^r F_r$。对次数向量 $k=(k_1,\ldots,k_D)$ 记
$$
     w_k=\prod_\alpha\frac{c_\alpha^{k_\alpha}}{k_\alpha!},\qquad
     R_k=\sum_\alpha r_\alpha k_\alpha,\qquad
     V_k=\prod_\alpha W_\alpha^{k_\alpha}.
$$
在删去 $i$ 的图上取右侧的均值及协方差，有
$$
 \begin{aligned}
   P(u)&=\frac{Z(u,0)}{Z(0,0)}[G(u,0)-G(0,0)]\\
       &=\sum_{R_k\ {\rm 偶}}w_k u^{R_k/2}\operatorname{Cov}(F_0,V_k)\\
       &\quad+\sum_{r=1}^m
          \sum_{R_k+r\ {\rm 偶}} w_k u^{(R_k+r)/2} E[F_r V_k].
 \end{aligned}                                                       \tag{3}
$$
令 $\bar k_\alpha=k_\alpha\bmod 2$。由同点剥腿和 (2)，
$$
 \begin{aligned}
     E[F_r V_k]&\le E[F_r V_{\bar k}],\\
     \operatorname{Cov}(F_0,V_k)
       &\le\operatorname{Cov}(F_0,V_{\bar k})
            + C_l\sum_{\alpha:k_\alpha\ge2}
                         k_\alpha\operatorname{Cov}(F_0,W_\alpha^2).
 \end{aligned}
$$
每剥去一份 $W_\alpha^2$，只剥了至多 $l$ 对同点腿，若 $W_\alpha=1$ 则不需费用。关键是 $W_\alpha^2$ 本身就在 (3) 中，只需取 $k=2e_\alpha$，不要求邻点另有独立的场或二次作用。

于是 $P'(1)\le C_{B,\Delta,l,m}P(1)$。确实 $R_k$ 与 $R_{\bar k}$ 同奇偶，$R_k\le l|k|$。对固定 $\bar k$，$\sum_{k:k\bmod 2=\bar k} (1+|k|) w_k\le C_{B,\Delta}w_{\bar k}$，由减掉各处的零或一次后对余下指数直接求和即得。另有 $\sum_{k:k_\alpha\ge2} |k| k_\alpha w_k\le C_B c_\alpha^2$，减去 $\alpha$ 的两次即可。两项由 (3) 的相应低次系数支付。

接着[上端短段及阈值估计 (4)–(6)](peel.md)原样使用。本点 $X_i$ 改长度时，$X_i\partial_{X_i}\mathcal H$ 的附加项恰是 $p_{\alpha i}t_\alpha U_\alpha$，模总计至多 $lB$，所以恢复边缘的协方差仍受控。最后横轴等价和两块键符号不变，即证 (1)。

## 多星和一般奇偶选择

设在 $S$ 上各处都有上述局部界。将实际长度 $r_j$ 乘 $e^{s_j},\, |s_j|\le L$，所有作用和 $F$ 都代入实际坐标。此时 $d_j$ 按本点活动平方**比例**取协方差。则[多星 (1)、(3)、(4) 与本点全阶 (6)](sleeve.md)仍成立。事实上给定两块平方比例后，所有新增 $U_\alpha$ 都是第一块的余弦词正组合，前因子为半径的非负幂。对数配分的异点混合导数只是原有同号协方差、同项强度的非负混合导数乘其角均值之和。故格条件和给定表后的各项单调性不变。只改含场分量所在块的长度时，对数配分导数仍递增，绝对值至多 $l B$。两种逐块导数对 $E F$ 的费用由 (1) 支付。这里另一块仍只含普通作用。放大 $S$ 上所有长度后，一项强度至多放大 $e^{l L}$，所以原证明中的常数仍然可用。

还有一项不要求 $F$ 的次数上界的后果。取支在 $S$ 的一批可选项，包括下列两类，要求其强度至少为 $\eta>0$。

* 普通边 $ij$ 给纵轴字 $X_iX_j$。
* 正系数纵向项直接给 $U_\alpha$，包括单点场。

将这些字的次数向量按模二送入 $\mathbb F_2^S$，取其线性张成 $V$。设 $M$ 是 $S$ 上任一纵坐标乘积，次数模二在 $V$ 内。则
$$
        \boxed{\qquad
           0\le\operatorname{Cov}(F,M)
                \le C_{B,\Delta,l,\eta}^{\,|S|}\max_{j\in S}d_j .
                \qquad}                                             \tag{4}
$$
确实可从可选项中选出至多 $|S|$ 个不重复的字，乘积与 $M$ 的次数同奇偶。先设 $F$ 不读 $S$，在[森林比较](lace.md)中用此选择代替树边。各点剥尽至零或一次，反向放大长度并添回偶次幂，即得所选字的积，度数总和至多 $l|S|$。普通边照[逐边公式 (4)](lace.md#逐条使用真边)处理，横轴等价仍在。若所选的是 $U_\alpha$，就直接对 $t_\alpha$ 微分，以其强度的双倍图支付未归一导数。余下的 $\operatorname{Cov}(F,U_\alpha)$ 用 (1) 和 $t_\alpha\ge\eta$ 支付。每个中间图的未归一 $d_i$ 仍由全部长度放大四倍压住，原因是每个加倍项至少有一枚外腿在 $S$ 且所有系数非负。再用上段的多星界，常数只需 $m=0$。

对 $F$ 中读到 $S$ 的各项，沿用[符号比较](lace.md#不限制-f-的次数且允许把一枚真场当作端点)。纵向符号多出了非负系数的符号乘积相互作用，Ising 的两项相关不等式仍然适用。也可直接用两复制的半和、半差，它们的单点实矩非负，乘积的和差按偶次、奇次展开。各处绝对坐标至少为 $1/2$ 时，所选每项的符号均值至少为 $\tanh(2^{-l}\eta)$，故所用乘积有 $c^{|S|}$ 下界。本点条件密度比较与给定 $X_j^2$ 的单调性均不变，证 (4)。
