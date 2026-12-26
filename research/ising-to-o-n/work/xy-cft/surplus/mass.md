# 二次场的横向指数质量与给定外表的穿越

**原格推导，待复核。** 沿用[全程时间](range.md)的 W、H、固定剂量检验 U 和格点单位。H、U 均可按该文所列路线由 W 得到。施加非负第一轴场 $h_i X_i$ 和非负二次场 $v_i\cos2\theta_i$，$X=\cos\theta,\ Y=\sin\theta$。写 $K_{h,v}=\langle YY\rangle_{h,v}$，$\mu^{v}_{xy,h}$ 是两枚 $Y$ 腿间的实色开路。二次项作为两枚 $X$ 标签展开，横路只经过普通边。$T_i,D,N$ 仍为实际时间、全程时间、边长 $s$ 的已访问格盒数。

## 局部穿越

任取 $\alpha>0$。若 $Q_{8R}$ 内普通原格完整，$R\ge C_\alpha s$，并且在 $Q_{6R}\setminus Q_{2R}$ 上
$$
                     v_i\ge \alpha/\Gamma_s ,
$$
则在横向 FK 表中，给定盒外横振幅及外外开闭以后，有
$$
 \boxed{\quad
 \Pr\left(Q_R\leftrightarrow\partial Q_{8R}
       \text{ 经盒内开边}\ \middle|\ \text{所给资料}\right)
                          \le C_\alpha e^{-c_\alpha R/s}.
 \quad}                                                            \tag{1}
$$
允许全部非负纵场和盒外任意非负二次场。这里不钉住真实的外部横号。

按[给定外表的比较](../smoothing/mass.md#给定外表后仍有小穿越概率)，只需上盖为撤掉全部一次场，仅保留中间环上的二次场 $\alpha/\Gamma_s$，并将 $Q_R$ 和 $\partial Q_{8R}$ 各自合为单位振幅的一枚公平横号的连接率。确实给定横振幅 $b_i=|Y_i|$ 后横色仍是零场 Ising，额外保留的二次场权是 $\exp(-2v_i b_i^2)$ 乘常数。它逐点递减，也不改变格条件，所以所引余表比较仍成立。

先在两组端上分别给有限 $Y$ 场 $u,w$，记 $l=u+w$，中间二次项记 $V$。下文所有图均在完整的 $Q_{8R}$ 上。用 $Z(Y_l+V)$ 表示所示场项下的配分函数，普通边作用略去。将 $w$ 的号翻转，配对中每条从 $u$ 到 $w$ 的路给负号。故在同号图中标一条这样的横路，条数为 $N_{uw}$，则
$$
  1-\frac{Z(Y_u-Y_w+V)}{Z(Y_l+V)}
                         \le 2 E_{Y_l+V} N_{uw}.
$$
按[正交场中的指定路](../smoothing/orthogonal.md#测度比较)先抽这条路，有
$$
    E_{Y_l+V} N_{uw}
          \le \frac{Z(X_l+V)}{Z(Y_l+V)}\,K_{l,v}(u,w).
                                                                    \tag{2}
$$
逐条路的配分分子是在余振幅上把 $Y_l$ 换成 $X_l$，由全对齐上界只增，分母换回即上式。这里指定路的两个端标签不随余图旋转。只改余下的场，二次项在余图上乘振幅平方。

在 (2) 的两份配分中，同时给 $V$ 的支撑加一次正 $X$ 场 $b$。该比值随 $b$ 不减，因对数导数是一个全对齐读数减去偏角读数。这里的[对齐比较](../../continuity/order.md#正边界的极端性与四单位电荷)允许 $\cos 2\theta_i$，直接在双份角证明中将其作为整数角形式即可。送 $b$ 至硬钉，$V$ 变为常数并在比值中消去。因此
$$
     \frac{Z(X_l+V)}{Z(Y_l+V)}
       \le\lim_{b\to\infty}\frac{Z(X_l+X_b)}{Z(Y_l+X_b)}
       \le C .
$$
末步用[正交角的压强比较](../../lee/phase/angle.md#定理)，$l$ 与 $b$ 两组隔固定比例的间距，按[分片](../../lee/series.md#串联与分片)及 H 得统一常数。这个比较不在分母中把二次项改成负数。

最后由[一条指定横路的真实改权](../pulse/alltime.md#一条指定的实路)，
$$
        d\mu^{v}_{uw,l}
                =e^{-\sum_i v_i T_i-L}\,d\mu_{uw,l},\qquad L\ge0 .
                                                                    \tag{3}
$$
取 $s'\asymp_\alpha s$，使 $\Gamma_{s'}^{-1}\le\alpha/\Gamma_s$。因为不加二次项时两组之间无一次场，直接用[整条自由环的时间下尾 (4)](../screening/time.md#反向的相对时间估计)及 U 下 $\Lambda_L(s')$ 一致有界，得
$$
            K_{l,v}(u,w)\le C_\alpha e^{-c_\alpha R/s} K_{l,0}(u,w)
                        \le C_\alpha' e^{-c_\alpha R/s}.
$$
末项由 H。送 $u,w$ 至硬钉，两号连接率为同号和异号配分之差除以两者之和，故得 (1)。

## 全格

给定 $A\ge1$，以下用齐次一次、二次场及全格自由态。若
$$
       0\le h\le A h_s,\qquad 0\le v\le A/\Gamma_s,\qquad
                    h/h_s+v\Gamma_s\ge A^{-1},
$$
则
$$
 \boxed{\begin{aligned}
   K_{h,v}(0,x)&\le C_A g_l e^{-c_A |x|_\infty/s},
                     &&l=\min(s,1\vee |x|_\infty),\\
   K_{h,v}(0,x)&\ge c_A' g_l,
                     && |x|_\infty\le c_A' s,\\
   \chi_Y=\sum_x K_{h,v}(0,x)&\asymp_A s^3g_s,\qquad
   m_Y=\sup\left\{m\ge0:\sum_x e^{m|x_1|} K_{h,v}(0,x)<\infty\right\}
                         \asymp_A s^{-1}.
 \end{aligned}}                                                     \tag{4}
$$
并且[全程时间 (1)](range.md#结论)两行对 $\mu^v_{0x,h}$ 都成立，常数可依赖 $A$。

若 $h\ge h_s/(2A)$，逐路撤掉二次项，第一行和时间估计均由[一次场](range.md)得到。若 $v\ge1/(2A\Gamma_s)$，把[格盒数的证明](range.md#到访格盒的指数尾)中条件穿越概率换成 (1) 即可。说明对两端小盒的使用。先撤掉这些小盒内部的两类场，由 (3) 和一次场单调性，逐路质量只增。二次剂量从一个非负表增加到另一个时，(3) 的 $L$ 增量仍非负，因为全图的 $\cos2\theta_i$ 均值不小于余图上乘振幅平方的均值。横路与 FK 表的补开耦合不变，额外的成对 $X$ 端口都在横路之外，按平方振幅付费。只读完全外部的开闭事件时，扣除纯内直接项仍按[条件外角 (3)–(5)](range.md#先扣除完全留在盒内的路)。这样得到同一格盒数尾。关于任意已选盒族的指数矩仍可逐路撤场到零场，故原合并证明适用。有限耗尽盒中可先对每个固定的盒数门槛应用该尾界。为将路径本身送至全格，盒数有界时所有路径支于固定有限集合。在任何有限图，插入 $Y_0Y_x$ 的横色展开中，经过指定边的标记路重数至多为该边的横色总重数。对这份总重数取未归一的一阶矩等于 $\beta_\chi\langle Y_0Y_xY_iY_j\rangle_{h,v}$，$ij$ 为所选边，至多 $\beta_\chi$。故在该有限集合内可截断步数，再按固定步列收敛。两步截断保留全格总质量。

第二行只用场上界。由[混合场磁化](turn.md#加回一次场)，自由有限盒中相对零场的熵每点至多
$$
                   h\,m(h,v)+v\,U(h,v)\lesssim_A s^{-3}.
$$
此处 $U(h,v)=\langle\cos2\theta_0\rangle_{h,v}$。在[磁二点的小熵比较 (5)](../pulse/entropy.md#相对熵)中，直接以此代替纯二次场的每点熵。两种场的磁矩均有 Ginibre 单调性，保留坐标及面对角反射正性，故该文的[点态结论](../pulse/entropy.md#从均值到点态)给
$$
         \langle z_0 z_x\rangle_{h,v}=o(g_l)
           \quad\text{沿 }l\to\infty,\quad l/s\to0 .
$$
有界 $l$ 时也有相同结论，先固定一个大盒，以全正外壁上盖，送两场到零，再送盒大小到无穷。又 $\langle z_0\bar z_x\rangle_{h,v}$ 不低于零场。两者相减除以二即得小比例内的统一下界，否则取一列比例趋零的反例即可。

对前两行按格壳求和得 $\chi_Y$ 的两侧界，并得 $m_Y$ 的下界。取 $d=\lfloor c_A' s/3\rfloor$，$K_{h,v}(0,2d e_1)/K_{h,v}(0,d e_1)$ 有正下界。由[轴向谱的对数凸性](../smoothing/mass.md#上界)，沿 $d$ 的倍数外推即得 $m_Y$ 上界。

特别，在没有一次场时有
$$
               \lim_{v\downarrow0}\frac{\log m_Y(0,v)}{\log v}
                            =\frac1{3-D_2}.
$$
这里只证明了弱轴的质量尺度。强轴 $X$ 的远距行为并不由 (4) 给出。
