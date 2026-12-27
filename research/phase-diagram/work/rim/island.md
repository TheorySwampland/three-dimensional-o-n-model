# 对任意大的一批小盒同时拆分两色振幅

研究推导，待复核。将[任意次热浴的两张表](separate.md)中的每处改成一个完整小盒。关键在于用**局部同号概率的对数**代替各点导数上界的和。这个对数的指数矩只需原图的接线和只切一色的比较，余下的同时小量用两色的交比亏损。

## 结论

三维最近邻 XY 在 $\beta_\chi$，有限自由格图，可删弱。取若干中心 $x_i$，彼此以及到远端 $F$ 的最大范数距离均至少 $100r$，$r\ge1$。$S_i\subset x_i+Q_b$，$1\le b\le r/8$。在 $S=\bigcup_i S_i$ 上按[两张表试验](separate.md#结论)取样，报告 $D=S^c$ 的全部振幅及远端 $F$ 的全部真自旋。允许各种所列的更新及额外的远端同色合并。对 $0<\epsilon<4\gamma-2$，任意两种试验报告律的总变差满足
$$
 \boxed{\qquad
      \|\mathcal L_1-\mathcal L_2\|_{\rm TV}
        \le C_\epsilon (b/r)^{4\gamma-\epsilon}
              \sum_{i,j}\left(1+\frac{|x_i-x_j|_\infty}{r}
                                                  \right)^{-4\gamma}.
         \qquad}                                                    \tag{1}
$$
特别对固定张格面上 $m$ 处，右边至多 $C_\epsilon m (b/r)^{4\gamma-\epsilon}$。没有付每盒点数。下述证明可将 $(b/r)^{4\gamma-\epsilon}$ 换成 $(b/r)^{4\gamma}(1+\log(r/b))^2$。

## 随局部振幅变化的标量上界

给出全表 $a=X^2$ 后，以 $B_i=x_i+Q_r$ 为本色符号自由图，$P_i=x_i+Q_{2b}$，$V_i$ 为 $B_i$ 最外一层。对 $Z=X,Y$，令
$$
       H_i^Z=\log
       \frac{\mu^Z_{B_i}(W_{P_i},W_{V_i})}
                    {\mu^Z_{B_i}(W_{P_i})\mu^Z_{B_i}(W_{V_i})}
                     \ge0 .
$$
$\mu^Z_{B_i}$ 在**未加任何接线**的诱导图上，$W_A$ 表本色在 $A$ 全同号，端内的一切原有普通边都保留。固定 $a_D$ 后，$H_i^Z$ 只依赖 $S_i$ 的未给部分。

令 $p_Z$ 表用全图及允许的 $F$ 上附加合并算出的远端号律。对 $u\le v$ 两份 $a_S$，有
$$
 \begin{aligned}
    \|p_Z(v)-p_Z(u)\|_1 &\le 2(L_Z(v)-L_Z(u)),\\
           L_X&=-\sum_i H_i^X,\qquad L_Y=\sum_i H_i^Y .
 \end{aligned}                                                       \tag{2}
$$
两标量均不减。确实先以本色某一条强度 $K_e$ 增大为例，$e$ 接触 $S_i$，故 $e\subset P_i$。按[局部得分](gateaux.md#一个有界区域内的最坏改动)，$\partial_{K_e}p_Z$ 的正部质量至多为本色在 $F$ 全同号与未合并时的边乘积均值之差。前者不超过将 $V_i$ 全同号时的均值，用 Griffiths 补上等号以及接好后的分隔。后者不小于只保留 $B_i$ 的自由符号均值。故上界恰为
$$
            \partial_{K_e}\log\mu^Z_{B_i}(W_{V_i})
                         =-\partial_{K_e}H_i^Z .
$$
后一步因给定 $W_{P_i}$ 后改变 $e$ 不动任何概率。对第一色沿增大的 $a_S$ 积分，对第二色反向积分，即得 (2)。允许边强为零或振幅取端值，先在开区间积分再取极限即可。

## 小盒外层没有实际切开

令期望仍按真实振幅 $\lambda$，小盒外层不会先切开。我们有
$$
 \begin{aligned}
              E e^{H_i^Z/2}&\le C,\\
     E[(1-e^{-H_i^X})(1-e^{-H_j^Y})]&\le C (b/r)^{4\gamma}
                                             \quad\text{所有 }i,j .
 \end{aligned}                                                       \tag{3}
$$
第二式先把各自两端的内部边都去掉，只会变大，再用[删去端内作用 (1)](../../../ising-to-o-n/work/xy-cft/density/bare.md)。$i=j$ 时用同表乘积，$i\ne j$ 时两环互离，各色单独付一次。固定小宽比用一即可。

为证首式，记 $\mu$ 为全图未合并的给定振幅符号律。写 $h_{\rm 全}$ 为用 $\mu$ 计算的 $W_{P_i},W_{V_i}$ 概率交比。$V_i$ 已经同号时，$W_{P_i}$ 的概率在全图及小盒图相同，故
$$
             e^{H_i^Z}
                 =h_{\rm 全}\cdot
                         \frac{\mu(W_{P_i})}{\mu^Z_{B_i}(W_{P_i})}.
$$
第一项的均值由[原图接线矩 (1)](../../../ising-to-o-n/work/xy-cft/clock/wire.md#可以读哪一批资料)控制，必要时将 $b/r$ 的上限从 $1/8$ 改小到 $1/16$。在固定的较大宽比，可直接用[一道分隔 (3)](../../../ising-to-o-n/work/xy-cft/clock/wire.md#一道分隔的平均)，此处 $P_i$ 半径至多 $r/4$。第二项是只在 $B_i$ 外沿撤去本色出边前后，$W_{P_i}$ 概率的比。其均值由同一[只切一色的证明](../../../ising-to-o-n/work/xy-cft/clock/wire.md#一道分隔的平均)控制。具体地，在 $W_{P_i}$ 给定后的振幅律中，切去本色出边只会降低本色平方振幅，所以切后条件概率的倒数的期望只会增加。于是第二项的均值至多为 $W_{P_i}$ 在原图和切后图中的两份退火概率之比。切后图中把 $V_i$ 全钉另一色正向，只会进一步压低该同号概率，此时原切边作用本就为零。由[单轴未归一比较](../../../ising-to-o-n/work/xy-cft/risk/background.md)及固定比例分片，其代价有统一上界。对两项作 Cauchy 得首式。

因此也有
$$
             E[H_i^X H_j^Y]\le
                       C (b/r)^{4\gamma}(1+\log(r/b))^2.            \tag{4}
$$
事实上两项都不超过 $A$ 时，乘积受 $(1+A)^2(1-e^{-H_i^X})(1-e^{-H_j^Y})$ 上盖，若有一项超过 $A$ 则余项按首式至多 $C e^{-c A}$，取 $A=C_1(1+\log(r/b))$ 即可。

## 协方差随两盒分开而减小

给定 $a_D$，$a_S$ 条件律为 $\nu$。由 (2) 及[有序耦合与鞅差 (3)](separate.md#只用条件振幅的正关联)，任意更新后的报告律与条件独立复制的总变差至多
$$
                     C E\operatorname{Cov}_\nu(L_X,L_Y).
$$
所引证明只用 (2) 中两个标量不减，完全不需要是坐标线性函数。同盒项直接由 (4) 的两份变量及条件 FKG 处理。具体地，
$$
  E\operatorname{Cov}_\nu(-H_i^X,H_i^Y)
        \le E[(E_\nu H_i^X)(E_\nu H_i^Y)] .
$$
这个乘积**不小于** $E[H_i^X H_i^Y]$，故这里尚须用两色同时的上界。用 $q_i^Z$ 表将 $P_i,V_i$ 两端内部作用全删后的交比亏损，$1-e^{-H_i^Z}\le q_i^Z$。$q_i^Z$ 只读 $a_D$，因为 $S_i$ 距 $P_i$ 最外层至少一步。于是对来自任意两份有共同 $a_D$、各自有正确边缘的表，(3) 仍成立，首式逐表，第二式直接用 $q_i^X q_j^Y$。按相同截断，(4) 对这种乘积同样成立，正好给出所需同盒界。

异盒时固定 $A=(B_i\cup B_j)\cap D$。给定 $a_A$ 而尚未给 $a_{D\setminus A}$，$-H_i^X,H_j^Y$ 分别随自己的未给坐标不减，故
$$
    E[\operatorname{Cov}_\nu(-H_i^X,H_j^Y)\mid a_A]
               \le \operatorname{Cov}(-H_i^X,H_j^Y\mid a_A).
$$
对右端用[两处无号记录的交比](../../../ising-to-o-n/work/xy-cft/stress/label.md)，在各自小盒的振幅记录中再给本侧的 $a_A$。条件联合密度对条件边缘乘积在 $\exp(\pm C T(B_i,B_j)^2)$ 之间。由[两端分别串联](separate.md#两端各自付一次小接线)，$T(B_i,B_j)^2\le C(r/|x_i-x_j|_\infty)^{4\gamma}$。故
$$
  \operatorname{Cov}(-H_i^X,H_j^Y\mid a_A)
       \le C(r/|x_i-x_j|_\infty)^{4\gamma}
                          E[H_i^XH_j^Y\mid a_A].
$$
这里用了两函数的非负性以及密度比的双侧界。用 (4) 求和即得 (1) 及其对数版本。

这个比较不要求在各小盒内保留一个代表点，允许整个小盒的振幅作两次独立抽样。不过小盒间必须有足够宽的共同振幅区域，尚不能将互相紧邻的小盒直接接成整面。
