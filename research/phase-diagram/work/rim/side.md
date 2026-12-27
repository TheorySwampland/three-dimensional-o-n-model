# 两个端面各自都要有高费用的返回开迹

**研究推导，待复核。** 依[真实球面散度](radial.md)、[两臂的上盖](contact.md)及[实际柱的低角谱](../oneaxis/angular.md)。以下 $N\ge5,\ m_*(\beta)=0$，三维最近邻铁磁。取原端距 $n$、截面积 $S\asymp n^2$ 的有限四图，按[有限延伸和齐次场](../oneaxis/radial.md#有限延伸和齐次场)在每侧任选零层或 $n$ 层延伸。设普通自由立方盒的固定中心有沿柱轴不平移不变的聚点。

## 实际柱与强场的截断

用[整柱小场](../oneaxis/shell.md#整柱求和)的 $\theta>0$，取
$$
      w=n^{-2+2\theta}\log^{-2\theta}(2n),\qquad
      L=t\mathbf1_{\rm 左端},\quad R=s\mathbf1_{\rm 右端},\qquad
      h=w+L+R
$$
在整个柱上加 $hT$，$T=Z^1$。固定一根空轴 $Y$，令 $K_{ij}=\mathbb E Y_iY_j$。可沿子列每次选出**一张**有限图、两个 $n^{-2}\le t,s\le C_*$，同时满足
$$
       \Gamma=L^{\mathsf T}KR\ge c\,n/\log(2n),\qquad
          n^{-3}\sum_i\mathbb E T_i\lesssim(\log(2n)/n)^{2\theta}.
                                                                    \tag{1}
$$
$C_*$ 是常数，可依赖异常子列的下界。事实上[同轴的四图选样 (1)](../oneaxis/angular.md#场和半径)中未加两端场时，四图对数交比至少 $c_*n\log n$，加至两端锁定时交比为零。补充说明大端场如何截去。对每张实际图，
$$
 \left|\partial_t\partial_s\log Z_{\rm 柱}\right|
  \le \frac{CS}{\sqrt{(1+t)(1+s)}}\,
              \min\left(\frac1t,\frac1s,\frac C{nts}\right).
$$
用[强场端点 (7)](../../../ising-to-o-n/work/ising-ii/cavity.md#强场端点的额外衰减)，其中端点本来的 $w$ 与端场同向。再用 $K h=\mathbb E T$，及[逐表角速度 (3)](../oneaxis/angular.md#固定表的证明)在 $k=N$ 时只留相隔的两端项。故 $\max(t,s)>C_*$ 区域的绝对积分至多 $C C_*^{-1/2}n\log(2n)$，足以取 $C_*$ 充分大。端场小于 $n^{-2}$ 时在剩下的有界区间只付 $O(\log n)$，用 $S\min(1/t,1/s)$ 积分即可。剩余方形按 $d\log t\,d\log s$ 选择单个样本，第一式来自同轴协方差支配。第二式由整柱小场估计对这张图同样成立。

## 只读一道高斯切口

取 $2\le d\le N-1$，取包含 $T$、正交于 $Y$ 的 $d$ 维块 $Z$，$x_i=|Z_i|$。对 $\ell=L,R$ 分别作[径向积分 (2)](radial.md#指定源的散度)得到 $A_i^\ell$。令 $I$ 为位于原端距中间三分之一内的任一固定正比例子带，以下常数可依赖此比例。横截面点用 $a$ 表示。在 $k,k+1$ 两层都在 $I$ 的单位步中取区间 $1/4\le u\le3/4$，记 $\tau=k+u$。写
$$
 \Xi_\tau=(1-u)s_k+u s_{k+1}
           +\sqrt{u(1-u)/\beta}\ \xi ,\qquad
 B^{\ell}_{\tau,a}
      = \mathbb E[(1-u)x_{k,a} A_{k,a}^\ell+
                     u x_{k+1,a} A_{k+1,a}^\ell\mid\Xi_\tau] ,
$$
这里 $s_k$ 是全层真实自旋，$\xi$ 是独立标准高斯。积分仅走上述区间的并。则每个 $\ell=L,R$ 各自都满足
$$
 \boxed{\quad
  \begin{aligned}
    \int\!\sum_a \mathbb E B^\ell_{\tau,a}\,d\tau
        &\le Cn^3(\log(2n)/n)^{2\theta},\\
    \int\!\sum_a \mathbb E[(B^\ell_{\tau,a})^2]\,d\tau
        &\ge c\,n^3/\log^2(2n).
  \end{aligned}
       \quad}                                                        \tag{2}
$$
第二式为下界。这里的条件均值使用一份确定精度范围的切口。还可把速度上界改为向量的条件均值模长，另见下文。将 (2) 用在同样尺寸的多个切口时，没有换一张图或另选端场。

第一式由 $\mathbb E x_i^2 A_i^\ell=(K\ell)_i\le\mathbb E T_i$ 推出。说明除去一份 $x_i$ 的代价。给定其它半径，以单点半径先验为基准，$x_i$ 的条件密度正比于 $\mathcal Z(x)$ 乘剩余块的方向配分，后一因子随 $x_i$ 至多变化固定倍数。由[单路积分 (3)](radial.md#指定源的散度)，$x_i^2(\mathbb E_x A_i^\ell)\mathcal Z(x)$ 是以 $x_i^{2m}$、$m\ge1$ 为幂次的非负系数级数。因固定先验在 $x_i\in[1/2,1]$ 有正概率且 $x_i$ 的逆一次矩有限，每个单项除去一个因子的平均代价都一致有界。故 $\mathbb E x_i A_i^\ell\lesssim\mathbb E x_i^2 A_i^\ell$。代入 (1) 即可。

为证第二式先取 $\ell=L$。沿用[角速度与右侧预测](../oneaxis/angular.md#固定表的证明)，这里只取未给定任何条件半径的 $k=N$ 情形（该处 $k$ 表角块维数）。用 $g$ 在右端及延伸为一，在柱内右侧四分之一线性降到零，置
$$
       F_R=(g h)\cdot Y,\qquad Q_\tau=\mathbb E[F_R\mid\Xi_\tau].
$$
[连续切口耗散 (2)](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)及角速度平方给
$$
       \int\mathbb E|\nabla Q_\tau|^2\,d\tau\le Cn,\qquad
       \mathbb E[(L\cdot Y)Q_\tau]=\mathbb E[(L\cdot Y)F_R]\ge\Gamma .
$$
末式用切口左右条件独立及横向核非负。现在固定噪声，用[球面散度 (1)](radial.md#指定源的散度)于 $Q_\tau$，再对噪声平均。若 $U_i^\ell$ 是该式给出的实际球面切向量（用嵌入欧氏坐标），则右端成为
$$
 \mathbb E\sum_a\nabla_a Q_\tau\cdot
       \mathbb E[(1-u)U_{k,a}^\ell+
                           u U_{k+1,a}^\ell\mid\Xi_\tau] .
$$
内层条件均值的模至多为 $B^\ell_{\tau,a}$。对时间积分并 Cauchy 得 (2)，因时间长度 $\asymp n$。对于 $\ell=R$ 用左侧预测。这里 $F_R$ 必须带上右段小场，但 $\ell=L$ 自己仅取原端场，不标中间的小场腿。

因此任意固定 $0<\eta<2\theta$，(2) 第二式可只计 $B^\ell_{\tau,a}>n^\eta$ 的部分。低值部分由第一式只付 $O(n^{3+\eta-2\theta}\log^{2\theta}(2n))$。只要在其中一侧把高值部分证到 $o(n^3/\log^2 n)$，即可排除异常。

## 同侧的轨迹必须有大交叠

按[接触集合与上盖](contact.md#两臂的上盖)写 $E=A\cup B$。给定实际配对表，两臂从 $I$ 内的一个根 $o$ 出发，**都终止于 $\ell$ 所指定的原端面场腿**，不包含延伸或小场腿。两种方向均计。真实 $N$ 维图的配对、各色及 $x$ 按[开迹联合律](radial.md#用一枚真实开迹根计算二阶矩)读取。任取 $0<\zeta<124/321$，取 $c_0>0$ 充分小，记
$$
     \mathcal B(o)=
       \{\Lambda_d R_x>n^\zeta,\quad |E|>c_0\log\log(10n)\}.
$$
则在 (1) 同一张图上，分别有
$$
 \boxed{\qquad
   \frac1{n^3}\mathbb E
        \sum_{i\in I}\sum_{o\in\mathcal O_i^\ell}
           \Lambda_d(o)R_x(k,k')\,\mathbf1_{\mathcal B(o)}
               \ge c/\log^2(2n),\qquad \ell=L,R .
        \qquad}                                                      \tag{3}
$$
也可把 $R_x$ 换成其上盖，条件同样换成上盖。给定 $d$ 后 $Z$ 块内垂直于 $T$ 的轴任选。

由 (2) 的条件 Jensen 及[两条指定臂 (5)](radial.md#用一枚真实开迹根计算二阶矩)，未删去任何根时，(3) 的左端已有所需下界。另一方面，真实图全部开迹的总访问数期望是 $O(n^{3-\rho})$，可取任意 $\rho<124/321$。确实用[开迹的内块估计 (3)、(4)](../centerlift/exit.md#全部开迹以及内块内的长圈)中开迹一项：三根受场轴可以只有一根真正加场。距端场及自由边界均至少 $l$ 的二进档用 $O(n^2/l^2)$ 个边长 $\asymp l$ 的小块覆盖，单块平均上界为 $C_Q\log(2l)[l^{-2}\log^2(2l)]^{4/Q}$，取 $Q>642/31$ 使 $8/Q>\rho$。有界距离处用有界场及局部访问矩，求和即得。故 $\Lambda_d R_x\le n^\zeta$ 的部分可取 $\rho>\zeta$ 直接删去。

最后若 $|E|\le c_0\log\log(10n)$，由 (1) 的有界端场和[费用上盖 (1)](contact.md#两臂的上盖)，
$$
    \Lambda_d R_x\le\exp\left(C\sum_{v\in E}(1+Q_v)\right),
$$
$Q_v$ 是真实图在 $v$ 的配对数。这里 $m_v\le Q_v$，根只多一。对固定 $E$ 和根位置 $i$，$u\ge 1$，
$$
   \mathbb E Q_i \exp\Big(u\sum_{v\in E}Q_v\Big)
                 \le \exp(C(|E|+1)e^{2u}).
$$
可将 $Q_i\le e^{Q_i}$，然后把接触这些点的所有边和场同时放大，按正系数展开及实际自旋的点态作用界即得。若在该集合上仍有 $\Lambda_d R_x>n^\zeta$，必有 $\sum_{v\in E}Q_v\ge c_\zeta\log n$。取 $u=(\log\log(10n))/8$，每个指定集合的加权费用至多 $\exp(-c'_\zeta\log n\log\log(10n))$。不论轨迹如何挑选集合，大小为 $l$ 的候选数至多 $(C n^3)^l$。取 $c_0$ 充分小，求和仍为小量。证得 (3)。

取 $d=N-1$ 时，只有同点重合或一边至少经过 $N-1$ 次又碰到另一臂的相邻点才计入 $E$。单臂折返而与另一臂隔开不计。这里没有估计高费用返回轨迹的总贡献。
