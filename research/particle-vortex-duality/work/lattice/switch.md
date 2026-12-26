# 两份非负质量表下的紧支角相位

**研究推导，待复核。** [零增量小盒的结论](interior.md)已经允许盒外的物理质量平方增量任意非负。这里在盒内加回任意有界的**重标质量平方**。参数、重标和极限按[热场与物质流的非齐次窗口](../gauge/profile.md#输入和结论)。即 $r\downarrow0$，每个 $r$ 先沿共同容许周期取热力学聚点，再去格距 $\epsilon$，记 $\eta=\epsilon/r$。重标空间用 $x\in\eta\mathbb Z^3$ 及相应半格平移格。真实物理增量为 $r^{-2}w$，$0\le w\le M$，允许 $w$ 随 $r,\epsilon$ 和周期变化，按胞在每个有界重标盒内以 $L^1$ 趋于 $v$。按该页次序用上极限理解。中心仍为原中心，热场为 $U_r(f)=T_N(f(\cdot/r))/(er^2)$，增加表 $p$ 即乘 $e^{-U_r(p)/2}$ 后归一。

## 紧支角和结论

用[实弦约定](interface.md#结论和坐标)。每个 $x$ 在同一给定小盒中，$\gamma_x$ 为由 $x$ 到 $o$ 的格折线。写
$$
    A_x=\chi A_{{\rm C},x},\qquad
        A_{{\rm C},x}=-2\pi(*D)^*G_{\mathbb Z^3}\gamma_x ,
$$
$\chi$ 的取值用重标坐标。置
$$
   Y^\chi_{d,\eta}(\varphi)=e^{b[d]}\eta^{3-p_d}\sum_x
                   \varphi(x)e^{id\alpha+i d(I,A_x)},\qquad
                      p_d=\Delta_d .
$$
$\alpha$ 是一枚独立均匀角，$I$ 是物质流。这里只用 $1\le |d|\le8$。


取固定中性标签 $\boldsymbol d$，$a=\sum p_{d_i}$，$b$ 为实光滑紧支一形式，$A(\mathbf x)=\sum_i d_i A_{x_i}+b^{\rm lat}$。记
$$
       L_w(\mathbf x)=
             \eta^{-a}\exp(\textstyle\sum_i b[d_i]) H_{r^{-2}w}(A(\mathbf x)),
              \qquad H_\nu(A)=E_{\nu,\rm loop} e^{i(I,A)} .
$$
取 $w_D=w\mathbf1_{\{|x|\le D\}}$。则 $Y^\chi$ 的全部固定阶局部测试矩一致有界，且若各 $4p_{d_i}<3$，
$$
        \boxed{\quad
          \lim_{D\to\infty}
             \limsup_{r\downarrow0}\limsup_{\epsilon\downarrow0}
                          \limsup_{\rm per}
              \int_{\mathbf x}|L_w(\mathbf x)-L_{w_D}(\mathbf x)|=0.
              \quad}                                               \tag{1}
$$
积分为给定重标盒内各点的 $\eta^3$ 格和。特别可用于所有单位荷矩。对其余低荷，在本页末用[合并一致性](interface.md#结论和坐标)恢复。

## 同一只固定盒内移去质量

取 $R$ 为一次固定大数，使全部 $A$ 及以下所需的线性组合符合[小盒比较 (1)](interior.md#结论)。令 $w^-=w\mathbf1_{\{|x|>10R\}}$。对任一固定有限表 $\mathbf x$，
$$
      H_{r^{-2}w^-}(A(\mathbf x))\asymp
                            \exp[-\mathcal D(q_{\mathbf x})].       \tag{2}
$$
这里 $\mathcal D(q)$ 为**未截**的无限格纯荷行列式。因为 $A-A_{\rm C}$ 是重标平滑势或其格逼近，重标 $L^2$ 和一步差分范数有界，按[每长度界 (7)](lifted.md#固定终点看见平坦背景)及[行列式差 (2)](combined.md#无质量行列式的差)只多有界项。

具体地，支撑外的弦势及固定阶差分每次都多一个距离倒数，因 \(\gamma_x\) 的总长为 $O(\eta^{-1})$，支撑内的切口带在离弦有余量处。故势的格平方和至多 $C/\eta$，差分平方和至多 $C\eta$。这也说明行列式差在所有标签合并时有唯一连续极限，只按极限位置及极限联络读取。重标后极限额外势为
$$
        b+\sum_i d_i b^\chi_{x_i},\qquad
   b^\chi_x=(\chi-1)[-2\pi\operatorname{curl}(-\Delta)^{-1}
                                             \gamma_x^{\rm cont}] .
$$

从 $w^-$ 加回任一 $0\le p\le M$ 的同盒内表，密度 $\rho_p=e^{-U_r(p)/2}/E_{w^-} e^{-U_r(p)/2}$ 的各固定正次矩一致有界，常数可依赖这个固定 $R$。这是[任意非负表下的压强及均值界](../gauge/profile.md#可测窗的近似)，负指数用齐次 $M$ 基线，上界矩也可在该处先放大质量段，分母用 Jensen。给定非负光滑紧支窗上的 $U_r$ 及其任一绝对值较小的非负窗，任意固定阶矩同样有界，由真实热窗夹在零与 $M$ 两端的随机序。于是可在 $w^-$ 以 Cauchy–Schwarz 支付这些附加读数。

先记两个推论。各角槽联合固定阶矩在 $w^-$ 由 (2) 和[最近距离支配](vortex.md#穿过重合点)有界，测试上确界有界即可。乘上 $\rho_p$ 后亦然。在不要求逐点界时，$L_{w^-+p}$ 对 $\mathbf x$ 一致可积。事实上对任意点表可测集 $E$，

$$
       \int_E L_{w^-+p}
         \le C_R\left[
                 \int_{E\times E}
                  \eta^{-2a} H_{r^{-2}w^-}(A(\mathbf x)-A(\mathbf y))
                              \right]^{1/2}.                        \tag{3}
$$
把左边的格和置于无增量盒的物质律期望内，取 $\rho_p$ 的二阶界即可。由 (2)，右侧平方中的核作胞延拓后由全部 $2m$ 个位置的最近距离可积核支配，$m$ 为槽数。这里没有要求 $\mathbf x,\mathbf y$ 的各坐标不同。用[物质流正核](../gauge/crossover.md#不同质量下的正核)或有限环面的实角变换知，$H_\nu(A)$ 严格正且随质量表不减。因此若各位置互距至少 $\zeta>0$，由 (2) 及[纯格行列式渐近](fusion.md#逐点常数和全表公式)还有 $L_{w^-+p}\ge c_\zeta$。这些推论可在比较中每次取同一个 $R_0$，与接下来的耗尽长度无关。

## 整合两张表

取 $w_1\ge w_0$ 两张非负有界重标质量表，$u\ge0$ 支在固定重标盒，$E_i$ 为各自物质期望。沿用[不同质量下的正核 (2)](../gauge/crossover.md#不同质量下的正核)，以任意实细键 $A,C$ 为指标，则
$$
     \mathbb K(A,C)=
         E\big[(U_{r,0}(u)-U_{r,1}(u))\,
                     e^{i(I_1,A+C)+i(I_0,A-C)}\big]
$$
半正定。该正性已在有限格成立，$U_{r,i}$ 与 $I_i$ 是同一副本的两种读数。记 $\delta=E_0 U_r(u)-E_1 U_r(u)\ge0$。


给 $|c(\mathbf x)|\le1$。在该核中，把指标 $A(\mathbf x)$ 以 $\eta^{-2a}c(\mathbf x)$ 加权积分。其对角二次式至多 $C$，只要求所有 $4p_{d_i}<3$。确实该式是两份物质概率中
$$
         (U_{r,0}-U_{r,1})\,P_+P_-,\qquad
    P_\pm=\int_{\mathbf x}\eta^{-2a} c_\pm(\mathbf x)
                            e^{i(I_1\pm I_0,A(\mathbf x))}
$$
的期望，$c_+,c_-$ 取 $c$ 与其共轭。对两张表分别用前节同一固定盒内的 $\rho_{p_i}$ 改权，两个 $P$ 都只需在改权前有四阶矩界，热场和密度用各自的高阶矩。在第四矩中展开四组点，两个独立副本的格相位由 (2) 控制，所有数据点的列表相同，荷符号可不同。定标后至多为 $4m$ 点的最近距离核，其中每个指数为 $2p_{d_i}$。由 $4p_{d_i}<3$ 恰可用[有向图积分](vortex.md#穿过重合点)。这里不必在未取角测试前估计单枚 $U_x$ 乘上的发散定标。

把此向量与零指标作核 Cauchy，得到
$$
      \left|\int_{\mathbf x}
                  \eta^{-2a} c(\mathbf x)\,\mathbb K(A(\mathbf x),0)\right|
                                \le C\sqrt{\delta}.                 \tag{4}
$$
常数允许依赖 $u$ 的支撑及上界，后文只在共同比较方向固定后使用。


## 先定内盒再耗尽外盒

对任一 $R\ge R_0$ 取 $D>10R$，记 $u=w\mathbf1_{\{|x|\le10R\}}$。沿
$$
                 w_1=w-su,\qquad w_0=w_D-su,\qquad 0\le s\le1
$$
作共同移除。各点互距至少 $\zeta$ 的区域记作 $E_\zeta$。此时 (4) 中选取相应符号，并使用 $L_i\ge c_\zeta$。实际热改权的对数导数给
$$
    \int_{E_\zeta}\left|\frac{d}{ds}
                     \log\frac{L_{w_1}}{L_{w_0}}\right|
                    \le C_{R,\zeta}(\delta_s+\sqrt{\delta_s}).
                                                                    \tag{5}
$$
确实各表 $H$ 的对数导数是角改权本身归一的 $U_r(u)$ 与原真空均值之差的一半。两份角改权均值之差正是 $\mathbb K(A,0)$ 除以 $-H_{r^{-2}w_1}(A)H_{r^{-2}w_0}(A)$。权 $c$ 可选定在该互离区外为零。微分先在有限环面完成。

对固定 $R$，先取本页的三重极限，再令 $D\to\infty$，$\sup_s\delta_s\to0$。由[有界非负质量表的热场极限](../gauge/profile.md#输入和结论)，两份热均值在任意 $s\to s_*$ 时分别用 $w_v=e^{-O_v/2}$ 的占时公式，将轮廓换成
$$
     v-s_* v\mathbf1_{10R},
          \qquad v\mathbf1_D-s_* v\mathbf1_{10R}.
$$
$u$ 可由重标固定窗逼近，用该页[有界窗的 $L^1$ 近似 (4)](../gauge/profile.md#可测窗的近似)。在占时公式中两者之差由 $O_{M\mathbf1_{10R}}\min(Ct,1)$ 支配，$t$ 是时长。

因每条连续闭桥有界，支配收敛及参数紧性给所需结论。

在 $s=1$，两表皆在半径 $10R$ 的重标盒内为零，[小盒比较 (1)](interior.md#结论)使两份对数差的上极限至多 $C R^{-1/2}$，与 $D$ 无关。积分 (5)，先取所列极限及 $D\to\infty$，最后再送 $R$，得到在 $E_\zeta$ 上的对数差按体积均值趋零。由 (3) 的一致可积性，将此收敛传给 $L_w-L_{w_D}$ 的绝对积分，再令 $\zeta\downarrow0$，得 (1)。这一步用固定 $R_0$ 支付 (3)，不要求吸收随 $R$ 增长的热指数矩。

## 大于单位荷的局部合并

设已对照无质量回路场的[同号单位荷合并](vortex.md#其余低荷是单位荷的极限)，构造 $W_{\lambda,d}$，但把各槽取为上面的 $Y^\chi_{1,\eta}$，在重标空间的位移尺度 $\lambda$ 平滑。对所有 $2\le d\le8$，
$$
     \lim_{\lambda\downarrow0}\limsup_{r\downarrow0}
          \limsup_{\epsilon\downarrow0}\limsup_{\rm per}
              E_w|W_{\lambda,d}(\varphi)
                                -Y^\chi_{d,\eta}(\varphi)|^2=0.      \tag{6}
$$
先回到固定的零增量盒 $w^-$。此时每个固定列表除去纯荷格行列式后的余因子一致有界，沿任意位置合并与合并表相差趋零。这由[小盒合并 (1)](interface.md#结论和坐标)及本页 (2) 后的连续行列式差。因而可先沿子列使各固定表的余因子在紧盒内一致收敛至某个连续函数。具体用逐层最坏误差的对角选择，(1) 型位置准则排除等度连续性失败。


对固定 $\lambda$ 先去网格，所有试验矩可按 (2) 和[碰撞支配](vortex.md#穿过重合点)取极限。余下按[物理角场的相同合并](phase.md#单位荷的矩增长)，集群内部常数 $A_d$ 不变，异点通过合并的余因子，近区只付 $O(\lambda^{3-2p_d})$，故 (6) 在 $w^-$ 成立。

为加回同一固定盒内的质量，说明 $W_{\lambda,d}$ 的较高偶矩在先去格距的次序下对 $\lambda$ 一致有界。在 $w^-$ 由 (2) 及全表有限部分，每个 $k$ 次矩的上界只多一个与 $\lambda$ 无关的常数，比较的正积分为
$$
         E|W_{\lambda,d}^{0}(|\varphi|)|^k
$$
中所有测试取非负后的积分，使用无质量回路的单位荷。$k$ 取偶数，半数组取共轭。令 $x_i$ 为各组中心，$\delta_i$ 为到其它组中心的最近距离，$y_\alpha$ 为所有实际单位荷位置，$\zeta_\alpha$ 是它们的最近距离。将[布朗有限部分](fusion.md#布朗回路的有限部分)在时长 $\lambda^2$ 拆开。短端用[单荷分球界 (2)](vortex.md#穿过重合点)，长端先合并各组，误差在每时长为 $O(\sqrt\lambda\, t^{-1/4})$，积分只付常数。对合并后的长端再次用分球界即可得
$$
     \lambda^{k(dp_1-p_d)}
                      e^{-F_{\rm all}(y)}
       \le C_{k,d}
       \prod_\alpha(1\wedge(\zeta_\alpha/\lambda))^{-p_1}
          \prod_i(1\wedge(\delta_i\vee\lambda))^{-p_d}.
$$


第一乘积以各个独立的单位荷偏移变量积分即可，换成 $\lambda$ 单位后它们为有界密度、支撑直径固定、位置可任意平移。用截在距离一的有向图核，叶和圈积分都一致有界。第二乘积按 $p_d<3/2$ 的同一积分即可。得所称任意固定偶阶上界。$Y^\chi_{d,\eta}$ 自身的上界已知，故 (6) 在 $w^-$ 也可插值至四阶。再用 $\rho_p$ 的二阶界即回到 $w$。复共轭给负荷。没有把 $4p_d\ge3$ 的一枚高荷直接放进双副本空间平均。
