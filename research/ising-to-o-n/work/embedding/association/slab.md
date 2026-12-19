# 三维圆自旋无磁化区的自由薄层

记 $S_w=\mathbb Z^2\times\{1,\ldots,w\}$。在最近邻铁磁 XY 模型中，对这个诱导子图用自由边界并作水平自由穷竭。自旋 $z_x=e^{\mathrm i\theta_x}$，记 $E_{xy}=\cos(\theta_x-\theta_y)$，$G(x,y)=\langle E_{xy}\rangle$。下标指定取哪张图。全格自由磁化率阈值和对齐边界磁化阈值分别为 $\beta_\chi,\beta_m$。

**定理。** 固定 $\beta_\chi\le\beta\le\beta_m$。有 $c>0$ 及有限的 $p$，对全部正整数 $w$、所有层 $a,b$ 和 $x\in\mathbb Z^2$，
$$
 \boxed{\qquad
 G_{S_w}((0,a),(x,b))\le 2\exp\{-c|x|_\infty/w^p\}.
 \qquad}                                                        \tag{1}
$$
下文可取 $p=11013$，仅为展示多项式性。低于 $\beta_\chi$ 时全格已经指数衰减。因此**任意一个固定厚度的自由薄层若没有指数衰减，三维全格必有正磁化**。这里允许薄层只有无质量行为，不要求薄层存在非零磁化，也不预设薄层有任何给定的临界指数。

证明先假定在很大一段尺度上平面 Simon–Lieb 判据都不收缩。它为薄层的两个外表面给出二点下界。将两份这样的薄层隔开许多层，在中间略降垂直耦合。由能量协方差的行列式下界，两端平面磁化的长波响应在调整后的某个参数上接近成比例。恢复耦合后，所得交叉项下界仍成立。于是每接入一份新的薄层，都能显著增加最底层同一测试的方差。这与全格红外界冲突。

## 平面判据和两面下界

写 $Q_r=[-r,r]^2\cap\mathbb Z^2$，$D_r=Q_r\times\{1,\ldots,w\}$。定义
$$
 \varphi_w(r)=\frac\beta2\max_a
 \sum_{\substack{u\in D_r,\ v\in S_w\setminus D_r\\u\sim v}}
 G_{S_w}((0,a),u).
$$
若 $\varphi_w(r)\le1/2$，则以水平平移后的 $D_r$ 迭代 [Simon–Lieb 不等式](../../infrared/scale.md#首次越界与临界下界)，把内部有限图二点放大到薄层二点，每步水平位移至多 $r+1$，得到 $G_{S_w}((0,a),(x,b))\le 2\cdot 2^{-|x|_\infty/(r+1)}$。

记 $R$ 为后面选择的大整数，暂假设
$$
 \varphi_w(r)>1/2\qquad(1\le r\le R).                            \tag{2}
$$
由[自由态红外界](../../infrared/scale.md)及[磁化阈值扩展](../../infrared/sharpness/extension.md)，任一全格子图上耦合不超过 $\beta$ 时
$$
 G(u,v)\le C/(1+|u-v|_\infty).                                  \tag{3}
$$
所有常数 $c,C$ 只依赖于所固定的温度，行间可变。由 Ginibre 不等式，任意三点还满足 $G(u,v)\ge G(u,y)G(y,v)$。确实，在 $\theta_y=0$ 的坐标中，余弦乘积用 Ginibre，正弦乘积给定所有余弦后由无场铁磁 Ising 符号的正相关非负。

每个 $r$ 的越界边至多 $Cwr$ 条，所以有某层对和水平位移 $|x|_\infty=r$，使二点至少为 $c/(wr)$。关于达到该距离的坐标的中垂面作反射正 Cauchy–Schwarz，得到某一层 $a$ 的同层轴向二点 $g_a(r)\ge c/(wr)$。水平坐标面、对角面的[同侧反射比较](../../infrared/scale.md#自由态与两个方向的反射)在自由薄层照常成立，故该层每个 $|x|_1\le r$ 的二点都至少为 $g_a(r)$。

为转移到指定的面，先记录一个三维比较。任意两层相距 $d$，在它们夹成的整个自由薄层中，可由第一层的指定点到第二层的某点取得
$$
 G\ge c(1+d)^{-4},\qquad |\text{水平位移}|_\infty\le d.             \tag{4}
$$
若 $d=2l\ge2$，取以中层为中心、高和宽的半径均为 $l$ 的三维自由立方体。因 $\beta\ge\beta_\chi$，全格 Simon–Lieb 判据在此盒不收缩，立方对称性给每个面上中心至该面的二点和至少 $1/(3\beta)$。两相对面各选一个二点至少为 $c/l^2$ 的点，经过中心作乘积下界，再作水平平移。奇距离先补一步最近邻，零距离直接成立。

用 (4) 从第 $a$ 层到任一指定层 $b$，两个端点同样平移，作两次乘积下界。尽管 $a$ 可随 $r$ 变，所得
$$
 G_{S_w}((0,b),(x,b))\ge \frac{c}{w^9(1+|x|_1)}
 \qquad (|x|_1\le R)                                             \tag{5}
$$
对所有 $b$ 同时成立。下文只需两端面上的 (5)。

## 从一端的窗到另一端

取高度上限 $H\ge\max(w,2)$，平面半径 $L\ge C H^{200}$，且 $R\ge4L$。对每个 $1\le h\le H$，取
$$
 A_h=\mathbb Z^2\times\{-w+1,\ldots,h+w-1\}.
$$
底端 $[-w+1,0]$ 与顶端 $[h,h+w-1]$ 各含一个完整的 $S_w$。先把第 $j$ 层至第 $j+1$ 层的所有垂直键同时改为 $\beta-t$，只改 $0\le j<h$，其中 $0\le t\le\tau=c_0H^{-5}$，$c_0$ 充分小。用 $G_t$ 记所得二点，$W=Q_L$。对 $0\le a,j\le h$ 和 $x\in Q_{\lfloor L/2\rfloor}$ 定义
$$
 B_{aj}(x)=\frac1L\sum_{u\in W}G_t((u,a),(x,j)).
$$
由水平平移和反演对称性 $B_{aj}=B_{ja}$。由 (3)、(5)，
$$
 0\le B_{aj}\le C,\qquad B_{00},B_{hh}\ge c w^{-9},\qquad
 B_{jj}\ge c H^{-13}=:m .                                       \tag{6}
$$
最后一个下界说明如下。中间点至 $0,h$ 中较近一层的距离为 $d$。以该点为中心取半径 $d$ 的三维自由立方体，在较近面上有某点的二点至少为 $c/d^2$，此处先用 $t=0$。只在这个有限盒中减弱耦合，每个余弦期望改变至多 $C t d^3$，因为每条边的协方差绝对值至多一。故整个参数段仍有 $c'/d^2$ 下界。通过这条连接把两个第 $j$ 层端点同样平移至较近面，付出 $c H^{-4}$，再用 (5) 即可。

**行列式估计。** 对任意 $0\le a,b\le h$ 和 $0\le j<h$，置
$$
 D_{ab,j}(x)=B_{aj}(x)B_{b,j+1}(x)-B_{a,j+1}(x)B_{bj}(x).
$$
若 $t$ 在 $[0,\tau]$ 均匀、$x$ 在内方块 $Q_{\lfloor L/2\rfloor}$ 独立均匀，则
$$
 \mathbb E_{t,x}|D_{ab,j}(x)|^2\le C H^5/L .                      \tag{7}
$$
先在水平方向作有限自由截断。记 $u'=(u,a),v'=(v,b),i=(x,j),k=(x,j+1)$。[有限图行列式不等式](../../infrared/sharpness/charge.md#有限图的行列式界)给
$$
 (G_{u'i}G_{v'k}-G_{u'k}G_{v'i})^2
 \le 2\operatorname{Cov}(E_{u'v'},E_{ik})
          \langle z_{u'}z_{v'}\bar z_i\bar z_k\rangle .
$$
对 $u,v\in W$ 求和前用 Cauchy–Schwarz。右端第二因子的和由[荷四点配对界](../../sector/matching.md#二洞与四洞)和 (3) 至多为 $C L^2$。于是
$$
 L^4 |D_{ab,j}(x)|^2
 \le C L^2\sum_{u,v\in W}\operatorname{Cov}(E_{u'v'},E_{ik}).
$$
对 $x$ 求和、对 $t$ 积分，右侧协方差之和被 $-\partial_t\sum_{u,v\in W}G_t(u',v')$ 控制，因为其余被减弱的键也贡献非负协方差。该导数的积分至多为 $C L^3$，仍由 (3)。除以 $L^4$、内方块点数和 $\tau$，再取水平自由极限，便是 (7)。无需无限体积关于耦合可微。

只取 $(a,b)=(j,j+1),(0,j+1)$，对 $j$ 求和，置 $\eta=L^{-1/4}$。由 (7)，至少有一个 $t$，使得至少一半的 $x$ 对这 $2h$ 个行列式均有 $|D|\le\eta$，因为总坏比例平均至多 $C H^6 L^{-1/2}$。以下固定这样的 $t,x$，写
$$
 u_j=B_{jj},\quad v_j=B_{j,j+1},\quad a_j=B_{0j},\quad
 r_j=a_j/\sqrt{u_j}.
$$
则
$$
 |u_j u_{j+1}-v_j^2|\le\eta,\qquad
 |a_j u_{j+1}-a_{j+1}v_j|\le\eta .
$$
由 (6)，$v_j\ge m/2$ 且 $|v_j-\sqrt{u_j u_{j+1}}|\le\eta/m$。代入后一式，得 $|r_{j+1}-r_j|\le C\eta m^{-5/2}$。因 $L\ge C H^{200}$，总误差至多 $\sqrt m/2$。故 $r_h\ge r_0/2$，也就是 $B_{0h}\ge \sqrt{B_{00}B_{hh}}/2\ge c w^{-9}$。

恢复 $t=0$ 只会增大二点。由 (4)，第 $h$ 层的每个好点可用同一水平平移接到顶面 $b_h=h+w-1$，位移至多 $w$，仍留在 $W$。对好点求和即得
$$
 \boxed{\qquad
 \sum_{u,v\in W}G_{A_h}((u,0),(v,b_h))\ge c w^{-13}L^3
 \qquad(1\le h\le H).
 \qquad}                                                       \tag{8}
$$

## 接入一个薄层

取 $D=\lceil K w^{13} L\rceil$，$K$ 是充分大的温度常数，要求 $R\ge D+4L$。记 $P=W$，$P'=W+D e_1$，$U=P\cup P'$。始终在固定第零层测试
$$
 F=\left|\sum_{a\in U}z_{(a,0)}\right|^2,\qquad V_h=\langle F\rangle_{A_h}\le C L^3.
$$
在 $A_h$ 上方另取独立厚 $w$ 薄层，其下表面自旋记作 $s'_i$。上表面旧自旋记作 $s_i=s_{(i,b_h)}$，并令
$$
 Y=\sum_{i\in U}s_i\cdot s'_i,\qquad \lambda=\frac{c_1}{L\sqrt{\log(2L)}} .
$$
以 $\mathbb E$ 表示两图独立时的平均。小常数 $c_1$ 可取到使
$$
 \mathbb E e^{\lambda Y}\le2.                                    \tag{9}
$$
具体地，$Z=\sum_{i\in U} z_{(i,b_h)}\bar z'_i$ 满足 $Y=\Re Z$。对 $\mathbb E|Z|^{2k}$ 展开，两图分别使用[带标签复 Wick 上界](../../loop/overlap.md#极点以内)，得两套排列之和。令 $J_{ij}=C/(1+|i-j|_\infty)$ 支配两图的二点。固定两套排列后，对所有 $2k$ 个标签求和，两套乘积用 Cauchy–Schwarz，至多为 $(\sum_{i,j\in U}J_{ij}^2)^k$。所以
$$
 \mathbb E|Z|^{2k}\le(k!)^2(C L^2\log(2L))^k.
$$
由独立整体旋转对称性，$Y$ 的奇矩为零，偶矩为 $2^{-2k}\binom{2k}k\mathbb E|Z|^{2k}$，逐项求和得 (9)。

$Y^l$ 是非负系数的整数荷余弦之和。Ginibre 使 $\operatorname{Cov}(F,Y^l)\ge0$。接入全部新键支配只在 $U$ 上加小耦合 $\lambda$，从而
$$
 V_{h+w}-V_h\ \ge\ \frac{\operatorname{Cov}(F,e^{\lambda Y})}{\mathbb E e^{\lambda Y}}
 \ \ge\ \frac{\lambda^2}4\operatorname{Cov}(F,Y^2).                \tag{10}
$$
独立新层的圆对称性给
$$
 \operatorname{Cov}(F,Y^2)=\frac12\sum_{i,j\in U}G_{\rm new}(i,j)
       \operatorname{Cov}_{A_h}(F,s_i\cdot s_j).
$$
旧层的每个余弦协方差非负。只保留 $i\in P,j\in P'$ 以及 $F$ 展开中第零层 $a\in P,b\in P'$ 的项，新层二点由 (5) 至少为 $c w^{-9}/D$。

为估计保留的旧层协方差之和，写 $a^0=(a,0)$，$i^+=(i,b_h)$，
$$
 T_P=\sum_{a,i\in P} z_{a^0}\bar z_{i^+}.
$$
两余弦积展开的两个整数荷期望均非负。保留其中一个，关于 $P,P'$ 中垂面作反射正性，得到
$$
 \begin{aligned}
 \sum_{a,i\in P\,;\ b,j\in P'}\operatorname{Cov}_{A_h}(E_{a^0 b^0},E_{i^+ j^+})
 &\ge \tfrac12\langle T_P\overline{T_{P'}}\rangle_{A_h}-C L^8/D^2\\
 &\ge \tfrac12|\langle T_P\rangle_{A_h}|^2-C L^8/D^2
 \ge c w^{-26} L^6 .
 \end{aligned}                                                 \tag{11}
$$
减项由 (3)，末步由 (8) 和 $K$ 的选择。反射正性只用水平方向，适用于任意有限厚度的两面自由薄层。

结合 (9)–(11)，
$$
 V_{h+w}-V_h\ge c\, w^{-48}L^3/\log(2L)
 \qquad (1\le h\le H).                                         \tag{12}
$$

## 尺度选择

取
$$
 L=\lceil A w^{11000}\rceil,\qquad
 N=\lceil w^{48}\log^2(2L)\rceil,\qquad H=1+Nw,\qquad R=D+4L.
$$
$A$ 取足够大的温度常数就保证 $L\ge C H^{200}$，因为 $H^{200}\le Cw^{9800}\log^{400}(2L)$。在 $h=1,1+w,\ldots,1+(N-1)w$ 累加 (12)，得到 $V_{1+Nw}\ge c L^3\log(2L)$，与 (3) 所给 $C L^3$ 上界冲突。故 (2) 不成立，存在 $r\le R\le C w^{11013}$ 使 $\varphi_w(r)\le1/2$，遂得 (1)。

这也给出单投影 Wolff 簇的一个有限尺度检验。给定幅度的符号 FK 连接概率随幅度递增，利用[幅度正关联](reflection.md#fk-表示)，有
$$
 \Pr(u\leftrightarrow v)\le (\pi^2/8)G_{S_w}(u,v).
$$
因此在这里的温度区间，自由薄层中水平距离远大于 $w^p\log(2w)$ 的多项式大小测试集之间不会有高概率连接，具体上界由 (1) 对端点对求和得到。尚未把周期立方体的奇绕高概率转成同温下这种自由薄层的长距离连接。

## 温度余量

记 $\beta_{\chi}(S_w)$ 为薄层磁化率发散阈值。以上论证还给
$$
 \beta_\chi(S_w)\ge\beta_m+c w^{-(3p+2)} .                       \tag{13}
$$
在 $\beta_m$ 取上文的 $r\le C w^p$。把 $\varphi_w(r)$ 的内部二点减小到有限图 $D_r$ 的自由二点，仍然不超过 $1/2$。这个有限量在 $[\beta_m,\beta_m+1]$ 上的 Lipschitz 常数至多 $C w^2 r^3$，因为有 $O(wr)$ 条越界边，每个二点的温度导数至多为内部边数 $O(wr^2)$，取最大值保留共同 Lipschitz 界。故升温度参数 $c w^{-(3p+2)}$ 后，该量仍不超过 $3/4$。在此温度参数直接用有限内部图迭代 Simon–Lieb，给指数衰减。

## 对三维 Ising 的检验

同一结论 (1) 在三维最近邻 Ising 的全格磁化率阈值成立，(13) 中也可将右侧的基准点取为这个阈值。取 $E_{xy}=\sigma_x\sigma_y$。这里列出需更换的论证。

* 全格阈值处的 (3) 可用 [Aizenman–Duminil-Copin 的红外界及其滑动版本](https://arxiv.org/pdf/1912.07973)。也可按[自由态的两尺度估计](../../infrared/scale.md)在可和区间用坐标面、对角面反射正性并取左极限。同侧比较所需的镜像差相关非负，可把对称点对的和、差分别除以二，给定支撑后是两组铁磁 Ising，差分量零场。Ginibre 的用途都由 Griffiths 代替。
* Simon–Lieb 中将 $\beta/2$ 换成 $\beta$。在全图上取源 $a,b$ 的流，在内部 $S$ 上叠加真空流，$a\in S,b\notin S$。第一份流必有一条 $a$ 至 $b$ 的路径。对可能的首次越界边 $x\to y$ 取并集上界，标出并删去该边的一次使用，付出 $\beta$。此时叠加图在 $S$ 内仍有 $a$ 至 $x$ 的连接，可沿它将 $a,x$ 换入第二份流。丢掉连接限制给 $\beta G_S(a,x)G(y,b)$。这是[切换引理](https://arxiv.org/pdf/1912.07973#page=11)在内部边上的使用。有限内部量若小于一会在稍高的温度参数仍收缩，故全格阈值处仍有 (4)。
* 这里行列式满足更直接的
$$
 |G_{ai}G_{bk}-G_{ak}G_{bi}|\le\operatorname{Cov}(E_{ab},E_{ik}).
$$
  在四源和真空叠加的同一未归一化质量下，两个乘积分别是 $a$ 连到 $i$、$a$ 连到 $k$ 的质量。全连通项抵消，其差的绝对值不超过 $a$ 未连到 $b$ 的质量，即右边。若有重合，用 $\sigma^2=1$ 直接得到。对两端求和便有 $L^2|D_{ab,j}(x)|\le\sum_{u,v}\operatorname{Cov}(E_{u'v'},E_{ik})$，积分得 $\mathbb E_{t,x}|D|\le C H^5/L$，由 $|D|\le C$ 可用 (7)。
* (9) 对独立层用[单分量 Wick 比较](../../os/cluster.md)，两份各有 $(2k-1)!!$ 种配对。固定两配对后仍用同一个 Cauchy–Schwarz 界，且 $[(2k-1)!!]^2/(2k)!\le1$。在 (10) 之后的新层平均中去掉 $1/2$，(11) 以 $z=\sigma$ 作实数反射正性，首项系数也可换成一。

可见此论证在两模型中只需对单个余弦能量或 Ising 边能量的响应下界，无需无条件的全图有符号关联比较。
