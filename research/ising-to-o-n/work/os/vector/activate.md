# 随机加入局部仿射权与投影唯一性

在三维最近邻球面铁磁模型取 $N\ge2$，$0<\beta<\infty$，$e$ 为固定单位轴，$X_i=e\cdot s_i$。取任意包含 $e$ 且维数至多 $\max(1,N-2)$ 的投影空间 $E$，设 $\pi_E$ 是正交投影。使用[余维二协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，尤其包括三分量定理允许的单点对数凹权。$N=2$ 时用[圆周上的完整支撑仿射乘积](../../ising-ii/signed.md#对裁短弦的限制)，此时 $E=\mathbb Re$，下文的每个仿射因子都在全区间严格为正，因而无须支持裁短。

## 结论

* **正场。** 任意固定的同轴齐次正场 $h>0$ 下，所有平移不变 Gibbs 态的 $(\pi_E s_i)_i$ 联合律相同。
* **零场的支撑面。** 沿用[键能与磁化](trade.md)的符号。对任意实 $t$，所有零场平移不变 Gibbs 态中达到
$$
 \Phi(t,1)=\max_{\nu\in\mathcal G_\beta}
          \{t e_\nu+\nu(X_0)\}
$$
的态有同一个 $(\pi_E s_i)_i$ 联合律。它等于逆温度 $\beta+t h$、纵场 $h\downarrow0$、偶周期立方体满足 $Lh\to\infty$ 时的投影极限。$t=0$ 即最大轴向磁化的支撑面。
* **零磁化。** 若 $m_*=0$，则同一 $\beta$ 下全部平移不变 Gibbs 态在任意维数至多 $\max(1,N-2)$ 的固定投影上同律。因为此时 $t=0$ 的支撑面就是整个集合，且可为每次试验自由选择 $e$。

以上联合律允许任意多个格点，投影空间在这些格点间共用。由不同投影各自的联合律直接恢复所有未投影联合律并非形式上的推论。

## 正仿射因子

取有限小窗 $D$ 和乘积
$$
 F=\prod_{\ell=1}^k(1+\epsilon_\ell\, b_\ell\cdot s_{i_\ell}),
 \qquad i_\ell\in D,\quad b_\ell\in E,\quad |b_\ell|=1,
 \qquad \epsilon_\ell\in\{-1/2,1/2\}.
$$
允许重复顶点和重复因子。存在常数 $0<b\le B<\infty$ 使 $b\le F\le B$。记 $F_x$ 为其平移。取充分大周期立方体 $\Lambda$，体积 $V$。本节任取同轴场 $0<h\le H_0$，逆温度在某个正紧区间内。以 $Z_\varnothing$ 为周期配分函数，对 $S\subset\Lambda$ 加入权 $\prod_{x\in S}F_x$，所得配分函数、期望记为 $Z_S,\langle\cdot\rangle_S$。窗可重叠，任一格点承受的因子数由 $k$ 控制。

固定单位轴 $Y\perp E$，简记 $Y_i$ 为该坐标，置 $K_S(i,j)=\langle Y_iY_j\rangle_S$。给定除 $Y$ 外的投影，符号仍是零场铁磁 Ising，因而 $K_S$ 逐项非负。增加一整个窗时
$$
 b\le Z_{S\cup\{x\}}/Z_S\le B,\qquad
 K_{S\cup\{x\}}(i,j)\le (B/b) K_S(i,j)\quad(x\notin S).                     \tag{1}
$$
后式由投影密度比和条件二点非负得到。只加窗内一部分因子时调整常数即可。

对任意 $S,x,y$，
$$
 |\operatorname{Cov}_S(F_x,F_y)|
 \le C_F\sum_{i\in x+D,\ j\in y+D} K_S(i,j).                              \tag{2}
$$
为见此，依次添这两组仿射因子。每个已添的单点权均为投影上的正对数凹函数，故余维二支配在任何中间状态成立。下一对因子 $f,g$ 分别位于 $i,j$，其协方差绝对值至多为当时横向二点的 $1/4$，后者由 (1) 至多为 $C_F K_S(i,j)$。因各因子在 $[1/2,3/2]$ 内，
$$
 \left|\log\langle fg\rangle
      -\log\langle f\rangle-\log\langle g\rangle\right|
 \le4|\operatorname{Cov}(f,g)|.
$$
对两组前缀长度作双重望远镜，再取指数，即得 (2)，包括窗重合或 $S$ 中已有同一平移权时的情况。这里与[能量比较的单点证明](energy.md#仿射单点权)相同，只用到 $E$ 内的分量。

## 随机子集上的 Ward 行和

取强度 $s>0$，以
$$
 \mathbb P_s(S)=\frac{s^{|S|}Z_S}{\sum_{T\subset\Lambda}s^{|T|} Z_T}
$$
随机选取加入的窗。给定 $S$ 后，用概率 $\theta\in[0,1]$ 独立保留各元素，得到 $T$。以下 $\mathbf E_{s,\theta}$ 表示这两步平均，$\theta=1$ 时 $T=S$。对任意 $x\in\Lambda$ 和非负函数 $G$，
$$
 \mathbf E_{s,\theta}[\mathbf1_{x\in T}G(T\setminus\{x\})]
 \le \theta s B\,\mathbf E_{s,\theta}[G(T)].                               \tag{3}
$$
确实，左侧在 $S\ni x$ 上求和，先把它换成 $S'=S\setminus\{x\}$，概率比至多 $sB$。在其余点独立保留，$x$ 自身给出 $\theta$。最后放宽 $x\notin S'$ 的要求。

固定 $T$，在 $X,Y$ 平面作全局旋转，令 $X'=-Y,\ Y'=X$。对 $Y_i$ 分部积分有
$$
 \langle X_i\rangle_T =
 h\sum_j K_T(i,j)
 +\sum_{x\in T}\sum_{j\in x+D}
       \langle Y_iY_j\,\partial_{X_j}\log F_x\rangle_T .
$$
对数导数是环境坐标的偏导，逐项有界且只依赖 $E$ 内的投影。因此每项绝对值至多 $C_F K_T(i,j)$。在这些项上先用 (1) 删去 $x$，再用 (3)，得
$$
 h\,\mathbf E_{s,\theta}\sum_j K_T(i,j)
 \le 1+C_F s\,\mathbf E_{s,\theta}\sum_j K_T(i,j),
$$
其中每个 $j$ 至多在 $|D|$ 个平移窗内出现。故存在 $c_F>0$ 使
$$
 \boxed{\quad
 \mathbf E_{s,\theta}\sum_j K_T(i,j)\le 2/h
 \quad(0<s\le c_F h,\ 0\le\theta\le1).
 \quad}                                                                \tag{4}
$$
只在随机平均后吸收有符号误差。对于任意指定的稠密 $T$，同一上界不由该证明给出。

## 加窗的压强误差

对固定的一个读数 $F_z$，令 $L(T)=\langle F_z\rangle_T$。对 $x\notin T$，由 (2) 有
$$
 |L(T\cup\{x\})-L(T)|\le
 C_F\sum_{i\in z+D,\ j\in x+D} K_T(i,j).
$$
微分 $\mathbf E_{s,\theta}L(T)$ 中的保留概率。给定 $S$ 的导数是对 $x\in S$ 求和，在 $S\setminus\{x\}$ 的独立保留集 $T'$ 上平均 $L(T'\cup\{x\})-L(T')$。用 $\mathbb P_s(S)\le sB\mathbb P_s(S\setminus\{x\})$。取绝对值后将每项以上面的横向核界控制，再放宽删去后的 $S$ 不含 $x$ 的限制，即得
$$
 \left|\frac d{d\theta}\mathbf E_{s,\theta}L(T)\right|
 \le C_F s\sum_{i\in z+D}\sum_j\mathbf E_{s,\theta} K_T(i,j)
 \le C_F' s/h .
$$
故 $\theta=1$ 时的平均与原图期望相差至多 $C_F' s/h$。将子集求和，得到
$$
 P_{\Lambda,h}(s)=\frac1V
 \log\left\langle\prod_{x\in\Lambda}(1+s F_x)\right\rangle_\varnothing .
$$
其导数是 $\mathbf E_{s,1}\langle F_z/(1+s F_z)\rangle_S$ 对 $z$ 的空间平均，因为按 $S$ 混合后的自旋律恰是上述乘积倾斜。把分式换成 $F_z$ 只多 $O_F(s)$。积分得
$$
 \boxed{\quad
 |P_{\Lambda,h}(s)-s\langle F\rangle_\varnothing|
       \le C_F'' s^2/h \qquad(0\le s\le c_F h).
 \quad}                                                                \tag{5}
$$
在固定 $H_0$ 下常数与 $h$ 的正下界、图的大小无关。

## 压强传递

先取背景正场 $h>0$ 固定，逆温度为 $\beta$。任取该背景的一平移不变 Gibbs 态 $\nu$。用 Gibbs 条件律把有限周期盒换成 $\nu$ 在盒内的边缘律，密度比至多 $e^{C_{\beta,h}L^2}$。越过接缝的 $O_D(L^2)$ 个窗可去掉，对数误差仍然同阶。再由 Jensen，
$$
 P_{\Lambda,h}(s)\ge s\nu(F)-C_F s^2-O_{\beta,h,F}(1/L).
$$
沿任一周期格子列先令 $L\to\infty$，再令 $s\downarrow0$，由 (5) 得 $\nu(F)$ 不超过该子列极限的 $F$ 期望。对同一因子表的 $2^k$ 种符号选择均成立，而它们的 $F$ 之和恒为 $2^k$。因此每个比较都是等号。展开并再次取符号线性组合，可得全部投影坐标矩相同，由紧致性得到正场结论。

现在取零场的任一支撑面态 $\nu$，固定实 $t$。在 $\beta+th$、正场 $h$ 的周期格上使用 (5)，对同一列 $h\downarrow0,\ Lh\to\infty$ 取局部极限 $\eta$。用零场 $\beta$ 的周期格作基准，按刚才的边缘律比较与 Jensen，在 $\nu$ 中同时加入 $th$ 的键改动、$h$ 的纵场和新增窗权。写 $p_L$ 为未加窗权的每点周期压强，得
$$
 p_L(\beta+th,h)-p_L(\beta,0)+P_{\Lambda,h}(s)
 \ge h(t e_\nu+\nu(X_0))+s\nu(F)-C_Fs^2-O_{\beta,t,F}(1/L).
$$
令 $s=\delta h$，其中 $0<\delta\le c_F$。由[支撑函数 (4)](trade.md#压强的方向导数)，除以 $h$ 后前两项压强之差趋于 $\Phi(t,1)$，与右侧的支撑值相消。上界 (5) 给
$$
 \delta\,\nu(F)\le\delta\,\eta(F)+C_F''\delta^2 .
$$
送 $\delta\downarrow0$，再将每个因子的两种符号求和得到等号。所有支撑面上的态因此有共同的投影律。整个论证无需预设周期极限唯一，也无需在原始模型中施加负的多点权。

## 选定支撑面的稳定性

同一证明允许每个平移各选自己的仿射因子符号。在 (1)–(4) 及删除一个窗的步骤中，界只依赖窗大小与因子数，不用平移协变性。故 (5) 的一次项可换成
$$
 \frac sV\sum_{x\in\Lambda}\langle F_x\rangle_\varnothing
$$
而误差不变。这给出以下两种加强。

第一，在零场任意平移不变 Gibbs 态 $\nu$ 上，不必假设恰好达到支撑值。令 $\eta_t$ 表示该面的共同投影律，$P$ 为投影坐标的任意固定局部多项式。则
$$
 \boxed{\quad
 |\nu(P)-\eta_t(P)|\le C_P\sqrt{\Phi(t,1)-t e_\nu-\nu(X_0)} .
 \quad}                                                                \tag{6}
$$
事实上，在 (5) 后的压力传递中把未抵消的非负差记为 $d$，即得
$\nu(F)-\eta_t(F)\le d/\delta+C_F\delta$。对小的 $d$ 取 $\delta=\sqrt d$，其余用有界性。每个差的负部由其余符号组合的正部之和控制，再按线性组合即得结论。常数可与 $t$ 无关，因为每个固定 $t$ 对充分小的 $h$ 均有 $\beta+th$ 落在同一紧区间。

第二，令 $\nu_\Lambda$ 为边长 $L$ 的立方体中零场 $\beta$ 的 Gibbs 律，边界条件任意或取混合，允许普通自由边界。记 $e_\Lambda$ 为其全部内边读数的期望和除以 $V$，$M_\Lambda=V^{-1}\sum_i\nu_\Lambda(X_i)$。记 $\mu_{\Lambda,h}$ 为同尺度 $\beta+th$、正场 $h$ 的周期律。则
$$
 \frac1V\sum_{x:\,x+D\subset\Lambda}
 \left|\nu_\Lambda(P_x)-\mu_{\Lambda,h}(P)\right|
 \le C_{P,t}
 \sqrt{
 \frac{p_L(\beta+th,h)-p_L(\beta,0)}h-t e_\Lambda-M_\Lambda+
       \frac{C_{\beta,t}}{Lh}} .                                         \tag{7}
$$
这里 $P$ 支在 $D$，$h$ 充分小且为正。可把 $D$ 扩大到含原点，$C_{\beta,t}$ 如有必要也允许依赖 $D,P$。确实，对每个不跨接缝的 $x$，选取 $2^k$ 种符号中使 $\nu_\Lambda(F_x)-\mu_{\Lambda,h}(F_x)$ 最大的那一组。该最大值非负，控制任一符号组合差的绝对值除以 $2^k$。不使用的窗可直接置为一。用非均匀的 (5) 和有限盒 Jensen，所得平均最大值至多为根号内的量除以 $\delta$ 再加 $C_{P,t}\delta$。边界体积比的误差已含在 $C_{\beta,t}/(Lh)$ 内。取无窗扰动的 Jensen 保证调整常数后根号内非负。再优化 $\delta$，表示一般投影多项式，得 (7)。

特别地，若 $m_*=0$，取 $t=0$，再取 $h=L^{-1/2}$，则任意外部条件下的左侧趋零。因为此时 $M_\Lambda$ 也必一致趋零，否则取违例盒中根点的均匀平均，将得到有非零磁化的平移不变零场 Gibbs 态。压力差商趋于 $m_*=0$，周期律的投影极限由前文给出。由多项式一致逼近，这个定性结论对任意固定连续投影观测成立。这里是绝对误差的空间平均，不保证给定中心点的误差趋零。

## 先选键能端点再选磁化

取[键能与磁化](trade.md)中的 $e_\pm,M(e)$。在所有平移不变 Gibbs 态中，先固定 $e_\nu=e_+$ 或 $e_\nu=e_-$，再要求 $\nu(X_0)=M(e_\pm)$，每种要求都恰好指定**一个**态。即使不存在有限 $t$ 使该点被 $t e_\nu+\nu(X_0)$ 单独选出，此结论仍成立。此外，[正场方向的唯一支撑面态](../../continuity/face.md)在 $t\to+\infty$ 或 $t\to-\infty$ 时分别收敛到这两个态。

确实，令 $\sigma=\pm1$，$T\to\infty$，在 (6) 取 $t=\sigma T$。对上述相应端点上的候选态，误差由
$$
 d_\sigma(T)=\Phi(\sigma T,1)-\sigma T e_\sigma-M(e_\sigma)
$$
控制。它非负且趋零，因为若支撑点的能量为 $e_T$，则
$$
 0\le d_\sigma(T)
 =M(e_T)-M(e_\sigma)-T|e_T-e_\sigma|
 \le M(e_T)-M(e_\sigma).
$$
这迫使 $e_T\to e_\sigma$，再用 $M$ 连续。由于 (6) 的常数与 $T$ 无关，各候选态的所有共同投影读数都相同。它们的平移遍历分量同样先取此端点能量、再取此最大轴向磁化，因为这两次均为相应仿射泛函在紧凸集上的极值。因此各分量的磁化均平行于 $e$。对 $N\ge3$ 用[条件圆周的识别](../../continuity/face.md#条件圆周)，即知完整态相同。$N=2$ 用[零场平移不变态分类](../../continuity/state.md)。同理它们是纯态。任一 $t\to\sigma\infty$ 的支撑面态聚点满足所需两个条件，故有全列收敛。

特别地，若在 $\beta_*$ 有 $M(e_-)=0$，则[自高温侧取临界极限](fixed.md#从高温侧直接选取临界纯态)不需要选子列。所有这些极限的能量是 $e_-$，见[低能端点实现](trade.md#在高温侧端点再向下补齐)，所以都等于刚才确定的同一个态。这一条件只涉及最低键能处的最大磁化，未要求其它键能处的磁化都为零。

作为另一种表述，给定任意可行键能 $e_0$，再使固定轴的磁化最大，也只得到一个态。对能量区间的两个端点已证；内点由 $M$ 的凹性有一条有限斜率支撑线，直接使用[方向支撑面的唯一性](../../continuity/face.md)即可。因紧性及 $M$ 的连续性，所得态随 $e_0$ 连续。这里没有按固定能量分类所有较小磁化的 Gibbs 态。

在固定键能 $e_0$ 的集合内还能将 (6) 写成只含磁化差的估计。记刚才得到的唯一最大轴向磁化态为 $\xi_{e_0}$。则该能量的每个平移不变 Gibbs 态 $\nu$ 都满足
$$
 |\nu(P)-\xi_{e_0}(P)|
 \le C_P\sqrt{ M(e_0)-\nu(X_0) } .
$$
内点取一条相应的有限斜率支撑线，端点取上面的 $t\to\pm\infty$ 即可。常数不依赖所选键能。若给定能量的 $M(e_0)=0$，则该能量下所有平移不变态已经相同，因为它们都实现最大值。
