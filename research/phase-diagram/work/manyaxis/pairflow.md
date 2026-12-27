# 两块各取两根轴，对数比表上的行和算子与实际对角 Hessian

**研究推导，待复核。** 取[真实两块](../resample/rotation.md)的有限图，$N=k+l$，$k,l\ge2$，$P,Q$ 为两块。以 $U,U'$ 表 $P$ 的两根轴，$V,V'$ 表 $Q$ 的两根轴。写
$$
          t_i=|\Pi_P s_i|^2,\qquad v_i=t_i(1-t_i),\qquad
                         y_i=\tfrac12\log((1-t_i)/t_i).
$$
给定 $t$ 表后记 $A_{ij}=E_t U_i U_j,\ B_{ij}=E_t V_i V_j$，
$T_{ij}=A_{ij}B_{ij}$，两块方向独立。固定严格正的列 $a$，令
$$
        m_i=(Ta)_i,\quad d_i=m_i/v_i,\quad
             \mathcal L\psi=-\operatorname{div}_\mu(d\nabla_y\psi).
$$
这里 $\mu$ 为真实 $y$ 律，$d$ 在散度中作为对角阵。本页考虑的算子只在半径表上，和[非线性自适应](matched.md)不同，并且同点速度已经按对数比作归一化。

## 精确平方公式

取实光滑紧支 $\psi(y)$，记 $p_i=\partial_i\psi,\ H_{ij}=\partial_i\partial_j\psi$，以及
$$
 \begin{aligned}
        Z&=\sum_j a_j U_j V_j,\qquad Z'=\sum_j a_j U'_j V'_j,\\
        C_{ij}&=\mathbf1_{\{i=j\}}H_{ii}/v_i+J_{ij}(p_i-p_j),\\
        R&=\sum_i a_i p_i(V_i^2-U_i^2)-Z\sum_{ij} C_{ij}U_i V_j .
 \end{aligned}
$$
$J$ 为对称耦合表，对角为零。把两轴同时换成上撇的两轴得到 $R'$。另令
$$
           M_{ij}=E_t[ZU_iV_i Z'U'_jV'_j]\ge0 .
$$
此非负性按每块的实色矩展开。则
$$
 \boxed{\begin{aligned}
      \mathcal L\psi
         &=E_t R=\sum_i a_i p_i(B_{ii}-A_{ii})
                           -\sum_{ijk} C_{ij} a_k A_{ik} B_{jk},\\
      \mu(\mathcal L\psi)^2
         &=\mu\left[\sum_{ij} M_{ij}\frac{H_{ij}^2}{v_i v_j}
                             -\operatorname{Cov}_t(R,R')\right].
 \end{aligned}}                                                       \tag{1}
$$
条件协方差只读 $H$ 的对角及 $p$ 的一阶项，不读任何异点二阶导数。即便实际算子解的 Hessian 很复杂，异点项仍单独非负。

证明令 $D_i$ 为 $\dot V_i=U_i,\dot U_i=-V_i$ 的转动，$D'_j$ 同理，伴随用完整 Gibbs 概率。于是 $D_i y_i=U_i V_i/v_i$，且
$$
           R=\sum_i D_i^*(p_i Z),\qquad
             D_i D_j^{\prime *}=D_j^{\prime *}D_i .
$$
前式中边作用的导数合成 $J_{ij}(p_i-p_j)$。后式因为两份转动逐处作用在不交分量上，而且对数权中没有两者的混合项。一次分部对任意半径测试即得 $E_t R=\mathcal L\psi$，同样有 $E_t R'=\mathcal L\psi$。两次分部给
$$
        E RR'=\sum_{ij}E[D'_j(p_iZ)D_i(p_j Z')]
               =\mu\sum_{ij}M_{ij}\frac{H_{ij}^2}{v_i v_j}
$$
因为 $D'_j Z=D_i Z'=0$。这证得 (1)。

## 一张表的行上界

图的度数和入射总强度有界。记 $B_* =a^{\mathsf T} T a$，则逐表
$$
                 \frac{a_i}{kl}\le d_i
                    \le C (a_i+\sqrt{B_*}) .                         \tag{2}
$$
下界只取同点。异点按[首步 (2)](incident.md#固定角图的端点比较)分别用于两块，任意维时仍只须给出一根轴的绝对值及其余坐标。因此
$$
       \sum_{j\ne i} a_j A_{ij} B_{ij}
          \le v_i\sum_{b,c\sim i}J_{ib} J_{ic}
                                  \sum_j a_j A_{bj} B_{cj}.
$$
末和为 $E_t[U_b V_c Z]\le\sqrt{B_*}$。这是用两块不同端点同时控制小 $t_i$ 和小 $1-t_i$，没有负幂。

## 还需的估计与所得体积指数

固定 $S$、$n=|S|$，先取 $a_i=1$ 于 $S$，$a_i\in(0,1]$ 在外部取正且 $\sum_{i\notin S}a_i\le1$。考虑下列判据，其中 $b\ge1$ 可以依赖 $n$，
$$
     \mu\sum_i d_i p_i^2
       \le b\,\mu\left[\sum_{ij} M_{ij}\frac{H_{ij}^2}{v_i v_j}
                              -\operatorname{Cov}_t(R,R')\right].
                                                                    \tag{3}
$$
若对所取图上所有紧支光滑 $\psi$ 有 (3)，则任意只读 $S$ 的有界 Lipschitz 测试有
$$
                   \operatorname{Var}F\le b\,\mu\sum_{i\in S}d_i
                                                       |\partial_i F|^2
                                                                    \tag{4}
$$
（导数关于 $y_i$）。在固定图上 $\mathcal L$ 的紧支光滑像稠密于零均值子空间。确实 $d_i$ 光滑、有正下界且有界。若 $g\in L^2(\mu)$ 正交于像，局部椭圆正则性给 $\mathcal Lg=0$ 的光滑版本。在半径 $2r$ 球内取截断，测以 $g$ 乘截断平方，得半径 $r$ 球内的梯度能量至多 $C r^{-2}\mu g^2$，故为常数。现在用逼近 $F-\mu F$ 的像、一次分部及 Cauchy 即得 (4)。这也说明只在所需读数的线性解逼近上有 (3) 就够。

在三维最近邻 $m_*(\beta)=0$ 的充分大偶周期上，[无迹二次场](../../../ising-to-o-n/work/large-charge/tensorpressure.md#定理)和 Jensen 给
$$
         \|\sqrt{B_*}\|_q\le \|Z\|_q
                               \le C q n^{2/3}\qquad(q\ge2).
$$
这里只用普通二点平方在任意 $n$ 点上的总和至多 $C n^{4/3}$，外点贡献按一上盖。所以若 (3) 对所取的图列均成立，只需每图有一份上述 $a$，则
$$
           \|F-\mu F\|_q\le C\sqrt b\, q^{3/2} n^{1/3}
                              \sup\|\nabla_y F\|_2  \qquad(q\ge2).
                                                                    \tag{5}
$$
证明在 (4) 先测 $F$，再测 $|F-\mu F|^{q/2}$，用 (2) 和 Hölder 作[方差递推](early.md#对数半径的高阶方差递推)。因为 $\log\sqrt{t_i}$ 对 $y_i$ 的导数模至多一，代入截断的两种范数距离，若两表事件概率至少为 $e^{-D}$，其固定容差 $\delta$ 的双向超额下确界会至多为
$C b(1+D)^3 n^{2/3}/\delta$。该推论以 (3) 为条件，未作为对[已有 $7/9$](early.md)的无条件改进。

点态直接丢掉条件协方差的做法没有理由。即使只取 $\psi$ 在某一点的二阶导数，涉及的核也变为 $m m^{\mathsf T}-M$，其中 $M$ 用两块各自的四腿相乘。两块单独的[交叉配对](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)并未给出这份乘积的矩阵次序。
