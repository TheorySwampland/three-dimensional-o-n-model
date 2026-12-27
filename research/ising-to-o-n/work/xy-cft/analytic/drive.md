# 一个周期的解析控制及可由漂移支付的微分缺陷

**研究推导，待复核。** 取[周期表](cycle.md) $\mathbf X_\eta$ 与 $\mathbf T_s$、[整步矩阵](monodromy.md) $\mathcal L(\mathbf T)$ 及 $R_s(y)=J_{\rm c} U(0)$。$\ell=\log b$，$b_0=\log B$，$f_s$ 为柱一步漂移。全篇在[有界系数的漂移商](germ.md)计算。实零次均在给定基点的小邻域内，$Q$ 无非磁三次正底，磁秩任意。对独立的 $\mathbf T$，所有矩阵均按其自身的图坐标读出。

## 结论

存在相容的全纯场 $\mathfrak U$，对每个固定 $0\le\alpha<\beta\le\eta_*$，有
$$
          \|\mathfrak U(\mathbf T)\|_{\mathbb C^r\to\mathbf X_\beta}
                         \le C/(\beta-\alpha)                       \tag{1}
$$
在 $\mathbf X_\alpha$ 的共同半径球上。还有从一个固定较强参数球到较弱参数球的全纯场 $\mathfrak C$，所需严格正间距可在一切后续运算的参数以前预定。令
$$
        \mathbf Y_s=\mathbf T_s-\mathfrak C(\mathbf T_s)R_s f_s .
$$
则在任一留足余量的表权中有
$$
 \boxed{\begin{aligned}
        \partial_y\mathbf Y_s
                   &\equiv \mathfrak U(\mathbf Y_s)R_s ,\\
       R_s(1+\partial_y f_s)R_s^{-1}
                   &\equiv\mathcal L(\mathbf Y_s)
                                            \pmod{\mathcal I}.
 \end{aligned}}                                                       \tag{2}
$$
也就是每个右端以外的缺陷都可用同一份 $f_s$ 支付，乘子各阶有共同上盖，另有任意固定速度幂的余量。第二行已经由[整步式 (1)](monodromy.md#取一个周期的序列)及 $\mathbf T_s-\mathbf Y_s\in\mathcal I$ 给出。下文证明第一行。

## 准备一列与时间有关的插入系数

独立周期表的 $C_a,M_{a,n}$ 由[周期读法](cycle.md#任一有实际位置的图)从 $\mathbf T$ 读取。用[整步的相位补齐 (3)](monodromy.md#在商内取解)定义 $\mathfrak A(v;\mathbf T)$，$0\le v<\ell$。具体地，$v=a b_0+v'$，$0\le v'<b_0$，该处右边去掉 $R_s$ 即是 $\mathfrak A(v;\mathbf T)$；$v'=0$ 时就是 $\mathcal A_a$。再令
$$
            w(v;\mathbf T)=C(v;\mathbf T)^{-1}\mathfrak A(v;\mathbf T).
$$
实参数 $v$ 只要求有界 Borel 选择，各项解析上盖共同。按[折回 (3)](atlas.md#幂次和尾)，对真实式的任一 $v\in\mathbb R$，
$$
       A_s(v)=C(v)^{-1}U(v)
                \equiv w(\bar v;\mathbf T_s)
                       \mathcal L(\mathbf T_s)^{p(v)}R_s ,
       \quad  p(v)=\lfloor v/\ell\rfloor,\quad
             \bar v=v-\ell p(v).
                                                                    \tag{3}
$$
可在 $e^{-\epsilon|v|}$ 的任一小固定权内使用。对整数 $p$，令
$$
   Q_p(L)=
     \begin{cases}
         \sum_{h=0}^{p-1}L^h,&p>0,\\
         0,&p=0,\\
         -\sum_{h=p}^{-1}L^h,&p<0 .
     \end{cases}
       \qquad L^p=1+Q_p(L)(L-1).
$$
代入 (3) 后，插入系数等于
$$
        w(\bar v;\mathbf T_s)R_s
          +w(\bar v;\mathbf T_s)Q_{p(v)}(\mathcal L(\mathbf T_s))
                                             R_s\partial_y f_s
                                      \pmod{\mathcal I}.           \tag{4}
$$
$\mathfrak U$ 和 $\mathfrak C$ 分别使用第一、二项在 $R_s$ 前面的矩阵。这里先剥去**整数**周期，未断言不同分数倍率的表相同。

## 正常区域与接触区域

给每个 $\tau,\omega$，取实际尺度代表 $e^\tau\omega$。采用[实际积分](density.md#全部切分)各个切口的分区以及同距参考。分区可以固定为[原行计算](drift.md#先将所有时间位移留在速度上)的有界权，包含其分部求和后的项也可以。为明确一致性，这里按该处 (5) 用
$$
                         \psi+\tfrac13 W_C\cdot\nabla\psi
$$
为权，对一个总分区这些额外项相加为零；每份接触区在两个参考孔同步使用，近处都是同一个相对径向运动。将正常位置再按空位半径以 $\theta_m$ 分配时只乘 $\theta_m$，不添导数。只有原积分的同一标量被重分配。所有几何规则先在归一位置取，再按 $e^\tau$ 一起放大，因而空位的实际对数半径要加 $\tau$。

在[正常位置 (1)](density.md#一片中的标量)，全部未动图及新臂按周期表读取，$v-jb_0$ 的系数分别按 (4) 的两种选择。保留全部真空扣除。对接触与远端，在第 $n$ 个壳用[双向求逆的 $D_{n,j}$](strip.md#独立周期表的逆)。记 $r_n$ 为该壳半径，$v_n=\log(\kappa r_n)$ 为新臂外端。若插入矩阵选择记作 $P(v)$，则壳上的密度乘壳体积因子为
$$
              \frac{q_n}{(L_0\kappa)^3}
                   \sum_{j\ge1} B^{3j} D_{n,j}(\mathbf T)
                                                    P(v_n-jb_0).    \tag{5}
$$
无穷远 $q_n=1$。接触处为使同一腿改回自己的实际单位，取
$$
              q_n=P(r_0,\tilde r;\mathbf T)
                       \prod_{a=1}^n P(r_a,r_{a-1};\mathbf T)
$$
右边的三参数 $P$ 为[二点单位比 (1)](cycle.md#任一有实际位置的图)，与当前插入矩阵的记号分开。独立表的共同邻域可使 $|q_n|\le C B^{n(h_Q+\gamma/4)}$。真实移动系数折回时，这一乘积的误差在同一漂移理想内，乘子上盖可用 $C B^{n(h_Q+\gamma/2)} e^{\epsilon\Lambda}$。确实真实零次每一步的比一致趋于 $B^{h_Q}$，各正次在任意小指数权内有界。一次只对其中一项作差，任一固定总次数只在固定多个位置出现正次；组合数为固定多项式。各自的整数周期改动仅付[带任意小指数的乘子](atlas.md#幂次和尾)。远端人为截断外可补相应的固定基值，其影响按余下指数尾支付。

对所有未改动的内外片均按[固定枚切口的计数](geometry.md#展开一个切口)读取，逆矩阵微分单独按一次作用，规则同[未动边的分组](drift.md#正常区域只损失一次复杂度)。每个规则都只包含一个插入矩阵 $P(v)$。所定义的两份线性行合计为 $\mathfrak U,\mathfrak C$。

## 各个权的损失

对 $\mathfrak U$，每个 $P(v)$ 在共同球上有界。对 $\mathfrak C$，给任意小 $\mu>0$，先缩小球可得 $|P(v)|\le C_\mu e^{\mu|v|}$，因为 $\mathcal L(\mathbf T_Q)=1$。用[几何计数 (4)](geometry.md#给新点让出一个小球)及[双端序列 (3)](strip.md#独立周期表的逆)得以下三组估计。

* 在 $z$ 是新点的正常区域，第一种上盖不超过 $C d(z)^{-3}W_\alpha(\omega)$。因新臂取 $e^v\asymp d(z)$，$B^{3j}$ 由新臂的收缩吸收。第二种只多 $C_\mu e^{C\mu\Lambda}$，因为 $|v-j b_0|\le C(\Lambda+j)$。积分按[空隙 (1)](geometry.md#空隙)只需 $C\Lambda$。
* 接触处由 (5) 有 $C W_\alpha(\omega) B^{-c n}$ 的上盖。实际权 $q_n$ 已与 $B^{-(h_Q+\gamma)n}$ 合并。远端用 $B^{-h_Q n/2}$。第二种多 $C_\mu e^{C\mu(\Lambda+n+j)}$，取 $\mu$ 充分小即仍可对 $n,j$ 求和。每个原腿和打开的端点模板只计一次。
* 对任一对侧的有界位置及两点参考的剩余正常区域，用自己的尺度计只需固定的空位及固定复杂度的正常积分。各次切分的乘积保留旧图共同的 $W_\alpha$。逆矩阵导数的费用只要一份固定普通词的上述上盖，故整类选择至多 $C\Lambda$ 个。

所以 $\mathfrak U$ 的行上盖为 $C\Lambda W_\alpha$，$\mathfrak C$ 另乘 $C_\mu e^{C\mu\Lambda}$。取 $\mu$ 使这份指数被所留的正参数间距吸收，得 (1) 和关于 $\mathfrak C$ 的声明。各读数和积分都只需标量 Borel 运算。正常收敛和共同上盖给全纯性，具体可沿每条复直线逐坐标用 Cauchy 公式，余项在目标上确界范数一致，极化得同一空间中的连续多项式。

## 真实式中的误差与修正

按上一节的分组计算每个真实积分时，先限制 $\Lambda\le C_0 l_s$，$n,j$ 至 $l_s$ 的足够大固定倍。在(1) 及 $\mathfrak C$ 的各个操作中，实际零次全都在所用邻域，正次可用更强的固定空间。各读数作一次差时，[周期读取的比较 (2)](cycle.md#任一有实际位置的图)、[壳的比较 (5)](strip.md#实际的带权比较)及 (3)–(4) 给出的漂移乘子都只多任意小的指数损失。这里对 $n,j$ 先用严格几何余量，旧图的 $W_\alpha$ 留到最后。不同位置的误差乘子按固定次先在**整个未改变图**上的读数式取，不把内部所有切口重新打开。因此按刚才三类相加，确有一份有界系数乘 $f_s$。对漂移以外的余量，按[真实图的积分](density.md#全部切分)取足够高精度，允许乘 $e^{C\Lambda}$ 的绝对费用。所有带指数尾的读数、乘子及最后积分，可按原来的 $A_s$ 截断规则统一给出，不依赖本次的 $C_0$ 或目标精度。对 $n,j$ 或 $\Lambda$ 超出上述范围的贡献由保留的表权及几何尾支付任意幂，先定所需幂再增大各倍数。如此在整张表上有
$$
     \partial_y\mathbf T_s\equiv
                  \mathfrak U(\mathbf T_s) R_s+
                  \mathfrak C(\mathbf T_s)R_s\,\partial_y f_s
                                            \pmod{\mathcal I}.
$$
$R_s$ 的每个固定次数已由[插入的上盖 (5)](field.md#固定各次的读数)控制。求 $\partial_y\mathbf Y_s$，附加微分只在 $\mathfrak C(\mathbf T_s)R_s$ 上发生时都乘一份 $f_s$，其余项相消。再用 $\mathbf Y_s-\mathbf T_s\in\mathcal I$ 和一次全纯复合，即得 (2)。各式可在固定的预留正表权以后逐次使用，只要总共有限次，每处再留任意小的间距即可。这里 $\mathfrak C$ 只需从原始 $\mathbf T$ 作用一次。
