# 真面首达向量的二次矩与迹的上界

**研究推导，待复核。** [首段在磁场空间的一粒子投影](particle.md)控制一枚选定前缀。真镜面还允许在两枚首段之间乘原来的面自旋。在 W 下，首达向量加权的面磁律只剩一次与二次 Hermite 多项式。由二次矩阵的正性，两条真首达桥各接面窗所产生的额外迹，必须由首达向量在整个磁空间以外的平方范数支付。此处不要求各前缀的跨割质量有正底。

## 真面上的标量系数

沿用[首穿投影](particle.md#记号)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点的周期极限态、W 及宽二荷纪录，改用格点镜面 $P$，反射为 $\theta$。先在偶周期图上同时取相对的两层，再作同一热力学极限。以 $\xi$ 记真面自旋，$Q^a=\sqrt2 s^a$。

记 $\alpha=(f_\alpha,\chi_\alpha)$，$f_\alpha\ge0$ 是开左侧的磁窗，$\chi_\alpha$ 是实首达测试，$|\chi_\alpha|\le1$，只读到第一次进入 $P$，不扣入步以后的停留。取[真面首达向量](../slow/march.md#前缀和内积)的实色版本 $Y_\alpha^a$。逐点有
$$
                 Y_\alpha^a(\xi)=\sum_{i\in P}
                                     L_{\alpha i}(\xi)Q_i^a .
                                                                    \tag{1}
$$
$L_{\alpha i}$ 为该首段的裸步权、实际时间权乘扣量后对原半图的配分比，再乘 $\chi_\alpha$ 积分到 $i$。因余图只在开左侧改半径，给定 $\xi$ 后配分比只在这一侧计算。到达点半径仍为一，故系数不依赖 $a$，若 $\chi_\alpha\ge0$ 则非负。对未作筛选的 $\alpha=(f,1)$，
$$
             Y_{(f,1)}^a=\mathbb E[Q_f^a\mid\xi].
$$
确实把左侧内部场的每一项按真正固定的边界自旋展开，单枚 $f$ 腿须接到边界场，按第一次接到它的位置计即得 (1)。

取有限个实面窗 $g_1,\ldots,g_d$，在极限的 $G$ 内正交归一，写 $T_{R,aj}=Q^a_{g_j}$，极限为标准高斯表 $T$。设
$$
\begin{aligned}
 M_{\alpha\beta}&=\lim_R\int\chi_\alpha(\omega)
                      \chi_\beta(\overleftarrow\omega)
                                      \,d\mu_{f_\alpha,\theta f_\beta},\\
 p_{\alpha j}&=\lim_R\int\chi_\alpha(\omega)\,d\mu_{f_\alpha,g_j},\\
 K_{\alpha j,\beta l}&=\lim_R\int\chi_\alpha(\omega_1)
                         \chi_\beta(\omega_2)
                          \,d\Pi_{f_\alpha,g_j;\theta f_\beta,g_l}.
\end{aligned}                                                       \tag{2}
$$
最后一行是两条指定配对的**联合**质量，右侧首段反射回左侧再读取；两条桥从远端朝实际面终点走，首次到达与终点不必相同。极限前的 $\mu,\Pi$ 含格点定标，面窗有号时按线性组合。取共同子列使所有 (2) 存在。由[固定配对界](../arrival/linear.md)可同时取任意可数批。令
$$
             S_{\alpha\beta}=M_{\alpha\beta}-
                               \sum_j K_{\alpha j,\beta j}.
$$

## 加权面磁律

对面表的任意固定多项式或有界连续函数 $F$，
$$
 \boxed{\begin{aligned}
  \lim_R\mathbb E[Y_\alpha^a F(T_R)]
       &=\mathbb E\left[F(T)\sum_j p_{\alpha j} T_{aj}\right],\\
  \lim_R\mathbb E[Y_\alpha^a Y_\beta^b F(T_R)]
       &=\mathbb E\left[F(T)
                \left(\delta_{ab} S_{\alpha\beta}
                    +\sum_{j,l}K_{\alpha j,\beta l}T_{aj}T_{bl}
                \right)\right].
 \end{aligned}}                                                     \tag{3}
$$
这两个公式只对加权测度取极限，不要求随机向量 $Y_\alpha^a$ 的平方一致可积。

确实先取多项式。在第一式，首段的活动腿只能接到面磁腿。在第二式可将 $Y_\beta^b$ 的开半图反射到另一侧，因为它只依赖 $\xi$。若两枚活动腿互接，得 $\delta_{ab}M_{\alpha\beta}$ 乘原面磁矩。否则各自接到一枚有编号的面端，得
$$
           \sum_{j,l}K_{\alpha j,\beta l}
                             \mathbb E[\partial_{aj}\partial_{bl}F(T)].
$$
即使 $a=b$、$j=l$，也按两条已标号的腿依次选取。每份完整配对都唯一决定这两个首段，两侧在开半图用掉的时间互不相交。面上没有预先扣去的停留，故余下的普通磁配对由[保留旧桥 (2)](particle.md#任意旧桥上的固定配对)按初图 Wick 计算，误差趋零。最后用高斯分部积分，给出 (3)。

对有限个 $Y$ 的任意固定实线性组合 $W_R$，$W_R^2$ 加权的面表律是非负有限测度。以上计算控制它的全部固定阶矩，尤其紧且任意固定幂一致可积。矩的候选极限为高斯乘至多二次的多项式，具有全部实指数矩。因而由矩确定性得到弱收敛，具体也可用每个方向的偶矩级数先证明聚点有指数矩，再比较特征函数。给 $W_R$ 加常数和极化即得全部有界连续测试。

## 二次型及磁空间外的费用

取任意有限个 $\alpha$，令
$$
                  D_{\alpha j,\beta l}=K_{\alpha j,\beta l}
                                                -p_{\alpha j}p_{\beta l}.
$$
则
$$
 \boxed{\begin{gathered}
       S\succeq0,\qquad
       \sum_{\alpha,\beta,j,l}D_{\alpha j,\beta l}
             Z_{\alpha j}Z_{\beta l}\ge0
                     \quad\text{若实矩阵 }Z\text{ 的秩至多 }N.
 \end{gathered}}                                                     \tag{4}
$$
确实在上述 $W_R$ 中加入常数一，(3) 对应的整块矩阵密度处处半正定。它是连续多项式且高斯底测度支撑处处稠密。对常数项作 Schur 补便得对每个实表 $x$，
$$
       \left(\delta_{ab} S_{\alpha\beta}
                +\sum_{j,l} D_{\alpha j,\beta l} x_{aj}x_{bl}
                                              \right)_{\alpha a,\beta b}
                                               \succeq0 .
$$
令 $x=0$ 得第一项。令 $x$ 乘任意大倍数，取二次型系数 $u_{\alpha a}$，则最高项使用 $Z_{\alpha j}=\sum_a u_{\alpha a}x_{aj}$，正好给第二项。一般秩不由这一步涵盖。

用 $\mathcal H$ 表全部开侧磁窗及面窗按跨镜内积 $B$ 完备的单色磁空间，$G(g_j,g_l)=B(g_j,g_l)$。令 $p_\alpha\in\mathcal H$ 为 $Y_\alpha^a$ 的一粒子投影，即
$$
        \langle p_\alpha,h\rangle_{\mathcal H}
              =\lim_R \int \chi_\alpha(\omega)
                                    d\mu_{f_\alpha,\theta h}.
$$
存在性由真面版本的[反射投影 (1)](particle.md#一枚前缀)得到，也可只用 (1) 与右侧磁窗的反射 Cauchy。所有 $p_{\alpha j}$ 正是相应坐标。则
$$
 \boxed{\qquad
      0\preceq\left(\sum_{j=1}^d D_{\alpha j,\beta j}\right)_{\alpha,\beta}
         \preceq M-\big(\langle p_\alpha,p_\beta\rangle_{\mathcal H}
                                               \big)_{\alpha,\beta}.
       \qquad}                                                       \tag{5}
$$
左侧由 (4) 的秩一情形逐个 $j$ 相加。右侧如果只扣面上这 $d$ 个坐标，正是 $S\succeq0$。要扣整个磁空间，可在原来的标签表中另添任意有限个**无筛选**的预定窗。对无筛选的 $\beta=(h,1)$，用 (2) 的两条桥先读第一条，[撤除另一条](particle.md#任意旧桥上的固定配对)得
$$
                   K_{\alpha j,\beta l}=p_{\alpha j}p_{\beta l}.
$$
故左侧新添的行列全为零。对任意 $c_\alpha$，在 $\sum_\alpha c_\alpha Y_\alpha^a$ 中再减去一个无筛选的预测向量，使其极限一粒子向量逼近 $\sum_\alpha c_\alpha p_\alpha$。可以将逼近窗写成有号线性组合，面窗也可直接用 (1) 的空前缀。左侧不变，右侧的面上坐标误差趋零，而整个平方范数趋于扣去一粒子投影后的平方范数，得到 (5)。

沿任意递增的正交面窗表，左侧在半正定序下递增而有共同上界。因而可把整个面磁空间的迹放入 (5)。特别若某一份首达向量没有磁空间以外的余量，则对任意实面窗 $g$，两条对称取样的联合积分满足
$$
            K_{\alpha g,\alpha g}=p_\alpha(g)^2 .
$$
一般情形只得到迹的费用。这里没有把真面记录所带的预测全部认作极限磁场内的一粒子。
