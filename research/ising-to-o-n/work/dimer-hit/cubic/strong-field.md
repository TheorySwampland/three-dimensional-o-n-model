# 一般图上的实场方向与带权行和

## 结论

固定整数 $N=2\alpha\ge3$。取有限组高斯向量 $X_i\in\mathbb R^N$，各列独立且同为协方差 $A$ 的中心高斯。$A$ 对称半正定，逐项非负，且各对角元严格正。允许重复标记。取
$$
 \Lambda(Y)=\log\mathbb E\prod_i\frac{|X_i+Y_i|^2}2 ,
 \qquad Y_i=y=\sqrt{2z}\,e,\quad z\ge0,\quad |e|=1 .
$$
求导后才把各 $Y_i$ 取为相同。用 $\nabla_V$ 表示沿 $Y_i\mapsto Y_i+V_i v$ 对 $v$ 的梯度。沿用[树上热方程](../tree-heat.md#一组随公共方差演化的量)的记号，$a=A p$，其中 $p\ge0,\ \sum_i p_i\le1$。$V$ 为任意实列。设
$$
 \begin{aligned}
 T[V]&=\tfrac12\operatorname{tr}\nabla_V^2\Lambda,\qquad
 D[V]=-\frac1{\sqrt{2z}}\, e\cdot\nabla_a T[V],\\
 \nabla_a\nabla_V^\mathsf T\Lambda
     &=R_{aV}(I-ee^\mathsf T)+L_{aV}ee^\mathsf T,\qquad
 b[V]=\frac{R_{aV}-L_{aV}}{2z},\\
 k&=1+R_{a\mathbf1},\qquad p_\parallel=1+L_{a\mathbf1},\\
 H[V]&=D[V]-(N-1)z\,b[V]^2/k .
 \end{aligned}
$$
$z=0$ 用连续延拓。$D$ 是[带源方向的三阶检验](../leaf.md#一条边的一阶作用)在实场的版本。

记列向量间的乘法为逐点乘法，置
$$
 m_i=z+\alpha A_{ii},\quad q_i=m_i^{-1/2},\quad h_i=a_i q_i,\quad
 B_{ij}=\mathbf1_{i\ne j} A_{ij}q_i q_j,\quad
 \delta_*=\frac{2^{-34}}{\alpha+2}.
$$
若存在 $0\le\delta\le\delta_*$ 使
$$
       Bc\le\delta c\quad\text{逐点成立于 }
                         c=\mathbf1,\ q,\ h,\ hq,                    \tag{1}
$$
则
$$
 \boxed{\quad
     k\ge1,\quad p_\parallel\ge\tfrac14,\qquad
     H[V]\ge\frac{\alpha-1}{6}\sum_i\frac{a_i V_i^2}{m_i^2}.
      \quad}                                                         \tag{2}
$$
若在 (1) 中取 $c=\mathbf1,q,q^2$，则
$$
               -\partial_z T[V]\ge
                      (\alpha-1-N/128)\sum_i V_i^2/m_i^2.             \tag{3}
$$
常数从下述粗略估计选取。行和要求只施加在非对角项上。

特别地，取任意逐项正的逆 $M$ 矩阵，$A^{-1}\mathbf1\ge0$。只要
$$
                     z\ge 2^{36}(\alpha+2)\operatorname{tr} A,       \tag{4}
$$
则 (2)、(3) 对所有上述 $a$ 同时成立。确实此时各 $m_i$ 之比不超过二，且[条件协方差非负](minor.md#向量归一与非对角检验)给
$A_{ij}\le A_{jj},\ A_{ij}a_j\le A_{jj}a_i$。逐项求和即可在 (1) 和 (3) 的假设中取 $\delta=2\operatorname{tr} A/z$。

任意逐项正的超调和窗口 $U$ 可先把第 $i$ 行除以 $U_i$，再检验 (1) 或 (4)。原协方差若为 $A^{\rm old}$，所用矩阵就是 $A_{ij}=A^{\rm old}_{ij}/(U_i U_j)$，(4) 右端用这个矩阵。原位移方向也除以相应的 $U_i$。若只需 $D$ 的符号，第二个非负源 $a$ 可先乘正常数使相应的 $p$ 满足质量限制，再由线性还原。对于一般强耦合图，(4) 本身不能到达零场。

## 分离单点项

令 $Y_i=\sqrt{2m_i}(\lambda_i e+\xi_i)$，其中 $\lambda_i=\sqrt z\,q_i\le1$，$\xi_i$ 是扰动。记 $v_i=\lambda_i e+\xi_i$，
$$
               Q_i=1-\lambda_i^2+v_i^2 .
$$
复变量的平方取双线性内积。标记乘积的期望可以写成
$$
           \exp\Lambda(Y)=\prod_i(m_i Q_i)\,Z .
$$
这里 $Z$ 为互不相交的有向简单圈和有向简单开路径的权重乘积之和，包括空集。只用至少含两个顶点的成分 $\gamma$，其权为
$$
 w_\gamma=
 \frac{\prod_{(i,j)\text{ 为弧}}B_{ij}}{\prod_{i\in\gamma}Q_i}
   \begin{cases}
       \alpha,&\gamma\text{ 为圈},\\
       v_i\cdot v_j,&\gamma\text{ 为端点 }i,j\text{ 的路径}.
   \end{cases}
$$
由[路径展开](first-delete.md#插入标记的公式)，分开单点并保留不同均值即可。单点对角高斯贡献已在 $Q_i$ 中。

当各 $|\xi_i|\le1/8$ 时，$|Q_i|\ge1-2/8-1/64>1/2$。因而
$$
       |w_\gamma|\le u_\gamma
              :=(\alpha+2)2^{|\gamma|}\prod_{(i,j)\text{ 为弧}} B_{ij}.
                                                                    \tag{5}
$$
这里 $|\gamma|$ 是顶点数。在所有涉及的 $\lambda_i\le1/2$ 时，还可把 $v_i$ 改作 $s\lambda_i e+\xi_i$，$0\le s\le1$，而保持 $Q_i$ 中的常数 $1-\lambda_i^2$ 不变。这时 $|Q_i|\ge1-1/4-1/8-1/64>1/2$，仍有 (5)。

## 对数级数的带权界

先把 $\log Z$ 看成独立变量 $w_\gamma$ 的形式级数。其每个非零次项记为 $\Gamma$，系数的绝对值乘相应的 $\prod_{\gamma\in\Gamma}u_\gamma$ 记为 $\omega_\Gamma$，允许同一成分在单项式中有重数。记顶点并集为 $I_\Gamma$，$c(\Gamma)=\sum_{i\in I_\Gamma}c_i$。置
$$
                         \eta=1024(\alpha+2)\delta\le 2^{-24}.
$$
则对每个顶点 $i$ 有
$$
 \boxed{\quad
    \sum_{\Gamma:\ i\in I_\Gamma}
          \omega_\Gamma |I_\Gamma|\, h(\Gamma) q(\Gamma)
                       \le 8\eta h_i q_i .
   \quad}                                                            \tag{6}
$$
以下证明也覆盖某些 $a_i$ 为零的情形，无须除以这些量。

对任意顶点子集 $S$，用 $Z_S$ 表示相应的和。定义
$$
      G_{S,i}=\log Z_{S\setminus i}(-w)-\log Z_S(-w).
$$
按使用 $i$ 的成分分类，
$$
 G_{S,i}=-\log(1-P_{S,i}),\qquad
 P_{S,i}=\sum_{\gamma\subseteq S,\ \gamma\ni i}
         w_\gamma\exp\left(\sum_{j\in\gamma\setminus i}G_{S_j,j}\right).
                                                                     \tag{7}
$$
在每一项中从 $S\setminus i$ 起依次删去 $\gamma\setminus i$ 的各点，$S_j$ 是删去 $j$ 前的集合。由归纳，各式系数非负。全图的 $G_{S,i}$ 正好给 $-\log Z(-w)$ 中所有涉及 $i$ 的项，因而也给相应绝对系数。

取 $w_\gamma=2^{|\gamma|}u_\gamma$。令 $\partial_c$ 为乘权方向
$\partial_c w_\gamma=w_\gamma\sum_{j\in\gamma} c_j$，并用乘法法则延拓。以下四个和从同一项
$2^{|\gamma|-1}w_\gamma$ 开始，分别再乘
$$
              1,\quad \sum_{j\in\gamma} h_j,\quad
              \sum_{j\in\gamma} q_j,\quad
              \left(\sum_{j\in\gamma} h_j\right)
                 \left(\sum_{j\in\gamma} q_j\right).
$$
对 $\gamma\ni i$ 求和，所得值分别不超过
$\eta,\eta h_i,\eta q_i,\eta h_i q_i$。事实上对含 $m$ 点的路径，$i$ 及两个指定权各有至多 $m$ 个位置。从两端向 $i$ 求和，每一步用 (1)，当两个权已汇合时用 $hq$ 的条件。对圈只须先去掉一弧，其权至多 $\delta\le1$，并把含 $i$ 的圈按固定位置剪开。

合计用到
$$
          (\alpha+2)\sum_{m\ge2} m^3 8^m\delta^{m-1}
                        \le 1024(\alpha+2)\delta .
$$
首项为 $512(\alpha+2)\delta$，后续相邻比不超过 $27\delta$。

在 (7) 中对较小集合归纳，有
$$
   G_{S,i}\le2\eta,\quad
   \partial_c G_{S,i}\le4\eta c_i\quad(c=h,q),\quad
   \partial_h\partial_q G_{S,i}\le8\eta h_iq_i .
$$
确实每个子项的指数因子至多 $2^{|\gamma|-1}$。所以
$P_{S,i}\le\eta$，$\partial_c P_{S,i}\le(1+4\eta)\eta c_i$，混合导数至多
$[(1+4\eta)^2+8\eta]\eta h_i q_i$。对 $-\log(1-P)$ 求导即可验证所列常数。这里均为正级数，可按次数截断后取极限。取全图及混合导数，由
$|I_\Gamma|\le2^{\sum_{\gamma\in\Gamma}|\gamma|}$，且按重数的权和支配并集上的权和，得到 (6)。同一个级数界也证明 $\log Z$ 的展开在 (5) 的复邻域绝对收敛，逐项微分可用 Cauchy 估计。

## 三阶导数和平方修正

置 $S_V=\sum_i a_i q_i^4 V_i^2,\ S_*=\sum_i a_i q_i^4$，
$w_i=|V_i|q_i$。这里小写 $w_i$ 只表示顶点权。由 (6) 和 Cauchy 不等式，
$$
       \sum_\Gamma\omega_\Gamma h(\Gamma)q(\Gamma)w(\Gamma)^2
                                       \le8\eta S_V .                \tag{8}
$$
确实 $w(\Gamma)^2\le|I_\Gamma|\sum_{i\in I_\Gamma} w_i^2$。同理把 $w$ 换为 $q$ 得到 $8\eta S_*$。

用下标零表示只保留单点的贡献。令 $C=4!\,8^4$。有
$$
 \begin{aligned}
    |D-D_0|&\le N C\eta S_V,\\
    |b-b_0|&\le2 C\eta\sqrt{S_V S_*},\\
    |p_\parallel-p_{\parallel,0}|&\le512\eta \sum_i a_i q_i^2 .
 \end{aligned}                                                        \tag{9}
$$
逐项说明估计。在 (5) 的范围内，对单项式 $\Gamma$ 的指定位点、指定单位实方向求 $j$ 阶导数，其绝对值至多 $j!\,8^j\omega_\Gamma$。所用方向在每个点只需为纵向或任一固定横向，若在同一点需要多次不同方向微分，可在该点用正交坐标多圆盘。更具体地，在同一点分别需要 $k,l>0$ 次纵横导数时，把两半径选成 $\sqrt{k/(k+l)}/8,\sqrt{l/(k+l)}/8$。由于 $k+l\le4$，直接检查
$k!l![(k+l)^{k+l}/(k^k l^l)]^{1/2}\le(k+l)!$。不同点的阶乘相乘也不超过总阶乘。

对 $D$ 的一项，有三次位移微分和 $1/(2\sqrt{2z})$ 的因子。每次位移微分还分别给 $h_i/\sqrt2$ 或 $V_i q_i/\sqrt2$。若 $I_\Gamma$ 内某个 $\lambda_i\ge1/2$，则 $1/\sqrt z\le2 q(\Gamma)$。否则把 $\lambda_i e$ 一起改成 $s\lambda_i e$，由 $s=0$ 时奇数次位移导数为零，积分一次四阶导数。这个额外微分给 $\sqrt z\,q(\Gamma)$，抵消分母。故两种情形的绝对值都不超过
$$
             \frac{NC}{8}\,\omega_\Gamma h(\Gamma)q(\Gamma)
                                                w(\Gamma)^2 .
$$
按 (8) 求和给 (9) 第一式。

对 $b$，两次导数给 $h_i V_j q_j/2$，还要取纵横两个读数的差并除以 $2z$。若上述某个 $\lambda_i\ge1/2$，则 $1/z\le4 q(\Gamma)^2$。否则在 $s=0$ 由旋转对称性，两个读数相同，且各自的一阶 $s$ 导数消失。因此可用二阶 Taylor 余项，两个额外微分给 $z q(\Gamma)^2$，余项的 $1/2$ 与读取两项的因子二抵消。合计上界为
$$
             \frac C4\,\omega_\Gamma h(\Gamma)q(\Gamma)^2 w(\Gamma).
$$
用 (8) 的两个版本及 Cauchy 不等式给 (9) 第二式。最后，$p_\parallel$ 的二阶导数给
$64\omega_\Gamma h(\Gamma)q(\Gamma)$，用 (6) 对所有 $i$ 求和即可。

## 完成估计

单点项可直接求导，
$$
 \begin{aligned}
 D_0[V]&=\sum_i a_i V_i^2
       \frac{(\alpha-1)z+(\alpha+1)\alpha A_{ii}}{m_i^3}
                 \ge(\alpha-1)S_V,\\
 b_0[V]&=\sum_i a_i V_i/m_i^2,\qquad
 |b_0[V]|\le\sqrt{S_V S_*},\\
 p_{\parallel,0}&=1+\sum_i a_i
                       \frac{\alpha A_{ii}-z}{m_i^2}.
 \end{aligned}
$$
$k\ge1$ 由 $R_{a\mathbf1}=y\cdot\nabla_a\Lambda/|y|^2$ 及非负路径展开得到，在 $z=0$ 取极限。由 $a=A p$、$\sum p_i\le1$ 及 $B q\le\delta q$，有
$$
            \sum_i a_i q_i^2\le1/\alpha+\delta,\qquad
                      z S_*\le 1/(4\alpha)+\delta .
$$
第二式在对角项用 $z A_{ii}/(z+\alpha A_{ii})^2\le1/(4\alpha)$，非对角项按第一式处理。

于是 $p_\parallel\ge1-(1+512\eta)(1/\alpha+\delta)\ge1/4$。又 $C\eta\le1/128$，
$$
 H[V]\ge
  \left(\alpha-1-\frac{N}{128}
        -(N-1)(1+1/64)^2(1/(4\alpha)+\delta)\right)S_V
      \ge\frac{\alpha-1}{6}S_V .
$$
末步可用 $(1+1/64)^2(1/(4\alpha)+\delta)\le9/(32\alpha)$，对 $\alpha\ge3/2$ 直接整理。得 (2)。若只求 (3)，在 (9) 的第一式用 $a=\mathbf1$，该式的证明未使用 $a=A p$。此时 $h=q,\ D=-\partial_z T$，所以也得到 (3)。

以上证明需要单点余量 $\alpha-1>0$，不覆盖 $N=2$。这里的实场结论也未给首根前的虚场符号。
