# 首达与末访之间的重数涨落

**研究推导，待复核。** 任意有限零场铁磁 XY 图，乘积圆周均匀概率，各无向边作用 $J_{ij}\operatorname{Re}(z_i\bar z_j)$，$J_{ij}\ge0$，$z_i=e^{\mathrm i\theta_i}$。点集分成保留侧 $D$ 和删除侧 $S$，$w\ge0$ 支于 $D$，$W=\sum_i w_i z_i$。记全图点积核为 $G$，$B=G^D$ 为自由诱导子图的点积核，$H=G_{SS}$，$c_a=\mathbb E[W\bar z_a]$ 于 $a\in S$。可将 $S$ 限于连接到有源保留分量的**出口点**来作预测，仍把所有其余外点放在图中。

[Ising I 的增长子列](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Growth.lean)早于接线盒的整列比较。其[方差延拓](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Deletion/Finite.lean)用有符号场的二阶响应。XY 上有[有符号反例](../../large-charge/signedfailure.md)，但[正源障碍](../../large-charge/positiveobstacle.md)中的删除环节只需同一非负测试的比较
$$
 V=\min_{h\in\mathbb R^S}\mathbb E|W-\textstyle\sum_a h_a z_a|^2
      = \mathbb E|W|^2-c^{\mathsf T}H^{-1}c
      \ \le\ w^{\mathsf T}Bw.                                         \tag{1}
$$
这里给[首达测度](../../large-charge/firstsurface.md)再加一个从终点反读的停止。两个端段只通过同一份中段流的局部重数相互作用。(1) 的剩余项等于两个端段响应的中心乘积减去重访损失和未出界损失。下文给出精确恒等式与一类无条件稀疏割比较，尚未在临界大盒上压住该中心乘积。

## 两个端段

展开为有向箭头，每个 $i\to j$ 的 $m$ 个副本权为 $(J_{ij}/2)^m/m!$，按出减入等于源筛选。以 $Z$ 表示零源配分函数。源 $a-b$ 的质量除以 $Z$ 等于 $H_{ab}$，以 $\mathbb E_{ab}$ 表示改除以有源配分函数后的概率期望。$H_{ab}=0$ 的项略去。$a=b$ 时中段可为根闭迹，保留两个端头。$n_x$ 表示这份有源流在 $x\in D$ 的出次数，等于入次数。记
$$
 b_\ell(n)=\prod_{x\in D}\frac{n_x!}{(n_x+\ell_x)!}.
$$
一个端段 $p$ 是从 $i_0\in D$ 出发、首次进入 $S$ 时停在 $a$ 的最近邻步列 $(i_0,\ldots,i_m=a)$，允许重复。写
$$
 u(p)=w_{i_0}2^{-m}\prod_{j<m} J_{i_j i_{j+1}},
 \qquad \ell_x(p)=\#\{j<m:i_j=x\}.
$$
下文 $p\to a$ 表示所取端段终于 $a$。定义
$$
 F_a(n)=\sum_{p\to a}u(p)b_{\ell(p)}(n),\qquad
 F_{ab}(n)=\sum_{p\to a,q\to b}u(p)u(q)b_{\ell(p)+\ell(q)}(n).
$$
它们有界。事实上 $\prod_x \ell_x!^{-1}\le |D|^m/m!$，且每一步的选择数及权都有界。同理处理两个端段，或用下面的逐项不等式 $F_{ab}\le F_a F_b$。

全图中 $W,\bar W$ 两标签按[普通有向配对](../../switch/visit/ordinary.md)相连，记开迹至少一次进入 $S$ 的质量为 $P$，除以真空配分函数，开迹总质量是 $\mathbb E|W|^2$。则
$$
 \boxed{\quad c_b=\sum_a H_{ab}\mathbb E_{ab}F_a(n),\qquad
             P=\sum_{a,b} H_{ab}\mathbb E_{ab} F_{ab}(n) .\quad}        \tag{2}
$$
对第一式只从 $W$ 读至首次进入 $S$。对第二式从 $W$ 和 $\bar W$ 分别读到首次入 $S$，后者反向。余下的中段从 $a$ 到 $b$，**仍允许任意多次进出两侧**。若只有一次访问，$a=b$ 且所留开迹为零步。任取两端段和带配对的中段都可唯一合成这样一条开迹，端段碰到中段或彼此重叠不影响判别。

具体计数时，同方向有 $k$ 次指定步骤、余下 $l$ 个副本，有 $(l+k)!/l!$ 种依序取号，恰消去边阶乘里的新因子。$D$ 上每个 $x$ 多出的配对数等于两个端段在该点的访问次数之和，包括从 $W$ 的外腿起步及到 $\bar W$ 的外腿停止。指定这些接合后，局部权比是 $n_x!/(n_x+\ell_x(p)+\ell_x(q))!$。在 $S$ 上只把中段的两枚外腿换成两条实际入射边的半边，接合总数不变。首达公式同理。这证明 (2)。交换 $a,b$ 并反转全部箭头不改 $n$ 的分布。

## 中心乘积与重访损失

令
$$
 L=w^{\mathsf T}Bw-(\mathbb E|W|^2-P)\ge0,\qquad
 T=\sum_{a,b}H_{ab}\mathbb E_{ab}(F_a F_b-F_{ab})\ge0 .
$$
第一式是[未越边路径的配分损失](../../large-charge/firstsurface.md#证明与精确余项)。也可给每条避开 $S$ 的开迹作[阶乘积分](../../large-charge/twotrail.md#一条和两条开迹的权)，其余图配分比在去掉割边时只增，故避开质量至多是 $w^{\mathsf T}Bw$。

第二式逐点使用
$$
 \frac{b_{\ell+r}(n)}{b_\ell(n)b_r(n)}
  =\prod_{x\in D}\prod_{j=1}^{r_x}
       \left(1-\frac{\ell_x}{n_x+\ell_x+j}\right)
 \le \exp\!\left(-\sum_{x\in D}
                       \frac{\ell_x r_x}{n_x+\ell_x+r_x}\right),       \tag{3}
$$
零分母项记为零。给定 $n,a,b$，以权 $u(p)b_{\ell(p)}(n)$ 和 $u(q)b_{\ell(q)}(n)$ 分别归一后独立抽两个端段，则 $F_a F_b-F_{ab}$ 至少为 $F_a F_b$ 乘 (3) 最右端从一扣除后的均值。若只知道二者有一个共同点 $x$，在该样本上就可从一扣除至少 $1/(n_x+2)$，由 $j=1$ 的因子即得。此处遍历端段的标号顺序，不要求几何自避。

对任意实系数 $h$ 置
$$
 \mathcal V(h)=\sum_{a,b} H_{ab}\mathbb E_{ab}
                          [(F_a-h_a)(F_b-h_b)].
$$
由 (2) 与配方，
$$
 \boxed{\quad
 V-w^{\mathsf T}Bw
     =\mathcal V(h)-T-L-(h-H^{-1}c)^{\mathsf T}H(h-H^{-1}c).
 \quad}                                                              \tag{4}
$$
因此 $\min_h\mathcal V(h)\le T+L$ 恰与 (1) 等价。不预设 $\mathcal V$ 恒非负，因不同点对所用的重数分布不同。$h$ 只用出口点时，(4) 仍给上界。特别可取 $h_a=\mathbb E_{aa} F_a$，即首达测度的总质量。这样每个对角项恰为一份**真空重数**的方差，非对角项用两端的有源重数。这个写法把所需比较从两种不同图的逆矩阵换成了一张图的两种重数读数，$T$ 只用同一个点上两段的重访，$L$ 还保留完全没出界的路径项。

## 稀疏出口的常数一比较

以下给出不需估计 $\mathcal V$ 的直接判据。令 $I$ 是 $S$ 中与带源的 $D$ 连通分量相邻的点。对 $a\in I$ 置
$$
 d_a=\mathbb E[W^2\bar z_a^2],\qquad
 q_a=d_a/c_a^2,\qquad Q=\operatorname{diag}_{a\in I}(q_a),\quad C=H_{II}.
$$
$c_a>0$ 由正耦合路径给出。则
$$
 \boxed{\quad
   0\le\mathbb E|W|^2-w^{\mathsf T}Bw
     \le P \le
        \|Q^{1/2} C Q^{1/2}\|_{\rm op}
                       c_I^{\mathsf T}C^{-1}c_I .\quad}               \tag{5}
$$
确实左端是 Ginibre 单调性。开迹进入 $S$ 必经过 $I$，[普通一访](../../switch/visit/ordinary.md)和并集界给 $P\le\sum_{a\in I}d_a=c_I^{\mathsf T}Q c_I$。对 $C^{1/2}Q C^{1/2}$ 用最大特征值，非零特征值与 $Q^{1/2}C Q^{1/2}$ 相同，即得 (5)。$I$ 为空时 $P=0$。这一步还可把 $I$ 换成任何拦住所有出界开迹的点集，变分延拓需相应势在该集消失。

若 $q_a\le1-\delta$ 且 $\|C-I_{\rm id}\|_{\rm op}\le\delta/(1-\delta)$，则 (1) 成立。这里 $I_{\rm id}$ 是单位矩阵。对出口处度数有界、正边强有统一正下界和有限上界的图，依[严格单点损失](../../ising-i/pin.md)可取一致的 $0<\delta<1$。因此允许任意多出口、无界割秩和无界总边强。例如在三维临界自由格点的任意有限子图中，可取出口为一条坐标直线上间距至少 $M$ 的任意有限点集，删除这些点。由[严格幂上界](../../large-charge/magneticpower.md)，每行非对角和至多 $2C M^{-1-\epsilon}\sum_{n\ge1}n^{-1-\epsilon}$。取 $M$ 充分大即得比较，对子图及源一致。此例可以从有限盒取自由极限。

另一种情形是 $K(y)/G(y)^2\to0$，其中 $K(y)=\langle z_0^2\bar z_y^2\rangle$ 是临界全格荷二读数。若只从全格删去有限集，先取全格自由极限，且出口距 $w$ 支撑至少 $l$，则[全方向三角](../../large-charge/fartriangle.md#一点比值控制两条任意远腿)给 $q_a\le\epsilon_l\to0$。因此只要 $\epsilon_l\|C\|_{\rm op}\le1$，仍有 (1)。未假定任何幂次速率。以上充分条件未覆盖整块长方体的外面和随机触面孔集的联合删除。

## 球面上的中段重数

恒等式 (2)–(4) 可对任意有限整数 $N\ge2$ 使用。改以 $\mathbb E[s_i\cdot s_j]$ 为全图和自由图的核，$W$ 为向量和，$c_a=\mathbb E[W\cdot s_a]$。使用[球面普通开链](../../large-charge/universalwire.md#拆点的积分规则)，即每个闭圈带权 $N$，唯一开链也带权 $N$ 以符合点积归一化。$\mathbb E_{ab}$ 是两腿位于 $a,b$ 的图经有源归一化后的概率，$n_x$ 是在 $x\in D$ 的配对数。取 $\nu=N/2$ 和上升阶乘 $(s)_l$，改用
$$
 b_\ell(n)=\prod_{x\in D}\frac1{(\nu+n_x)_{\ell_x}},\qquad
 \frac{b_{\ell+r}(n)}{b_\ell(n)b_r(n)}
      =\prod_{x\in D}\prod_{j=1}^{r_x}
            \left(1-\frac{\ell_x}{\nu+n_x+\ell_x+j-1}\right).
$$
端段权仍是 $w_{i_0}2^{-m}\prod_{j<m}J_{i_j i_{j+1}}$。事实上 $2k$ 枚半边的指定配对带权 $2^{-k}/(\nu)_k$，多出 $\ell_x$ 次接合时的权比是 $2^{-\ell_x}/(\nu+n_x)_{\ell_x}$；把二次幂移给端段即可。此处按无向边副本取编号，反读末段后仍同时消去全部阶乘。两个端段接续的是中段的开链，没有新增闭圈，连 $a=b$ 也保留一条带标签的开链。于是 (2)、(4) 完全不变，(3) 按上式把 $n_x$ 换成 $n_x+\nu-1$，$T\ge0$。

对应地，若 $d_a$ 改为[严格单访](probe.md#严格单访)中的 $P_a$，则 (5) 的 $P$ 及其右边仍按同一方向比较，且 $q_a\le1-\delta_a$。这里对一般 $N$ 未给 $L$ 定号，也未主张 (5) 的最左两条比较。若 $D$ 内无边，避开质量只含零步开链，逐项至多为 $w_i^2$，故有 $L\ge0$，从而上述稀疏出口条件足以推出 (1)。对有内边的 $D$，下一节从余图读出一个充分条件。

## 只在保留侧比较径向缩放

上面的 $L$ 有另一种表达，只要求在保留图上做内部比较。对任意 $N\ge2$，存在同一个随机向量 $t\in[0,1]^D$，使
$$
 \boxed{\quad \mathbb E|W|^2-P
     =\mathbb E_t\sum_{i,j\in D} w_i w_j\sqrt{t_i t_j}\,
          g^D_{\sqrt t J\sqrt t}(i,j) .\quad}                         \tag{6}
$$
这里 $g^D$ 仍取点积核。对 XY 可参看[普通配对披露 (4)](../../embedding/association/probe-mirror.md#披露后的精确读数)。具体地，在球面真空图上披露所有接触 $S$ 的闭圈。对要求开链避开 $S$ 的带源图也作同一披露。记一个 $D$ 内顶点的已披露接合数为 $l$，其余为 $n$，外腿参与的接合也算在 $n$ 内。若 $l>0$，将此点配对因子拆成余图的原配对因子乘
$$
 \frac{2^{-l}}{(\nu+n)_l}
     =2^{-l}\int_0^1 t^n
                \frac{t^{\nu-1}(1-t)^{l-1}}{(l-1)!}\,dt .
$$
$l=0$ 时取 $t=1$。选出各边已披露副本的二项系数恰分开两个阶乘，闭圈因子也相乘。余图位于 $D$，各半边和外腿各得一个 $\sqrt t$。把余图零源配分乘入披露权，除以全图零源配分，即得 (6) 中的概率。因为披露条件只看已披露闭圈，同一概率适用于所有端点。

特别，若对 $0\le p\le1$ 有
$$
                p_i p_j g^D_{p J p}(i,j)\le g^D_J(i,j)
                         \qquad(i,j\in\operatorname{supp} w),         \tag{7}
$$
则 $L\ge0$，从而 (5) 的 $P$ 上界直接成为全图与删后自由图之差的上界。若出口相互作用满足 (5) 之后的小量条件，使用[球面单访的统一常数](probe.md#严格单访)即得 (1)。没有要求 $S$ 内或跨割的相互作用满足径向缩放比较，也没有限制它们的秩。

(7) 在保留图为任意森林时显然成立，因为两点间仅需对唯一路径上的单边点积均值求积。更一般地，[两个非负方向的稠密图](../../dimer-hit/cubic/rank-two.md#锐界)中形如 $J_{ij}=u_i u_j+v_i v_j$ 的保留图，以及该文的仙人掌图等可径向缩放的图类也满足 (7)。事实上令所有 $p_i$ 从给定值线性升至一，沿途仍属同一类，且每条边强不减，因此对点积二点求导可用该文的点积正关联。还有一种无须保留图限制的例子是 $w$ 每个连通分量只支于一点，此时 (7) 只比较对角和分量间的零项。这些情形允许任意有限分量和任意铁磁外图。未证明 (7) 对一般临界立方体成立。
