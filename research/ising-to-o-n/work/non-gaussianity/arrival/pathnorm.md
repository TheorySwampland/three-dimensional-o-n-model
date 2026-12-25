# 在一条真实桥的时间上控制整张末图磁核

**研究推导，待复核。** 三维最近邻铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。把[两枚时间之间的末图磁能量](../stair/energy.md)改成沿路的算子范数，允许看完路径后才选时段、位置集和系数。关键是把各枚时间都改成三根不同实色的乘积，其中一根留给末图，另两根沿原桥交替。高矩只在能量分散时使用。

## 结论

记 $G(i,j)=\langle z_i\bar z_j\rangle$，$b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle$，$z=s^1+\mathrm i s^2$。写
$$
      p=\limsup_{r\to\infty}\log_r(r^3 b_r),\qquad
      x=\limsup_{r\to\infty}\log_r\sum_{j\in Q_r}G(0,j).
$$
由[时间与普通增长](../twoplane/budget.md)及[严格幂次增益](../summable/strict.md)有 $1\le p\le x<2$。不需要 W。以下也可把 $p,x$ 换成给出相同幂上界的数。

用 $\mu_{w f}$ 表从格点 $w$ 到 $f$ 的未归一[真实普通桥](../traceaxis/active.md)，$T_i$ 为总实际时间，$q_*=\mathbf1-T$，$G_*$ 是此末图上含实际半径的普通磁核。$R\ge2$，固定 $C$，两端在 $Q_{CR}$。写 $T|_D$ 为对角阵。

对任意 $\epsilon,M>0$，除去质量 $O(R^{-M})$ 的路径，下列结论同时成立。令 $D\subset Q_{CR}$ 为任一边长 $d$ 的格盒或任一单格厚的坐标面上边长 $d$ 的方片，维数分别为 $k=3,2$。则
$$
 \boxed{\qquad
       \|\sqrt{T|_D}\ G_*\sqrt{T|_D}\|_{\rm op}
                  \le C_\epsilon R^\epsilon d^{\gamma_k},
           \qquad
       \gamma_k=\left(k-3+p+\frac{x-3}{2}\right)_+ .
         \qquad}                                                   \tag{1}
$$
也可在这里将 $T_i$ 换成 $\widetilde T_i=-\log q_{*,i}$。先在有限偶周期图使用，图可依赖 $R$ 取充分大，然后取热力学极限。允许多项式个预定选择、端点混合和多项式稀少筛选，预先提高 $M$ 即可。特别在 $p\le3/2$ 时，即使横向跨度达到 $R$，一张真面上也只须 $R^\epsilon$。对任意 $0\le t_i\le T_i\mathbf1_D(i)$ 有
$$
               G_*(t,t)\le C_\epsilon R^\epsilon d^{\gamma_k}
                                        \sum_i t_i .               \tag{2}
$$
与[真面片的时间 (1)](../replica/recordtime.md#任意一层的局部时间)合用即可给任一后选片段的能量上界。

## 分离位置的高矩

取三根正交实色 $X,Y,Z$，各含因子 $\sqrt2$。固定整数 $m\ge1$，取 $2m$ 处格点 $i_1,\ldots,i_{2m}$。有
$$
 \begin{aligned}
 \int \prod_{\ell=1}^{2m}T_{i_\ell}
             \prod_{a=1}^m G_*(i_{2a-1},i_{2a})\,d\mu_{wf}
     &\le
        \left\langle X_w X_f
               \prod_{\ell=1}^{2m}(X_{i_\ell}Y_{i_\ell}Z_{i_\ell})
                    \right\rangle\\
     &\le
        \left\langle X_w X_f\prod_{\ell=1}^{2m}X_{i_\ell}\right\rangle
        \left\langle\prod_{\ell=1}^{2m}Y_{i_\ell}Z_{i_\ell}\right\rangle .
 \end{aligned}                                                       \tag{3}
$$
先在末图上用[一根轴的正关联](../../os/vector/cluster.md#振幅单调差与正链权)，把诸 $G_*$ 的积上控为全部 $Z$ 腿的同一磁矩。确实给定两块振幅，实轴所在块是一维或二维，非负同轴单项式的乘积比较由 Griffiths 或 Ginibre 以及振幅格条件即得。把全部标记时刻按路上次序排列。给从 $w$ 开始的第一段涂 $X$ 色，此后各段交替涂 $Y,X$，最后一段为 $X$ 色。每个标记点恰留下 $X,Y$ 各一枚。切开的所有段及未动 $Z$ 矩都是首行右端的指定实色配对，按[时间切口](../traceaxis/active.md#普通链的绝对时间)系数为一。不同的有标号次序由从 $w$ 沿配对走并在标记处换色唯一认出，故可以相加。这里只在各 $i_\ell$ 及外腿带独立编号时计算。

次行用 $Y,Z$ 为同一平面，其余轴含 $X$，给定两块振幅以后两份角平均独立。$Y_i Z_i$ 是平面双荷的虚部。其偶数枚的乘积均值写成正负各半的双荷表之和，每份系数非负，随该平面的各处半径不减。另一块的同轴矩则与它反序，故可用[两块条件比较](../amplitude/tilt.md#另一块的整张条件矩表)。

设 $i_\ell$ 在同一 $D$ 中，彼此和到两外端的距离都至少为 $c d$，其中 $c>0$ 固定。对任意小 $\delta>0$，(3) 的上界至多
$$
                       C_{c,m,\delta}
               \big(d^{x-3+\delta} d^{2(p-3+\delta)}\big)^m .       \tag{4}
$$
事实上，[逐对配磁腿](../stair/point.md#实轴的逐个配对)至少给 $m$ 对长距离，轴值上界 $g_{\lfloor c d\rfloor}\lesssim_{c,\delta}d^{x-3+\delta}$ 用盒和与位置比较。双荷表直接用[分离逐点估计 (1)](../twoplane/envelope.md#分离多点)，取 $\rho>3-p$ 即可。$c d$ 小于一时把常数放大。先固定 $R,m,c$，原图的有限个测试都可传回足够大周期盒。

## 用最大特征值排除集中

定一份路径和 $k$。令 $A_D=\sqrt{T|_D}\,G_*\sqrt{T|_D}$，$\lambda_D=\|A_D\|_{\rm op}$，$\sigma=\gamma_k+2\delta>0$。在上述全部 $D$ 中选择 $\lambda_D/d^\sigma$ 最大的一个，记 $\lambda=\lambda_D$。只考虑 $\lambda>0$ 的情形。取非负最大特征向量 $v$，$\|v\|_2=1$，在 $D^2$ 上放概率
$$
               \pi(i,j)=v_i A_D(i,j)v_j/\lambda .
$$
其两边缘均为 $v_i^2$。对 $D$ 内任一边长 $l$ 的小胞 $B$（同维），令 $v_B=\mathbf1_B v$，则
$$
 \begin{aligned}
     \lambda\|v_B\|_2^2&=v_B^* A_D v
           \le\sqrt{\lambda\lambda_B}\|v_B\|_2,\\
                \sum_{i\in B}v_i^2&\le(l/d)^\sigma,\\
              \pi(B\times B)&\le (l/d)^\sigma\|v_B\|_2^2 .
 \end{aligned}                                                      \tag{5}
$$
第一式用末图协方差的半正定性。取 $l=\lceil 4cd\rceil$，可用有界重叠的这些小胞盖住全部距离小于 $cd$ 的点对。具体将各坐标以 $\lceil cd\rceil$ 分段，合并相邻两段再在大胞内补齐长度即可。先固定 $m,\delta$，取 $c$ 充分小，再令 $d\ge1/c$。独立抽 $m$ 对，至少有一半的概率全部 $2m$ 处满足 (4) 的分离条件。
确实每一对内部用 (5) 末式求和；不同对之间及到 $w,f$ 用边缘和 (5) 第二式，再对至多 $C m^2$ 个限制求并。

令 $\sum'$ 仅对满足分离条件的有序位置表求和。Cauchy 及 $0\le G_*(i,j)\le1$ 给出
$$
    \tfrac14\lambda^{2m}
         \le\left(\sum'\prod_{\ell=1}^{2m}v_{i_\ell}
                         \prod_{a=1}^m A_D(i_{2a-1},i_{2a})\right)^2
         \le\sum'\prod_{\ell=1}^{2m}T_{i_\ell}
                         \prod_{a=1}^m G_*(i_{2a-1},i_{2a}) .
$$
这一步的右侧不含随机特征向量。对每个固定 $D$，由 (4) 右侧在桥上的积分至多
$$
       C_{m,\delta,c}\big(d^{2k+x-3+2(p-3)+3\delta}\big)^m
                   \le C_{m,\delta,c} d^{2m\sigma}.
$$
故在该 $D$ 达到最大比值且 $\lambda>R^\delta d^\sigma$ 时，质量至多 $C_{m,\delta,c} R^{-2m\delta}$。先选 $m$ 使 $2m\delta>M+6$，再取 $c$，便可对所有 $D$ 求并。$d<1/c$ 用 $\lambda\le |D|$。取 $4\delta<\epsilon$，已得 (1) 的 $T$ 版。

由[单点占时的 Beta 律](../armmass/sweep.md#指定一点的条件占时)，除去 $O(R^{-M})$ 的质量，可在整座大盒内同时要求 $q_{*,i}\ge R^{-C_M}$。于是 $\widetilde T_i\le C'_M\log(2R)\,T_i$，对角合同只须另付该因子。取 $t_i/\sqrt{T_i}$ 作向量，在零时间处取零，就得到 (2)。

(1) 给出任意依赖路径的权 $a,b$ 之间的
$$
     |G_*(a T|_D,b T|_D)|
            \lesssim R^\epsilon d^{\gamma_k}
                    \left(\sum_D a_i^2 T_i\sum_D b_i^2 T_i\right)^{1/2}.
$$
同样适用于对数时间。这里每个子集使用同一个末图磁核。

## 任意固定数目的时段

还能在 (1) 和 (2) 中同时换用任意固定数目的时间区间之并 $I$，将 $T$ 改成 $T^I$（仅在 $I$ 内积分），$\widetilde T$ 改成 $-\log(1-T^I)$，$G_*$ 改成
$$
                            G_{\mathbf1-T^I} .
$$
对选取的区间只要求非起终处的切口位置在 $Q_{CR}$ 内，允许看完全部路径再选。特别包括任意前缀、只扣两外段以及只扣中段。此处每次给出的是一整张矩阵的界，矩阵内所有点对用同一个 $I$。

先令各段均以完整的停留为单位。每处切断一条边，固定这些边及朝向，用[最后一步分解](../slow/energy.md#可任意选择已到达的前缀)把保留的各段先读完，其余段接回的总质量至多一。按指定边计数包括全部可能的切口，每条边支付有界因子，有多项式个边表。因此只需对固定数目的指定普通桥共同扣量证明 $T$ 版，起终点可在大盒及其近邻。证明 (3) 时只标记其中一条桥，其它完整桥均给 $X$ 色，右侧多有限枚 $X$ 腿。令参与最大化的矩阵用该条桥自己的时间、全部桥的共同末图。让分离位置同时避开全部外腿，(4) 仍成立，故可对每条桥分别用同一证明。将各桥时间合并用
$$
     \|\sqrt S\,G_*\sqrt S\|=\|G_*^{1/2} S G_*^{1/2}\|
$$
及次可加性即可。

对停留中间的切口，把相交的停留整个算入 $I$。扩张后多算的时间只在有界数目的格点。改动这些点的半径只改变有限条边，在方向变量上两种 Gibbs 密度之比有共同上界。故对这些点以外的任意向量，磁二次型至多放大固定倍数。被改动点的主块用迹上界即可，合并两主块用半正定性。最后对原始整条桥用一次前述 Beta 尾界，便可同时将所有选段的时间换成对数时间。
