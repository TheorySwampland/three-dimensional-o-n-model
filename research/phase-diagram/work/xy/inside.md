# 外部任意削弱时内部二荷与普通链的时间

研究推导，待复核。三维最近邻零场铁磁 XY，固定 $\beta_\chi\le\beta\le\beta_c$。全格自由态的整数荷矩记 $c(P)$，位置兼表单位荷，$G(x)=c(x-o)$，$K(x)=c(2x-2o)$，$H_{ab}(x)=c(2x-a-b)$，$g,k$ 为 $G,K$ 的轴向值。$|\cdot|$ 为最大范数。记 $S=Q_R$，$B=\sqrt{k(R)}$，$F=R^3B$。

固定 $0<\eta<3/2$ 和 $D\ge1$，以下只用满足下式的充分大二进半径 $R$，
$$
             \sqrt{k(r)}\le D B(R/r)^{3-\eta}
                      \qquad(1\le r\le R,\ r\text{ 二进}).        \tag{1}
$$
例如 $r^{3-\eta}\sqrt{k(r)}$ 的历史纪录无穷多，否则 $\sum K<\infty$，与[二荷盒和发散](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)矛盾。可用[合格半径 (3)](../../../ising-to-o-n/work/embedding/association/residence-power.md#结论)的
$$
 G(v)\asymp g(R)\asymp R^{-3}\sum_S G,\qquad
 K(v)\asymp B^2\qquad(\delta R\le |v|\le C_0R),                    \tag{2}
$$
其中 $0<\delta<C_0$ 固定。还用[尺度下降 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)和[荷比 (9)](../../../ising-to-o-n/work/large-charge/pointmirror.md#利用两个横向辅助点控制荷比)给出的
$$
              g(MR)\lesssim g(R)/M,\qquad
                   k(MR)\lesssim B^2/M\qquad(M\ge1).
$$

## 结论

取任意零场有限铁磁子图，各最近邻强度介于零与 $\beta$ 之间，在 $Q_{MR}$ 中保留全部点与内部键强 $\beta$，$M$ 充分大。上标 $p$ 指此改图，不要求削弱由顶点半径给出。记 $W^p_{ab}$ 为该图上从 $a$ 到 $b$ 的普通单链，质量为 $G^p(a,b)$，局部时间 $T_x$ 采用每点全部配对段加一空位的全一 Dirichlet 份额，含起终点。写 $L_E=\sum_{x\in E}T_x$。不带 $p$ 采用全格极限。常数可依赖固定的 $\eta,D,\beta$。

* 对 $W_{oo}$ 这条两端在原点的普通链，记 $\mathcal A_R=\{\delta R\le|v|\le C_0R\}$。则
    $$
            W_{oo}(L_{\mathcal A_R}^q)\asymp_q B F^q
                     \quad(1\le q<\infty),\qquad
            W_{oo}\{\text{离开 }Q_R\}\asymp B .                         \tag{3}
    $$
    第一式常数还依赖 $\delta,C_0$。对每个 $x\in S$，有
    $$
         \sum_{y\in S:\ |x-y|\ge\delta R}
            [K(x-y)-K^p(x,y)]\le C_\delta M^{-1/4}R^3B^2 .           \tag{4}
    $$
    从而在固定比例的分离小盒间，改图平均二荷仍有全格的量级。常数不要求 $G$ 与 $\sqrt K$ 可比。

* 固定任意 $b$ 在 $Q_{4R}$ 外，写
    $$
           v_a=G^p(a,b),\qquad \bar v=|S|^{-1}\sum_{a\in S}v_a .
    $$
    则
    $$
    \boxed{\begin{aligned}
      &v_a\ge c\bar v\qquad(a\in S),\\
      &\sup_{a\in S} W^p_{ab}(L_S^m)\le C_m \bar v F^m
                          &&(m\text{ 为充分大的固定奇数}),\\
      &|S|^{-1}\sum_{a\in S} W^p_{ab}(L_S^q)\asymp_q\bar v F^q
                          &&(1\le q<\infty).
    \end{aligned}}                                                     \tag{5}
    $$
    特别是把 $a$ 按 $v_a$ 加权抽取再取归一桥，$L_S\ge cF$ 有一致正概率。第二行的右边只用平均值，即使 $v_a/\bar v$ 很大也成立。该结论尚未给出固定起点归一桥的统一短时间尾。

## 带根闭迹与内部二荷

对任意奇数 $m\ge3$，$m$ 个标记 $x_i$ 及 $o$ 互距至少 $l\ge1$，有
$$
                W_{oo}\Big(\prod_{i=1}^m T_{x_i}\Big)
                          \le C_m k(\lfloor l/64\rfloor)^{(m+1)/2}.
                                                                         \tag{6}
$$
确实，按[分开的时间标记 (3)](duration.md#分开的时间标记)证明中的振幅公式，只须估计
$c(\sum_i2\sigma_i x_i-2o)$，$\sigma_i=\pm1,\ \sum\sigma_i=1$。这次把两个同号普通端看作一枚双荷，与所有标记同样分配辅助点。所引证明中每枚双荷的权为 $\sqrt{k(\lfloor l/64\rfloor)}$，没有普通端，得 (6)。

取 $m$ 充分大，$\eta(m+1)>7$。以固定大整数 $A$ 为分格比，记 $V(s)$ 为同层边长 $s$ 各格内 $\mathcal A_R$ 上总时间的 $m$ 阶矩之和。由[分格递推](duration.md#从平均时间控制二荷轴值)，
$$
      V(s)\le (54m^2)^m V(s/A)
                + C_{m,A} B F^m (s/R)^{\eta(m+1)-6} .
$$
确实格内选互距至少 $s/A$ 的 $m$ 点，用 (6)、(1) 及元组总数 $O(R^3s^{3m-3})$。顶层边长为 $R$ 的固定倍数，$A$ 取大使所需分离距离也小于 $\delta R$。底层 $1\le s<A$ 只须 $V(s)\le C_{m,A}R^3$，因 $BF^m\ge c_m R^{\eta(m+1)-3}$。取 $\log_A(54m^2)^m<\eta(m+1)-6$ 后递推即得 $W_{oo}(L_{\mathcal A_R}^m)\lesssim BF^m$。

另一方面，时间标记给 $W_{oo}(T_x)=K(x)/2$，所以一次矩可比于 $BF$。链走到 $\mathcal A_R$ 要触及内侧某个坐标面，按[带根闭迹触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)，此概率至多 $C_\delta B$。用 Hölder 便得任意次矩的上下界，强制从 $2R\le |v|\le3R$ 的一次矩也得离开 $Q_R$ 的下界。这些读数先在热力学极限取固定位置。需要使用整条链时可由[固定距离的一致完成](../disorder/bend.md#固定距离上的一致完成)传极限。

凡完全留在 $Q_{MR}$ 中的步列，在改图中带相同时间的质量不减。因为所走步的耦合不变，抽去时间的剩余真空配分比在较弱的图中只会增大，见[真空配分的比较](count.md#真空配分的逐系数比较)。亦可直接对未归一的步列密度用真空 Ginibre。故 (4) 左边至多是
$$
       2W_{xx}\big(L_{x+\mathcal A_R};\ \text{离开 }Q_{MR}\big)
                \lesssim (BF^2)^{1/2}\big(\sqrt{k(\lfloor MR/2\rfloor)}\big)^{1/2},
$$
取 $C_0=2$，再用尺度下降即得 (4)。同样只取不离盒的 $u\to w$ 链，用[混合触面界](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)给
$$
        0\le G(u-w)-G^p(u,w)\le Cg(R)/M
                        \qquad(u,w\in S).                           \tag{7}
$$
于是 $G^p(u,w)\asymp G(u-w)$，包含很近的位置。

## 任意外端的上矩

先说明 (5) 第一行。$b$ 若与 $S$ 不连通，则 (5) 平凡。否则在[双副本开迹](../../../ising-to-o-n/work/switch/background.md#定理)中从 $a$ 走至 $b$，记 $I_x$ 为访问 $x$ 的指标，
$$
      U=\sum_{x\in S} I_x/G^p(a,x).
$$
这步不使用普通单链。由单访及双访式，
$$
    (\mathbb E U)^2
       =\left(\frac{\sum_{x\in S}v_x}{v_a}\right)^2
       \le \mathbb E U^2
       \lesssim \sum_{x,y\in S}\frac{G^p(x,y)v_y}{G^p(a,y)v_a}
       \lesssim R^3\mathbb E U.
$$
最后一步用 (2)、(7)。于是 $v_a\gtrsim\bar v$。

写 $V=\sum_{x\in S}v_x$，$N=\sum_{a\in S} W^p_{ab}(L_S)$。下面证明
$$
         W^p_{ab}(L_S^m)\le C_m F^m |S|^{-1}(V+N/F)
                                       \qquad(a\in S),              \tag{8}
$$
其中 $m$ 是充分大的固定奇数。关键在于不付点值 $v_a$。对 $x_1,\ldots,x_m,a\in S$ 互距至少 $l$，置
$$
 h=\lfloor l/8\rfloor,\quad U=g(h),\quad J=\sqrt{k(\lfloor h/128\rfloor)} .
$$
这里只讨论 $l$ 大于某个绝对常数。对每个 $x_i$ 配一个 $u_i=x_i\pm h e_1\in S$，选向原点的符号。令
$$
   D_i=\{z\in S:h/32\le |z-x_i|\le h/16\},\qquad
   A_i=\frac1{|D_i|}\sum_{z\in D_i}H^p_{zb}(x_i) .
$$
有如下依赖于标记处读数的界，
$$
 W^p_{ab}\left(\prod_{i=1}^m T_{x_i}\right)
       \le C_m J^m\sum_{i=1}^m \big(v_{x_i}+v_{u_i}+A_i/J\big).    \tag{9}
$$

为证此式，对距 $x_i$ 至少 $h$ 的伙伴 $w\in S$，由[三点交换三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)知
$$
 G^p(x_i,z)H^p_{wb}(x_i)\le
       G^p(x_i,w)H^p_{zb}(x_i)+v_{x_i} H^p_{wz}(x_i).
$$
在 $D_i$ 上有 $G^p(x_i,z)\gtrsim G(x_i-z)\ge U$，$G^p(x_i,w)\le U$，$H^p_{wz}(x_i)\le C J G(x_i-z)$，末式用 Ginibre 及[逐腿反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md)。取平均得
$$
                   H^p_{wb}(x_i)\le C(A_i+Jv_{x_i}).               \tag{10}
$$

在[辅助偶极的多标记交换](duration.md#分开的时间标记)中，需估计的表是 $\sum 2\sigma_i x_i-a-b$，$\sigma_i=\pm1,\ \sum_i\sigma_i=1$。与所引证明相同，每枚双荷赋权 $J$，每枚普通腿赋权 $\sqrt U$，但把 $b$ 的权改为
$$
                    U^{-1/2}\sum_i(v_{x_i}+v_{u_i}+A_i/J).
$$
辅助表分母仍至少为 $c_m U^d$，$d$ 为所用偶极数。确实 $G^p(x_i,u_i)\gtrsim U$ 由 (7)，再用反向取偶极的乘积界和普通配对上界。辅助表交换中不含 $b$ 的各个费用可先用 Ginibre 放大到全格。普通配对中，若给 $b$ 配一根普通腿，伙伴不可能是 $a$，因为两个原端同号，交换只会把它们分到不同表，不会在同一表中变为异号。故费用只用 $v_{x_i}$ 或 $v_{u_i}$。若 $b$ 作最后一枚双荷的伙伴，则用 (10)。这里两枚异号双荷带一对普通腿的直接估计只在所引证明的第二份中使用，此时从选定正双荷交换的腿落在负双荷中心，第二份中并无 $b$。落在 $b$ 时第二份只有一枚双荷，仍适用 (10)。于是所有表合计只付一次 $b$ 的权，证得 (9)。

在分格递推中固定 $a$，每一格按 $T$ 抽 $m$ 个点。若两点过近或其中一点距 $a$ 小于 $s/A$ 的概率至少一半，则有子格占本格至少 $1/(108m^2)$。因为任一格点的 $s/A$ 邻域最多接触 $27$ 个子格，对所有点对和单点事件相加即可。否则只计满足 (9) 的元组就够支付本格矩的一半。取顶层为单个边长 $4R$ 的格，递推到 $s/A$ 小于上述绝对常数即停，$A$ 充分大。

具体令 $V_a(s)$ 为各格内 $S$ 的时间和的 $m$ 阶矩之和，均用 $W^p_{ab}$。令 $l=\lceil s/A\rceil$。由于 $\#D_i\asymp l^3$，对 $x_i$ 求和时
$$
   \sum_{x_i\in S} (v_{x_i}+v_{u_i})\le 3V,\qquad
   \sum_{x_i\in S} A_i\lesssim l^{-3} N ,
$$
后者用 $H^p_{zb}(x_i)=2W^p_{zb}(T_{x_i})$。每个已选的 $x_i$ 所在格还有至多 $O_m(s^{3m-3})$ 个元组。因此
$$
 \begin{aligned}
 V_a(s)&\le (108m^2)^m V_a(s/A)
          +C_{m,A}s^{3m-3}(J^m V+s^{-3}J^{m-1}N)\\
 &\le (108m^2)^m V_a(s/A)
          + C'_{m,A}\frac{F^m}{|S|}(V+N/F)
                               (s/R)^{\eta(m-1)-3}.
 \end{aligned}
$$
末步用 (1)。在底层用格内时间有界和 $T_x\le1$，有 $V_a(s)\lesssim_m W^p_{ab}(L_S)\le N$，常数也允许依赖 $A$。因 $F^{m-1}/|S|\gtrsim R^{\eta(m-1)-3}$，取 $\eta(m-1)>4$，$\log_A(108m^2)^m<\eta(m-1)-3$，迭代即得 (8)。

对 $a$ 求和并用 Hölder，得 $(N/(VF))^m\le C_m(1+N/(VF))$。这证明 $N\lesssim VF$，代回 (8) 即为 (5) 第二行，并给最后一行的上界。

## 任意外端的平均下界

仍假定 $V>0$。若有反例列 $N=o(VF)$，则由上矩插值
$$
                  \sum_{a\in S} W^p_{ab}(L_S^2)=o(VF^2).          \tag{11}
$$
在 $Q_{\lfloor R/8\rfloor}$ 取满足 $v_a\le C_1\bar v$ 的点，$C_1$ 固定充分大，这样的 $a$ 有至少 $cR^3$ 个。取
$$
   R/2\le|x|\le 3R/4,\qquad \epsilon R\le|y-a|\le 2\epsilon R ,
$$
$0<\epsilon<1/40$ 固定充分小。写 $P=x-y$，$A=a-b$，下文 $G^p_{ij}=G^p(i,j)$，$K^p_{ij}$ 同。普通四点配对差的下界给
$$
 c^p(P+A)
        \ge v_x G^p_{ay}-v_a G^p_{xy}\ge 5v_a G^p_{xy}.
$$
第一步可在 $G^p_{ay}G^p_{xb}$ 中从差方向交换，得到 $c^p(P+A)$ 和 $v_aG^p_{xy}$ 两项。亦可用[反向取偶极的乘积界](../../../ising-to-o-n/work/infrared/charged.md#证明)及普通四点上界。第二步用 (5) 第一行、(2)、(7) 和尺度下降，$G^p_{ay}\gtrsim g(R)/\epsilon$。

再用[六点交换及有限桥驻留](duration.md#从平均时间控制二荷轴值)得
$$
 \begin{aligned}
 G^p_{xy}c^p(2P+A)
           &\ge K^p_{xy}c^p(P+A)-H^p_{yb}(x)H^p_{xa}(y),\\
 W^p_{ab}(T_xT_y)&\ge \tfrac14 c^p(2P+A)-\tfrac12 v_a K^p_{xy}\\
           &\ge \tfrac34 v_a K^p_{xy}-C_\epsilon B H^p_{yb}(x).
 \end{aligned}
$$
这里 $H^p_{xa}(y)\le C_\epsilon g(R)B$ 由全格逐腿反射。对每个 $a,y$，由 (2)、(4) 取 $M$ 足够大后，$x$ 在指定壳上求和有 $\sum_x K^p_{xy}\gtrsim R^3 B^2$。所以对 $a,x,y$ 求和，正项至少 $c_\epsilon V F^2$。负项的绝对值至多 $C_\epsilon BR^3 N=o(VF^2)$，与 (11) 矛盾。得 $N\gtrsim VF$，再用 Jensen 即得 (5) 全部结论。

这些推导允许在 $Q_{MR}$ 外加入整片自由边界或任意多处局部削弱。它们不要求在外端附近预留完整邻域，故也适用于在离外端尚远的地方切开，再给后段留下的余图。若后段本身已经进入 $Q_{MR}$，则不在这组结论的假设内。
