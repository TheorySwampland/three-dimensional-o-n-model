# 两条独立单流开迹给出荷二传播的对数下界

取零外场有限自由铁磁 XY 图，无自环，度数至多 $\Delta$，各边耦合 $0\le J_e\le J_*$。用乘积 Haar 概率测度，写 $z_i=e^{\mathrm i\theta_i}$，
$$
 G_{ab}=\langle z_a\bar z_b\rangle,\qquad
 K_{ab}=\langle z_a^2\bar z_b^2\rangle,\qquad
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle .
$$
当 $G_{ab}>0$ 时，有
$$
 \boxed{\qquad
 \log\frac{2G_{ab}^{\,2}}{K_{ab}}
 \le C_{\Delta,J_*}\sum_x\left(\frac{H_{ab}(x)}{G_{ab}}\right)^2 .
 \qquad}                                                             \tag{1}
$$
更一般地，$f\ge0$，$M=\sum_b f_b z_b$，$u_a=\langle z_a\bar M\rangle>0$ 时，
$$
 \boxed{\qquad
 \log\frac{2u_a^2}{\langle z_a^2\bar M^2\rangle}
 \le C_{\Delta,J_*}\sum_x\left(\frac{\langle z_a M\bar z_x^2\rangle}{u_a}\right)^2 .
 \qquad}                                                             \tag{2}
$$
右端求和包括两个端点。这里控制同一份流中两单位同向外荷的总质量。比较用的两条路径则从两份独立的单荷流中分别抽取。所有有限图结论都不使用临界性。

## 一条和两条开迹的权

每条边的权按两个方向分别展开。方向 $i\to j$ 的因子为 $J_{ij}\bar z_i z_j/2$，有 $n$ 个副本时除以 $n!$。每个正外端添一根入腿，每个负外端添一根出腿，所有外腿带标签。在满足散度约束的流中，把每点入出半边独立均匀地一一配对，端点也如此。每一正端引出一条有向开迹，终止于某一负端，余者为闭圈。开迹可重访，位置相同的外端允许直接相连，按一次配对计。把每条开迹记为从指定正端起的有序步列，固定其终止标签，忽略边副本的编号。

给定一个或多个这样的步列 $\Gamma$，每个正负外端各用一次。记 $h_x$ 为在 $x$ 处用的配对数，等于步列中 $x$ 的出现次数总和，包括首尾。令 $Z(J)$ 是真空配分函数，$J(t)_{ij}=J_{ij}\sqrt{t_i t_j}$。各点独立抽 $t_x\in[0,1]$，其分布满足
$$
 \Pr_h(t_x>v)=(1-v)^{h_x}\qquad (0\le v<1).
$$
$h_x=0$ 时取 $t_x=1$。按 $Z(J)$ 归一的指定步列质量为
$$
 W(\Gamma)=
 \left(\prod_{\text{全部步 }e}\frac{J_e}2\right)
 \left(\prod_x\frac1{h_x!}\right)
 \mathbb E_h\frac{Z(J(t))}{Z(J)} .                                    \tag{3}
$$
这里已固定负端的指派，没有额外的末端排列数。

证明沿用[单流删迹公式](erosion.md)。给每个箭头副本编号，某方向 $n$ 箭头中有 $j$ 支用于指定步骤，有 $n!/(n-j)!$ 种按序指派，余下的分母为 $(n-j)!$。在 $x$ 处原有 $m+h_x$ 对，未使用的 $m$ 对有 $m!$ 种配法，故指定配对的总因子为
$$
 \frac{m!}{(m+h_x)!}=\frac1{h_x!}\mathbb E_h t_x^m
$$
（直接积分，$h_x=0$ 也成立）。其余流无源，每个剩余半边分得一个 $\sqrt{t_x}$，求和即 (3)。所有展开项非负，可直接交换求和和积分。任何有序步列的拼入都使用不同的箭头副本，允许不同步列走同一条边。

## 真空比的乘性下界

令 $Z_t=Z(J(t))$。函数 $\log Z_t$ 逐坐标不减，又有非负的异坐标混合偏导。事实上在开立方体内，链式法则给出的两类项分别是边耦合的混合偏导乘边余弦均值，以及两个边耦合的一阶导数乘两边余弦协方差，均由 Ginibre 不等式非负。积分混合偏导，再用连续性扩展到闭立方体，得
$$
 Z_{t\wedge t'} Z_{t\vee t'}\ge Z_t Z_{t'},\qquad
 \frac{Z_{t\wedge t'}}{Z(J)}\ge
       \frac{Z_t}{Z(J)}\frac{Z_{t'}}{Z(J)}.                            \tag{4}
$$
独立抽取参数 $t,t'$，分别来自 $\Gamma,\Gamma'$ 的配对数 $h,h'$。由生存函数直接相乘，$t\wedge t'$ 恰好有 $h+h'$ 的参数律。故合并两条开迹，真空比不损失，只有配对阶乘的代价。用 (3) 和 (4)，
$$
 W(\Gamma,\Gamma')\ge W(\Gamma) W(\Gamma')
               \prod_x\binom{h_x+h'_x}{h_x}^{-1}
 \ge W(\Gamma)W(\Gamma')\exp\left[-(\log 2)\sum_x h_x h'_x\right].      \tag{5}
$$
最后一步用 $\binom{j+k}j=\prod_{i=1}^j(1+k/i)\le2^{jk}$。

## 单点次数与访问概率

对一条从 $a$ 到 $b$ 的开迹，有
$$
 \sum_\Gamma W(\Gamma)=G_{ab},\qquad
 \sum_\Gamma W(\Gamma)h_x\le C_{\Delta,J_*} H_{ab}(x).                 \tag{6}
$$
第一式直接求和。第二式先在 $x$ 不配对，别处照常。若两外端都接至 $x$（端点在 $x$ 处时包括零长段），则补上配对后开迹必访问 $x$。若两外端直接相连而未接至 $x$，补配不会使开迹经过 $x$。在前一类中，把 $b$ 与 $x$ 之间这条未配对端段反向并反转 $b$ 的外端，在 $x$ 增加两枚负端。结果正是物理源 $a+b-2x$ 在 $x$ 不配对的展开。两个正端必接至 $x$，故变换可逆。为核对重数，按无向边总副本数编号后再求和每个副本的方向，副本有序权与方向无关，$x$ 以外配对分母也不变。$x$ 处原配对及输出配对都已各自求和为一。于是访问事件质量恰为 $H_{ab}(x)$，且这个转向保持普通边的总副本数 $n_e$。这也是[普通单副本的一访恒等式](../switch/visit/ordinary.md)。原来的 $h_x\le 1+\tfrac12\sum_{e\ni x}n_e$，只需在输出源律上控制这些重数的一阶矩。

下面给出对可能很小的正耦合同样一致的界。固定总正荷至多 $p$ 的中性源 $P$，总质量非零，记 $\mathbb E_P$ 为按该源总质量归一的期望。对 $e=ij$ 令 $\lambda=J_e>0$，$D=i-j$，$c_k$ 为删去该边后源 $P+kD$ 的真空归一化矩。由[相遇矩中的删边计数](encounter.md)，$k>p$ 时
$$
 c_k\le\binom{k}{p}^2 c_p,\qquad c_{-k}\le\binom{k}{p}^2 c_{-p}.
$$
确实，与真空叠加时，差方向从 $k$ 条新增正腿到新增负腿至少有 $k-p$ 条路，选这么多同时反向。指定选出的两组标签后可以逆转，不用指定相互间的配法。输出为 $P+pD$ 与 $(k-p)D$，后一关联至多一，反号情形同理。放回边，以 $I_k$ 记修正 Bessel 函数，得到
$$
 \mathbb E_P e^{n_e}=
 \frac{\sum_{k\in\mathbb Z}I_{|k|}(\mathrm e\lambda)c_k}
      {\sum_{k\in\mathbb Z}I_{|k|}(\lambda)c_k}\le C_{p,J_*}.
$$
为见一致性，$I_k(\lambda)\ge(\lambda/2)^k/k!$，$I_k(\mathrm e\lambda)\le
 e^{\mathrm e^2J_*^2/4}(\mathrm e\lambda/2)^k/k!$，$k\ge0$。故 $|k|\le p$ 时逐项比较，正尾用分母的 $k=p$ 项比较，负尾用 $k=-p$ 项比较。两尾只需求和常数倍的 $\binom{k}{p}^2(\mathrm eJ_*/2)^{k-p}/k!$，$k>p$。若 $c_{\pm p}$ 为零，同号相应尾部为零。零耦合边直接省略。取 $P=a+b-2x,\ p=2$，在 $x$ 的至多 $\Delta$ 条边上相加即得 (6)。若该源总质量为零，访问质量本身为零。

## 合并

固定两枚正端在 $a$，两枚带标签负端各按 $f$ 求和。两种终止标签的指派在求和后等权，纵使终止位置相同也分别计数。令 $\Gamma,\Gamma'$ 独立，各按 $f_b W(\Gamma)/u_a$ 抽取终止位置 $b$ 及开迹。由 (5)、Jensen 及独立性，
$$
 \frac{\langle z_a^2\bar M^2\rangle}{2u_a^2}
 \ge \mathbb E\exp\left[-(\log 2)\sum_x h_x h'_x\right]
 \ge \exp\left[-(\log 2)\sum_x(\mathbb E h_x)^2\right].
$$
再用 (6) 对 $b$ 加权求和，即为 (2)。取 $f$ 支撑在单点得到 (1)。

若在无限格上给定有限支撑 $f$，可先不定标，在有限自由盒应用 (2)。把含分母的右侧先乘回 $u_a^2$，各个分子均由 Ginibre 增边单调性受无限体积值控制，盒外按零延拓。再固定端点及窗口，令自由盒趋于无限，$u_a$ 收敛到正的全空间值。于是 (1)、(2) 对自由极限也成立，允许右端为无穷大。无需假设开迹本身在穷竭时有无限体积极限。
