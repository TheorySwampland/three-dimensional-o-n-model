# 余图的真实新增边数与累计删量在整段时间上相加为常数

**研究推导，待复核。** [磁极点上的删量极限](jump.md)没有记录初始真空的新增边。以下给出保留边种的耦合，并将**精确的余增边数**也放入已知资料。此时可以读出它的条件生成元。未改权过程上，每段时间的实际删量还可直接换为删掉的增边数，误差在固定有界时段上一致趋零。

## 耦合和结论

使用[删量极限](jump.md#取限和结论)的三维最近邻、周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、W、可积二荷牛顿纪录及增边图 $J'=J+\tau\ell\ell^{\mathsf T}$，$\tau=1-\delta$。$H,F$ 及取限次序同该页。$\kappa=N/2,\ a=1+1/\kappa$。记[未改权程序](unweighted.md#取限与结论)的历时为 $s$，速率参数 $v_i(s)=H_i$ 固定，比例用可预测规则，或用确定时段内的零比例规则。$q(s)$ 为当前平方半径表。每次删除时，保留删去回线的步列、实际时间以及各边是否为新增边。至今所有这些记录和已用的独立随机性组成历史 $\mathcal F_s$。

可以在同一概率空间上取一份初始真空的全部边重数，以后逐次扣去被删边的真实重数。令 $n_s$ 为尚余新增边的总数。给定 $\mathcal F_s$，当前剩余边重数是 $q(s)$ 上的原真空边重数。记
$$
       d_0=\delta/\tau,\qquad X_s=d_0 n_s,\qquad
       D_s=H\cdot(\mathbf1-q(s))/N,\qquad
       \mathcal G_s=\mathcal F_s\vee\sigma(n_0)
                   =\mathcal F_s\vee\sigma(n_s).
$$
两份扩充资料相同是因为已删边的种类已知。比例的选择仍只用 $\mathcal F$ 的过去，不提前看 $n_0$。

对任意固定 $T$ 有
$$
       \boxed{\qquad
          \sup_{0\le s\le T}|X_0-X_s-\kappa D_s|
                                 \ \longrightarrow\ 0
                                    \quad\text{依概率}.
                \qquad}                                             \tag{1}
$$
对任意实多项式 $f$ 或有界二阶连续可微且前两次导数有界的 $f$，以 $b_f(s)$ 表 $f(X_s)$ 关于 $\mathcal G$ 的可预测漂移率。则
$$
   \boxed{\quad
        \mathbb E\int_0^T
             \left|b_f(s)-\mathcal A f(X_{s-})\right|\,ds\to0,
   \qquad
        \mathcal A f(x)=a x\int_0^1
                     [f(bx)-f(x)]\kappa b^{\kappa-1}\,db .
         \quad}                                                     \tag{2}
$$
这里 $X_0$ 的极限为形状 $\kappa$、率一的 Gamma 变量，由[增边数的混合律](ewens.md#按总数分组)及初始磁极点的高斯极限即得。

## 怎样保留原来的边重数

对正比例程序，先抽边重数。某点 $i$ 被选到时给定当前边重数和半径，按原真空的条件律补足其余位置的配对及实际时间，不预先向策略披露。按[点上的独立删除](erosion.md#点与回线)删去若干根回线，已删部分对策略公开，其余配对和时间不用保留。由该页的回线分解，给定刚才删去的部分，剩余的边重数在更新后的半径上仍有真空律。分解允许逐边保留边种，因为两种给同一位置的步权分别展开即可。下一时刻的跳率只读 $\mathcal F$ 的过去，不另读隐藏的余边重数。归纳即得所需耦合，额外给定 $n_s$ 时，当前真空只须再条件于这一总数。

零比例时，在确定的时段内使用[连续减小的规则](flow.md#连续减小本点半径的版本)。给定整张边重数，在 $i$ 的每根回线以同一率 $H_i q_i/N$ 删除。具体地设 $2d_i$ 为当前边度数，则 $i$ 处总率为 $d_i H_i q_i/N$，一旦跳到 $i$，再随机补足配对时间，并均匀选其中一根。无跳时 $\dot q_i=-H_i q_i^2/N$，因而无跳的似然恰给边重数的各项乘
$$
                       \prod_i
                  \left(\frac{q_i(s')}{q_i(s)}\right)^{d_i}
                                       \qquad(s'>s),
$$
零半径点不含边，可省略。乘子正是从旧半径到新半径的真空边权比。跳时 $d_i$ 与选根的分母相消，剩下的单根强度由[回线指数 (3)](erosion.md#变换所有读数)给出，去掉这根后再得剩余真空。固定图上边数几乎处处有限，每次实际删除至少一枚边。由此在任意确定时段交替两种做法都成立。

## 末图的逐圈命中率

在当前 $q$ 的真空上对每枚圈记
$$
       x_\gamma=H\cdot T^\gamma/2,\qquad
       y_\gamma=d_0 n_\gamma,\qquad
       D_\gamma=\sum_i H_i q_i I_i^\gamma/N .
$$
$I_i^\gamma$ 为经过 $i$ 且用过边的指示，$n_\gamma$ 为该圈的新增边数。下文 $\mathbb E_q$ 表给定半径重新抽真空，期望 $\mathbb E$ 对程序再平均。在 $0\le s\le T$ 的任意确定时刻，$q=q(s)$，有一致的
$$
 \begin{aligned}
       \mathbb E\mathbb E_q\sum_\gamma(x_\gamma-y_\gamma)^2&\to0,
          & \mathbb E\mathbb E_q\sum_\gamma(D_\gamma-a x_\gamma)^2&\to0 .
 \end{aligned}                                                       \tag{3}
$$
第一式逐时由[同圈平方差 (1)](ewens.md#每张有限图上的公式)和[末图二荷恢复](unweighted.md#取限与结论)得到。一致性也可直接用[同次数的比较 (5)](ewens.md#每个历史上的比较)，因平方差的均值是 $\kappa$ 乘 $P_2-2C_1+C_0^2$ 的物理读数加 $\kappa d_0 G_1$，见该页的变换。

为证第二式，对每份 $q$ 将半径吸收到边强里，按[单圈的有限图估计 (1)](site.md#有限图)取格点权 $H_iq_i$。需要对角以外控制
$$
                     \sum_{ij}H_i H_j q_i q_j
                                  (H_4^q(i,j))^{3/4},
$$
其中 $H_l^q$ 是[归一球谐二点](../plateau/site.md#单点无色圈时间的精确相关算子)，单位方向上计算。这里用的是[单圈估计的两点配对版](../plateau/range.md#两个点之间只有一枚共同访问时)，可保留 $H_4^{3/4}$，理由是该页用四阶边数矩作 Hölder，尚未在格上求和时可以取 $\epsilon=1/4$。行和在初始增边图上一致有界，缩小半径后仍然如此。对角费用至多 $C_N\sum_i H_i^2\to0$。

在 $q_i,q_j\ge\xi>0$ 时，所求的均值至多
$$
       \xi^{-1}\sum_{ij}H_i H_j
                   \big(\mathbb E q_i^2 q_j^2 H_4^q(i,j)\big)^{3/4}
          \le \xi^{-1}\sum_{ij}H_i H_j (H_4^{\mathbf1}(i,j))^{3/4}
                                                      \to0.
$$
最后一个不等式用[正路径乘积的上鞅](unweighted.md#读数的非负路径展开)，因四荷带实际半径后的乘子是固定正常数乘 $A_{ij}^4$。收敛由 $H_4\le H_2^2$ 和[增边图的两处平移平均](site.md#通过极点和带标记的增边)。若 $q_i<\xi<1/2$，用 $H_4^{3/4}\le H_2$，再对真二荷矩阵 $Q_{ij}=q_i q_j H_2^q(i,j)$ 取 Cauchy，得到
$$
       \sum_{i:q_i<\xi} H_i\sum_j H_j Q_{ij}
           \le \sum_{i:q_i<\xi}H_i q_i\sqrt{H^{\mathsf T}QH}
           \le 2N\xi D_s\sqrt{H^{\mathsf T}QH}.
$$
该式的均值为 $O_T(\xi)$。确实 $H^{\mathsf T}QH$ 与 $\langle |B|^2\rangle_q$ 成固定比例，有各固定阶矩上界。$D_T$ 有二阶矩上界，因为其漂移率为 $H^{\mathsf T}QH/N^2$，鞅部分的二次变差均值由[二阶跳量 (1)](chain.md#条件漂移和带跳量的条件漂移)在空乘积上的估计及[初值界](jump.md#初始的路径乘积)控制。$q_j<\xi$ 同理。故得 (3)。

## 新增边按整圈计算的费用

当前点 $i$ 拆开以后，第 $b$ 根回线上新增边数乘 $d_0$ 记为 $r_b$。给定所有回线，正比例更新时，$X=X_{s-}$ 减少
$$
                        \sum_b \xi_b r_b,\qquad
           \xi_b\ \text{独立，}\quad \Pr(\xi_b=1)=u_i .
$$
对 $f$ 如 (2)，用二次差分并逐根相加，有
$$
  \left| \frac1{u_i}\mathbb E_\xi
           [f(X-\sum_b \xi_b r_b)-f(X)]
                      -\sum_b[f(X-r_b)-f(X)]\right|
       \le u_i \sup_{[0,X]}|f''|\sum_{b<c}r_b r_c .
$$
零比例时就是单根之和。再补上 $i$ 处的真空配对，把单根之和改成所有到过 $i$ 的整圈之和 $\sum_\gamma I_i^\gamma[f(X-y_\gamma)-f(X)]$，误差仍至多 $\sup_{[0,X]}|f''|\sum_{b<c}r_b r_c$。这是因合成一枚圈时，$y_\gamma$ 为该圈各根 $r_b$ 的和。

给定其余配对和全部边重数，任意两根回线分到不同圈的概率是 $\kappa/(\kappa+1)$，由[局部排列圈](sample.md#收缩后的度数)即得，即使再给定 $n_s$ 也成立。因此
$$
       \mathbb E_q\sum_{b\ne c}r_b r_c
         =a\,\mathbb E_q\sum_{\gamma\ne\eta}
                            I_i^\gamma I_i^\eta y_\gamma y_\eta
         =a\kappa^2 L_i(q).
$$
$L_i$ 使用[两条普通桥同点接触](adaptive.md#有限图的界)的 $k=2$ 版本，窗为 $F$。后一式按[开链读数 (2)](ewens.md#每张有限图上的公式)在两枚不同圈上各标一枚新增边并切开，同时要求都到过 $i$。乘 $H_i q_i/N$ 求和后，其程序平均趋零，因为 $0\le q_i\le1$，$L_i$ 为非负上鞅，且[初始接触的和](adaptive.md#磁极点上的结论)趋零。

先取一、二阶导数有界的 $f$。上式说明 $b_f(s)$ 与
$$
       \mathbb E_q\!\left[\sum_\gamma D_\gamma
                    [f(X-y_\gamma)-f(X)]\,\middle|\, n_s\right]
$$
相差趋零，误差按程序和时间积分的一次平均计算。这里给定 $n_s$ 的记法就是给这份真空的新增边总数取当前值。再由 (3) 及 $\sum y_\gamma^2\le X^2$，可用 $a y_\gamma$ 换掉 $D_\gamma$，因 $X\le X_0$，后者各阶矩有界。对多项式先限制 $X\le C$。放开限制时，原跳跃的差值由 $c_f(1+X)^p$ 乘删掉的 $X$ 量上控，沿一条轨道总删量至多为 $X_0$，故时间积分的尾部可由 $X_0$ 的高矩控制。整圈近似项在 $D_\gamma$ 换为 $a y_\gamma$ 后也如此。可直接在 $X\le C$ 区域做完两步替换，再对最终结果放开限制，不需在中间估计乘无界的 $f''$。

最后给定 $n_s=n>0$，按新增边数取一枚圈，其中的新增边数根据[Ewens 分拆](ewens.md#按总数分组)具有
$$
                1+\operatorname{Bin}(n-1,U),
                       \qquad U\sim\operatorname{Beta}(1,\kappa)
$$
的混合律。可先指定一个编号，其余编号逐个插入，以当前所在圈大小除以 $\kappa$ 加当前总数为入圈概率。对任意一批给定的入圈和不入圈次序，逐项相乘正好等于所列 Beta 随机概率下独立选择的积分。故给定 $n_s$，换掉 $D_\gamma$ 后的式子为
$$
       a X\,\mathbb E_U\mathbb E_{\rm Bin}
                  [f(X-d_0(1+\operatorname{Bin}(n-1,U)))-f(X)] .
$$
$n=0$ 时按零处理。被减去的量与 $XU$ 的一次平均差至多 $d_0+\sqrt{d_0 X}$。由 $X_0$ 的矩界及 $1-U\sim\operatorname{Beta}(\kappa,1)$，这就证明 (2)。特别这里允许在误差外乘任何由 $\mathcal G_{s-}$ 决定的绝对值至多一的可预测读数。

## 累计删量和余增边数

先只看固定终点 $T$。给定 $\mathcal F_T$ 时 $n_T$ 的条件律由[余图的混合 Poisson 公式](ewens.md#按总数分组)读出，缩放成 $X_T$ 后与磁长度 $|s_F|^2/2$ 可以按均方差 $d_0\mathbb E X_T$ 耦合。按[删量与磁矩的联合极限 (1)–(2)](jump.md#取限和结论)，$X_T$ 的极限为形状 $\kappa$、尺度 $c_T=(1+a T)^{-1}$ 的 Gamma 变量，独立于 $D_T$ 的极限。由两者的 Laplace 变换相乘，
$$
             X_T+\kappa D_T\ \Longrightarrow\
                                \operatorname{Gamma}(\kappa,1),
$$
恰好与 $X_0$ 的极限相同。

要使两者在同一份样本上相等，用初始增边数作似然检验。取任意固定 $\lambda<0$，把增边参数 $\tau$ 换成 $\tau'=\tau+\lambda\delta$，于充分小的 $\delta$ 仍为正。因程序从初始边重数出发，给定它们以后，补配对、分时间及选删均不再用增边参数，后续比例的选择规则保持原样，故在完整样本空间的新旧似然为
$$
           \frac{(1+\lambda d_0)^{n_0}}
                       {\mathbb E(1+\lambda d_0)^{n_0}} .
$$
即使原来的策略在定义中用了旧参数，也将其原封不动放入新图，仍是许可的策略。新的极点余量为 $\delta'=(1-\lambda)\delta$，相应的标准窗为 $\sqrt{1-\lambda}\,F$ 和 $(1-\lambda)H$。把时钟改作 $T'=T/(1-\lambda)$，得到相同的实际更新率。新的 $D_{T'}$ 为旧记号的 $(1-\lambda)D_T$，新的 $X_{T'}$ 为旧记号的 $(1-\lambda)\tau X_T/\tau'$。所以在这份似然下，$X_T+\kappa D_T$ 和 $X_0$ 的边缘仍有同一极限，只是尺度变为 $1/(1-\lambda)$。

沿任意共同子列，记原律下 $(X_0,X_T+\kappa D_T)$ 的极限为 $(U,V)$，两边缘均为上述率一 Gamma 律。因似然有界且其分子趋于 $e^{\lambda U}$，故
$$
                \mathbb E[e^{\lambda U}g(V)]
                      =\mathbb E[e^{\lambda U}g(U)]
$$
对任意有界连续 $g$ 成立。取 $g(v)=e^{\lambda v}$，由同边缘得 $\mathbb E(e^{\lambda U}-e^{\lambda V})^2=0$。因此 $U=V$ 几乎处处。固定 $T$ 的差在一次平均趋零，因 $D_T$ 有二阶矩界。

最后
$$
           Z_s=X_0-X_s-\kappa D_s
$$
是 $\mathcal F_s$ 可测的。按[总数公式 (4)](ewens.md#按总数分组)，
$$
          X_0-X_s+\kappa G_1(q(s))
                      =\mathbb E[X_0\mid\mathcal F_s] .
$$
由[两个条件漂移式 (1)](chain.md#条件漂移和带跳量的条件漂移)对 $C_0$ 和空乘积的精确版本，$G_1$ 和 $D_s$ 的漂移率分别为 $-a\mathcal I_q(C_1)$ 和 $a\mathcal I_q(P_2)$。后者用 $j=1$，这两处没有接触误差。故 $Z_s$ 是一份 $\mathcal F$ 鞅加上一项总变差在一次平均趋零的漂移，由[同次数的比较 (5)](ewens.md#每个历史上的比较)即可。固定终点已经有 $Z_T\to0$ 于一次平均，故该鞅的终值同样趋零。Doob 最大不等式给 (1)。

## 给定扩充历史的转移

令 $P_l f(x)$ 表从 $x$ 起，以率 $a x$ 跳至 $b x$、$b\sim\operatorname{Beta}(\kappa,1)$ 的过程运行 $l$ 后的期望。每次跳跃后用新的当前值确定下一跳率。此过程从有限值起不爆炸，因状态不增。对任意固定有界时段 $[0,T]$、任意 $\mathcal G$ 停时 $\sigma\le T$、任意有界连续 $f$，
$$
   \boxed{\qquad
      \left\|\mathbb E[f(X_T)\mid\mathcal G_\sigma]
                         -P_{T-\sigma} f(X_\sigma)\right\|_1\to0 .
            \qquad}                                                 \tag{6}
$$
在 $\{X_0\le C\}$ 上先取 $f$ 为 $[0,C]$ 的二次连续可微函数。$\mathcal A$ 是这个紧区间上关于 $C^2$ 范数的有界算子，直接对积分求导即可。故 $P_l f=e^{l\mathcal A} f$ 在此范数下连续可微，等于相应的跳跃期望，可按常数率 $aC$ 的候选时钟求和验证。对 $P_{T-s}f(X_s)$ 用 (2)，其中的误差只依赖测试函数的一、二阶导数在区间上的统一界，故也适用于这组时间依赖的函数。由于时间导数和 $\mathcal A$ 项相消，从 $\sigma$ 到 $T$ 的漂移积分在一次平均趋零。事件 $\{X_0\le C\}$ 在起始即为 $\mathcal G$ 可测，故可在其上使用此估计。再用连续函数的一致逼近及 $X_0$ 的紧性去掉两项限制，得 (6)。

逐个时段应用 (6)，并由 (1) 将删量增量换成 $X$ 的下降量除以 $\kappa$，可在给定 $\mathcal G_\sigma$ 时读取以后任意固定有限个确定时刻的联合转移，要求这些时刻都不早于 $\sigma$。先对有界连续乘积测试迭代，若含当前状态则先在紧盒上用乘积逼近。最后若只给定 $\mathcal F_\sigma$，要按这份历史下 $X_\sigma$ 的条件分布再取平均。这里没有由 (6) 推出这份分布本身与 $\mathcal F_\sigma$ 无关。
