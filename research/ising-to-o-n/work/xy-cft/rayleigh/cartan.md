# 先从四形式去掉全部旋转方向

**固定共形聚点上的推导，待复核。** 本页直接处理[光滑读数上的四形式](../weakform/tetrahedron.md#字母微分)，无需[远块的条件尾](atomic.md)。给出保球子群的输入，特别是消去最高一次时无需解带横向导数的一形式方程。以下尚未消去余下的四个分量。

## 读数和支撑

用 $G=SO_0(4,1)$ 及 $\mathfrak g$ 表共形群和李代数，$K=SO(3)$ 是固定欧氏原点及无穷远的转动群，$\mathfrak k$ 为其李代数。注意 $K$ 这里不是整个三球面转动群。用 $V_g F=F(\Phi^g)$ 表[真磁场的保测作用](../modulus/casimir.md#记号和结论)。外微分按李代数余链的约定，亦即在群上对左平移标架中的值 $V_g\alpha$ 作外微分。下文的各阶导数均只需任意预定的有限阶，可在开始时多留固定阶数。支撑指物理场的支撑。

在[有孔四余链](../comparison/star.md#循环与得分)上取光滑表的真场形式 $\omega_w$，见[短链的记号 (1)](group.md#表和检测)。这里甚至可取每块只含一个单位格。取 $\sigma=(C_0 N)^{-1}$，$C_0$ 充分大。在左平移标架写
$$
   \alpha(X_1,\ldots,X_4)
       = V_{D_\sigma}\omega_w
                 (\operatorname{Ad}_{D_\sigma^{-1}}X_1,\ldots,
                  \operatorname{Ad}_{D_\sigma^{-1}}X_4),
       \qquad D_\sigma x=\sigma x .
$$
其系数支在固定欧氏球 $B_{1/4}$，对任意给定有限阶 $m$，在某个 $u>1$ 有
$$
 \begin{aligned}
       \|\alpha\|_{m,u}&\le C_m N^{C_m},
        &\|d\alpha\|_{m,u}&\le C_m e^{-cN},\\
          J\big(\alpha(D,P_1,P_2,P_3)\big)&=
                  \tfrac13 J(H_{\rm Cas})+O(e^{-cN}) .
 \end{aligned}                                                      \tag{1}
$$
这里 $\|\cdot\|_{m,u}$ 是固定基上的全部系数施至多 $m$ 个生成元后各 $L^u$ 范数之和，$H_{\rm Cas}$ 是原[Casimir 势](../modulus/casimir.md#得到真正的势)，$J$ 是任一所需的能量三标量初级 $Z$ 在无穷远的插入。

事实上 $d\omega_w=\omega_{\delta w}$，由概率乘积求导和 $d\sum_xp_v(x)=0$ 直接得到。只需[四余链及其外微分的矩 (1)](../comparison/star.md#量词和结论)中无孔的两项，再用[共形微分的矩 (3)](group.md#表和检测)。$\operatorname{Ad}$ 的损失只为 $N$ 的固定幂。最后一行由 $J V_{D_\sigma}=\sigma^3 J$ 及 $\operatorname{Ad}_{D_\sigma^{-1}}P_i=\sigma^{-1}P_i$ 和四次配对得到。系数及其固定阶导数还满足[有限表的小帽近似与截断 (4)–(5)](../screening/boost.md#有限表的常数)，因为缩放后窗的各固定阶光滑范数至多增加 $N$ 的固定幂。需要时可对内部反号及空间手征作相应的有限平均。

下文称数值或系数为小量，指固定所需阶数下的 $O(Ce^{-cN})$，容许常数改变和预留降阶。所用的有界线性操作及余链微分只损失固定阶数。

## 相对四形式

令
$$
                \xi=D\wedge P_1\wedge P_2\wedge P_3 .
$$
称一份余链是相对的，若
$$
    V_k\gamma(\operatorname{Ad}_{k^{-1}}\cdot)=\gamma,\qquad
        \iota_Y\gamma=0\quad(k\in K,\ Y\in\mathfrak k).
$$
前式在全部输入上作同一次变换。等价地，群上的形式是右 $K$ 不变且在 $G\to G/K$ 的纤维方向为零，因而 $d$ 保持此条件。

有相对四形式 $\gamma$，支撑仍在 $B_{1/4}$，保留 (1) 两个上界以及小帽近似和截断性质，满足
$$
                 \boxed{\quad J(\gamma(\xi))
                         =J(\alpha(\xi))+O(e^{-cN}).\quad}           \tag{2}
$$
所作操作只有紧群平均、有限维线性映射和固定阶微分。

先按 $K$ 右平均。它与 $d$ 交换，且 $J$ 与 $\xi$ 各自转动不变，故 $J(\alpha(\xi))$ 不变。此后仍记平均结果为 $\alpha$。取任意 $\operatorname{Ad}_K$ 不变补空间 $\mathfrak l$，使 $\mathfrak g=\mathfrak k\oplus\mathfrak l$。将 $\mathfrak k$ 的方向称为垂直，其余称为水平。对右 $K$ 不变形式 $a$，按垂直输入数 $i$ 写成 $a_i$，先放垂直输入。$d$ 至多把这个数提高一。提高一的部分 $d_{\rm v}$ 在每个固定水平输入上就是 $K$ 的右不变形式的外微分。

说明末句。把每个水平输入沿一条纤维用右平移移过去，这些场仍然水平。在 $G/K$ 取局部截面，用 $\mathfrak l$ 所定的右 $K$ 不变水平分布作基本向量场提升。受限于该纤维，若固定截面点为起点，所得水平场为沿纤维的右平移。在计算提高一次的部分时，只用垂直微分与两垂直输入的括号。垂直场可沿邻近纤维续为右不变场，和水平提升的括号也是垂直场，对所求分量不贡献。故该部分正是纤维的外微分。因 $\mathfrak{so}(3)$ 上括号 $\Lambda^2\mathfrak k\to\mathfrak k$ 是同构，$d_{\rm v}$ 从垂直一次到二次为同构，从二次到三次为零。

取全群上的 Cartan 三形式
$$
           \kappa(X,Y,Z')=c\,\mathcal B(X,[Y,Z']) ,
$$
$\mathcal B$ 为 Killing 形式，$c$ 使它在 $\mathfrak k$ 上为约定的体积形式 $\nu$。因为 $\mathcal B$ 不变且括号满足 Jacobi 恒等式，$\kappa$ 是双不变闭三形式。$\mathcal B$ 在紧旋转子代数上负定，故所需 $c$ 存在。唯一地写 $\alpha_3=\nu\wedge\theta$，$\theta$ 是相对一形式。于是
$$
              b=\alpha-\kappa\wedge\theta
$$
最多含两枚垂直输入。由 $d_{\rm v} b_2=0$，$db$ 的垂直三次分量为零。而 $d(\kappa\wedge\theta)=-\kappa\wedge d\theta$，且 $d\theta$ 相对。故 $d\theta$ 为小量，$db$ 也为小量。

选只含一枚垂直输入的右 $K$ 不变三形式 $\eta$，使 $d_{\rm v}\eta=b_2$，用上述同构逐值取逆即可。该逆与右 $K$ 不变性相容，因为括号与转动交换。置 $a=b-d\eta$，则 $a$ 至多含一枚垂直输入。其外微分的垂直二次分量是 $d_{\rm v} a_1$，为小量，故 $a_1$ 自身为小量。取 $\gamma=a_0$ 就得相对四形式，$d\gamma$ 仍小，并有
$$
       \alpha=\gamma+\kappa\wedge\theta+d\eta+O(e^{-cN}).
$$
在 $\xi$ 上，$\kappa$ 的任意三个输入都含两枚平移，故为零。又由[李代数边界 (4)](../weakform/tetrahedron.md#读数和转移公式)有 $J(d\eta)(\xi)=0$。所有小量的 $J$ 读数仍小，因为物理支撑固定，可用有间隙的球面代表及 Hölder。由此得 (2)。

## 保球子群的四个分量

取 $H=SO_0(3,1)$ 是保持单位球的连通子群。按欧氏图上的速度 $P_i=e_i,\ K_i(x)=2x_i x-|x|^2e_i$，置
$$
       B_i=(P_i-K_i)/2,\qquad C_i=(P_i+K_i)/2,\qquad
       \mathfrak b=\operatorname{span}\{B_i\},\quad
       \mathfrak m=\operatorname{span}\{D,C_i\}.
$$
$\mathfrak h=\mathfrak k\oplus\mathfrak b$，且 $\mathfrak g=\mathfrak h\oplus\mathfrak m$ 为对称对。具体地，$\mathfrak h$ 是相对于单位球反演不变的方向，$\mathfrak m$ 是反号的方向。$[\mathfrak b,\mathfrak b]\subset\mathfrak k$，$[\mathfrak m,\mathfrak m]\subset\mathfrak h$，$[\mathfrak h,\mathfrak m]\subset\mathfrak m$，$\mathfrak m$ 是 $H$ 的标准四维模。这也可在 $\mathfrak{so}(4,1)$ 矩阵中按固定的正长度轴及其正交补分块核对。

对相对余链以 $(j,q)$ 表示先用 $j$ 枚 $\mathfrak b$ 输入再用 $q$ 枚 $\mathfrak m$ 输入。按次数增量分解
$$
             d=d_H+d_M+c,\qquad
          (1,0),\quad (0,1),\quad (-1,2) .
$$
第一项是 $H/K$ 相对微分，以原系数模张量 $\Lambda^q\mathfrak m^*$ 为系数。它包括对 $\mathfrak m$ 输入的括号。第二项为 $\mathfrak m$ 方向对原系数的导数交错和。最后一项只用两枚 $\mathfrak m$ 输入的括号投到 $\mathfrak b$，完全是有限维线性映射。各符号取自 $d$，不再给 $d_M$ 另加号。特别 $d_Hd_M+d_Md_H=0$，$d_M^2+d_H c+c d_H=0$。

记 $\gamma_j=\gamma_{j,4-j}$。$0\le j\le3$，已经没有 $j=4$。以 $r_j=(d\gamma)_{j,5-j}$，有
$$
   \begin{aligned}
     r_3&=d_H\gamma_2+d_M\gamma_3,\\
     r_2&=d_H\gamma_1+d_M\gamma_2+c\gamma_3,\\
     r_1&=d_H\gamma_0+d_M\gamma_1+c\gamma_2 .
   \end{aligned}                                                     \tag{3}
$$
先把 $\gamma$ 的普通期望减去也无影响，因为 $J$ 杀常数且 $V$ 保测。对任一相对三形式作 $d$ 后减去，(3) 的右侧保持不变。只要该三形式支在一只固定有限球内并在所需导数上有 $L^v,\ v>1$ 的有限矩，读数 $J(\gamma(\xi))$ 也不变。此处不需要这些矩随 $N$ 有一致上界。

## 球外点态的记号

本节给可用的点态换元，说明还需在哪一步使用原真场的近闭性。采用圆球坐标
$$
           q(x)=\frac{(1-|x|^2,\,2x)}{1+|x|^2},\qquad
           y=(y_0,y')\in S^3,\quad \rho(y)=-y_0>0 .
$$
这里把欧氏单位球选为北半球，和[另一种立体坐标](group.md#用单位四元数封口)相差固定倍率。记南极为 $p$。对支在开北半球的真场读数 $F$ 定义
$$
      U F(y)=\langle Z^{\rm round}(y) F\rangle,\qquad
      T F(y)=\rho(y)^3 U F(y),\qquad
                U F(p)=2^{-3} J(F).
                                                                    \tag{4}
$$
确实圆量纲因子是 $(2/(1+|x|^2))^{-3}$。所用 $Z$ 是标量初级，点态只在报告支撑外使用。可以把 (4) 逐系数作用于余链。

若 $F$ 支在 $B_{1/4}$，则每个固定阶 $l$ 有
$$
                     \|U F\|_{C^l(\overline{S^3_-})}
                                      \le C_{l,u}\|F\|_u,\quad u>1.
                                                                    \tag{5}
$$
证明是在与 $B_{1/4}$ 有固定间隙的球上取点态代表。对点位置的小变化，球面代表在二阶中可展开至任意固定阶，见[截能导数及有缓冲的球内嵌入](../stress/radial.md#两个任意径向态的分离配对)。各阶系数只用有限能带，因而有[全部固定矩](../oddgain/fixed.md)。小变化后的代表也有一致的任意固定矩，可先在更小的球取代表，再投到共同的球面芽。将二阶的高阶余项与这些固定矩插值，先把阶数取得充分大，便得 $u/(u-1)$ 阶下所需的任意固定阶展开。各点用同一余隙，可取有限张图。由 Hölder 得 (5)。对于只知支在北半球而无共同余隙的 $F$，此论证只给开南半球内紧集上的相应估计。

共形保测给
$$
    U(V_g F)(y)=\lambda_{g^{-1}}(y)^3 U F(g^{-1}y),\qquad
    T(V_h F)(y)=T F(h^{-1}y)\quad(h\in H).
                                                                    \tag{6}
$$
第一式在两端均有正隙的区域使用，长度用圆度量。第二式用了 $H$ 保持南半球双曲度量 $\rho^{-2}ds_{\rm round}^2$。因此在 $U$ 的记号上，真场导数 $X$ 转为 $-X\cdot\partial-\operatorname{div}_{\rm round}X$，在 $T$ 上对 $\mathfrak h$ 只需 $-X\cdot\partial$。在 $U$ 上即便是 $\mathfrak m$ 方向的微分，系数到赤道也仍光滑。

(5)–(6) **单独**不足以从 (3) 推出 (2) 的读数为零。可在反演坐标 $z=x/|x|^2$ 中采用欧氏三密度，取
$$
            a=D^*\wedge P_1^*\wedge P_2^*\wedge P_3^*
$$
为常值系数，星号指原李代数基的对偶。此例只作为球外点态系数。转回圆密度后它在闭南半球光滑，且 $\xi$ 上南极读数非零。它是相对的，球外的四余链微分严格为零。事实上在反演图中 $K_i$ 是平移方向，按 (6) 在常密度上为零。旋转保持该常密度与三枚平移的体积。检验五个输入时，只剩含至少一枚 $K_i$ 的情况，删除这枚后的微分项为零。括号 $[K_i,P_j]$ 只给转动或已重复的伸缩，$[K_i,D]$ 仍给特殊共形，其余项都保留一枚 $K_i$。因此全部为零。这个例子没有断言相应系数可提升到普通真场上的闭四形式。它说明后续至少要保留某些来自真场的约束。
