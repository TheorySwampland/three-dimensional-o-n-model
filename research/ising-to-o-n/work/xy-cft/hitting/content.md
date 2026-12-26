# 正曲率需要的内部覆盖与余图上的分区

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，先只假设[标准柱曲率界 H](../../os/vector/twist.md)。以 $Q_l$ 表最大模半径为 $l$ 的格盒。在[稀疏诱导环](../pruning/dilute.md)中，不论活跃图如何选取，只要保留正的端曲率，就有严格高于任何已给定的低于二维指数的分散程度。这里控制能传递曲率的**整个支撑**，与[一条实际路的三半覆盖](../screening/translate.md)所计的集合不同。

## 任意混合半径的覆盖

取两枚外端 $u,v$，给定两角为零，以 $N$ 记从 $u$ 流出的净荷，$\mathcal T=E N^2$。假定在 $3l<|x|_\infty<6l$ 中只有普通原格边，允许删弱。该区把 $u,v$ 分隔开，内外其余图可任意铁磁连接，只从各自的边层接入。设 $P$ 为所留顶点在 $4l<|x|_\infty<5l$ 中的部分。对任意指数 $0<\alpha<2$，
$$
   \boxed{\qquad
      \mathcal T\le C_\alpha
                       \sum_i (r_i/l)^\alpha
         \quad\text{只要}\quad P\subset\bigcup_i Q_{r_i}(x_i),
                         \quad r_i\ge1 .
         \qquad}                                                    \tag{1}
$$
半径全部为 $r$ 时可把右边换成 $C\sum_i(r/l)^2$。小的有界 $l$ 要求中间带确实含分隔层，下文只取充分大 $l$。

选固定的光滑函数 $\varphi$，在 $Q_{17/4}\subset\mathbb R^3$ 上为一，$Q_{19/4}$ 外为零。将 $\varphi(x/l)$ 在内端整图取一，外端整图取零。对原格边 $e$ 写 $\nabla_e\varphi_l$ 为按定向的差值。净流 $I$ 在每一内点守恒，故
$$
                    |N|=\Big|\sum_e I_e\nabla_e\varphi_l\Big| .
$$
给定两端同为零角时也可把这两角合并，其他外角如需再钉正，只会增大任意指定相位速度的曲率，见[任意偏移比较](../../lee/phase/rayleigh.md)。因此在局部光滑小盒上都可以用[体积净流上界 (2)](../smoothing/volume.md)，先将各小盒充分远的外部全钉正即可。特别以固定多座小固定比例的光滑格块给 $\nabla\varphi_l$ 分片便有 $\mathcal T\le C$。若有 $r_i\ge l/10^4$，这已证 (1)。

将其余覆盖按相邻的二的幂向上取整，逐尺度移到步长为该半径的公共网格并把半径再放大二倍，去掉重复盒。每层扩大固定倍后的重数有统一上界。可以先去掉不碰 $\nabla\varphi_l$ 端点的原盒。按从大到小的次序，取光滑 $\chi_i$ 在第 $i$ 座网格盒为一支在二倍盒中，$0\le\chi_i\le1$，零至二阶格差至多 $C r_i^{-k}$。按每条正向边的起点取
$$
                    A_i=\chi_i\prod_{j<i}(1-\chi_j)\nabla\varphi_l .
$$
在所有实际边上 $\sum_i A_i=\nabla\varphi_l$。每个 $A_i$ 的零至二阶格差至多 $C l^{-1} r_i^{-k}$，因为只需考虑在该点两步内非恒定的先前因子，每级有界多个，正阶导数按半径的负幂作几何和。故 $A_i$ 是[半径 $C r_i$ 的平滑测试](../smoothing/amplify.md)乘上 $C' r_i/l$。

固定同一半径级 $r$，共有 $m_r$ 座。按网格指标取固定多色，使同色各测试的三倍保护盒互离。对一色的总和，在这些保护盒外及其壁全钉零角。曲率只增，钉后各盒内部独立，边界带来的非负场离测试仍有足够距离。由体积净流界相加，再对各色用三角不等式，
$$
          \Big\|\sum_{i:\,r_i\asymp r} A_i\cdot I\Big\|_2
                                      \le C\sqrt{m_r}\,r/l .
$$
这里求和按上述网格分档。单档即得二次幂。对所有档再用三角和 Cauchy，因 $\sum_r(r/l)^{2-\alpha}\le C_\alpha$，得到 (1)。该式对在同一带中改变分隔的固定比例同样成立。

若 $\mathcal T\ge c_0>0$，在 $P$ 上存在一张概率 $\nu$ 满足
$$
                  \nu(Q_a(y))\le C_{\alpha,c_0}(a/l)^\alpha
                              \qquad(1\le a\le l).                 \tag{2}
$$
以下称 (2) 为分散条件。具体把包含 $Q_{6l}$ 的边长 $\asymp l$ 的二进立方体逐层分割到单点。给边长 $a$ 的节点容量 $(a/l)^\alpha$，空叶给零。由叶到根，每个节点取自身容量和子节点所取总量的较小者。根值就是以这些立方体盖住 $P$ 的最小容量，按 (1) 有固定正下界。由根向下分配该量，每次不超过子节点的各自容量，归一即得 (2)，因为一座半径 $a$ 的格盒只碰固定多个边长 $\asymp a$ 的同级立方体。

## 在干净点上试任意分散表

再假设[非零全格距磁极限 W](../normalization.md)。假设[正场检验 U](../winding/replace.md)失效。沿用[双端同时低磁化 (1)](../pruning/bilateral.md#结论)及[两幽灵增广图 (2)](../pruning/dilute.md#留住两枚幽灵)的 $s,l=\lfloor\eta s\rfloor,E,p',h,j,u,v,G,e,f$，中心平移到零。这里 $E=Q_{7l}\setminus Q_{2l}$，$e=\delta_u+\delta_v$，$f_i=\sqrt{p'_i}\operatorname{unif}(E)_i/a_s$，$G$ 是把振幅吸入边和两组幽灵连接后，单位角读数的零场核。记 $a_s^2=g_s$ 为全格轴值。对任意固定 $A>3$、$3-2\gamma<d<2$、$d<\alpha<2$，有
$$
        G(u,v)\ge c_0,\qquad G(e,f)\le C N^{-A}.
$$
$\gamma>1/2$ 可先取至小于 $3/4$，故 $\alpha>3/2>2\Delta$。令 $r=\lfloor s/N\rfloor$，$S=\{i\in E:p'_i<1\}$，有 $N_r(S)\le C N^d$。固定充分大的 $C_1$，取
$$
         D_0=(Q_{5l}\setminus Q_{4l})
                     \setminus\bigcup_{i\in S} Q_{C_1r}(i) .
$$
下文可去掉最外一层。对任何满足 (2) 且支在 $D_0$ 的概率 $\nu$，有
$$
       \boxed{\quad
            G(e,\nu/a_s)\le C N^{3-A},\qquad
            G(i,f)\ge c N^{-3} a_s \quad(i\in D_0).
          \quad}                                                    \tag{3}
$$
第一式的常数允许依赖 (2) 的预定常数，且可在看到整张增广图后选表。

为证，用步长 $r$ 的有界重叠格盒 $B$ 盖住 $D_0$，只取碰到它的盒，$C_1$ 取大使 $B$ 及足够大的固定邻域仍为完整普通格图。补为任意外接图不妨碍
$$
 \inf_{i,k\in B}G(i,k)\gtrsim g_r,\qquad
 G(i,k)\lesssim g_{1\vee|i-k|_\infty}\quad(i,k\in B).
$$
下界只留普通内图。上界用[增广图二点 (2)](../pressure/ghost.md#增广图内的输入)的同一论证，也可直接在距离 $c r$ 的壁上全钉正，用[撤场二点加两枚全正一臂](../wire/pair.md#两枚端点可在窗内或取场点)。两臂的乘积至多 $C g_r$。因此由 (2) 对任何 $i\in B$，
$$
           \sum_{k\in B} \nu_k G(i,k)\le C g_r .
$$
确实按二进距离求和，取介于 $2\Delta,\alpha$ 之间的正规变化上界幂即可。固定 $w=u,v$ 任一，用[无背景开迹一访与二访 (1)](../../switch/background.md#定理)，对 $i\to w$ 的开迹计 $B$ 内所访问点的 $\nu_k$ 之和。其一阶矩至少为 $c g_r\sum_{k\in B}\nu_k G(k,w)$，二阶矩至多 $C g_r^2\sum_{k\in B}\nu_k G(k,w)$，故
$$
          G(i,w)\gtrsim\sum_{k\in B}\nu_k G(k,w).
$$
按 $i$ 取 $B$ 平均，再对 $B$ 以重数上界求和得到 (3) 第一式。第二式只需在距 $i$ 至多 $r$ 的邻域求和，即得 $G(i,f)\gtrsim(r/s)^3 g_r/a_s$。

## 分区的次序

对任一 $\nu$ 如上，用[最佳分区 (2)](../kelvin/bond.md)于 $e-t(f+\nu/a_s)$，$t=c_* N^{A-3}$，$c_*$ 充分小。可得互补的诱导子图 $P,L$，$u,v\in P$，使
$$
   G^P(u,v)\ge c_0/2,\qquad
     [G-G^L] (f+\nu/a_s,f+\nu/a_s)\lesssim N^{6-2A}.
$$
这用两份差逐项非负，以及 $G(e,e)=2+2G(u,v)$。取 $P$ 中 $\nu$ 的位置作第一端，另一端用 $f$，由 (3) 得
$$
          \boxed{\qquad \nu(P)\lesssim N^{9-2A}.\qquad}             \tag{4}
$$
同一选择对有限多个试验可先用平均，但对每个试验的上界会乘试验个数。省去 $\nu$ 单独对 $e-tf$ 分区时得到的 $P$ 也保留 $G^P(u,v)\ge c_0/2$。

对**任何**这样保留的 $P$，给出 $u,v$ 两角为零时的曲率至少为固定正常数，见[相对角比较 (2)](../../lee/phase/angle.md#定理)。由 (1)–(2)，$P\cap(Q_{5l}\setminus Q_{4l})$ 支撑满足 (2) 的概率。其中在 $D_0$ 外的部分至多为 $C N^{d-\alpha}$，因为 $S$ 的 $C_1r$ 邻域可用 $C N^d$ 座半径 $C_2r$ 的盒覆盖。故对充分大 $N$，可在 $P\cap D_0$ 上保留至少一半质量，归一后仍满足 (2)，常数事先固定。

(4) 是先给任意一份分散表，再据此选出一张避开该表大多数质量的 $P$。末段允许由 $P$ 本身另造一份分散表。两次不一定是同一份。尚未证明存在一张分散表同时给所有保留端响应的分区以固定质量，故这里没有导出矛盾。
