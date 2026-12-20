# 两根标记轴的远处不变性与成对权

[单奇扇区](defect.md)的端点问题可通过两个不同颜色并允许各有一处奇度来修复。每个端源沿另一种颜色的单奇扇区延拓为同一个函数。这样得到准确的远处不变性。以下计算同时表明，若只改变两类单奇位置的权而保持乘积，代价中一项双点总和无法由调权消去。

## 两种颜色

沿用该文的三根隐藏轴，依次记为 $T,U,Z'$，另有一根可见的空轴 $Y$。实场在 $T,U$ 上为非负的 $L,R$，支撑不交，$Z'$ 上无场。仍允许可见的其余坐标上有任意实场。写
$$
 \gamma=L^{\mathsf T}K R,\quad K_{ij}=\mathbb E Y_i Y_j,\qquad
 M_{ij}=\mathbb E T_i U_j .
$$
对 $T,U$ 的场分别展开，用 $k_i^T,k_i^U$ 记录两类场腿，$W(n)$ 包括相应的两组阶乘和场强幂。三坐标度数仍记作 $d_i$，总度 $D_i$。令
$\epsilon_i=(d_{i1}\bmod 2,d_{i2}\bmod 2,0)$，要求第三种度数总是偶数。前两种颜色各限至多一个奇点。用 $(a,b)$ 标记两个奇点的位置，$0$ 表示没有该类奇点。允许 $a=b\ne0$。定义
$$
 \rho_n=\frac{W(n)}{\mathcal Z}\,e^{U_{\rm vis}(z)}
             \prod_i c_N g(d_i+\epsilon_i)r_i^{D_i+1+|\epsilon_i|_1} .
$$
$\mathcal Z$ 是原配分，$U_{\rm vis}$ 是可见作用，$r_i$ 为三根隐藏轴的总半径。对一个固定扇区用 $\int_{ab}$ 表示按 $\rho_n dz$ 积分求和。于是
$$
     \int_{ab}\Phi(z)=\mathbb E[T_a U_b\Phi(z)],
                  \qquad T_0=U_0=1 .                                \tag{1}
$$
沿用实内积，给每个扇区再乘常数 $\alpha_a\beta_b$，其中 $\alpha_0=\beta_0=1$，其余是任意正数。定义向量
$$
        F=\mathbf1_{\{a=0\}} L\cdot Y,\qquad
        G=\mathbf1_{\{b=0\}} R\cdot Y.
$$
它们的交量只有全偶扇区贡献，故为 $\gamma$。

在 $a\ne0$ 的扇区令
$$
   Q_a^T(n,z)=\frac{D_a+1+|\epsilon_a|_1}{d_{a1}}\frac{Y_a}{r_a^2}.
$$
用 $U$ 的度数对应地定义 $Q_b^U$。取
$$
 \boxed{\begin{aligned}
 X_i&=\mathbf1_{\{a=0\}} L_i Y_i
      +\mathbf1_{\{a\ne0\}}\frac{Q_a^T}{\alpha_a}
            \left(\mathbf1_{\{i=a\}}\sum_j n_{aj,1}-n_{ai,1}\right),\\
 V_i&=\mathbf1_{\{b=0\}} R_i Y_i
      +\mathbf1_{\{b\ne0\}}\frac{Q_b^U}{\beta_b}
            \left(\mathbf1_{\{i=b\}}\sum_j n_{bj,2}-n_{bi,2}\right).
 \end{aligned}}                                                       \tag{2}
$$
约定对角次数为零。显然 $\sum X_i=F,\ \sum V_j=G$。

## 局域性

对于第一色，取[单奇散度的算子 (3)、(4)](defect.md#单个点的局域算子)，只在 $a=i$ 时取输出。边移位使 $a$ 从 $i$ 移至该邻点，场腿移位使 $a$ 改为零，均不动 $b$。第二色反过来。两种算子都用同一个可见导数 $\partial_{Y_i}$。对于任一内部紧支的光滑测试 $\varphi$，
$$
  \langle X_i,\varphi\rangle
      =\sum_b\beta_b\int_{ib}
          \left[d_i^{{\rm loc},T}\varphi+
                    k_i^T Q_i^T d_i^{{\rm end},T}\varphi\right].       \tag{3}
$$
没有场腿时第二项为零。确实本点径向幂次改成 $D_i+1+|\epsilon_i|_1$，相应球面矩比改成
$(D_i+1+|\epsilon_i|_1)/d_{i1}$。本点全部度数减去场腿数后就给出 (2)。这也证明第二色的版本。沿用原文 (8) 的截断论证可将 (3) 用于核正交。即使两种奇点重合，径向幂次也只会增加。

第一色的算子作用在 $G$ 时边和场腿的差分都为零，只剩 $\mathbf1_{\{b=0\}} R_i$。对于 $V_j$，当 $\operatorname{dist}(i,j)>2$ 时，同样全部差分和导数为零。事实上 (2) 第二行除场项外只在 $b=j$ 或 $b\sim j$ 的扇区非零，系数只读 $b$ 的局部数据，不受远处的第一色变化影响。把颜色交换也成立。因此
$$
 \begin{gathered}
       \langle X_i,G\rangle=0\quad(i\notin\operatorname{supp}R),
    \qquad \langle F,V_j\rangle=0\quad(j\notin\operatorname{supp}L),\\
       \langle X_i,V_j\rangle=0\quad(\operatorname{dist}(i,j)>2).
                                                                    \tag{4}
 \end{gathered}
$$
这些测试可通过在第 $i$ 点截断后作 (3)，其它点不需要微分。(2) 的有界图二阶可积性也见下节。

## 成对权的代价

令 $I,J$ 是两个内点集，离两个端源都有至少两步，所在局部的边强度、度数和场强有固定上界。则
$$
 \begin{aligned}
     \|X_i\|^2 &\ge c\left(
       \frac{\mathbb E T_i}{\alpha_i}
                   +\sum_{b\ne0}\frac{\beta_b}{\alpha_i}M_{ib}\right),\\
     \|X_i\|^2 &\le C\sum_{a:\operatorname{dist}(i,a)\le1}
                  \left(\frac{\mathbb E T_a}{\alpha_a}
                    +\sum_{b\ne0}\frac{\beta_b}{\alpha_a} M_{ab}\right).
 \end{aligned}
$$
第二色交换角色即可。特别对非空的 $I,J$，
$$
   \boxed{\quad
       \left(\sum_{i\in I}\|X_i\|^2\sum_{j\in J}\|V_j\|^2\right)^{1/2}
                    \ge c \sum_{i\in I,j\in J} M_{ij} .
        \quad}                                                       \tag{5}
$$
最后一步只取双奇扇区，再用 Cauchy 合并互为倒数的权。

事实上在 $a=i$ 上，(2) 第一行的括号恰为 $d_{i1}$，因内点无第一色场。给定其它变量和计数表，$U_{\rm vis}$ 在该点的变化有界，而单点密度中的 $r_i$ 幂次可能很大。使用整个因子 $(D_i+1+|\epsilon_i|_1)^2Y_i^2/r_i^4$。若升幂为 $b=D_i+1+|\epsilon_i|_1$，仅在可见作用外取平均，$\mathbb E Y_i^2=1/(N-3+b+2)$，于是上述整个因子的一致下界成立。

上界中先如[单奇式 (8)](defect.md#二次代价)控制 $r_a^{-4}$。还需将 $2^{D_a}$ 在双奇权上积分。按 (1)，这等于在插入 $T_aU_b$ 时加倍接触 $a$ 的三色隐藏轴作用。给定全部振幅和可见坐标，三组符号分别是独立的 Ising。用逐边 $\cosh K(1+\tanh K\,\sigma_i\sigma_j)$ 展开，分子全部非负，任一局部加倍把未归一积分至多放大固定倍，因为 $\tanh(2K)\le2\tanh K$，$\cosh$ 比至多为 $e^K$。这给出所需上界。对固定图也给出端点的有限二阶矩。

## 错开的截断

取两端分别为零、一的剖面 $f$，以及反向的剖面 $g$。要求 $1-f$ 与 $1-g$ 的支撑间距大于二。用 $I$ 包含 $f$ 全部变化边的两个端点，$J$ 对 $g$ 如此，并要求两者相隔大于二。记单步变化绝对值的上界为 $d_f,d_g$。由 (4)，
$$
       \left\langle \sum_i f_i X_i,\sum_j g_j V_j\right\rangle=\gamma .
$$
对第一向量，(2) 只在 $a\in I$ 留下
$$
               \frac{Q_a^T}{\alpha_a}
                            \sum_i n_{ai,1}(f_a-f_i) .
$$
另一个向量只在 $b\in J$ 有相应形式。因此交量不读单奇扇区，且所有调权都相消。这也给出
$$
      \boxed{\qquad
        \gamma\le C d_f d_g
               \sum_{a\in I,b\in J}\mathbb E[T_aU_b Y_aY_b] .
      \qquad}                                                        \tag{6}
$$
为证 (6)，将系数绝对值各用总度数乘单步变化界控制。给定各点 $Y$ 以外的坐标和 $|Y|$ 后，$Y$ 符号的二点非负，可在取绝对值时保留这一符号均值。因 $a,b$ 不相邻，可分别对两点积分去掉 $r_a^{-2},r_b^{-2}$，此处还保留 $Y_aY_b$。具体地，优先对 $Y$ 符号在有界参数的相接边作指数展开，奇偶筛选使分子非负；展开高次可能增加 $|Y|$ 的幂次，故不直接在每个次数上取一致界。可改用 $\tanh$ 展开，相接正耦合边的 $\tanh(J|Y_iY_j|)$ 与 $J|Y_iY_j|$ 在固定倍数内，故每个端点在每条边上至多多一次幂。于是单点径向比仍一致有界。最后用上一节加倍隐藏轴的方法去掉次数，因 $Y$ 的符号独立，插入 $Y_aY_b$ 不影响比较。按 (1) 还原即得。

(6) 可理解为开路有序地经过两条过渡带的双点计数。它保留一根 $Y$ 色连接，但尚不提供距离平方所需的一阶磁化界。式 (5) 则说明，在只给双奇扇区使用两组位置权乘积的方案中，单独调大或调小其中一种颜色的权都没有除掉双点项。
