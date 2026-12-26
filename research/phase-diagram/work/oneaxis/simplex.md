# 配对颜色连续细分时的端点预测

**研究推导，待复核。** 将[互补半径的输运](../../../ising-to-o-n/work/infrared/radius.md)改成任意多块的单纯形。各块分配到的闭圈权和场端开路权可以独立选，而且都可以任意小。单腿改权下，沿嵌套细分逐次读出一条路的端点预测，所得鞅的总平方变差由实际端间传输控制。该控制还可保留一份不参与细分的权，或在留有一根实轴时给出带格边的版本。

## 分色和合并

原图为有限连通铁磁球面图，整数 $N\ge2$，边强为 $J_{ij}=J_{ji}\ge0$，无自环。场 $h_i=L_i+R_i$ 沿 $T$，$L,R\ge0$，支撑不交且各非空。以 $Y$ 为任一横轴，记
$$
      K_{ij}=\mu(Y_iY_j),\qquad m_i=\mu T_i=(Kh)_i,\qquad
      \Gamma=L^{\mathsf T}KR,\qquad
      \ell_i=\mathbf1_{\{L_i>0\}} .
$$

任取有限标号集，给每个标号 $a$ 分配两个数
$$
       d_a>0,\quad b_a>0,\qquad
             \sum_a d_a=N,\quad\sum_a b_a=1 .
$$
用[实配对图](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。给每个闭圈独立按 $d_a/N$ 分色，场腿间的每条开路独立按 $b_a$ 分色。给定这些资料，在各点独立取
$$
     (x_i^a)_a\sim\operatorname{Dirichlet}
                         ((d_a/2+n_i^a)_a),
$$
其中 $n_i^a$ 是该色在该点的配对数。对于非空标号集 $A$，把质量、维数、平方半径按集内求和记为 $b_A,d_A,x_i^A$。

给定一项分划的各块平方半径后，各块图独立。块 $A$ 的规则为

* 每个闭圈给 $d_A$，每个普通边副本给 $J_{ij}\sqrt{x_i^A x_j^A}$，每个场腿给 $\sqrt{b_A x_i^A}h_i$，重数取阶乘分母。
* 每点 $2k$ 枚半边或腿，每份配对给 $1/[2^k(d_A/2)_k]$，其中 $(s)_k$ 为升阶乘。

相对于各点 $\operatorname{Dirichlet}((d_A/2)_A)$ 的乘积先验，半径表密度正比于这些配分函数 $Z_A$ 的乘积。确实，把各边和场腿按颜色选标号的组合数消入相应阶乘分母。逐点积分 $\prod_A(x_i^A)^{n_i^A}$ 恰将各块配对分母换回原 $N$ 维分母，后验也是所述 Dirichlet 律。固定正实数 $d_A$，同点全体配对数除以分母至多按 $k$ 的固定多项式增长，圈权至多按总阶数指数增长，故各幂级数及固定阶导数绝对收敛。这里只用配对，并未引入非整数维球面概率。

## 一条标记路

在 $A$ 的图于 $i$ 添一枚测试腿，乘 $\sqrt{x_i^A/b_A}$。沿这枚腿的路到第一枚场腿。仅保留该场腿在左端的项，除以 $Z_A$，记为 $U_i^{A,L}$。同理定义 $U_i^{A,R}$，再置
$$
       U_i^A=U_i^{A,L}+U_i^{A,R},\quad
       a_i^A=U_i^{A,L}/U_i^A,\quad
       S(A)=\sum_i h_i\,\mathbb E[U_i^A a_i^A(1-a_i^A)].
$$
添腿也按同样的配对分母计算，场端开路完全由场腿系数计权。开单纯形内 $U_i^A>0$，$0\le a_i^A\le1$。块 $A$ 等于全部标号时 $U_i^A=m_i$，$U_i^{A,L}=(KL)_i$，因为标记的这一条路可赋横色。每个 $U_i^A$ 和 $a_i^A$ 只读整张 $x^A$。

若 $A\subset C$，在把 $C$ 合成一块而其余标号保留的资料 $\mathcal F_C$ 下，
$$
      \mathbb E[U_i^A\mid\mathcal F_C]=U_i^C,\qquad
      \mathbb E[U_i^A a_i^A\mid\mathcal F_C]=U_i^C a_i^C .
                                                                    \tag{1}
$$
证明与分色合并相同。标记路只按 $A$ 色计，其测试腿的 $1/\sqrt{b_A}$ 消掉另一端的 $\sqrt{b_A}$，故合并时无需 $b_A/b_C$ 因子。若两枚测试腿在不同块 $A,B$，则在合并全部标号后，它们各自通向一枚场腿。两测试腿互连的配对在 $T_iT_j-Y_iY_j$ 中相消，因此
$$
   \mathbb E[U_i^A U_j^B]=\mu(T_iT_j-Y_iY_j)=:M_{ij}
                   \quad(A\cap B=\varnothing).
                                                                    \tag{2}
$$
包括 $i=j$ 的情形。由[实场比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)有 $0\le M_{ij}\le m_i m_j$。

## 所有细分只付一次

由 (1) 的两项，直接展开平方可得
$$
 \boxed{\qquad
   \sum_i h_i\,\mathbb E[U_i^A|a_i^A-a_i^C|^2]
                 =S(C)-S(A),\qquad 0\le S(C)\le2\Gamma .
      \qquad}                                                       \tag{3}
$$
上界用 $a(1-a)\le1-a$ 于左场，$a(1-a)\le a$ 于右场，再把全部标号合并。对固定 $i$，以最细块 $U_i^A/m_i$ 改权，从最粗块到最细块逐次揭示，$a_i$ 沿该次序恰是左端事件的条件均值。

于是对任意嵌套链 $A_0\supset A_1\supset\cdots\supset A_p$，(3) 左侧对每次 $A=A_j,C=A_{j-1}$ 加总仍至多 $2\Gamma$。$p$ 与最小块维数均不进入上界。还可在每个 $i$ 的等式两端保留同一非负 $\mathcal F_{A_0}$ 可测乘子。特别地，对任何与 $A_0$ 不交的 $B$，
$$
 \sum_{l=1}^p\mathbb E\big[
       U_i^{A_l}U_j^B |a_i^{A_l}-a_i^{A_{l-1}}|^2\big]
      \le\mathbb E[U_i^{A_0}U_j^B a_i^{A_0}(1-a_i^{A_0})]
      \le M_{ij}/4.                                                  \tag{4}
$$

若 $h_i\ge w>0$，$N-d_{A_0}$ 为正整数，$b_{A_0}<1$，另有
$$
 \boxed{\quad
 \sum_{l=1}^p\sum_{ij}J_{ij}\mathbb E\big[
       U_i^{A_l}U_j^B |a_i^{A_l}-a_i^{A_{l-1}}|^2\big]
       \le\frac{2\max_i\sum_j J_{ij}}{w\sqrt{1-b_{A_0}}}\,\Gamma .
       \quad}                                                        \tag{5}
$$
事实上保留 $A_0$ 内全部细分，合并外部。由 (1)，$U_j^B$ 取条件均值就是外部块的 $U_j$。这块是整数维，所以其真实磁化除以 $\sqrt{1-b_{A_0}}$ 至多为 $1/\sqrt{1-b_{A_0}}$，一维时用 Ising。再用 (3) 得 (5)。

## 每个尺度的空间式

对任意两个不交非空块 $A,B$，有
$$
 \boxed{\begin{aligned}
    &\sum_{ij}J_{ij}\mathbb E\big[
      U_i^A U_j^B(a_i^A-a_j^A)^2\big]
        +\sum_i h_i\mathbb E\big[U_i^B(a_i^A-\ell_i)^2\big]=S(A),\\
    &\sum_{ij} J_{ij}(f_i-f_j)\mathbb E\big[
             U_i^A U_j^B(a_i^A-a_j^B)\big]=2\Gamma .
 \end{aligned}}                                                       \tag{6}
$$
第二行的实 $f$ 在两端分别为一、零。在整数维球面上证明[单点径向式 (2)](../../../ising-to-o-n/work/infrared/radius.md#逐坐标输运)时，只有添腿递推需要维数。这里配对分母之比直接给
$$
  2\partial_{x_i^A}\big[(x_i^A)^{d_A/2-1}Z_A U_i^{A,L}\big]
        =(x_i^A)^{d_A/2-1}Z_A
                     \left(L_i+\sum_j J_{ij} U_j^{A,L}\right).
$$
这个导数先把各平方半径当作独立正变量。对 $R$ 和总场 $h$ 同样成立。将 $A,B$ 的式子合并，沿保持 $x_i^A+x_i^B$ 不变的方向求导，边界项仍为零，因为 $U_i^A=O(x_i^A)$、$U_i^B=O(x_i^B)$ 在相应的零端成立。对第一个等式，按单点递推对 $A$ 的 $U_i^A(a_i^A)^2$ 求导，利用
$2a_i^A a_j^A-(a_i^A)^2=(a_j^A)^2-(a_i^A-a_j^A)^2$。乘另一侧 $U_i^B$ 及完整密度后积分求和，边项中的两个平方交换 $i,j$ 抵消，所余即首式。对第二个等式，在 $U_i^{A,L}U_i^{B,R}$ 的递推与 $U_i^{A,R}U_i^{B,L}$ 的递推上相减，乘 $f_i$ 后积分求和，端项用 (1) 即得。其余块可一直作为固定的条件资料。

因此在[显著传输样本](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)的中段，可按[小场构形](radial.md#有限延伸和齐次场)将两端方向均取作 $aX+bT$。先给定含 $T$ 且垂直 $X$ 的四轴以外的坐标，剩下四维模型的 $J$ 和 $h$ 吸收相应半径。用实际传输量的外层平均代替 $\Gamma$。由 (2)、(6) 及 Cauchy，若固定中心异常，在每一对分色块上均须有
$$
    \sum_{ij}J_{ij}\,\mathbb E[
          U_i^A U_j^B(a_i^A-a_i^B)^2]\ \gg\ \Gamma,
$$
这里 $\gg$ 表示两边之比趋于无穷。确切地，令
$\mathcal C(f)=\sum_{ij}J_{ij}M_{ij}(f_i-f_j)^2=o(\Gamma)$，左侧至少为
$(2\Gamma/\sqrt{\mathcal C(f)}-\sqrt{S(B)})_+^2$，条件图外也用同一 Cauchy。这个差比较的是两个**不交**块的预测。(3)–(5) 控制嵌套细分，不能直接把对不交块的下界累加到嵌套链上。
