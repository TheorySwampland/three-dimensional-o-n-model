# 任意实色次数单项式的远处协方差

**研究推导，待复核。** 零场铁磁球面，$N=3,4$。直接处理[真实端口](../plateau/port.md#局域表示)的任意混色阶乘单项式。每一边的两腿同色，颜色可随边变化。两个局部读数的协方差只付两根跨区线，允许标号数任意大。下面的有限图常数不随标号数增加。

## 一枚色表

令 $P,Q$ 是两份实坐标单项式，各份中每一种实色均有偶数枚标号，允许重合。把标号位置保留、全部颜色换为同一根轴 $X$，所得为 $P^X,Q^X$。令 $Z$ 为另一根轴，定义
$$
         W(P,Q)=\langle P^X Q^X\rangle-\langle P^Z Q^X\rangle .
$$
在[实配对展开](../../large-charge/universalwire.md#拆点的积分规则)中，$W$ 恰为两表之间至少有一对相接的权。因为表长均偶，至少有两对相接。记 $P_A,P_B$ 为两块颜色上的限制单项式，同理用 $Q_A,Q_B$。两块维数均取一或二。则
$$
    \boxed{\quad |\operatorname{Cov}(P,Q)|
                   \le\sum_{D,E\in\{A,B\}} W(P_D,Q_E).\quad}        \tag{1}
$$
空表对应项为零。即便 $P,Q$ 的支撑相交，该式仍然成立。

### 先给两块半径

给定 $a_i=|P_A s_i|^2$，两块角度相互独立。此处 $P_A s_i$ 表正交投影，和标号表的限制按上下文区分。把二维块内各坐标写成半径乘余弦或正弦，展开每一枚为两种有号相位。由于正弦数是偶数，所有系数均实，大小均为 $2^{-l}$，$l$ 是本块的标号数。配上相反号表后，可用相同的实系数乘角和的余弦。一维块只需符号乘积。

具体地，令 $U,V$ 分别是这样在 $A,B$ 块取得的一项，包括全部半径因子，不含展开系数。$U',V'$ 来自 $Q$。给定 $a$ 后的均值为 $u,v,u',v'$，都在 $[0,1]$ 内。其中 $u,u'$ 随 $a$ 不减，$v,v'$ 随 $a$ 不增。同一块的条件协方差非负，$a$ 有正关联。这里用[两块角比较](../../os/vector/cluster.md#振幅单调差与正链权)中的圆周 Ginibre、符号 Griffiths 和半径格条件，任意整数角和的余弦适用。

条件独立给出
$$
 \begin{aligned}
 0\le \operatorname{Cov}(UV,U'V'\mid a)
   &=\operatorname{Cov}(U,U'\mid a)\mathbb E[VV'\mid a]
                      +u u'\operatorname{Cov}(V,V'\mid a)\\
   &\le\operatorname{Cov}(U,U'\mid a)+\operatorname{Cov}(V,V'\mid a).
 \end{aligned}
$$
又 $u-v\pm uv$ 随 $a$ 递增，带撇也然。四种正关联两两相加，得
$$
              |\operatorname{Cov}(uv,u'v')|
                           \le\operatorname{Cov}(u-v,u'-v').
$$
合用全协方差公式，
$$
     |\operatorname{Cov}(UV,U'V')|
       \le \operatorname{Cov}(U,U')+\operatorname{Cov}(V,V')
             -\operatorname{Cov}(U,V')-\operatorname{Cov}(V,U').
$$
按系数绝对值求和，等于把每块的全部实色都改为本块第一根轴，因为余弦展开恰取全正系数。对于任意两份限制表 $H,K$，同轴协方差非负，异块两轴协方差非正，两者的差正好等于 $W(H,K)$，故每一项的绝对值都至多 $W(H,K)$。这证明 (1)。

### 只移动两根实标签

取三根不同的轴 $X,Y,Z$。对 $W(P,Q)$ 选两对跨表外腿，第一对用 $X$ 色、第二对用 $Y$ 色，余下全部标号用 $Z$ 色。实配对非负，故以这些实色矩的和作上界即可。固定所有轴的绝对值后，$Z$ 轴的符号与其它两轴独立，所余标号的条件矩绝对值至多一，其它两轴的条件矩非负。由此
$$
   \boxed{\quad W(P,Q)\le
          \sum_{i\ne j\in P,\ k\ne l\in Q}\langle X_iY_j X_kY_l\rangle .
          \quad}                                                     \tag{2}
$$
下标的不等指不同标号。尤其未把所有余腿逐一移动。

若每份表的支撑直径至多固定 $L$，在三维最近邻周期图上可取代表点 $x,y$，由[移动单个实标签 (2)](../twoplane/current.md#移动单个实标签)及旋转，
$$
         |\operatorname{Cov}(P,Q)|
          \le C_L |P|^2 |Q|^2\,\langle z_x^2\bar z_y^2\rangle .        \tag{3}
$$
这里 $|P|,|Q|$ 是标号数，$z=X+\mathrm iY$。只把四枚腿移到各自代表点，$\langle X_xY_x X_yY_y\rangle=\langle z_x^2\bar z_y^2\rangle/8$。因此 $C_L$ 不依赖标号数。

## 真实次数和单面

记 $S_\lambda=J_{ij}s_i^a s_j^a$，$\lambda=(ij,a)$。对不同边色表上的下降阶乘单项式，按边指数展开，未归一插入
$\prod_\lambda(n_\lambda)_{\downarrow m_\lambda}$ 与插入
$\prod_\lambda S_\lambda^{m_\lambda}$ 相同。两份表若不交，乘积也如此。特别在 (3) 的两个局部区域不交时，任意两份次数读数 $F,G$ 满足
$$
          |\operatorname{Cov}(F,G)|\le
              C_L\|F\|_\infty\|G\|_\infty \langle z_x^2\bar z_y^2\rangle .
                                                                    \tag{4}
$$
事实上在有界个边色对上写多元 Newton 展开
$$
  F(n)=\sum_m \frac{\Delta^m F(0)}{m!}
                  \prod_\lambda(n_\lambda)_{\downarrow m_\lambda},
       \qquad \Delta_\lambda F(n)=F(n+\mathbf1_\lambda)-F(n) .
$$
可把函数在支撑外任意有界延拓。系数分子绝对值至多 $2^{|m|}\|F\|_\infty$，故在指数矩上绝对可和。换成实色单项式以后，(3) 中的长度因子仍可求和。此处单步 $\Delta$ 只用于确定系数，和[保奇偶的加两步差分](portgrad.md)用途不同。

在平移不变的偶周期极限中，取真坐标面 $\Pi$，$P$ 的支撑直径至多 $L$、距 $\Pi$ 至少 $r$。由整层 Markov 性及 (3)，
$$
          \|\mathbb E[P-\mathbb E P\mid\Pi]\|_2
              \le C_L |P|^2 b_{2r},\qquad
             b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle .           \tag{5}
$$
镜像间距按代表点的实际法向距离计，最后用轴值递减。若取 (4) 所用的 Newton 展开，将每个下降阶乘换成对应 $S$ 的幂并减去均值，其和也有 (5)，右侧换成 $C_L\|F\|_\infty b_{2r}$。这是一份对真实自旋函数的预测，不需要把原自旋与所有次数同时取成条件独立。
