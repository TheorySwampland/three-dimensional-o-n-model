# 用消失密度的匹配代替固定端面

取三维最近邻 XY，零场自由穷竭。沿用[平板](../large-charge/slab.md)的记号 $d_l,s_l,\Pi_l$，分别是固定两面相距 $l$ 的剩余压强、扭角曲率密度、压强的相邻长度差。这里把全固定平板改成两个**无场的匹配**。每个原顶点至多新增一条边，没有辅助顶点。所需的边密度和单边耦合都能趋于零。新边可以很长，本页没有控制其二阶长度矩。

## 结论

固定 $0<\beta_0<\beta_\chi$，取 $\beta_0<\beta<\beta_\chi$。令
$$
 s_j=s_j(\beta),\qquad x_j=j^2s_j,\qquad
 n\in\operatorname*{arg\,max}_{j\ge2}x_j,\qquad a_n=n s_n .
$$
存在这样的整数 $n$，因为亚临界时 $x_j\to0$。以下考察充分大的 $n$，特别允许 $\beta\uparrow\beta_\chi$。此时
$$
 c_0/n\le a_n\le n s_n(\beta_\chi)\longrightarrow0.                    \tag{1}
$$
下界用 $x_n\ge4s_2(\beta_0)>0$，上界用扭角单调及[临界刚度起点](../continuity/onset.md)。

取 $0<\sigma<1/2$ 和 $0\le\gamma<\sigma/5$，固定 $0<J_*\le1$。置
$$
 v=a_n^\sigma,\qquad J=J_*a_n^\gamma .
$$
每一面分成边长 $L=n^8$ 的方块。在每块内独立均匀选取一个给定大小的匹配，给其边添加耦合 $J$。即使两端本来相邻，也只在原边上增加 $J$。记两端的增强为 $U,V$，定义
$$
 D_l(U,V)=\log\frac{Z(U,V)Z(0,0)}{Z(U,0)Z(0,V)} .
$$
这里在两端之外还有任意长的自由延伸。以 $d_l^{\rm mat}$ 表示 $D_l(U,V)$ **先取对数再平均**，除以面面积，先送两侧延伸至无穷再取横向极限。取每侧每块边数相同，其值可选成不超过
$$
 C L^2 a_n^{2\sigma/5-2\gamma}.
$$
则在 $n/2-1\le l\le n$ 的所有整数长度上有
$$
 \boxed{\qquad
 0\le d_l-d_l^{\rm mat}
 \le C s_n a_n^{(1-2\sigma)/3}+2n^{-3}+C n^{-7}
 =o(s_n).\qquad}                                                    \tag{2}
$$
常数可依赖 $\beta_0,\sigma,\gamma,J_*$。若只取固定任意小的单边强度，可取 $\gamma=0$。例如 $\sigma=1/4$ 时密度为 $O(a_n^{1/10})$。

这个估计把大曲率时的障碍保留在稀疏体系内。若临界曲率无界，按[亚临界极大尺度](../large-charge/force.md#一次跨尺度比较)有 $x_n\to\infty$ 的一列使 $d_{\lfloor n/2\rfloor}-d_n\ge c s_n$。因此同一列和同一匹配分布也有
$$
 d_{\lfloor n/2\rfloor}^{\rm mat}-d_n^{\rm mat}\ge c s_n/2 .
$$
反之若临界曲率有界，右边的两个匹配压强各自都是 $O(n^{-2})$。故只须在这种匹配增强上控制压强差。简单按新增总强度计费仍远大于目标。

## 有限图上一点谐波的比较

以下先在任意有限铁磁 XY 图上取非负纵场，$X_i=\cos\theta_i$、$Y_i=\sin\theta_i$。$F$ 和 $P$ 是两套权，在 $F$ 上只增加一组非负纵场得到 $P$。以 $\Delta$ 记 $P$ 减 $F$。令 $m_{i,k}=\langle\cos k\theta_i\rangle$。有绝对常数 $C$ 使对每个 $k\ge1$，
$$
 0\le\Delta m_{i,k}\le C^k
 \begin{cases}
 \Delta m_{i,1},& k\text{ 为奇数},\\
 \Delta m_{i,2},& k\text{ 为偶数}.
 \end{cases}                                                         \tag{3}
$$
不要求 $i$ 有外场。

证明只须对一条场边 $e$ 求导，再沿非负方向积分。两份独立角改写成 $\alpha+\delta,\alpha-\delta$，如[二谐波的双角展开](../ising-ii/harmonic.md#一点谐波的相对界)。导数乘 $Z^2$ 等于
$$
 2\sum_b w_b
 \left(\int \sin(k\alpha_i)\sin(\nabla_e\alpha)
                   P_b(\alpha)\,d\alpha\right)^2 .
$$
$P_b$ 是全部普通余弦边和场余弦的幂乘积，$w_b$ 是相应的非负指数展开权，场边外端取角零。因为 $e$ 的外端角固定为零，$\sin(\nabla_e\alpha)$ 只是单个正弦。另外，$\sin(k\alpha_i)=\sin\alpha_i\,U_{k-1}(\cos\alpha_i)$，第二类 Chebyshev 多项式的系数绝对值和不超过 $3^{k-1}$，幂次奇偶性相同。将每条普通余弦分成两个实坐标的乘积之和，每一项多出的偶次余弦幂不改变奇偶性且只减小绝对积分。奇 $k$ 因此与 $k=1$ 比较，偶 $k$ 与 $\sin\alpha_i\cos\alpha_i$ 比较。

这里要求改变的是纵场。若直接改变普通边，$\sin(\nabla_e\alpha)$ 中出现两个有相反符号的项，不能使用同一逐项论证。最后比较两张增强面时会用一次 Ginibre 不等式，使 (3) 只需对一面有场和无场的差使用。

设 $i$ 处未加场，向两图同时加 $hX_i$，$0<h\le1$。由 (3) 和 Bessel 级数，
$$
 \begin{aligned}
 \Delta\langle e^{hX_i}\rangle&\le C h(\Delta m_{i,1}+h\Delta m_{i,2}),\\
 \Delta\langle X_i\rangle_{h e_i}
 &\le C(\Delta m_{i,1}+h\Delta m_{i,2}).                            \tag{4}
 \end{aligned}
$$
右边都是加 $h$ 以前的读数。第一式直接展开。第二式将磁化写成两项期望的比，分母在 $P$ 下较大，$F$ 的分子非负，故只需控制分子差。此时 $X_i e^{hX_i}$ 的第 $k\ge1$ 个余弦系数至多 $C h^{k-1}/(k-1)!$。

## 两个抽取点的解耦

在同一图上取不同两点 $i,j$，都有强度 $0<h\le1$ 的场。写 $K_{ij}=\langle Y_iY_j\rangle$。对 $f,g$ 分别取下列任一函数，
$$
 e^{-h\cos\theta},\qquad e^{-h\cos\theta}\cos k\theta,\qquad
 e^{-h\cos\theta}\sin k\theta,\qquad k=1,2,
$$
有
$$
 |\operatorname{Cov}(f(\theta_i),g(\theta_j))|\le C h^{-2} K_{ij}.
                                                                        \tag{5}
$$
两个正弦型函数时，给定余弦后用正弦符号的铁磁 Ising 非负性及 $|\sin k\theta|\le k|\sin\theta|$ 即得。只有一个正弦型函数时为零。余弦型时仍用 (3) 的证明，但 $i,j$ 都有谐波。固定两个正整数 $k,l$，令 $d_i,d_j$ 分别为 $k-1,l-1$ 的奇偶余数。记
$$
 I_b=\int\sin\alpha_i\sin\alpha_j P_b(\alpha)\,d\alpha .
$$
在第 $b$ 项内先逐个实坐标展开，再作比较，原积分绝对值至多
$3^{k+l} I_{b+d_i e_i+d_j e_j}$，$e_i,e_j$ 表示在场边次数上加一的坐标。这里逐点多出的偶次余弦幂仍然可以删去。对平方按 $w_b$ 求和并换指标，多出
$$
 \frac{b_i^{d_i}b_j^{d_j}}{(2h)^{d_i+d_j}} .
$$
相对于 $w_b I_b^2$，两个次数的二阶矩都一致有界。确实去掉同一场的两条腿使角偶矩不减，故二阶下降阶乘矩至多为 $(2h)^2$。若总质量为零则所有被比较项也为零。由 Cauchy 及[纵向协方差不超过横向核](../lee/response.md)，两个谐波的协方差至多为 $C9^{k+l} h^{-2}K_{ij}$。将指数因子的绝对可和级数代回，得到 (5)。

令 $U$ 是一批都有相同场 $h$ 的点，$N=|U|\ge2$。记上标 $-i$ 表示**只删该点的场**，$-ij$ 表示删两处。对 $k=1,2$ 定义
$$
 b_{i,k}=\langle\cos k\theta_i\rangle^{-i},\qquad
 b_k=N^{-1}\sum_{i\in U} b_{i,k},\qquad
 c_i=\langle e^{hX_i}\rangle^{-i}.
$$
在有序不同点对上均匀抽 $i,j$，期望写作 $\mathbb E_* $。对每个背景分别成立
$$
 \begin{aligned}
 \left|\mathbb E_*\langle\cos k(\theta_i-\theta_j)\rangle^{-ij}
                       -b_k^2\right|&\le C/(Nh^3),\\
 \mathbb E_*\left|\langle e^{h(X_i+X_j)}\rangle^{-ij}-c_i c_j\right|
       &\le C/(Nh^3).                                                \tag{6}
 \end{aligned}
$$
事实上回到全场时，删两处的归一化分母为 $\langle e^{-h(X_i+X_j)}\rangle\ge e^{-2}$，用 (5) 可将它与两个分母的乘积比较。分子同样处理，第二式的分子就是一。逐对误差至多为 $Ch^{-2}K_{ij}$。由整体角 Ward 恒等式，$h\sum_{j\in U} K_{ij}\le\langle X_i\rangle\le1$，得到 (6)。第一式还用了去掉相同点只改变平均 $O(1/N)$。没有假定给定非均匀背景后的点对独立。

## 极大长度附近的单面下界

在上述 $n,\beta$，对所有 $1\le R\le\sqrt n$，有
$$
 \sum_{y\in\{0\}\times[-R,R]^2}
 G_{\beta,Q_{C_0 R}}(0,y)\ge c\sqrt R .                              \tag{7}
$$
这里 $G$ 是点积。[双重滑动折叠](../large-charge/slide.md)只要求[有限支撑的 Simon 泛函](../large-charge/history.md#有限尺度的参照图)满足 $P_{64R}(\beta)\ge1/2$。若有某个 $R$ 不成立，同一递推给 $G_\beta(z)\le 2^{-\lfloor |z|_\infty/(64R+1)\rfloor}$。由[自由态的平面和上界](../large-charge/force.md#一次跨尺度比较)，
$$
 s_n\le \frac{\beta^2}2\sum_{y\in\mathbb Z^2}G_\beta(n-2,y)
 \le C R^2 e^{-c n/R}.
$$
这与 $n^2s_n\ge c_0$ 矛盾。这里 $n$ 要求充分大。对 $\beta=\beta_\chi$ 则任意 $R$ 都可以直接用 (7)。

在自由柱内部取一块边长 $L=n^8$ 的方形，距两时间端及侧面都超过 $C_0\sqrt n+2$。设 $U$ 占该块至少 $99/100$ 的点，施加统一场 $h\in(0,v]$。块外允许其它非负场和任意铁磁增边，$U$ 上没有其它场。上述删单点读数满足
$$
 b_1\ge c B(h),\qquad b_2\ge c h B(h),\qquad
 B(h)=\min(h^{3/5},n^{1/4}h).                                      \tag{8}
$$

先证第一式，并只计 $U$ 中至少有一个面内邻点仍在 $U$ 的点，记其集合为 $A$。剔除孤立点后仍有 $|A|\ge0.95 L^2$，可沿固定一条横向坐标给每个被剔除的内点配一个不同的缺失邻点，边界带单计。令 $R=\lfloor\min(h^{-4/5},\sqrt n)\rfloor$。取边长 $8R$ 的不交小方形铺在大块内。至少有 $c L^2/R^2$ 个小方形 $S$ 满足 $|S\cap A|\ge 3|S|/4$。对 $|z|_\infty\le R$ 的面内位移，这些方形中各有至少 $c R^2$ 个 $x$ 使 $x,x+z\in S\cap A$。用增边把 (7) 的盒移到每个这样的 $x$ 上作下界，在零场原柱中便有
$$
 \left\langle\left(\sum_{x\in S\cap A}X_x\right)^2\right\rangle
      \ge c R^{5/2}.
$$
只在 $S\cap A$ 加场，对数配分增量至少为 $\log(1+c h^2 R^{5/2})$，因零场的奇矩消失。由凸性，场导数至少为此式除以 $h$。现在加回其余场和边，磁化只增。对这些小方形求和再除以 $N$，用 $h^2 R^{5/2}\le1$，得 $A$ 对第一磁化均值的贡献至少为 $c h\sqrt R\ge c' B(h)$。逐点去掉自身场时，磁化最多减少 $h$，因为单点纵向方差不超过一。由 (1) 及 $h\le v$，$B(h)/h$ 一致趋于无穷，故仍有同阶下界。

对 $x\in A$ 选邻点 $y\in U$。把全部场看成到同一自由圆自旋 $g$ 的边，$x$ 的场已去掉，$yg$ 上仍有强度 $h$。在该图以 $C(q)$ 表示给定整数源的配分比。则
$$
 C(2x-2g)\ge c C(x+y-2g)\ge c' h C(x-g).
$$
第一步由[有界电荷换位](../embedding/energy.md#有界电荷的局部换位)用于原边 $xy$。第二步沿 $yg$ 移动一单位，说明小耦合时的常数。按所引证明中单边的指数尾，给定 $x-g$ 时该边净量的绝对值均值一致有界，且不依赖耦合的下界。取固定足够大的 $K$，$|k|\le K$ 至少占一半质量。在这些项中把净量改一，$I_{|k\pm1|}(h)/I_{|k|}(h)\ge c_K h$，直接由 Bessel 级数即知。其余边不变即得。对 $A$ 平均产生 (8) 第二式。

## 一次匹配更新

固定另一面的场，$F$ 表示无该场，$P$ 表示有该非负场。两图在当前面上的场和增边完全相同。记 $\mathcal I=\log Z_P-\log Z_F$。在一个块当前的 $U$ 上统一加场 $h$，其余点的状态固定。令
$$
 D(h)=\Delta b_1+h\Delta b_2\ge0.
$$
在 $U$ 上均匀抽两个不同点 $i,j$，去掉它们的场并加边 $J\cos(\theta_i-\theta_j)$。本次操作后这两点永不再参加匹配。记变动后的量为 $\mathcal I'$。有
$$
 \mathbb E_*[\mathcal I'-\mathcal I]
 \ge c J^2 B(h)D(h)-C h D(h)-C/(Nh^3),\qquad
 0\le\partial_h\mathcal I\le C N D(h).                              \tag{9}
$$
导数上界正是 (4) 逐点求和。

证明第一式。在两图的 $-ij$ 背景上令
$$
 W=\langle e^{J\cos(\theta_i-\theta_j)}\rangle^{-ij},
 \qquad V=\langle e^{h(X_i+X_j)}\rangle^{-ij}.
$$
则左侧的变化量为 $\Delta\log W-\Delta\log V$。因为 $W\le e$，且每阶余弦角差在添场后不减，保留前两阶得
$$
 \Delta\log W\ge c J^2\sum_{k=1,2}
      \Delta\langle\cos k(\theta_i-\theta_j)\rangle^{-ij}.
$$
用 (6)，平均后右侧至少为 $cJ^2\sum_k (b_k^P+b_k^F)\Delta b_k-C/(Nh^3)$。由 (8) 得到 (9) 的正项。另一方面 $V\ge1$，故
$$
 \mathbb E_*\Delta\log V\le\mathbb E_*\Delta V
   \le C\mathbb E_*[\Delta c_i+\Delta c_j]+C/(Nh^3)
   \le C h D(h)+C/(Nh^3)
$$
由 (6)、(4) 即得。

## 降场至零

因为 $J^2 B(h)/h\ge J^2\min(v^{-2/5},n^{1/4})\to\infty$，(9) 中的 $ChD(h)$ 可以吸收。此处用 $\gamma<\sigma/5$ 和 (1)。取 $h_*=n^{-3}$，初始 $h=v$，每步先使 $U$ 上的场降至
$$
 h'=\max\{h_*, h-c_1 J^2 B(h)/L^2\},
$$
再在场 $h'$ 下按上节方案作一次匹配。常数 $c_1>0$ 取充分小。若 $h'=h_*$，做完这一步就停止。$h/h'\le 2$ 对大 $n$ 成立，因为 $B(h)/h\le n^{1/4}$。在两图的任一图上由[纵横比较](../lee/response.md)及 Ward，有
$$
 0\le\partial_h^2\log Z
 \le\sum_{i,j\in U}K_{ij}\le N/h.
$$
所以降场时 $\mathcal I$ 的损失至多为
$$
 (h-h')\partial_h\mathcal I(h')+ C N(h-h')^2/h' .
$$
由 (9) 和 $B(h)\le2 B(h')$，第一项被匹配的条件均值增益吸收，第二项至多 $C/(N(h')^3)$。每次更新的条件期望损失于是至多 $C n^9/L^2$，只用了 $N\ge0.99 L^2$。

本算法所需的步数为确定数，最多为
$$
 1+C L^2 J^{-2}\int_{h_*}^v\frac{dh}{B(h)}
 \le 1+C L^2 J^{-2}(v^{2/5}+n^{-1/4}\log n)
 \le C' L^2 a_n^{2\sigma/5-2\gamma}.
$$
事实上完整一步所跨区间内 $1/B$ 至少为降场前的值。最后一步用 (1) 及 $2\sigma/5<1/4$。因而在全部步骤中 $U$ 的密度始终至少为 $0.99$。最后删除剩余各点的 $h_*$ 场，损失至多 $L^2 h_*$，用磁化差至多一即可。总计每单位面积损失至多 $n^{-3}+C n^{-7}$。从未匹配点中依次均匀抽两点，给出的就是给定最终大小的均匀匹配。

## 两面及压强极限

取很大自由柱，两面相距 $l$。最外侧一圈方块不作匹配更新，最后删除其场并按面积支付代价。逐块使用上节操作，已处理块保留所得匹配，未处理块保留 $v$。所有背景一致适用 (9)。另一面先用固定有限正场，再在有限图上送至硬固定。记 $A,B$ 为两个硬固定面。则
$$
 \frac1M\mathbb E D_l(U,B)\ge
 \frac1M D_l(v\mathbf1_A,B)-n^{-3}-C n^{-7}-o_M(1).
$$
这里 $M$ 是整个截面面积，$U$ 重新表示第一面的匹配。对另一面单独作同样的比较。

有一个逐图不等式
$$
 0\le D_l(A,B)-D_l(U,V)\le
 [D_l(A,B)-D_l(U,B)]+[D_l(A,B)-D_l(A,V)].                             \tag{10}
$$
左边用 Ginibre 增场分别锁住两面，锁住后同侧增强仅给常数因子。右边把 $U,V$ 都放在背景上，增加两面的钉扎场，其混合对数增压非负，再消去钉扎面上的常数。这样两张匹配不用在 (3) 中彼此充当普通边扰动。

对只带有限匹配的项，先取时间延伸极限，再送横向边长趋无穷。其平均每面积混合压强有极限。确实，在无限平面各块独立取匹配，将各新边从零同时增至 $J$，单个对数配分增量的导数为边点积之和。对每个位置类型，由固定邻域自由图和无限自由图夹逼，内部点的平均期望沿自由横截面收敛，有界支配给出积分收敛。最外圈块的匹配有无只改变趋零的面积比例。带固定端的原图极限按[平板](../large-charge/slab.md)及[弱场压强](../ising-ii/weak.md#不改层距的结论)取。单面 $v$ 与另一面硬固定的压强不小于两面都用 $v$ 时的 $f_l(v)$。用 (10) 得
$$
 d_l-d_l^{\rm mat}\le 2[d_l-f_l(v)]+2n^{-3}+C n^{-7}.
$$
由[亚临界极大尺度的弱场近似 (17)](../ising-ii/weak.md#只看趋零的场强)得 (2)。由于 (10) 左端非负，也可用 Markov 不等式在固定有限个长度上同时选图，或者仅使用对匹配的平均。
