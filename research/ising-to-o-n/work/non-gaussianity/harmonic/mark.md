# 只禁止同圈重复的取点与总删量

**研究推导，待复核。** 在[原真空的取点](../cascade/alarm.md)里去掉不同圈之间的冲突检查，只要求每枚物理圈至多一个根。这样保留下来的有根闭步可以重叠，开根后不必检查避开。给出[磁极点](../arrival/polemode.md)要求的一项负协方差和违反对数凹性的计数序列。这一项不依赖牛顿平台，在任意可积二荷纪录上相同。

## 取点与可逆增删

有限零场铁磁球面图，固定整数 $N\ge3$，$\kappa=N/2$。$H_i\ge0$ 不全为零，记
$$
    T=\sum_i H_i/N,\qquad
    d_\gamma=\sum_i H_i T_i^\gamma/N .
$$
$T^\gamma$ 为[指定真空圈的实际时间表](../saturation/loop/palm.md)，包括零步圈，$\sum_\gamma d_\gamma=T$。对每枚圈独立打均值 $t d_\gamma$ 的 Poisson 标记，$t>0$。条件于没有任何一枚圈收到两次标记。归一化前的保留概率写成
$$
                e^{-tT}C(t),\qquad
    C(t)=\mathbb E^\circ\prod_\gamma(1+t d_\gamma) .
$$
$\mathbb E^\circ$ 表原真空，$\mathbb E_t$ 表保留后的全部随机性。给出所有带标记的圈，记根数为 $n$，其余平方半径为 $q$，写
$$
   D=\sum_{\gamma\ {\rm 有根}}d_\gamma=T-H\cdot q/N,\qquad
   R(q)=\frac{H^{\mathsf T}\mathcal Q^q H}{N^2(\kappa+1)} .
$$
这里 $\mathcal Q_{ij}^q=q_i q_j K_{ij}^q$，$K^q$ 为余图单位方向的[真二荷](../arrival/hole.md#剩余半径)。零半径处令带因子后的条目为零。

给定有根表后，剩余圈是 $q$ 上的普通真空。与[检查整份足迹的程序](../cascade/birth.md#可逆过程)不同，此处可在任何有余量的点加根。给每个点 $i$ 以率 $tH_i q_i/N$ 添一条普通的 $i\to i$ 闭步，按归一的当前桥律抽取并从 $q$ 扣时间。每条有根闭步以率一整条移除，归还全部时间。这一过程在上述保留律下可逆。

事实上展开 $\prod(1+t d_\gamma)$，选择的每枚圈在选定的时刻切开给一条闭步，标号顺序只需除 $n!$。具体地，在平方半径的 Laplace 变量 $m/2$ 中，记 $A=(\operatorname{diag} m-J)^{-1}$。若 $\rho_N$ 是[径向配分](../arrival/wedge.md#全阶的恒等式)，在各初始半径上用相同的未中心化因子定义 $C_q$，则
$$
   \mathscr L[\rho_N(q) C_q(t)]
     =\det(\operatorname{diag}m-J)^{-\kappa}
                           \exp\left(t\sum_i H_i A_{ii}\right).     \tag{1}
$$
这由一次标记的乘子 $2\kappa A_{ii}/N=A_{ii}$ 及不同圈的阶乘矩得到。各乘子都按正展开取回实际时间，固定有限图的单纯形积分和紧盒收敛见[对角行列式的正表示](../arrival/puncture.md#有限图的正表示)。在当前余量上单条闭步的总质量 $q_i/N$ 也直接由实轴二阶矩给出。逐条增删便满足详细平衡。出生总率不超过 $tT$，过程无爆炸。

对生成元 $\mathcal L$ 有
$$
             \mathcal L n=t(T-D)-n,\qquad
                          \mathcal L D=tR(q)-D .                   \tag{2}
$$
确实在闭步上再读一个 $d_\gamma$，给第 $i,j$ 项的乘子是 $2A_{ij}^2/N$。取回余图后用 $\mathcal Q_{ij}^q=N(N+2)\mathcal I_q(A_{ij}^2)$，其中 $\mathcal I_q$ 表乘回真空、取逆变换后除该处真空，见[闭圈与二荷](../cascade/ewens.md#每张有限图上的公式)。故得到 $R(q)$。特别 $\mathbb E_tD=t\mathbb E_t R(q)$。另有
$$
 \boxed{\quad
  (\log C)''(t)=
    \frac{\operatorname{Var}_t n-\mathbb E_t n}{t^2}
       =-\frac{\operatorname{Cov}_t(n,D)}t
       =\operatorname{Var}_t D-\mathbb E_t R(q) .
 \quad}                                                             \tag{3}
$$
首式按 $t^n$ 微分，第二式对 $\mathbb E_t n=t(T-\mathbb E_tD)$ 微分，末式用
$\mathbb E_t[n D]=t\mathbb E_t[(T-D)D+R(q)]$，这是把当前新增的一条的删量算在内的详细平衡。所有矩都有限，因为原来总标记数为均值 $tT$ 的 Poisson。

## 磁极点的检验

三维最近邻单位球面，偶周期磁化率端点的指定周期热力学极限，假设 W，沿可积二荷纪录。[正增边的有限图](../arrival/polemode.md#逼近磁极点)及其权 $H$，先热力学和格距，再送 $\delta\downarrow0$。置 $x=t/\kappa$。则
$$
 \begin{aligned}
     e^{-tT} C(t)&\longrightarrow
                      (1+x)^{-\kappa}\exp\left(\frac{t}{1+x}\right),\\
     \mathbb E_t R(q)&\longrightarrow\frac{1}{\kappa(1+x)^2},\\
     \operatorname{Var}_t D&\longrightarrow
                            \frac{2x}{\kappa(1+x)^3},\\
     \boxed{\quad \operatorname{Cov}_t(n,D)
                         \longrightarrow \frac{x(1-x)}{(1+x)^3}.\quad}
 \end{aligned}                                                       \tag{4}
$$
所以只需证明这份有根表中，根数与总删量在某个 $t>\kappa$ 的协方差下极限非负，即与 W 冲突。若只用删量，任何固定 $c<2$ 的上界
$\operatorname{Var}_t D\le c\,\mathbb E_t R(q)+o(1)$ 对任意大的一组固定 $t$ 也足够。

用[未删前的长度极限 (6)](../arrival/law.md#未删以前的圈)，$\kappa d_\gamma$ 的平方加权点表趋于强度 $\kappa e^{-v}dv/v$ 的 Poisson 表再乘 $v^2$，总质量有固定高矩。该处按牛顿平台表述，实际这个长度极限只用[原图的三个实色 (5)](../arrival/puncture.md#只用原图三个实色)。在一般可积纪录中，带 $M_X^{2m}$ 的 $D_{YZ}$ 仍与 $M_X$ 独立，因它等于只读 $Y,Z$ 两磁场的 Wick 二次型加[独立余张量](../frequency/residual.md#等式)。$D_{XY}$ 多出的同一余项有固定高矩，故偏置下该页 (5) 仍成立。按[逐段替换](../arrival/law.md#逐段替换)，含 $k$ 条新增边的每枚圈替换总时长的平均误差至多 $C\delta\sqrt k$，总和 $O(\sqrt\delta)$，无新增边的圈在平方时长下质量趋零。高矩也可直接用逐圈独立分色，把平方质量的幂用两轴平方差的偶次矩控制，后者在该极点列有所有固定阶矩界。

因 $\log(1+xv)-xv$ 除以 $v^2$ 在零点可连续延拓且有界，去线性项后的乘积在 $[0,1]$，极限用 Poisson 乘积公式给
$$
     \exp\left\{\kappa\int_0^\infty
                  \big[(1+xv)e^{-xv}-1\big]e^{-v}\frac{dv}v\right\}.
$$
这即第一式。其一、二阶导数也收敛，因为去线性项后的对数导数在实正紧区间均由常数乘平方质量控制。代入 $(\log C)'=T-\mathbb E_t D$、(2)–(3) 即得其余三式。

最后给出只关于整数序列的版本。按固定真空的权 $d_\gamma/T$ 独立取 $j$ 枚圈，记全部互不相同的概率对真空的平均为 $a_j$，包括 $a_0=1$。则
$$
                          C(t)=\sum_{j\ge0}a_j(tT)^j/j! .
$$
若 $a_j$ 对数凹，则 $\mathbb E_t[n\mid\text{按根数偏置}]-1\le\mathbb E_t n$。确实按根数偏置后减一的概率质量相对原来只多乘常数与 $a_{j+1}/a_j$，后者递减，故有此序。于是在极点的有限图上必有 $a_j^2<a_{j-1}a_{j+1}$。固定真空逐份的对数凹性由初等对称式的 Newton 不等式得到，尚未证明在先抽真空后取平均时保留这一性质。
