# 在整个近高斯实场区预测自然单位的二荷涨落

**研究推导，待复核。** 对固定有限 $N\ge3$，主磁场沿一个方向趋于无穷。这里只要求主磁对数矩母函数与方差二次项的相对误差趋零，不限定场强乘亏损四次方根有界。用[余模报告](free.md)、[电阻树](../nullcone/tree.md)及[普通桥亲和度](../plateau/affinity.md)控制全段的二访。结论按磁系数的平方定标，若 $b_R/g_R\to0$ 不直接给出较细的二荷单位下的误差。

## 结论

在[极点剖面](profile.md#结论)的三维最近邻零场单位球面、偶周期磁化率端点、指定周期热力学极限、W 和可积二荷纪录上使用同一主窗。$Y_i=w_i s_i$，一轴二点阵 $K$ 满足 $Kv=v>0$，$\|v\|=1$，$M=v^\top Y$。取任意单位实色方向 $n$，按 $e^{h n\cdot M}$ 乘原图归一，记期望为 $\pi_h$。置
$$
    a=h^2/2,\qquad L(a)=\langle e^{h n\cdot M}\rangle_0,\qquad
    \epsilon(a)=1-(\log L)(a)/a,\qquad \mu=(\log L)'(a).
$$
若 $h\to\infty$ 且 $\epsilon(a)\to0$，则
$$
        M-\mu h n\ \Longrightarrow\ \mathcal N(0,I_N).
$$
对任意实对称无迹矩阵 $B$，记 $D_B=\sum_iY_i^\top B Y_i$，$c=\lim\alpha b_R/g_R$。有
$$
 \boxed{\qquad
     h^{-1}(D_B-\pi_h D_B)-2c(Bn)\cdot (M-\mu h n)
                              \longrightarrow0 .
      \qquad}                                                       \tag{1}
$$
两式都允许取任意固定次数矩，(1) 的绝对值乘固定正数再取指数的均值趋于一。特别 $h=o(d^{-1/2})$ 且 $h\to\infty$ 足够，因为 $\epsilon(a)\le ad/2$。这里按各图的真实均值定心，没有将 $\pi_h D_B$ 直接换成 $c_{0,R}h^2 n^\top B n$。

## 横向谱的代价由主磁亏损支付

令 $G_h$ 为任一横轴的二点矩阵。沿所取格点列，在全部 $h\ge0$ 一致有
$$
        G_h v\le v,\qquad
        \boxed{\quad\|G_h\|_{\rm HS}^2\le C(1+a\epsilon(a)).\quad}    \tag{2}
$$
首式见[横向谱和 (2)](refill.md#任意实场下横向平方谱和)。读取一份 $\pi_h$ 下的 $P Y$ 加独立标准高斯，$P=I-vv^\top$。密度相对于标准噪声的平方积分是两份独立带场信号的 $\exp\langle P Y,PY'\rangle$ 的均值。由[余模的高斯包络 (1)](free.md#一致的高斯包络)，这至多为
$$
                C\,e^{2a} L(a)^{-2}=C e^{2a\epsilon(a)} .
$$
因此其到标准噪声的相对熵至多 $C_0+2a\epsilon(a)$。只看一根横轴，均值为零，协方差为 $I+PG_hP$。同协方差高斯的相对熵是下界，因 $\|G_h\|_{\rm op}\le1$，下界至少 $c_1\|PG_hP\|_{\rm HS}^2$。剩下至多两个秩一项由算子范数控制。

## 带实场的一条桥

以下只须有限铁磁图，取同样的主窗单位。用 $d\Pi$ 表原图 $F,F$ 普通桥概率，其中 $F_i=w_iv_i$，实轴用单位自旋。扣去实际时间以后，余图的同场配分比除以初图同一比，记为 $R_h$。令
$$
                  S=\tfrac12\sum_i w_i^2 T_i
$$
读该桥的各点实际时间。则有小常数 $c_2>0$ 使
$$
       \boxed{\qquad
             \int e^{c_2 S}R_h\,d\Pi\le C\qquad(h\ge0).
              \qquad}                                               \tag{3}
$$
当 $N=3$ 时常数允许依赖初图的平方谱和上界。确实分成横向平面和场轴，按[两块反序](../continuation/weight/pole.md#与纵向场正交的两根轴)的同一证明，横向任意两点矩在场下不增。用[横轴永久式的时间尾 (8)](../continuation/space/pole.md#普通平方和控制整桥的指数尾)，相应二荷权为 $w_i^2$，场下的平方谱和因而统一有界，得 (3)。

### 三根空轴的电阻树

设 $N\ge4$。给定 $p$ 次读数的格点表 $i_1,\ldots,i_p$，允许重复。用 $p+2$ 个顶点，首尾各放一根 $M$ 腿，其余各放两根 $Y_{i_j}/v_{i_j}$ 腿。所有源都在同一三维横向子空间。记各顶点的单腿列为 $X_b$，令 $A_{bd}$ 为两列同一实轴的 $\pi_h$ 二点。则 $A$ 非负，首尾之间、磁端到任一内部点都至多为一。内部两点间为
$$
                  \frac{G_h(i_b,i_d)}{v_{i_b}v_{i_d}} .
$$
对概率权 $v_i^2$ 有行和至多一。

指定将全部编号腿配成一条遍历这些顶点的链，取其未染色权。即两根腿之间经普通边直接相接，未标记部分用真实场。所有这类配法的权和至多
$$
                     C_3^{p+2}\sum_{\mathcal T}
                                 \prod_{bd\in\mathcal T} A_{bd},    \tag{4}
$$
$\mathcal T$ 遍历编号顶点上的生成树。这里直接在有限图说明，以免用到格距极限后的逐点插入。

取 $A_{bd}+\delta$ 作完全图电导，$\delta>0$。将一处电势固定为零，取其余电势 $t_b$ 为删去这一行列的 Laplace 矩阵的逆所给的中心高斯。记 $R_{bd}=\mathbb E(t_b-t_d)^2$。沿用[电阻的零向量](../nullcone/tree.md#用零向量实现电阻)，在三根横轴里取单位实方向 $e$ 和与之正交的单位圆上的 $u_b$，令
$$
  u_b=\frac{(1-t_b^2,2t_b)}{1+t_b^2},
      \qquad l_b=(1+t_b^2)(e+\mathrm i u_b)/\sqrt2 .
$$
于是 $l_b\cdot l_d=(t_b-t_d)^2$，含同一编号时为零。固定电势，$H=\sum_b l_b\cdot X_b$ 有
$$
     \pi_h e^H\le\exp(\pi_h H^2/2),\qquad
           \pi_h H^2/2=\sum_{b<d} A_{bd}(t_b-t_d)^2 .
$$
确实用 $e$ 作时间方向，原来的实场只是[实锥](../../continuity/cone-source.md#实铁磁图)的横向实平移。标签组合系数非负，沿 $H$ 的单参数配分是虚零点的偶整函数，奇次项由横向共同翻号消失。根乘积给上界。各配对项非负，原场腿不能接这些标签，故可以只留所需次数和链，次数阶乘一共付 $2^p$。每条链的乘子是各边电势差平方之积。

如[生成树的行列式证明](../nullcone/tree.md#用零向量实现电阻)，对所有电势取对数均值。一边的对数乘子均值为 $\log R_{bd}$ 加绝对常数，另一边的指数均值至多 $p+1$，对正项和使用对数和指数函数的凸性。每条链本身为生成树，故由 Hadamard 及矩阵树等式，沿它的电阻乘积至少为总树权的倒数。求得 (4)，再送 $\delta\downarrow0$。

以 $v_{i_j}^2$ 对各内部点求和，消去所有单腿的分母。每棵树上先去掉一条首尾之间唯一路上的边，具体去掉靠近首端的一条，费用至多一。剩下两树各自以一个磁端为根，逐叶用行和得上界一。树数 $(p+2)^p\le C_4^{p+1}p!$，故求和结果至多 $C_5^{p+1}p!$。按[实际时间切口](../traceaxis/active.md#一访的矩阵)，$\int S^p R_h\,d\Pi$ 只需其中每种次序的一份链。具体地，插入 $w_i^2T_i/2$ 将路切成在 $i$ 结束和开始的两段，各放一根 $Y_i$ 腿；重复标记时按先后次序取有区别的标号，全排列之和给原幂。即便格点相同，时间重合也是零测集。这就证明 (3)。

## 二访与涨落

回到所取的格点列，取第一轴为 $n$，第二轴为任一垂直方向。令
$$
         Q=\sum_i(Y_i^1+\mathrm i Y_i^2)^2,\qquad
         Q_\perp=\sum_i(Y_i^2+\mathrm iY_i^3)^2 .
$$
由[一访与二访公式 (3)](../continuation/space/pole.md#一访的损失)（该处的一访时间取 $2S$），
$$
 \begin{aligned}
     \pi_h Q&=h^2 c_a,\qquad c_a=\int S R_h\,d\Pi,\\
     \pi_h |Q|^2-\pi_h Q^2
                  &=\pi_h|Q_\perp|^2+4h^2\int S^2R_h\,d\Pi,\qquad
                                      \pi_h Q^2\le(\pi_h Q)^2 .
 \end{aligned}                                                       \tag{5}
$$
在 $h\to\infty,\ \epsilon(a)\to0$ 时，
$$
        c_a\longrightarrow c,\qquad
         \limsup\int S^2 R_h\,d\Pi\le 2c^2,\qquad
                     h^{-2}\pi_h|Q_\perp|^2\longrightarrow0 .
$$
前两项因[亲和度 (2)](../plateau/affinity.md#两个实场)给
$\int(\sqrt{R_h}-1)^2d\Pi\le 1-\mu\le2\epsilon(a)$。用 (3) 及 Cauchy，两个积分都可换成零场值。零场一访由[磁混合矩](quench.md#零场初值)给出。二访用[零场常数比较](../continuation/space/pole.md#二访的常数与临界应用)，其中 $[h^2]\pi_h|Q|^2\to8c^2$，由 $K v=v$ 及[无余项](../blocktilt/vanish.md)；在主空间只须计算 $c^2\mathbb E |(Z_1+h)+\mathrm i Z_2|^4$ 的二次项。最后一项可对两根空轴用[中心二荷 (1)](half.md#一根空轴)，其 $r_i$、均值都为零，故只付 $C\|G_h\|_{\rm HS}^2$，再用 (2)。

于是 (5) 给实部和虚部的方差各至多 $(4c^2+o(1))h^2$。沿场求导，按[一访损失的凸性](../continuation/space/pole.md#一访的损失)有 $\operatorname{Cov}_{\pi_h}(\Re Q,M_1)/h\to2c$。转动场方向给 $\operatorname{Cov}_{\pi_h}(\Im Q,M_2)/h=2c_a$。主磁各轴的方差趋于一，确实纵向方差是 $\mu+2a\mu'$，根乘积逐项给 $0\le-a\mu'\le1-\mu$，横向方差为 $\mu$。在 $h n$ 上再加任一固定实向量时，这些比较沿整段一致成立，因为 $1-\mu$ 的根和式在自变量增为两倍时至多增为两倍。积分对数矩母函数的 Hessian 即得所述中心磁高斯极限。

两次方差比较都取等，给出 (1) 在含场轴的各平方差和交乘上的二阶收敛。两根横轴的无迹二次式本身除以 $h$ 后在二阶趋零，已由上面的 $Q_\perp$ 读出。故 (1) 对全部 $B$ 成立。最后用[中心二荷指数矩 (3)](half.md#任意主磁场)和同一主磁的中心实源界给收敛所需的一致可积性。
