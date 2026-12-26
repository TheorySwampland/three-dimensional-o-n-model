# 抽完全部场路后的随机零场图

**有限图推导，待复核。** 沿用[整路时钟](clock.md)的有限铁磁 XY 图。给定平方振幅 $q^0_i\le1$，边及读数含相应振幅，纵场 $h$ 非负。$K_h$ 是横向单分量核，$G_q$ 是平方振幅 $q$ 的撤场单分量核，$G=G_{q^0}$。从纵场图真实配对律起步，给所有访问赋绝对时间。对所有两场腿之间的路径 $\mathscr P$，同时扣掉它们的时间，
$$
        q_i=q^0_i-\sum_{\gamma\in\mathscr P}T_i(\gamma).
$$
不扣闭圈。这里取的是单层实色图，每根场腿只有一种颜色。

## 余图和加路

* 给定已取的全部场路、端标、步列和停留时间，余下闭圈和时间服从 $q$ 上真实零场律。
* 以 $\Pi^h$ 表任意指定配偶、任意多条横向桥的共同测度，除以带场图配分。以 $\Pi^{q,0}$ 表零场图上的对应量。则
$$
         \boxed{\qquad \Pi^h=\mathbb E\Pi^{q,0}.\qquad}              \tag{1}
$$
  等式保留指定桥的全部步列和绝对时间。若还读旧场路，就在右边保留取 $q$ 的那一份记录，不再重抽场路。
* 特别地，对任意实表 $f$，
$$
          \langle e^{Y_f}\rangle_h
                 =\mathbb E\langle e^{Y_f}\rangle_{q,0},
          \qquad K_h(i,j)=\mathbb E G_q(i,j).                       \tag{2}
$$
  这里两侧的 $Y$ 均含当前振幅。

证明采用[指定路的删减](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#有限图)。在实色指数展开中，按两枚端点组成一条路，先划出全部场端路。每条无向路可临时定向，再按两种端标次序除以二。对编号腿先求和，$2n$ 枚边界腿的阶乘抵消后，$n$ 条有序路的系数恰为 $1/(2^n n!)$，各端另带原场系数。普通边副本由编号选择抵消相应阶乘。在绝对时间变量下各路每次访问只受总时间不超过 $q^0_i$ 的限制，扣完后剩下纯闭圈配分 $Z_q(0)$。于是条件律正是第一条。即使附加若干指定横向桥也可先取全部场端路，因为它们不能接上横向标腿。把余图桥分子写为 $Z_q(0)\Pi^{q,0}$，即得 (1)。各阶横向标签按配偶相加，再由有限图上的指数可积性得 (2)。

另一种读法是先将场端路额外标出来。令 $h=u+v$，可在同点有两类标签。$\mathscr C$ 表一端 $u$ 一端 $v$ 的场路，$N=|\mathscr C|$。对非负可测 $A$，
$$
 \boxed{\quad
   \mathbb E\sum_{\gamma\in\mathscr C}
        A(\mathscr P\setminus\{\gamma\},\gamma)
       =\mathbb E\int A(\mathscr P,\gamma)\,d\mu^{q,0}_{uv}(\gamma).
 \quad}                                                             \tag{3}
$$
所有被读场路都可带绝对时间。右侧从当前 $q$ 上加一条真正的零场路。证明只需把指定场路改成横色，再用 (1) 的带记录版本。按 $u\to v$ 定向免去系数二。可将 $\gamma$ 换成任意多个有序互异场路，此时右边用同图多桥的共同测度。特别
$$
     T=\mathbb E N=\mathbb E G_q(u,v),\qquad
     \mathbb E (N)_k=\mathbb E W_{q,0}
                      (\underbrace{uv\mid\cdots\mid uv}_{k}).
$$
右侧后一个量通常不能换成 $G_q(u,v)^k$。给定原图的 $q$ 后也没有声称原有的 $N$ 条路独立。

## 联合删路的二点预算

记 $M_{ij}=\langle X_iX_j-Y_iY_j\rangle_h$。给定任意一张实际图，对 $\mathscr A\subset\mathscr P$，记
$q(\mathscr A)=q^0-\sum_{\gamma\in\mathscr A}T(\gamma)$。由零场 Ginibre 和 (2)，逐点有
$$
 \boxed{\begin{aligned}
  0\le\mathbb E\sup_{\mathscr A\subset\mathscr P}
                    (G-G_{q(\mathscr A)})(i,j)
     &=G(i,j)-K_h(i,j)\\
     &\le M_{ij}/2\le m_i m_j/2 .
 \end{aligned}}                                                     \tag{4}
$$
最大值由全体场路同时达到。上界用 $\langle s_i\cdot s_j\rangle_h\ge2G(i,j)$ 及[同号荷的乘积界](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#让磁化局部可比)。同样可对任意预定的非负矩阵加权。取 $i=j$ 还得到
$$
                   \mathbb E\sum_{\gamma\in\mathscr P}T_i(\gamma)
                      =M_{ii}.
$$
(4) 适用于选出全部贯穿、选出所有触面开路、先看完全部路径再删去任意子族。这是对同一张表的整体估计。[单路磁词](word.md)中的测度质量是 $T$，该处对单条贯穿的撤场界另有 $1/T$ 收益和同号荷阈值。这里没有该阈值，也没有把全删损失等同于各单删损失之和。

## 一个局部代价与穿越量的折中

任取非负表 $f,\ell$，记 $D(q)=(G-G_q)(f,\ell)$。若 $T>0$，对任意 $d>0$，
$$
 \boxed{\qquad
   \frac1T\,\mathbb E\int
       \mathbf1_{\{D(q-T(\gamma))>d\}}\,d\mu^{q,0}_{uv}(\gamma)
    \le \min\left(1,\frac{M(f,\ell)}{2d}
                          +\sqrt{\frac{M(f,\ell)}{2dT}}\right).
 \qquad}                                                            \tag{5}
$$
式中 $T(\gamma)$ 专指时间向量。由 (3)，左端是 $\mathbb E[N\mathbf1_{\{D(q)>d\}}]/T$。用[贯穿数的相对角母函数](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#计数与分配)给出的 $\operatorname{Var}N\le T$、Cauchy 和 (4) 即得。右侧也可控制在右边加路**以前**测得的 $D(q)$。同一证明中把 $D$ 换成已预定有限多对测试的非负加权和，$M(f,\ell)$ 同步替换。

更一般地，从实际图有序标出 $k$ 条贯穿再归一，假定 $\mathbb E(N)_k>0$。用 (3) 的多桥版对应到零场图。若事件针对原来全部场路扣完后的振幅，则在这份有标律下它的概率为
$\mathbb E[(N)_k\mathbf1_E]/\mathbb E(N)_k$。对 $1\le k\le T$，
$$
 \boxed{\qquad
  \big|\Pr_{\rm 标}(E)-\Pr(E)\big|
           \le \sqrt{ \Pr(E)(1-\Pr(E))
                     \left[\exp(2k^2/T)-1\right]} .
 \qquad}                                                            \tag{6}
$$
确实 $A_j=\mathbb E(N)_j$ 是独立 Bernoulli 和的阶乘矩或这种矩的极限，每个参数至多为 $1/2$。令 $A_0=1$。按实际的有序互异指标集展开，下一枚指标的可用参数和至少为 $T-j/2$，故 $A_{j+1}\ge (T-j/2)A_j$。同时由初等对称函数的 Newton 不等式有 $A_j^2\ge A_{j-1} A_{j+1}$。两式在有限乘积逼近中先用该乘积自己的均值，再取极限。对相交 $\ell$ 个指标的两组有序标记分类，
$$
    \frac{\mathbb E[(N)_k^2]}{A_k^2}
       =\sum_{\ell=0}^k\binom k\ell^2\ell!\,\frac{A_{2k-\ell}}{A_k^2}
       \le\sum_{\ell=0}^k \frac{k^{2\ell}}{\ell! A_\ell}
       \le e^{2k^2/T}.
$$
由中心化 Cauchy 即得 (6)。特别地，在大曲率假设下同时添加 $k=o(\sqrt T)$ 条指定零场桥，若按同图共同权归一，加完路以后的余图分布在总变差中仍与未指定桥时相差 $o(1)$。此比较保留全体原场路记录时要先忘掉指定的标号。
