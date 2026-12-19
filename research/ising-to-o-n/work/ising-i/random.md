# 独立稀疏长边的混合压强起点

取三维最近邻 XY 的自由柱，横截面积 $M$，两个完整内层 $L,H$ 相距 $l\ge2$。在每面独立新增 $K=\lfloor pM\rfloor$ 条强度 $J>0$ 的边，每条边的两端在该面独立均匀抽取。允许平行边和自环，自环的常数因子在混合压强中消去。下文也说明边数用均值 $pM$ 的独立 Poisson 变量时的结论。这里不限制新度数，若需要每点至多一条新边，见[匹配分割](range.md)。

新边集为 $U,V$，写
$$
 D(U,V)=\log\frac{Z(U,V)Z(0,0)}{Z(U,0)Z(0,V)},\qquad
 \overline D=M^{-1}\mathbb E D(U,V).
$$
以 $\liminf,\limsup$ 表示先让两端自由延伸趋于无穷后，横截面自由穷竭的下、上极限。固定 $\beta<\beta_\chi$，记
$$
 c_j=\tfrac12\sum_{y\in\mathbb Z^2}G_\beta(j,y),\qquad S=c_0+c_l,
 \qquad
 J_- =1-e^{-2J},\qquad J_+=2J e^J/I_0(J).
$$
则有
$$
 \boxed{\begin{aligned}
 pJ_+ S\le1 &\quad\Longrightarrow\quad\limsup \overline D=0,\\
 pJ_- S>1 &\quad\Longrightarrow\quad\liminf \overline D>0 .
 \end{aligned}}                                                      \tag{1}
$$
所以 $J\downarrow0$ 时，两条阈值在 $p$ 变量中都等于 $(1+O(J))/(2JS)$。这里没有假设 $\overline D$ 本身存在极限。整个判断使用的是先取对数、再平均的量。

## 下界与真实弱边的替代

取任意有限铁磁 XY 图。两类增强分别只增加非负边权。固定其它边的所有强度，将第一类中一条边的增强量记为 $u$。以 $d(u)$ 表示混合对数增压。则
$$
 d'(u)=\langle E_e\rangle_{P,u}-\langle E_e\rangle_{F,u}\ge0,
 \qquad E_e=\cos(\theta_x-\theta_y).
$$
$P,F$ 分别施加和不施加第二类增强。对 $u'\ge u$，
$$
 d'(u')\ge e^{-2(u'-u)} d'(u).
$$
事实上沿第二类的增加线积分，各场景下能量协方差乘相应的 $Z^2$ 都有关于 $u$ 的非负系数展开，见[双角实平方](../embedding/energy.md#精确比较)。而每个配分函数增长至多 $e^{u'-u}$。得到对 $0\le t\le J$，
$$
 d(t)-d(0)\le\frac{1-e^{-2t}}{1-e^{-2J}}[d(J)-d(0)] .                   \tag{2}
$$
这是将非减函数 $e^{2u}d'(u)$ 对 $e^{-2u}du$ 分别在区间 $[0,t]$ 和 $[0,J]$ 上取平均。两种增强可交换角色，故逐边独立作 (2) 的替代时，混合压强的期望不减。

在每面用 $p'M$ 均值的 Poisson 边。每个无序不同点对有至少一条边的概率为 $1-e^{-2p'/M}$，各对独立。对任意 $\lambda<p' J_-$，取 $M$ 足够大，(2) 在 $t=\lambda/M$ 时所需的概率不超过上述概率。多余的边由 Ginibre 不减性保留。因此对于[全连接压强](saddle.md)有
$$
 \boxed{\qquad \liminf\overline D\ge d_l(\lambda)
               \quad(0<\lambda<p J_-).\qquad}                          \tag{3}
$$
固定边数时先取 $p'<p$ 且 $\lambda<p' J_-$，按同一个无限序列耦合各面新增边。Poisson 数超过固定边数的概率指数小。混合压强至多为全固定端压强，也可直接用增加一条边至多改变 $2J$，故这一事件的单位面积代价趋零。由[全连接起点](saddle.md#亚临界增强的起点)，(3) 推出 (1) 第二行。此步的有限图比较不限于亚临界。

## 任意谐波的绝对值比较

对零场有限铁磁 XY 图，令 $C(a)$ 表示整数源 $a$ 的归一化积分。对任意零和整数配置 $a$ 及正整数 $k$，
$$
 \boxed{\qquad C(ka)\le k^{\|a\|_1} C(a) C((k-1)a)
                      \le k^{\|a\|_1} C(a) .\qquad}                     \tag{4}
$$
$k=1$ 为等式。这里允许 $a$ 有任意多的正、负点。

合并带 $ka$ 的流与一份无源流，按[两份方向的对应](../switch/identity.md)保留和方向及差方向，只给差方向补 $ka$ 的外腿并在每点配对。每个点的腿按每 $k$ 条一组固定分组。给定无向配对，若与所需方向相容，每条开迹都从正组接到负组。各组为点、各条开迹为边就形成 $k$ 正则二部多重图。由 Hall 条件有完美匹配，固定一个确定选择。反转其中开迹及其两端腿，差方向荷变成 $(k-2)a$，和方向不变。还原两份物理流时正是 $(k-1)a,a$。

记录每组中反转的那一条腿，最多 $k^{\|a\|_1}$ 种。给定记录和输出即能找回所反转的开迹。所有点的半度阶乘不变，输出的外腿在每组多一对方向相反的腿，保留这些腿再对所有入出配对求和仍为一。因此逐个记录放大到全部输出质量即得 (4)。最后 $0\le C((k-1)a)\le1$。

## 先平均边所得的上界

对 $A=L,H$ 写 $S_{A,k}=\sum_{x\in A}(\cos k\theta_x,\sin k\theta_x)$。用未增强图的零场期望，有任意二维实向量 $w_L,w_H$ 的上界
$$
 \left\langle e^{\sum_A w_A\cdot S_{A,k}}\right\rangle
     \le \exp\!\left(\frac{M k^2 S}2\sum_A|w_A|^2\right).
$$
逐项展开时先取系数的模，所有角向量对齐。每一项有总次数 $d$，其净源 $a$ 满足 $\|a\|_1\le d$。由 (4) 用 $k^d C(a)$ 放大，恰好是第一谐波场 $k|w_A|$ 的级数。用[零场次高斯界](../walsh/finite/pencil.md)及两平面单分量核的行和至多为 $S$ 即得。再用两个独立二维标准高斯向量积分，有
$$
 \left\langle e^{t\sum_A |S_{A,k}|^2/M}\right\rangle
 \le(1-2t k^2 S)^{-2},\qquad 0\le 2t k^2 S<1 .                       \tag{5}
$$

每一面单独加边时，其配分比至少为 $I_0(J)^K$，因为每条边的非零次 Fourier 系数和相应整数源积分都非负。对固定自旋，平均一条随机边的指数并除以 $I_0(J)$，恰为
$$
 1+2\sum_{k\ge1}\frac{I_k(J)}{I_0(J)}\frac{|S_{A,k}|^2}{M^2}.
$$
因此按 Jensen、独立性和 $1+x\le e^x$，
$$
 \mathbb E D(U,V)\le
 \log\left\langle \exp\!\left[
   \frac{2p}M\sum_{k\ge1}\frac{I_k(J)}{I_0(J)}
                          \sum_A |S_{A,k}|^2
                         \right]\right\rangle .
$$
记 $B=\sum_{k\ge1} k^2 I_k(J)/I_0(J)=J e^J/(2I_0(J))$，末式由两次微分 $e^{J\cos\theta}$ 得出。按权 $k^2 I_k(J)/(B I_0(J))$ 用凸性把指数函数移到求和内，各项用 (5) 在 $t=2pB/k^2$ 处比较，得
$$
 0\le\mathbb E D(U,V)\le -2\log(1-pJ_+ S),\qquad pJ_+S<1.               \tag{6}
$$
故单位面积极限为零。等号处从下方逼近 $p$，每增加一条边对混合压强的改变量至多 $2J$。同样的逐边控制使固定边数与独立 Poisson 数在平均单位面积读数上相差 $O_J(\sqrt{p/M}+M^{-1})$，证明 (1)。

若只加一面，同一证明把 $S$ 换成 $c_0$、右侧系数二换成一，控制的是边增强增压扣掉每条边 $\log I_0(J)$ 后的期望。因 $c_l>0$，对固定 $\beta,l$ 和足够小的 $J$，可取
$$
 (J_- S)^{-1}<p<(J_+ c_0)^{-1}.
$$
于是每面独立时扣掉单边常数后的单位面积增压都为零，两面同时存在时却有严格正的单位面积混合增压。

在[亚临界极大长度](saddle.md#与极大长度相配)的参数上，可取 $p=2\lambda/J_-$，由 (3)
$$
 0\le d_l-\liminf\overline D\le C s_n a_n^{(1-2\sigma)/3}.
$$
令 $J=a_n^\gamma$，$0<\gamma<2\sigma/5$，则 $p=O(a_n^{2\sigma/5-\gamma})$。这使平均新增度数与每条新增边的强度都趋零。与[局部匹配](range.md)不同，独立长边允许横向尺度随热力学极限发散。当前没有由 (6) 控制超出小参数区的压强差。
