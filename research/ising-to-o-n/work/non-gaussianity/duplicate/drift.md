# 删圈的四阶亏损漂移与两种真实响应

**研究推导，待复核。** 全轴[根闭迹删除](../traceaxis/active.md#时间衰减)中，方差跳变的平方可以用两次开桥换成同一张余图上的两种导数。它们分别是单点平方半径的响应和任意两处间增添一条铁磁键的响应。以下有一项固定符号，另一项只须排除两种响应异号的净收益。没有假定沿逐条删圈的方差变化有符号。

## 有限图

任意有限零场铁磁球面图，整数 $N\ge2$，$\kappa=N/2$，平方半径 $q_i>0$，单位方向 $s_i$。令 $X_i=\sqrt{2q_i}\,s_i$，作用为 $\frac12\sum_{i<j}J_{ij}X_i\cdot X_j$。非负窗 $f$ 固定。记
$$
  V_{ij}=\langle X_i^1 X_j^1\rangle_q,\quad
  V=V_{ff},\quad d=V^2-\tfrac13\langle (X_f^1)^4\rangle_q,\quad
  R(ab;cd)=\langle X_a^1 X_b^1 X_c^2 X_d^2\rangle_q .
$$
$R$ 是两条指定桥的质量。取
$$
   A_{ix}=V_{ix}V-R(ix;ff),\quad S_{ix}=R(if;xf),\quad
   E_i=V_{if}V-R(if;ff),\quad
   D_i=\partial_{q_i}V,\qquad W_{ix}=\partial_{J_{ix}}V .
$$
最后一个导数允许原来没有该键，$i=x$ 约定为零，因为自键只添常数。所有导数在给定图上对真实配分求，窗系数不变。按正交配对及[同号亏损 (1)](../traceaxis/exchange.md#正交亏损的符号)有
$$
 \begin{gathered}
  E_i\ge0,\qquad
  W_{ix}=S_{ix}-\kappa A_{ix},\qquad
  q_iD_i=f_iV_{if}+\tfrac12\sum_j J_{ij} W_{ij}.
                                                        \tag{1}
 \end{gathered}
$$
确实增键时同色四腿另有两种交叉配对，$N$ 个颜色都要扣断开项。最后一式也包括磁腿本身的半径导数。

以 $d\mu_{ab}^q$ 表[普通桥绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)，$p=q-T$ 是扣完被积桥后的表。取单根生成元
$$
     L_x F(q)=\kappa\int [F(p)-F(q)]\,d\mu^q_{xx}.
$$
则有精确恒等式
$$
  \boxed{\quad
     -\tfrac12 L_x d(q)=
        \int E_x(p)\,d\mu^q_{xf}
         +\sum_i\int D_i(p)W_{ix}(p)\,d\mu^q_{xi}.
       \quad}                                             \tag{2}
$$
第一项的一根桥以 $f$ 为终窗。第二项走到任意 $i$，在同一张末图读两种导数。它没有半径幂分母，也不用 $V_{ix}$ 的正下界。若所有可能余图上增键不减小 $V$，则由 (1) 两种响应都非负，故 $d$ 在删圈过程是非负上鞅。这给出圆周情形的无条件结论，用 Ginibre 即可。一般球面的增键符号尚未解决。

## 先走闭迹

对任意窗 $a,b$，从 $a$ 到 $b$ 的桥在一次停留中切开，前段的最后一份实际时间计到切口，余下部分从当前点另起。以 $p$ 表只扣前段的表，按[切口 (5)](../traceaxis/active.md#普通链的绝对时间)的同一密度，前段从 $a$ 至 $i$ 用 $d\mu^q_{ai}$，后段从 $i$ 至 $b$ 用 $d\mu^p_{ib}$。切口对整桥时长作 Lebesgue 积分。在整桥沿途写 $P_s=V(q-T_{<s})$，寿命为 $\zeta$，$P_*=P_\zeta$。于是
$$
 (P_*-P_0)^2=2\int_0^\zeta (P_s-P_*) D_{I_s}(q-T_{<s})\,ds.
$$
对 $x\to x$ 取上式的积分。后段给 $P_s V_{ix}(p)-R(ix;ff)(p)=A_{ix}(p)$，故
$$
    \tfrac\kappa2\int (V(p)-V(q))^2\,d\mu^q_{xx}
             =\kappa\sum_i \int D_i(p) A_{ix}(p)\,d\mu^q_{xi}.   \tag{3}
$$
这里右侧的 $p$ 始终只扣 $x\to i$。切口容许刚在 $x$ 出发且尚未走步的停留。方差沿单条路径为连续有界变差，因为有限图的分子分母关于每个半径都是偶整函数，配分在闭半径盒内有正下界。

## 再走两条共表的臂

记 $\Xi_x$ 为从 $x$ 到 $f$ 的两条有序编号普通桥，两条共用 $q$。质量 $S_{xx}$ 等于 $\int T_x\,d\mu_{ff}^q$。在两条 $f\to f$ 桥中选任一条作此切口，剩余一条在扣完切开的两臂以后读。用[时间衰减 (6)](../traceaxis/active.md#时间衰减)的生成元形式，
$$
    -L_x V=S_{xx},\qquad
    -L_x\tfrac13\langle (X_f^1)^4\rangle_q
                      =2\int V(p_{12})\,d\Xi_x ,
$$
$p_{12}$ 为两臂末表。于是
$$
     -\tfrac12 L_x d=
       \int[V(q)-V(p_{12})]d\Xi_x
          -\tfrac\kappa2\int(V(p)-V(q))^2\,d\mu^q_{xx}.              \tag{4}
$$
把第一项按只扣第一臂的表 $p_1$ 分成两项。$V(p_1)-V(p_{12})$ 在第二臂上积分后恰为 $E_x(p_1)$。另一项沿第一臂对 $D_i$ 积分，切口后的两条剩余臂是 $i\to f,x\to f$，给出
$$
        \int[V(q)-V(p_1)]\,d\Xi_x
             =\sum_i\int D_i(p) S_{ix}(p)\,d\mu^q_{xi}.
$$
代入 (3)–(4) 并用 (1) 得 (2)。沿途保留的是有号导数；取绝对值会失去 $S_{ix}-\kappa A_{ix}$ 的消去。

## 宽纪录上的集中判据

取三维最近邻、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)的原温度周期极限，W 及 $3/2<\rho<2$ 的宽二荷纪录共同子列。$f$ 为固定非负光滑紧支磁窗，按 $1/(R^3\sqrt{g_R})$ 离散化。取非负光滑紧支 $\phi$，$v_x=\phi(x/R)/(R^3 b_R)$，以 $L=\sum_x v_x L_x$ 从全一平方半径运行到任意固定 $t\ge0$。在每张有限偶周期图上置
$$
    B(q)=\sum_x v_x\int E_x(p)\,d\mu^q_{xf},\qquad
    C_\pm(q)=\sum_{x,i} v_x\int (D_i(p)W_{ix}(p))_\pm\,d\mu^q_{xi},
$$
其中 $a_\pm=\max(\pm a,0)$。有
$$
 \boxed{\quad
 \mathbb E\big[V(q(t))-G_{t\phi}(f,f)\big]^2
      =2\int_0^t\mathbb E\big[C_- - C_+-B\big](q(s))\,ds +o(1).
      \quad}                                                       \tag{5}
$$
$o(1)$ 先取热力学再格距，三项在有限图先作差。$G_{t\phi}$ 是[宽纪录势核 (1)](../saturation/zero.md#宽纪录)。确实时间衰减对一条及两条 $f,f$ 桥分别给出 $\mathbb E V(q(t))\to G_{t\phi}(f,f)$ 和 $\mathbb E R(ff;ff)(q(t))\to G_{t\phi}(f,f)^2$，用该页的一次范数公式依次撤去两条桥。故 (5) 左侧为 $\mathbb E d(q(t))+o(1)$，由 (2) 积分及 W 给出 $d(\mathbf1)\to0$ 即证。

特别只须将异号项 $\int_0^t\mathbb E C_-(q(s))ds$ 证到 $o(1)$，或者用其余两项补足。若 (5) 左侧沿某列有正底，同列上必须存在删圈及一条普通桥后的余图，在其上增加一条铁磁键会严格减小所测的磁方差。因为若 $D_i<0$，(1) 迫使一条已有的邻边响应为负，若 $W_{ix}<0$ 则已是所求键。这里的结论是必要条件，尚未从 W 证明异号项消失。

## 增键负响应只付一份弱腿缺口

在上述有限图上令 $u_i=V_{if}$，$e_i=E_i/u_i$，分母为零时取零。则
$$
 \boxed{\quad
 W_{ix}\ge u_i u_x-2\kappa
       \sqrt{u_i u_x V_{ix}\min(e_i,e_x)},\qquad
 (W_{ix})_-\le\kappa^2 V_{ix}\min(e_i,e_x)
             \le\kappa^2 V_{ix}\sqrt d .
  \quad}                                                        \tag{6}
$$
特别地，在 $u_i u_x>4\kappa^2 V_{ix}\sqrt d$ 时，增添该键严格增大 $V$。相反，若 $D_i<0$，则存在邻点 $j$ 使 $W_{ij}<0$，且
$$
          q_i (D_i)_-\le \tfrac12\kappa^2 e_i\sum_j J_{ij}V_{ij}.
$$

确实用[正交亏损的半正定性](../schur/gram.md#何处确实半正定)，在该处的 $D_{xf}$ 二次型上用方向 $i,f$，得到
$$
       |A_{ix}+u_i u_x-S_{ix}|^2
           \le 4 (V_{ix}u_i-R(xi;fi)) E_x
           \le4 V_{ix}u_i u_x e_x .
                                                               \tag{7}
$$
另一边可互换 $i,x$。取方向 $f$ 于 $D_{ix}$ 还给 $S_{ix}\le u_i u_x$，故 (1) 给出 (6) 第一式。对 $\sqrt{u_i u_x}$ 配平方，再按[单腿交错](../traceaxis/exchange.md#正交亏损的符号)用 $e_i\le\sqrt d$ 即得。$u_i=0$ 的分支可由非负配对及该交错的连续性处理。

## 原图上两次取时的真实响应

回到 (5) 的宽纪录，先取**尚未删圈**的初始表。$f$ 非零。取任意两枚非负光滑紧支时钟 $\phi,\psi$，$m_R=R^3 b_R$。在格点 $x,i$ 和 $x\to i$ 的中段上定义
$$
        d\Lambda=\frac{\phi(x/R)\psi(i/R)}{m_R^2}\,
                          d\mu_{xi}^{\mathbf1},\qquad
        d\mathcal M=S_{ix}(p)\,d\Lambda ,
$$
对 $x,i$ 求和，$p$ 只扣中段。允许两钟重叠。下式各响应都在 $p$ 上读。任意固定有限 $N\ge3$ 时有
$$
     \boxed{\qquad
         \frac{W_{ix}}{S_{ix}}\to1
                \quad\text{依 }\mathcal M\text{ 测度}.
              \qquad}                                            \tag{8}
$$
$S_{ix}=0$ 的点无须设定比例。$N=3,4$ 时进一步有
$$
                   \int |W_{ix}-S_{ix}|\,d\Lambda\to0 .            \tag{9}
$$
因此此时允许在未加 $S$ 的积分中检验增键导数的绝对误差，并保留任何中段微观筛选。

切开 $f\to f$ 普通桥的两处实际时间 $s<t$，第一、第二刀分别在 $x,i$。保留两份钟及中段，给出的恰是 $\mathcal M$。先设两钟支撑互离。由[直接闭合的费用 (3)](segment.md#中段上的两根活动臂)的同一换根，
$$
           \int V_{ix}(p)\,d\Lambda
             =\frac1{2m_R^2}\sum_{x,i}\phi(x/R)\psi(i/R)
                           \langle z_x^2\bar z_i^2\rangle=O(1).
$$
故 $V_{ix}/S_{ix}$ 在 $\mathcal M$ 下紧。并且
$$
       d(p)\to0,\qquad u_i u_x/S_{ix}\to1
                                \quad\text{依 }\mathcal M\text{ 测度}. \tag{10}
$$

说明 (10) 如何用[两臂的首根分析 (4)–(8)](segment.md#反读起刀排除第二枚首根)。那里中段在一次入步终止，另有一枚中间时间。这里直接在第二刀终止，不另加时间权。证明中各步仍成立，具体所需如下。

* 在带场整桥上作相同的两次切口。由于整条桥的[末图磁场集中](../saturation/center.md#结论)和[紧区占时高矩](../saturation/zero.md#宽纪录)，每个固定实场的换权误差在总变差趋零，所有固定磁系数在两臂末表恢复。以该页的 $P(t),H(t),D(t),W_i(t),W_x(t)$ 记带场量，$D(0)=S_{ix}$。直接闭合时 $\int P(t) H(t)\,d\Lambda/P_{\mathbf1}(t)$ 就是上式二荷和的带场版本，两根横轴各一腿，给每位以 $Y Z$。由[分离横轴张量](../offdiagonal/window.md#结论)，固定 $t$ 后的上极限有不依赖 $t$ 的界。故该页 (4) 的 $O(t^{-2})$ 概率估计照用。
* 给中段后两臂仍为共表真实桥。两条臂各自先扣时所得的表，分别是从相应一头读整桥到另一个刀点的表。两处都是实际时间取点，另一处的钟可由其紧区总时间支配，故[可见时刻恢复](../largefield/visible.md#结论)正反方向都适用。特别该页 (7) 中的 $a$ 为零，不必假设任意停时都无额外根。
* 该页 (6) 的根交错、(7) 的极限及 (8) 的二择一遂只留下 $P(t)=\exp(t^2G(f,f))$ 且 $R(0)=1$。前式取两阶系数给 $d(p)\to0$，后式就是 (10) 的另一项。

由 (7)，
$$
      \frac{|A_{ix}|}{S_{ix}}\le
      \frac{u_i u_x}{S_{ix}}-1+
      2\sqrt{\frac{V_{ix}}{S_{ix}}\frac{u_i u_x}{S_{ix}}\sqrt{d(p)}} .
$$
这给出 (8)。去掉支撑分离时，$\mathcal M$ 的近对角质量由[真实双访](../nullcone/full.md#结论)趋于可任意小，因为极限两刀密度只有局部可积的 $G(x-i)$ 一份奇性。余部用有限个分离盒覆盖。最后 $N=3,4$ 的[双端比较 (4)](../fock/reserve.md#两条指定桥)逐图给 $0\le A_{ix}\le S_{ix}$，遂有 (9)。

在 (5) 中，若按两刀单位衡量，尚多出一份 $m_R D_i$；而且还要在正剂量的随机初图上使用。因此 (8)–(9) 没有消去 (5) 的异号项。

## 全时段的补偿鞅

另有不要求 W 的有限图推论。允许每处速率 $v_x(s)$ 为有界非负可预测量，按所用速率计算 (5) 的 $C_-$。令
$$
   J_s=\sum_x v_x(s) S_{xx}(q(s-)),\qquad
   M_r=V(q(r))-V(q(0))+\int_0^r J_s ds,\qquad
   \eta=d(q(0))+2\mathbb E\int_0^t C_-(q(s-))ds .
$$
初图确定，记 $V_0=V(q(0))$。则
$$
   \boxed{\quad
    \mathbb E\sup_{r\le t}\sqrt{d(q(r))}\le 2\sqrt\eta,
       \qquad
    \mathbb E\sup_{r\le t}|M_r|^2\lesssim \eta+V_0\sqrt\eta .
         \quad}                                                    \tag{11}
$$
特别当 $N=2$ 时可直接取 $\eta=d(q(0))$，常数不依赖总剂量和点数。一般 $N$ 下，若 $V_0$ 有界且初图亏损趋零，全时段亏损上确界依概率趋零的充要条件为 $\mathbb E[M]_t\to0$，$[M]_t$ 为跳差平方和。

为证 (11)，由 (2)，在 $d(q(r))$ 上加
$2\mathbb E[\int_r^t C_-(q(s-))ds\mid\mathcal F_r]$
即非负上鞅。最大不等式给首项，且 $\|\sup_{r\le t}\sqrt{d(q(r))}\|_{3/2}\lesssim\sqrt\eta$。取 $V$ 的任意正整数次幂 $k$，由 Jensen 它不超过真实磁矩 $\langle (X_f^1)^{2k}\rangle$。这个上界由多桥生成元是非负上鞅，初值至多 $(2k-1)!!V_0^k$，见[实源乘积](../traceaxis/tilt.md#与普通源相同的交错)。取 $k=4$ 可得 $\|\sup_{r\le t}V(q(r))\|_3\lesssim V_0$。写 $H_r=\int_0^r J_sds$，对 $H_t^3$ 用补偿鞅 $M$ 及分部积分，
$$
    \mathbb E H_t^3=-3\mathbb E\int_0^t H_r^2 dV(q(r))
       \le 3\mathbb E[H_t^2\sup_{r\le t}V(q(r))],
$$
故 $\|H_t\|_3\lesssim V_0$。

最后 (4) 第一项介于零与 $2 S_{xx}\sqrt d$ 之间。确实在固定负荷源 $\bar z_f$ 下，于正源 $u f$ 依次插入两枚 $z_x$，每行按其常数项归一。三行在 $u=0$ 的一阶导数分别为 $V$、一臂后的方差均值及两臂后的方差均值。按[同号腿的交错](../traceaxis/exchange.md#全部负腿取真实终点窗)，每步之差在零和初始最大根参数之间，后者至多 $\sqrt d$。零质量时无需相除。因此由 (4) 和 Hölder，
$$
    \mathbb E[M]_t\le \mathbb E d(q(t))
                    +4\mathbb E[H_t\sup_{r\le t}\sqrt{d(q(r))}]
              \lesssim \eta+V_0\sqrt\eta .
$$
由二阶极大不等式得 (11)。同一式得到必要性，其中若全时段亏损上确界依概率趋零，按前述磁矩高阶上界可升到所需范数。充分性则由 (4) 将 $C_-$ 换成二次跳差率的一半，重复非负上鞅证明即可。
