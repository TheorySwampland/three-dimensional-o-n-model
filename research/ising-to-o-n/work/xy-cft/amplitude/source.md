# 正场二荷相对磁化平方的严格幂降

**研究推导，待复核。** 取三维最近邻铁磁 XY 的自由磁化率端点 $\beta_\chi$。以下不要求非零全格距极限、某一列二点指数、两临界阈值相等或柱曲率上界。将在一枚远小于磁化尺度的小窗上用[普通增长纪录](../drift/record.md#全部前缀)。先把同号双荷窗的高矩送到带场图，再把正场接到一枚共同的自由幽灵点。此时可对一条真正的普通开路使用[单链换色](../../large-charge/orderhit.md#单链的次序恒等式)。

## 结论

记 $z_i=e^{\mathrm i\theta_i}=X_i+\mathrm iY_i$。在齐次非负纵场 $h$ 下取全格自由穷竭，$M(h)=\langle X_0\rangle_h$。在 $Q_R=[-R,R]^3$ 外全固定为第一轴正向时，记
$$
  W_R=\langle X_0\rangle_{Q_R}^+,\qquad
  U_R=\langle\cos(\theta_0+\theta_{e_1})\rangle_{Q_R}^+ .
$$
存在固定 $\eta>0$ 和 $C<\infty$，使
$$
 \boxed{\begin{aligned}
     \langle \cos(2\theta_0)\rangle_h+
       \langle\cos(\theta_0+\theta_{e_1})\rangle_h
                           &\le C M(h)^{2+\eta},\\
     \langle \cos(2\theta_0)\rangle_{Q_R}^++U_R
                           &\le C W_{\lfloor R/4\rfloor}^{\,2+\eta}.
 \end{aligned}}                                                       \tag{1}
$$
第一式也允许任意 $0<\beta\le\beta_\chi$ 且 $\beta$ 在固定正紧区间内，**若所选小窗内有下文 (5) 的二点行和下界**。临界情形不需要这一额外检验。硬边界式右侧使用较小盒的磁化，未把它与 $W_R$ 作固定倍数比较。

## 把二荷窗的矩带入正场

先在有限图令 $h_i\ge0$ 任意，$m_i=\langle X_i\rangle_h$。对任意有标号的符号腿表 $z_{x_a}^{\sigma_a}$、$\sigma_a\in\{-1,1\}$，有
$$
  0\le\left\langle\prod_a z_{x_a}^{\sigma_a}\right\rangle_h
     \le\sum_{S\subseteq\{\text{标签}\}}
        \prod_{a\in S}m_{x_a}
        \left\langle\prod_{a\notin S} z_{x_a}^{\sigma_a}\right\rangle_0 .
                                                                    \tag{2}
$$
这里零场仍是该有限图。普通边及端点可以共用任何给定的非负逐点振幅，负号表示取共轭。

证明用[实颜色的配对及抽路](../arm/vacuum.md#记号与抽路)。给复腿取平面向量 $(1,\sigma_a\mathrm i)$，所有收缩用双线性内积。复腿同号互配给零，异号给二，复腿与纵场腿互配给一，故各项非负。按实际配偶，把所有接到纵场腿的标签组成 $S$。依标号顺序先抽这几条路，每条在当前余图上与任意纵场腿相连的质量正是当前磁化。确实选择该源副本消去指数展开的一项阶乘，最后用 $K_h h=m$，这里 $K_h(i,j)=\langle Y_iY_j\rangle_h$。振幅已在读数、耦合与场中同时计入。每次抽路只减小振幅，故磁化至多为原 $m_{x_a}$，这是 Ginibre 增边比较。

其余标签必须彼此互配。给定已经抽出的各段，再抽这些互配段，若使当前振幅 $p$ 变为 $pq$，带场权和零场权只差配分比的比较
$$
       Z_{pq}(h)/Z_p(h)\le Z_{pq}(0)/Z_p(0).
$$
这是因为沿 $0$ 到 $h$ 的射线，分子对数导数不大于分母对数导数。故去场后放开其余标签的所有互配，就得到削弱零场的复腿矩。由 Ginibre 恢复原振幅得 (2)。这个估计没有把复腿逐个用无色 Gaussian 上界代替。

取非负概率 $f$，支撑处 $m_x\le m$，$F=\sum_x f_x z_x^2$。对于偶整数 $p\ge2$，
$$
                   \|F\|_{p,h}\le \|F\|_{p,0}+3m .                  \tag{3}
$$
事实上展开 $|F|^p$ 后用 (2)。若一枚双荷标签至少有一腿进 $S$，这枚双荷的两种单腿选择和双腿选择的总系数至多为 $2m+m^2\le3m$。若仍剩一腿，则其位置求和后是 $\sum f_x z_x$ 或共轭，绝对值至多一。其他双荷位置求和后给 $F$ 或共轭。故留有 $k$ 枚完整双荷的零场项至多付 $\|F\|_{p,0}^k$，再作二项式求和。更精确地保留单腿的 $p$ 阶矩可以把 $3m$ 换成 $2m\|\sum f_x z_x\|_{p,0}+m^2$。下文只需 (3)。

## 在小盒上放大一条臂

记 $G(x)=\langle z_0\bar z_x\rangle_0$ 为全格临界自由二点，$X_s=\sum_{Q_s}G$，$A_s=X_s/s^3$。固定一个满足[增长纪录条件 (4)](cycle.md#三维临界尺度)的半径 $s$。令 $f$ 为 $Q_s\setminus\{0\}$ 上均匀概率。考虑包含此盒的临界自由子图加非负纵场，$m_i\le m$ 在 $Q_s$ 内成立。由 (3) 及[二荷矩 (5)](cycle.md#三维临界尺度)，有某个固定 $\gamma>0$，对每个偶整数 $p\ge2$，
$$
     \|F\|_{p,h}\le C_p A_s s^{-\gamma}+3m .
                                                                    \tag{4}
$$
这里也可直接用[二荷 Hardy 矩界](../../large-charge/hardycharge.md#定理)和[原格二荷幂降](../drift/power.md#结论)，只需 $p$ 固定。

设当前图还有
$$
          \sum_x f_x\langle z_x\bar z_0\rangle_h\ge c A_s.            \tag{5}
$$
以 $L$ 表 $Q_s\setminus\{0\}$ 上 $\langle z_x^2\rangle_h$ 的最小值。将所有非负场接到一枚自由幽灵点 $g$，记
$$
       H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle_{\rm aug}.
$$
在此无场增广图上 $H_{gg}(x)=\langle z_x^2\rangle_h$，$\langle z_x\bar z_g\rangle_{\rm aug}=m_x$。对[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)取两个相同的远端 $g$ 及一枚普通端 $0$，得到
$$
       H_{gg}(x)\langle z_x\bar z_0\rangle_h
                           \le 2m_x H_{g0}(x).
$$
于是
$$
                     c A_s L\le 2m\sum_x f_x H_{g0}(x).              \tag{6}
$$

在增广图中从 $g$ 至 $0$ 抽一条实颜色普通桥 $\mu$，质量为 $m_0/2$。给定配对，在 $x$ 处桥经过的接合数为 $l_x$，总接合数为 $d_x$，令 $P_x=l_x/(2+2d_x)$，$P=\sum f_x P_x$。由[单链一访 (3) 和多点换色 (4)](../../large-charge/orderhit.md#单链的次序恒等式)，
$$
 \sum_x f_x H_{g0}(x)=8\mu(P),\qquad
             \mu(P^p)\le C_p\left[s^{-3p}+\langle |F|^p\rangle_h\right].
                                                                    \tag{7}
$$
第二式的细节如下。给定一条桥，只要 $P\ge 2p^2\max f_x$，按 $f_xP_x/P$ 独立抽 $p$ 个点时，重复的概率至多一半。故 $P^p$ 至多为互异点表的和的两倍。其余情形直接用 $C_p s^{-3p}$。对互异点表用上述换色上界，右边是
$$
        \left\langle X_g X_0 \prod_{j=1}^p X_{x_j}Y_{x_j}
                                                 \right\rangle_{\rm aug}.
$$
每项非负，故可以补入重合点。按 $f$ 求和，$|\sum f_x X_xY_x|\le |F|/2$，而 $|X_g X_0|\le1$。最后 $|F|$ 在共同转角下不变，所以它在增广图的矩等于带场图的矩。这条普通桥在 $g$ 处也作配对。这里用的是单图桥，不是[两份流的横向桥](bridge.md)。

用 $\mu(1)\le m/2$ 作 Hölder，再合并 (4)、(6)、(7)，得到
$$
       \boxed{\quad
       L\le C_p m^{\,2-1/p}\big[s^{-\gamma}+m/A_s+s^{-3}/A_s\big].
       \quad}                                                       \tag{8}
$$
同样适用于全格齐次场的穷竭极限。先固定 $s,p$，上式消去全部路径后只剩有限点矩。即使 (5) 只在极限成立，也可先在足够大图中取一半常数。

## 选择小尺度

先设 $m$ 充分小。由[每个前缀的增长纪录 (3)](../drift/record.md#全部前缀)，存在固定 $c_0>0$，能在
$$
              m^{-c_0}\le s\le m^{-1/4}
$$
取上述纪录。全格 $X_s\ge c s$，故 $m/A_s\le C m s^2\le C m^{1/2}$，$s^{-3}/A_s\le C/s$。所以 (8) 中括号至多为 $C m^\xi$，其中 $\xi=\min\{c_0\gamma,1/2,c_0\}>0$。取固定偶整数 $p>2/\xi$，得到 $L\le C m^{2+\xi/2}$。较大的 $m$ 用常数上界，$m=0$ 时直接用同号矩界。

在临界齐次场中，(5) 由 Ginibre 增场及全格平移不变性得出，取 $m=M(h)$。每点二荷相同，故给出 (1) 中第一行的同点结论。在低于临界的均匀场版本中 (4) 仍然是临界上界，(5) 则须以临界 $A_s$ 检验。

对硬边界，先在 $Q_{\lfloor R/2\rfloor}$ 上全正固定外部，取 $m=W_{\lfloor R/4\rfloor}$。由[正边界下界](../../lee/equation.md#两个方向的比较)或只保留一枚距中心 $O(R)$ 的钉点，$m\ge c R^{-2}$，故可取 $s\le C R^{1/2}$。对大 $R$ 此窗中每点的磁化都至多为 $m$，因为以各点为中心的 $Q_{\lfloor R/4\rfloor}$ 包含在较大的固定盒内。又因外部正固定可由将全格外点全部接到共同幽灵点再把边强送至无穷得到，Ginibre 使内点的点积二点不低于全格自由值，(5) 成立。最后对窗中每个 $x$，$Q_{\lfloor R/2\rfloor}\subset x+Q_R$，同样的正固定比较说明
$$
         \langle z_0^2\rangle_{Q_R}^+\le
                           \langle z_x^2\rangle_{Q_{\lfloor R/2\rfloor}}^+ .
$$
故左边不超过 (8) 所估计的最小值。

从同点到邻点，直接在公共幽灵图中对 $2\cdot0-2g$ 用[有界电荷换位 (3)](../../embedding/energy.md)，把一腿移一条普通边，代价只依赖其固定正下界及总电荷数。这样得到 (1) 的两行。以上论证没有要求正边界磁化在临界点取特定幂次。
