# 分开两枚普通端的严格增益

三维最近邻铁磁 XY 的零场自由立方盒极限。逆温度取 $s\in I=[\beta_\chi,\beta_m]$。沿用[有限三点](triangle.md)的记号
$$
      G(x)=c_s(x-0),\quad K(y)=c_s(2y-2\cdot0),\qquad
      H_{ij}(y)=c_s(2y-i-j).
$$
$0$ 单独用作荷时是原点的一枚单位荷。以下证明在整个闭温带一致成立，不假定区间有正长度。推导待复核。

## 结论

只要 $r=\min(|y|,|b|)\to\infty$，就有
$$
 \boxed{\qquad
        \frac{K(y)G(y-b)}{G(y)H_{0b}(y)}\longrightarrow0,\qquad
        \frac{c_s(2y-P-b)}{H_{0b}(y)}-a_P(s)\longrightarrow0 .
 \qquad}                                                            \tag{1}
$$
$P$ 为任意固定的一荷整数表，$a_P$ 是[普通一荷系数](../separation.md)。尤其 $H_{ub}(y)/H_{0b}(y)\to1$ 对每个固定 $u$ 成立。**不再限制三个距离间的比值或幂次**，也不要求 $|y-b|$ 趋于无穷。先把 $b$ 送远，第一式就给出[一访平移比文中的 $K=o(G A)$](cone.md#比-a-g-更小)。

若三处两两趋远，则两份普通端的相对分离同时成立，
$$
 \frac{c_s(2y-P-\tau_b Q)}{H_{0b}(y)}-a_P(s)a_Q(s)
                           \longrightarrow0                          \tag{2}
$$
对固定一荷 $P,Q$ 成立。允许在双荷端另作固定二荷模板替换，分母作同一替换。这里没有假设双荷端有唯一的局部流极限。

证明的关键是对任意 $s_n\to\beta\in I,\ |y_n|\to\infty$，若取子列使下式对所有固定 $i,j$ 都有极限，则
$$
          q(i,j)=\lim_n H_{ij}(y_n)/K(y_n)
       \quad\Longrightarrow\quad
                 \boxed{\ \sup_{i,j}q(i,j)=\infty .\ }                \tag{3}
$$
下面先证 (3)。仅在需要区分时标明温度下标。

## 固定端的核

对固定 $i,j$，沿有限格路[移荷](../../embedding/energy.md#有界电荷的局部换位)，$H_{ij}(y)/K(y)$ 与倒数都有固定上界。故可用对角子列使 (3) 中各极限都存在。由[背景有向三角式](../../switch/background.md#定理)，在背景 $2y-i-j$ 中沿 $i-j$ 和 $j-i$ 移荷，
$$
                      H_{ij}(y)^2\ge K(y-i)K(y-j).
$$
结合[二荷固定平移比](triangle.md#普通二点的一个小量)知 $q(i,j)\ge1$。又由[同号交换三角式](../../large-charge/collisionlimit.md#两条格点比较)，
$$
          H_{ij}(y)G(y-w)
             \le H_{iw}(y)G(y-j)+H_{jw}(y)G(y-i),                     \tag{4}
$$
因此 $q(i,j)\le q(i,w)+q(w,j)$。

$q$ 在同时平移 $i,j$ 时不变。只需说明 $H_{ij}(y)$ 对远点 $y$ 的固定平移比也趋一。取 $R=|y|$，在 $y$ 开始沿任意格轴取 $\lfloor\sqrt R\rfloor$ 步。由[二荷平移界 (4)](triangle.md#普通二点的一个小量)与固定移荷，这段上的 $H_{ij}$ 至多为 $C_{i,j} K(y)$。关于远点的任意固定 $m$ 阶差分至多为 $C_{i,j,m} R^{-m}$，由[分离解析图](../../ward/flux/chart.md#结论)取两个有界插入。取 $m>16$，利用 $K(y)\gtrsim R^{-8}$，与二荷平移界相同的 Newton 插值给单位步差至多 $C_{i,j} K(y)/\sqrt R$。故所取子列的 $q$ 平移不变。

## 有界假设与远盒平均

反设存在 $M<\infty$ 使 $q(i,j)\le M$ 处处成立。记 $W_l=Q_{2l}\setminus Q_l$。取一列整数 $l_n\to\infty$ 充分慢，使 $l_n\le |y_n|^{1/4}$，且
$$
     \sup_{|i|,|w|\le 2l_n}
      \big|H_{iw}(y_n)/K(y_n)-q(i,w)\big|\longrightarrow0 .
$$
这是固定有限窗口上的对角选择。写 $W=W_{l_n}$、$y=y_n$，
$$
                S_n=\sum_{w\in W} H_{0w}(y).
$$
则对每个固定 $z$，
$$
 \begin{aligned}
       1-o(1)\le S_n/(|W|K(y))&\le M+o(1),\\
               \sum_{w\in W}H_{zw}(y)/S_n&\longrightarrow1 .
 \end{aligned}                                                       \tag{5}
$$
第二式用 $q(z,w)=q(0,w-z)$，固定平移造成的对称差占比趋零。

现在允许在固定有限点集将半径改成任意 $0<p_v\le1$，相应耦合为 $s_n p_vp_w$，上标 $p$ 表示在这个改图上取单位自旋矩。用[固定削弱的长腿](../arm.md#固定削弱下的长腿)定义
$$
                 \lambda_i(p)=\lim_{|x|\to\infty}
                        G_\beta^p(i,x)/G_\beta(x)>0 .
$$
下面证明固定 $p,i$ 有
$$
                \lim_n \sum_{w\in W} H^p_{iw}(y)/S_n
                                               =\lambda_i(p).         \tag{6}
$$
这里仅有 (5) 的平均平移比，不能预先在每个 $w$ 处套用普通端的相对分离。

### 平均后的预留键论证

先在原点附近的一组固定连通边上把耦合减半，记为撇号。固定该处一荷表 $P$，$U=P-0$，$d=c'_\beta(U)>0$。对每个 $w\in W$ 取背景 $U+w-y$，相应核记作 $D_w(v,z)$。由[普通二点小量 (3)](triangle.md#普通二点的一个小量)、固定端中性团分离及 $G(y-w)/G(y)\to1$，有
$$
 \begin{aligned}
   c'_{s_n}(U+w-y)/G(y)&\to d,\qquad
      D_w(0,z)\to c'_\beta(P-z)/d,\\
      D_w(v,z)&\to G_\beta(v-z)+O(G_\beta(v)G_\beta(z))
 \end{aligned}                                                       \tag{7}
$$
对固定 $v,z$，以上极限都对 $w\in W$ 一致。最后一行表示有确定极限，其与所给主项之差受该误差控制。

对固定的 $z$ 在 $U$ 支撑外，[普通端的两条跨团误差](triangle.md#从一个单位荷到任意固定一荷)给出
$$
 \left|c'_{s_n}(2y-z-w-U)-c'_{s_n}(U)c'_{s_n}(2y-z-w)\right|
     \le C_U G(z)H_{0w}(y)+ C_{U,z}G(w)K(y).
$$
这条不等式本身不用普通端相对平移比。后一项除以 $H_{0w}(y)$ 一致趋零，由该文 (8) 可知。沿预留键插值也有
$$
      |c'_{s_n}(2y-z-w)-H_{zw}(y)|
               \le C G(z)H_{0w}(y)+C_zG(w)K(y).
$$
于是对最后一条腿，(5) 与 (7) 给
$$
         \frac{G(y)}{S_n}\sum_{w\in W} D_w(z,y)
                    =1+O(G_\beta(z))+o(1).                            \tag{8}
$$

对每个 $w$ 用[带背景开迹](../../switch/background.md#定理)从 $0$ 走到 $y$，把测度相加再乘 $G(y)/S_n$。由 (7)–(8)，[反向单臂的多壳证明](cone.md#反向单臂)适用于这份混合。具体地，在极限温度的好壳 $A_r$ 上，访问和除以 $\sum_{A_r}G_\beta$ 后，一阶矩在先送 $n$ 再送 $r$ 时趋于 $a'_P(\beta)/d$，同壳二阶矩有界。对[两访的每个顺序](../separation.md#保留顺序的二访界)，只有最后一项是 $D_w(z,y)$ 型因子，其余项有 (7) 的一致极限。因此各顺序可以先用 (8) 求和，再对混合后的两项用 Cauchy–Schwarz 控制交叉项。先固定内壳送远外壳，再送远内壳，异壳二阶矩上极限仍至多为 $a'_P(\beta)/d$。取任意多个充分分离壳的算术平均，用 Cauchy–Schwarz 得总质量下极限至少为 $a'_P(\beta)/d$。第一行分母给出
$$
        \liminf_n\frac{\sum_{w\in W}c'_{s_n}(2y-P-w)}{S_n}
                                       \ge a'_P(\beta).
$$
展开恢复所留耦合，在原点单位荷上按 $S_n$ 归一后总和精确为一。所有固定项的下界取等，见[预留键取等](../separation.md#预留的键迫使所有下界取等)。由[加权降阶乘与固定窗](cone.md#反向单臂)，反向后混合流
$$
                S_n^{-1}\sum_{w\in W}\mathcal R_{2y-0-w}^{s_n}
$$
的每个固定窗趋于普通单源律 $\mathcal Q_0^\beta$。各有限荷数下的固定阶重数矩对 $w$ 一致有界，故同样能移根至 $i$ 再乘任意固定 $p$ 的削弱权。真空配分比按局部极限收敛，目标是 $\lambda_i(p)$。这证明 (6)。

## 一致于有限削弱的乘积上界

令 $i,j,p$ 固定。在改图上使用 (4)，再对 $w\in W$ 求和。对每个固定 $i$，$G^p(i,y)/G(y)\to\lambda_i(p)$，用[一荷联合极限](../coherence.md#固定壳只用极限温度)对局部改动展开即可。还有
$$
               G^p(w,y)/G(y)\longrightarrow1
                                   \qquad(w\in W\text{ 一致}).
$$
事实上固定中性改动在 $w-y$ 二点上的误差至多为 $C_p G(w)G(y)$，只须用[中性两团交换](../separation.md#固定局部更改下的短程项)。而 $G(y-w)/G(y)\to1$ 已由所取盒的半径上界保证。因此 (5)、(6) 给出
$$
       \boxed{\qquad
           \limsup_n \frac{H^p_{ij}(y_n)}{K(y_n)}
                     \le 2M\,\lambda_i(p)\lambda_j(p).
       \qquad}                                                       \tag{9}
$$
这里的 $2M$ 不随 $p$ 的支撑、大小以及 $i,j$ 改变。只取上极限，未要求改图归一化二荷核本身收敛。

## 在两枚同根腿中只走一枚

在温度 $s_n$ 的有向流 $2\cdot0-2y_n$ 上作普通均匀配对，按 $K(y_n)$ 归一，原点两枚正腿有标签。只从第一枚读前 $m$ 步，$m$ 先固定。取 $|y_n|>m$，这 $m$ 步必能读完。固定步列、各次离开点时分配的绝对时间，设前缀末点为 $z$，剩余平方半径为 $p_v^2$，即一减去此前在 $v$ 所分的时间之和。则前缀的密度为
$$
     (s_n/2)^m \frac{Z_{s_n,p}}{Z_{s_n}}
                          \ p_0 p_z\,
                  \frac{H^p_{0z}(y_n)}{K(y_n)} .                     \tag{10}
$$
配分比是固定局部的真空改动。具体地，按[普通前缀的单纯形计数](../arm.md#条件于任何有限前缀)先删除已用副本和配对，未走的原点腿及前缀末端各留一个半径因子，另两枚在 $y_n$ 的腿都还保有半径一。余图荷为 $0+z-2y_n$。未指定第一枚原点腿将接到哪一个负标签，无须另乘接法的因子。即使 $z=0$，两枚同址余腿仍给 $p_0^2$。先在有限盒归一后取自由极限，固定 $m$ 的步列有限，时间体积有限。

由 Ginibre，$H^p_{0z}(y_n)\le H_{0z}(y_n)$，故对固定 $m$，(10) 一致有界。对几乎每份时间，$p$ 是固定有限处的正削弱。由 (9)，(10) 的逐点上极限至多为
$$
         2M\,p_0\lambda_0(p)\;
             \left[(\beta/2)^m\frac{Z_{\beta,p}}{Z_\beta}
                                      p_z\lambda_z(p)\right].
$$
方括号正是温度 $\beta$ 下从原点出发的[普通无限臂前缀密度](../arm.md#条件于任何有限前缀)。因为 (10) 总质量为一，故
$$
                       1\le 2M\,\mathbb E_0[p_0\lambda_0(p)].
$$
令 $m\to\infty$。[最后离盒的耗尽结论](../../embedding/association/last-exit.md#结论)和[零融合](../zero.md#定理)使右侧趋于零。确实任一固定有限窗的削弱最终完成，整条臂的远腿系数是这些窗的下确界，前缀系数也单调趋于同一数。得到矛盾，证得 (3)。

## 从无界性到任意距离形状

若 (1) 第一条不成立，则可取 $s_n\to\beta,\ y_n,b_n$ 使 $r_n\to\infty$，且
$$
             H_{0b}(y)G(y)\le C K(y)G(y-b).
$$
取子列使 (3) 的 $q(i,j)$ 存在，也使 $H_{zb}(y)/H_{0b}(y)\to f(z)$ 对所有固定 $z$ 成立。固定位置的有界性来自有限移荷。由 (4)，
$$
                   q(0,z)\le C(1+f(z)).                             \tag{11}
$$
这里用 $G(y-z)/G(y)\to1$，$C$ 不依赖 $z$。

在极限温度 $\beta$ 取[好壳](../separation.md#二点的固定平移和好壳)，于其中取
$$
      S_l=\{z:5l/8\le z_1\le 3l/4,\ |z_2|,|z_3|\le l/32\}.
$$
有
$$
                        \sum_{z\in S_l}f(z)\le C' |S_l| .            \tag{12}
$$
为证，仍用[背景两访](triangle.md#由两访得到相对均值界)，只是现在先固定 $l$，再令 $n\to\infty$。背景 $b-y$ 的核 $D(v,w)\to G_\beta(v-w)$ 对所有固定点成立，由[普通二点小量 (3)](triangle.md#普通二点的一个小量)。访问 $S_l$ 的点数的一阶矩趋于 $\sum_{S_l}G_\beta(z)f(z)$，二阶矩上极限至多为
$$
             C\sum_{v,w\in S_l}G_\beta(v)G_\beta(v-w) f(w).
$$
好壳上 $G_\beta(v)\asymp X_l/l^3$，且 $\sum_{Q_{2l}} G_\beta\lesssim X_l$。代入 Cauchy–Schwarz 即得 (12)。这里不受 $R_n=\max(|y_n|,|b_n|)$ 增长速度限制。

由 (11)、(12)，$q(0,z)$ 在这些盒上的平均有界。对任意固定 $u$，取远大于 $|u|$ 的所选半径 $l$，在占固定比例的 $S_l\cap(u+S_l)$ 上平均
$$
                     q(0,u)\le q(0,z)+q(0,z-u).
$$
这是同时平移不变及 (4) 的结果。于是 $q(0,u)$ 有**与 $u$ 无关**的上界，违背 (3)。证明了 (1) 第一条。

对每个固定 $u$，再将 (4) 用两次，
$$
 \left|\frac{H_{ub}(y)}{H_{0b}(y)}
           -\frac{G(y-u)}{G(y)}\right|
      \le\frac{H_{0u}(y) G(y-b)}{G(y)H_{0b}(y)}
      \le C_u\frac{K(y)G(y-b)}{G(y)H_{0b}(y)}\longrightarrow0 .
$$
由[只需固定平移比的单端证明](triangle.md#从一个单位荷到任意固定一荷)，得到 (1) 第二条、相应的固定处削弱版本与普通端的局部流极限。再用[两个普通端的尾平凡论证](triangle.md#两个普通端)得到 (2) 及双荷端局部模板替换。所有推导允许任意 $s_n\to\beta\in I$，故由紧性得到所述一致性。

(1) 强化的是两枚普通腿分开时相对于同址的增益。它未给出统一的幂次下界，也没有把无界的 $q$ 识别成一个唯一的极限核。
