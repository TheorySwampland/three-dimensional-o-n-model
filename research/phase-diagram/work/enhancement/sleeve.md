# 同时改变多处长度与本点条件核的全阶比较

研究推导，待复核。直接使用[三、四分量的多项式整星](powers.md)、[两块振幅格条件](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)和[双副本](../anisotropy/replica.md)。以下沿用多项式整星的模型及 $F,d_i$。在一批点 $S$ 上要求 $h_j+\sum_kJ_{jk}\le B$，正度数至多 $\Delta$，$F$ 对每个 $X_j$ 的次数至多 $m$，其余点不加限制。记 $r_j=\sqrt{q_j}$。所有自旋取实际长度，$F$ 的系数固定。常数可读 $B,\Delta,m$。

## 同一批点的相对比较

对 $j\in S$ 同时将 $r_j$ 乘 $e^{t_j}$，$|t_j|\le L$，$j\notin S$ 时 $t_j=0$。以下 $d_i'$ 指改变后的响应，各自使用当前的 $q_i$ 归一。则
$$
 \boxed{\begin{aligned}
   e^{-C_L\sum_j |t_j|}\max_{j\in S}d_j
       &\le\max_{j\in S}d_j'\le e^{C_L\sum_j |t_j|}\max_{j\in S}d_j ,\\
   |d_i'-d_i|&\le
      (e^{C_L\sum_j|t_j|}-1)(d_i+\max_{j\in S} d_j)\qquad\text{每个 }i .
 \end{aligned}}                                                     \tag{1}
$$
第一行也可在 $\sum_j |t_j|$ 换成 $|S|\max_j|t_j|$ 后改用 $\sum_{j\in S}d_j$。$S$ 为单点时第一行就是本点自身的两侧比较。允许改后长度超过一，因为除去每处固定的放大因子后，可将其放入相接的键、场和 $F$ 的系数。这样入射上界至多乘 $e^{2L}$，次数和符号不变。

证明沿用第一圆周 $P=(X,Y)$，其余为 $Q$。记 $a_i=|P_i|^2/q_i$，全表边缘为 $\lambda$，$g=E[F\mid a]$，则 $d_i=\operatorname{Cov}_\lambda(g,a_i)$。固定表时第一块圆周上 $F$ 属于非负类，故 $g$ 非负不减。表律满足格条件。以下在各向同性点取两种导数，均将 $a$ 保持为先验坐标。

* 只将 $P_j$ 乘 $e^\tau$，包括场、外腿及本点入射键。
* 只将 $Q_j$ 乘 $e^{-\tau}$。

用点表示其中任一导数。给定表的未归一配分对数导数 $b$ 在两种情形都随表递增，且 $|b|\le B$。事实上前者是含场块的加权边均值及磁化之和，后者是另一块的负边均值之和，分别用各自的外部长度因子和角图或符号图的单调性即可。又 $\dot g\ge0$，第一种情形由圆周比较及外腿直接求导得到，第二种为零。因此
$$
       \dot{E F}=\lambda\dot g+\operatorname{Cov}_\lambda(g,b)\ge0 .
$$
记 $w=(a_i-\lambda a_i)(b-\lambda b)$。作为 $a_i,b$ 的函数，$2B a_i+b\pm w$ 均不减。于是
$$
 \begin{aligned}
     |\dot d_i|
       &\le|\operatorname{Cov}_\lambda(\dot g,a_i)|
                       +|\operatorname{Cov}_\lambda(g,w)|\\
       &\le\lambda\dot g+2B d_i+\operatorname{Cov}_\lambda(g,b)
        =2B d_i+\dot{E F}.
 \end{aligned}                                                       \tag{2}
$$
两导数之差是 $r_j\partial_{r_j}$，两个 $\dot{E F}$ 的和由[逐色整星 (1)](powers.md)支付，故
$$
             |r_j\partial_{r_j}d_i|\le C(d_i+d_j).                   \tag{3}
$$
沿 $r_j(s)=e^{s t_j}r_j$ 对 $0\le s\le1$ 应用此式。在 $S$ 上取最大值后双向用 Gronwall 即得第一行。另将任一 $i$ 添入取最大值的集合，再积分 (3) 给第二行。对 (3) 在 $i\in S$ 求和同理。这个证明全程只在各向同性点调用整星界。

若只缩短长度，即使缩到零，也有
$$
                d_i'\le e^{C |S|}d_i\qquad\text{每个 }i .               \tag{4}
$$
确实 $Z^2 d_i$ 对各长度有非负系数，由双副本对 $F$ 与 $a_i$ 的差展开即得。配分比只付局部总能量上界。在零处仍按 $a_i$ 的原先验取值，或用连续极限。

## 沿真边传到相邻点

若 $i,j\in S$ 相邻，则
$$
                d_i\ge c\,J_{ij}^{\,2}q_i q_j\, d_j .                \tag{5}
$$
按[单端费用](passive.md#不动活动平面的上尾比较)的条件序，在给定表的另一块仅留边 $ij$ 即得单位角点积均值至少为
$c J_{ij}\sqrt{q_i q_j(1-a_i)(1-a_j)}$，第二块为一轴时用 $\tanh$。故在表的开立方体内
$$
            \partial_{a_i}\partial_{a_j}\log
                \frac{d\lambda}{d\lambda_{\rm 先验}}
                        \ge c J_{ij}^2 q_i q_j .
$$
实际微分时只需保留 $ij$ 自身强度的混合导数乘单位角均值，其余项为同块非负协方差或第一块的同号量。给定 $a_j=t$，余表满足格条件，$\partial_t$ 对数密度减去 $c J_{ij}^2 q_iq_j a_i$ 后仍随余表递增。又 $a_i$ 的整点条件律与先验一致可比，故
$$
        \frac{d}{dt}\lambda(a_i\mid a_j=t)
          \ge c J_{ij}^2 q_i q_j \operatorname{Var}(a_i\mid a_j=t)
          \ge c' J_{ij}^2 q_i q_j .
$$
将 $d_i$ 对 $a_j$ 条件化，条件协方差非负，$\lambda(g\mid a_j=t)$ 不减，遂得 (5)。因而若 $S$ 由 $J_{ij}\sqrt{q_iq_j}\ge\eta>0$ 的边连通，(1) 对每个 $i\in S$ 给出
$$
           e^{-C_{L,\eta}|S|} d_i\le d_i'\le e^{C_{L,\eta}|S|} d_i.
$$
这里未要求 $S$ 外部的长度有下界。

## 本点任意固定阶的条件导数

取 $S=\{i\}$，按[本点双长度](peel.md#先到含场轴再只补很短的横向长度)定义 $G(u,v),Z(u,v)$，三分量删去最后的零。每个固定 $R\ge1$、每对整数 $k,l\ge0$，$k+l\ge1$，都有
$$
 \boxed{\qquad
   \sup_{0\le u,v\le R}
       \left|\partial_u^k\partial_v^l G(u,v)\right|
                               \le C_{R,k,l}\,d_i .\qquad}            \tag{6}
$$
这里 $d_i$ 只在原图取值。特别地，对 $a=X_i^2/q_i$，
$$
         \sup_{0\le a\le1}|E[F\mid a]-E F|\le C d_i .
$$

事实上将 $q_i$ 放大到 $T q_i$，其中 $T=6R$，由 (1) 放大后的本点响应至多 $C_R d_i$。放大图条件于含场坐标的平方比例 $a$，对应均值为 $\phi_T(a)=G(Ta,T(1-a))$，非负不减。边缘仍与 $\operatorname{Beta}(1/2,(N-1)/2)$ 一致可比。对 $\operatorname{Cov}(\phi_T(a),a)$ 用阈值分解，$[1/3,2/3]$ 内每个阈值核都有统一正底，故
$$
        \int_{1/3}^{2/3}\phi_T'(a)\,da\le C_R d_i .
$$
由[幂系数的符号](powers.md)，
$$
      A=Z^2\partial_u G,\qquad B_1=-Z^2\partial_v G
$$
各有非负整幂级数，故上述积分在乘常数后至少给出
$(A+B_1)(2R,2R)/Z(0,0)^2$。于是 $A,B_1$ 除以 $Z(0,0)^2$ 后在双复盘 $|u|,|v|\le2R$ 内模都至多 $C_Rd_i$。$Z/Z(0,0)$ 在同一盘有界，在实矩形上有正底，都是因为改动只读有界的本点作用。用 Cauchy 和实矩形上的商求导得到 (6)。

若只将 $q_i$ 缩至 $s q_i$，$0\le s\le1$，同一论证还给 $d_i'\le C s d_i$。此时只需用 (6) 的一阶界估计 $G(sa,s(1-a))$ 对 $a$ 的振幅。
