# 有序 XY 的两色随机核与刚度判据

取三维最近邻 XY 的固定有序温度。零场取磁化 $m(1,1)/\sqrt2$ 的纯态 $\nu$，$m>0$，横向振幅为 $A$，零动量刚度为 $\rho$。用[短程扣除](scalar-variance/potential.md)的 $\mu,t,x_i,y_i,v_i,K^1,K^2$。记 $G=(-\Delta)^{-1}$ 为连续牛顿势，$f,g$ 为实光滑紧支测试，$f_i=f(i/R)$。置
$$
      C_R^a(f,g)= R^{-5}\sum_{ij} f_i K^a_{ij}g_j,\qquad
      C_R^a(f)=C_R^a(f,f),\qquad a=1,2.
$$
这些是**给定全部象限角的随机量**。无需再抽取颜色内的路径。

## 结论

对每个 $f$，$C_R^a(f)$ 的一切有限阶矩一致有界。两色交换对称，而且
$$
  \boxed{\begin{aligned}
     \mu C_R^1(f)&\longrightarrow A(f,Gf),\\
     \mu[C_R^1(f) C_R^2(f)]&=\tfrac13\nu[\Phi_R(f)^4]
                              \longrightarrow A^2(f,Gf)^2,\\
     2\operatorname{Var}_\mu C_R^1(f)
                  &=\mu[(C_R^1(f)-C_R^2(f))^2]+o(1).
  \end{aligned}}                                                      \tag{1}
$$
$\Phi_R(f)=R^{-5/2}\sum_i f_iY_i$，$Y_i=(s_i^2-s_i^1)/\sqrt2$。若沿某一共同子列，对所有非负 $f$ 有
$$
                  C_R^1(f)-C_R^2(f)\longrightarrow0
                             \quad\text{依概率},                    \tag{2}
$$
则 $\rho A=m^2$。这也可只要求在每个固定紧盒中对一致范数稠密的可数族成立。下文还给出 (2) 的一个弱版本，不由弱版本直接推 (2)。

## 两个标记对

在有限图取同向正场。固定四个有标号的点 $i,j,k,l$，可有重合。给定角后第一色取 $K^1_{ij}$，第二色取 $K^2_{kl}$。据[标记展开 (7)](scalar-variance/transport.md#一带终点标签的-ising-符号)的单路计算，两份分母都被角密度抵消。固定两条有向完成路，一个点上余图在两色的次数为 $2p,2q$，两路各经 $r,s$ 次，首尾计入。记 $D(p,r)=\prod_{j=1}^r(2p+2j-1)$，空积为一。局部系数相对于余图的比为
$$
   \frac{\mathbb E_0[a^{2p+2r}b^{2q+2s}]}
        {D(p,r)D(q,s)\mathbb E_0[a^{2p}b^{2q}]}
           =\frac{1}{2^{r+s}(p+q+1)_{r+s}},
$$
其中 $(w)_n$ 为上升阶乘，$\mathbb E_0$ 取均匀象限角。因而这是原 XY 配对图中四个横向腿按 $ij,kl$ 配对的总权。确实横向为无场轴，四腿必须两两接通，所经路径的轴在每条边上传递。抽掉两条有编号路径后，余图不受限制，球面矩的新增因子正是上式。两路同点或共用同一条格边时也成立，消去边副本的顺序由四个标号及路径次序固定，选择副本抵消的仍是阶乘。

三个配对相加得到横向四点，对四个槽都乘同一 $f$ 后三项相等。先固定正场取自由穷竭，再固定 $R$ 令外场降至零，由[实际标记路无质量损失](scalar-variance/potential.md#五零场的实际标记路)可传两色乘积。各单核均至多一。第一行同理用一对标号。用[纯态磁窗的矩收敛](spin-wave.md)即得 (1) 前两行。第三行由交换两色及展开平方得到。这里只对全部槽相同的测试用了三项相等。

## 随机势在空间上的紧性

先用第一色，写
$$
  U_i=u_i(g),\quad c_i=R^{-2}\sum_j C^\sigma_{ij} a_jg_j,\qquad
  R^{-2}(K^1g)_i=x_i U_i+a_i c_i .
$$
$U_i$ 是[扣除短程项的标记势](scalar-variance/potential.md)。以下对任一固定有界盒 $B$，均采用 $RB\cap\mathbb Z^3$ 的计数测度乘 $R^{-3}$，宏观空间常值延拓用 $\mathcal U_R$ 表示。对每个 $p<\infty,\ p\ge1$，
$$
       \sup_R R^{-3}\sum_{i\in RB}\mu|U_i|^p<\infty,\qquad
       R^{-3}\sum_{i\in RB}\mu|U_i-U_{i+k}|^p\longrightarrow0
                     \quad(k\text{ 固定}).                          \tag{3}
$$
事实上由[小磁化集 (6)](road.md#二小磁化集)，存在 $d>0$ 使 $\mu v_i^{-d}<\infty$，正场的证明也适用于所取零场，或先传递小值概率。用到 $v_i\ge x_i y_i$。对第一式取 $q$ 充分大使 $p/(q-p)\le d$，对 $v_i |U_i|^q$ 与负次幂用 Hölder。第二式对单位步由[空间能量 (2)](scalar-variance/potential.md)及 $A_{ij}>0$ 几乎处处先得依测度趋零，再用第一式。一般 $k$ 用有限步。这里及下文对任意固定支撑盒及任意有界 $g$，可将势的尺度放大固定倍数，再乘常数，先对非负部和负部应用同一论证。

由 (3) 和 $c_i$ 的任意阶范数为 $O_g(R^{-2})$，得到 $C_R^1(f,g)$ 的一致任意阶矩界。且对所有有界实 $f,g$，只要 $f$ 光滑紧支且 $g$ 紧支，就有
$$
       C_R^1(f,g)-\frac m{\sqrt2}\int f\mathcal U_R
                    \longrightarrow0\quad\text{在每个有限阶范数}.   \tag{4}
$$
为证这点，把 $\sum f_i x_i U_i$ 中的 $x_i$ 换成其固定小盒平均。对每个位移可把和的指标移回，代价由 (3) 与 $f$ 的光滑性可略。再让小盒趋于全格，平移遍历性使该平均在每个有限阶范数中趋于 $\mu x_i=m/\sqrt2$。用 Hölder 及 (3) 处理与 $U_i$ 的乘积即可。

下面证明 $\mathcal U_R$ 的律在 $L^2_{\rm loc}(\mathbb R^3)$ 紧。用[保留集及代表点](road.md#三保留集合上的空间能量)将 $U_i$ 换为 $\widetilde U_i=U_{\pi(i)}$。由该文 (9)，$|\pi(i)-i|$ 有一致的拉伸指数尾。由 (3)，
$$
       R^{-3}\sum_{i\in RB}\mu|\widetilde U_i-U_i|^2\longrightarrow0 .
$$
确实先留有界位移。对其它每个位移 $k$，用 Cauchy 及 (3) 的四阶界，给出 $C_B e^{-c |k|^{1/4}}$ 的可和上界；(3) 的局部矩常数对盒的平移一致。又由该文 (11)，存在全部固定阶矩一致有界的 $D_e\ge1$ 使
$$
       R^{-3}\sum_{e\subset RB}
         \mu\frac{R^2|\nabla_e\widetilde U|^2}{D_e}\le C_g .
$$
故对任意 $1<p<2$，$R\nabla_e\widetilde U$ 在空间与环境乘积测度中的 $p$ 阶范数有界。用小格上的三线性插值，所得函数在每一有界盒上的 $W^{1,p}$ 范数的 $p$ 次方有界于一阶均值，与格胞常值版之差在同一乘积测度下的 $p$ 阶范数为 $O(1/R)$。二者的任意有限阶范数由 (3) 及代表点尾一致控制，故差的二阶范数也趋零。取 $6/5<p<2$，用有界盒上的紧嵌入 $W^{1,p}\Subset L^2$ 和逐盒对角选取即证紧性。

## 从两色之差到刚度

若 (2) 成立，(1) 与一致可积性给出 $C_R^1(f)\to A(f,G f)$ 在每一有限阶范数成立。对非负测试的和应用极化，再将任意光滑紧支测试写成两非负测试之差，即得双线性版本。对有界支撑上的一致逼近，按 (3) 与对称性可以在两个槽分别作估计。由紧性及 (4)，每个随机势极限因此都必须等于确定函数。对任意实光滑紧支 $g$，
$$
       \mathcal U_R\longrightarrow \frac{\sqrt2 A}{m}G g
                 \quad\text{在 }L^2_{\rm loc}\text{ 中依概率}.         \tag{5}
$$
用 (3) 插值，对每个固定盒内的格点和与环境乘积测度，上式在所有有限阶范数中也成立，右端可以取格点值。

使用[分离预测](plane-stiffness.md)中的真实自旋预测 $H_R$，固定该页的 $j$，写 $H_*=\lambda_t H_R$。除该页 (5) 外还可用
$$
    R^{-3}\sum_{i\in RB} \mu|R^{5/2}\partial_i H_*|^p\le C_{j,B,p},
                                  \qquad 1\le p<2.                  \tag{6}
$$
对真实自旋导数项该页已有 $p=2$ 的界。对条件符号协方差，按[预测截面的导数 (9)](scalar-variance/mass.md#二速度与截面导数)的证明，逐次减去 $H_{S\setminus Q_l(i)}$，$l$ 由一按二次幂增长至 $L\asymp R^{1/8}$。对相邻差项 $D=H_{S\setminus Q_l(i)}-H_{S\setminus Q_{2l}(i)}$，有
$$
  \|\operatorname{Cov}_{\lambda_t}(D,D_i^{\rm loc})\|_p
       \le \|D\|_2\,\|Z_i^l\|_{2p/(2-p)}
       \le C_p e^{-c_p l^{1/4}}\sqrt{\Delta_{2l}(i,S)}.
$$
这里 $Z_i^l$ 是给出小盒外全部符号后，局部得分的条件均值与只给出角时的差。它一致有界且二阶矩有拉伸指数尾；第一步是条件 Jensen 及 Hölder。只有在距截面至多 $2l$ 时差项才可能出现。平均截面后用[截面增量 (6)](plane-stiffness.md#有限盒的预测)即有
$$
       \sum_{i\in RB} \|\partial_i H_*\|_p^2\le C_{j,B,p} R^{-2}.
$$
首个半径的差直接用得分有界性，最后的余项用 $\|H_S\|_\infty\le C R^{3/2}$ 及半径 $L$ 的指数尾。对格点用 Hölder 即为 (6)。在含全部可能截面的固定倍 $R$ 盒外再留宽 $R$ 的缓冲带后，导数范数的和小于任意负次幂，由距离尾直接求和。

现在给定实光滑紧支 $b$，取 $g=-\Delta b$，则 $Gg=b$。对 $H_*$ 用[局部旋转 (7)](scalar-variance/diffusion.md#二全部起点的梯度)与[标记势 (3)](scalar-variance/potential.md)得
$$
 \begin{aligned}
 &\nu\!\left[H_*\left(J_R^\nabla(b)-\frac mA\Phi_R(g)\right)\right]\\
 &\qquad= R^{-1/2}\sum_i\mu\!\left[
       \left(v_i b_i^{\rm test}
                  -\frac m{\sqrt2 A}(v_i U_i+N_i c_i)\right)
                                      \partial_i H_*\right],
 \qquad b_i^{\rm test}=b(i/R).
 \end{aligned}
$$
在固定倍 $R$ 盒内用 (5)、(6) 及 Hölder，右侧趋零。外面用 $|U_i|\le C_g R$ 以及前述尾。由[分离预测 (2) 的第三行](plane-stiffness.md#有限盒的预测)，可将 $H_*$ 换回 $H_R$，故同页 (4) 所需的全空间散度为零。其余反射论证不变，即得 $\rho A=m^2$。此处未使用角扩散选取的子列，只须 (2) 的一列。

## 已有的弱读数

设 $H_R$ 为象限角光滑柱函数，支撑在固定倍 $R$ 的盒 $RB$。两色之差满足
$$
 \left|\mu\big[H_R(C_R^2(f)-C_R^1(f))\big]\right|
       \le C_{p,B,f} R^2
             \left(R^{-3}\sum_{i\in RB}\mu|\partial_i H_R|^p\right)^{1/p}
                \qquad(1<p<\infty).                                \tag{7}
$$
确实[两色输运 (2)](scalar-variance/transport.md#结论)取两输入都是 $R^{-2} f$，右边再乘 $R^{-1}$ 就是所求的配对。速度为
$(M_i U_i+c_i)(N_i U'_i+c'_i)$，撇号表示第二色的对应量。由 (3) 两个因子各有一致的局部平均任意阶矩，故 Hölder 即得 (7)。固定 $R$ 传到零场与 (1) 用同一论证。

故 (6) 这一级的测试与两色差的配对已是 $O(R^{-1/2})$，有上述可和尾的非柱预测可照[短程扣除的末段](scalar-variance/potential.md#五零场的实际标记路)逼近。这里没有给出 $C_R^a(f)$ 自身的这一级角导数界。仅由 (1) 中两色协方差趋零和 (7)，还不能认定 (2)。
