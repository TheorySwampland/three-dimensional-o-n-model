# 一根坐标上的星能量估计

研究推导，待复核。三维最近邻零场铁磁单位球面模型，固定有限 $N\ge2$，$\beta>0$，$m_*(\beta)=0$。令 $\pi$ 为零场平移不变参考态。用到[球面局部得分](../percolation/noise.md#球面分部给带振幅因子的界)及[真实四荷的格距估计](../dilation/fourth.md)。本页改取三枚和一枚同号标签，把一处裸星能量写成任意一根坐标上的局部量，加上两项方差可控的差。

## 单坐标与任意投影

写
$$
     U_i=\beta\sum_{j\sim i}s_i\cdot s_j,\qquad
     V_i=P s_i,\quad l_i=|V_i|^2,\quad
     B_i=\beta\sum_{j\sim i}V_i\cdot V_j ,
$$
$P$ 为任意固定秩 $1\le d\le N$ 的正交投影。定义只看投影的局部量
$$
    H_i^P=\frac{N+2}{d}\left[
      d-N l_i+\left(2-\frac{N+4}{d+2}l_i\right) B_i\right].
$$
则 $\pi H_i^P=\pi U_i$，并且对任意实有限支撑表 $a$，
$$
 \boxed{\qquad
   \pi\left[\left(\sum_i a_i (U_i-H_i^P)\right)^2\right]
                                \le C\sum_i a_i^2 .
       \qquad}                                                       \tag{1}
$$
常数可统一于固定 $N$、正紧逆温区间中的零磁化点。特别是 $d=1$ 时只要相邻点的同一个实坐标。也可以对每点在计算 $H_i$ 时各选一个投影，常数至多改变固定倍数，见下文。

例如对固定 $P$ 令 $\mathcal V$ 为全部 $V_i$ 的记录。设 $B_i^\perp=U_i-B_i$。由条件期望的最优性，
$$
 \boxed{\quad
       \pi\operatorname{Var}\left(\sum_i a_i B_i^\perp
                              \ \middle|\ \mathcal V\right)
                        \le C\sum_i a_i^2.
        \quad}                                                       \tag{2}
$$
这条是在**真实记录上平均**的星能量界，允许保留任意维数的活动块。无需给出活动块独立的 Gibbs 态分类，也没有控制 $\operatorname{Var}_\pi\sum a_i U_i$。

## 两项恰好抵消

先固定单位方向 $e$ 并令 $X_i=e\cdot s_i$，$c_{ij}=s_i\cdot s_j$。取
$$
 \begin{aligned}
    A_i^e &=1-N X_i^2+\beta\sum_{j\sim i}
                              (X_i X_j-X_i^2 c_{ij}),\\
    Q_{ij}^e&=X_i^3 X_j-\frac3{N+4}
                  (X_iX_j+X_i^2 c_{ij})
                       +\frac3{(N+2)(N+4)}c_{ij}.
 \end{aligned}
$$
第一项是球面上切向量场 $X_i\nabla X_i$ 关于条件单点密度的散度，给定其余自旋均值为零。相距超过一条格边的两个 $A_i^e$ 互不相关，且逐点有界。第二项是把 $e^{\otimes4}$ 去迹后与 $s_i^{\otimes3}\otimes s_j$ 缩并。直接代入有恒等式
$$
   \boxed{\quad
    (N+2)\left[1-N X_i^2+
        \left(2-\frac{N+4}3 X_i^2\right)
                     \beta\sum_{j\sim i} X_i X_j\right]-U_i
       =(N+2)A_i^e-\frac{(N+2)(N+4)}3\beta\sum_{j\sim i} Q_{ij}^e .
   \quad}                                                           \tag{3}
$$
这里 $X_i^2 c_{ij}$ 在右边完全消掉。对 $P$ 内的均匀单位向量 $e$ 平均，用 $\mathbb E_e X_i^2=l_i/d$，$\mathbb E_e X_i X_j=V_i\cdot V_j/d$ 和 $\mathbb E_e X_i^3 X_j=3 l_i(V_i\cdot V_j)/(d(d+2))$ 就得到 $H_i^P-U_i$。

## 格距输入

令 $e'$ 在 $e^\perp$ 的单位球面上均匀，$z_j=(e+\mathrm i e')\cdot s_j$。有
$$
       \mathbb E_{e'}\Re(z_i^3 z_j)
               =\frac{(N+2)(N+4)}{(N-1)(N+1)}\,Q_{ij}^e .
$$
这是在余维 $N-1$ 用二阶和四阶球面矩直接展开。因此 $\pi Q_{ij}^e=0$。固定一对正交轴，对 $i\sim j,k\sim l$ 有
$$
   0\le\pi(z_i^3 z_j\bar z_k^3\bar z_l)
           \le 4!\left[\pi((z_i+z_j)(\bar z_k+\bar z_l))\right]^4
           \le C(1+|i-k|_\infty)^{-4}.
$$
第一步用非负荷配对，第二步按[四荷测量](../dilation/fourth.md)中 (3) 的证明，取两个二点窗 $e_i+e_j,e_k+e_l$。末步用[块最大相关](../../../ising-to-o-n/work/continuity/maximal.md)取点窗。所需零场平移混合与反射正性来自[周期极限及平移不变态分类](../../input/README.md#哪些温度必须分清)，这里只对 $\pi$ 使用。取两个实部的乘积时，共同转动使同向八荷项为零。因为三维格距的负四次幂在无穷远可和，求和得到
$$
       \pi\left[\left(\sum_i a_i\sum_{j\sim i}Q_{ij}^e\right)^2\right]
                  \le C\sum_i a_i^2 .
$$
这与 (3) 的局部得分界合并即证 (1)。允许各点的方向不同时，把 $Q_{ij}^e$ 在有限维的四阶去迹张量空间中按一组固定方向展开，系数一致有界，再分别估计各份平方和。故逐点独立选择投影也成立。

## 条件圆周的每条边

若 $N\ge3$，取 $d=N-2$。对每条无向真边 $b=ij$ 记 $C_b=((I-P)s_i)\cdot ((I-P)s_j)$。此时无需星形的权重，对任意实有限边表 $w$ 有
$$
       \boxed{\qquad
         \pi\operatorname{Var}\left(\sum_b w_b C_b
                                  \ \middle|\ \mathcal V\right)
                         \le C\sum_b w_b^2 .
             \qquad}                                                \tag{4}
$$
由[平稳环境中的圆周识别](../../../ising-to-o-n/work/continuity/environment.md#结论)，给定 $\mathcal V$ 后的角图为带实际平面半径的自由圆周极限。这里 $\pi$ 旋转不变，磁窗平均平方趋零，正是[条件核识别](../resample/mass.md#无磁化发散点)的假设。条件边协方差由 Ginibre 逐项非负。取 $a_i=\beta^{-1}\sum_{b\ni i}|w_b|$，则 $\sum_i a_i B_i^\perp$ 在每条边上的权都不小于 $|w_b|$。由 (2) 及有界度即得 (4)。若 $d=N-1$，相同证明用条件符号的 Griffiths 不等式，亦见[符号高斯尾](../percolation/noise.md)。

(4) 在三、四分量也成立，不需要两个端点余长之和的负二阶矩。[余长法](../percolation/plane.md)在 $N\ge5$ 另有任意有限图与有场的优点。这里 (1)–(4) 只在真实零场三维参考态上使用四荷的可和性，尚未比较不同温度抽取的投影记录。
## 只看一根轴的平方

取固定 $e$，$q_i=X_i^2$，$\mathcal Q=\sigma(q_i:i\in\mathbb Z^3)$。用 $K_{ij}(q)=\pi[X_i X_j\mid\mathcal Q]$，其中包含两端振幅。在此零磁化情形，由[条件符号识别](../resample/mass.md#无磁化发散点)，只给定这一张表后，$X$ 号按边强 $\beta\sqrt{q_iq_j}$ 的自由 Ising 律抽取。置
$$
   H_i^\square(q)=(N+2)\left[
         1-Nq_i+\beta\left(2-\frac{N+4}3 q_i\right)
                                  \sum_{j\sim i}K_{ij}(q)\right].
$$
则仍有
$$
       \boxed{\qquad
        \pi\left[\left(\sum_i a_i(U_i-H_i^\square(q))\right)^2\right]
                                      \le C\sum_i a_i^2 .
        \qquad}                                                     \tag{5}
$$
事实上 $H_i^\square$ 正是 (3) 左侧第一项的条件均值。计算该项加权和的条件方差，出现的每条边的系数绝对值至多为 $C(|a_i|+|a_j|)$。由条件 Griffiths 把这些随机系数换成确定上界，再用 (4) 的一轴号版本即可。结合 (1) 证明 (5)。$H_i^\square$ 中的 $K_{ij}$ 可以依赖整个平方表。

例如 $U=\sum_i a_i U_i$，$H=\sum_i a_i H_i^\square$，在 $\pi$ 上乘 $e^{tU}$ 后归一。零处完整读数和仅有平方表读数对 $t$ 的 Fisher 信息分别为 $\operatorname{Var}_\pi U$ 和 $\operatorname{Var}_\pi\pi[U\mid\mathcal Q]$，差至多 $C\sum_i a_i^2$。这由对数密度的导数为中心化的 $U$ 及其条件期望得到。这里以 $H$ 给出明确的平方表估计。若归一到 $\sum_i a_i^2=1$ 而存在 $\operatorname{Var}_\pi U\to\infty$ 的序列，则任意两根固定轴各自的这两份平方表估计间的相关系数都趋于一，直接由 (5) 和三角不等式得出。
