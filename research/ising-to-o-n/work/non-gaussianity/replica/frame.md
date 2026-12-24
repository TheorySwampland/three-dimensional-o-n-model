# 两份自旋的夹角与正交二标架

**研究推导，待复核。** 这里给出任意固定有限 $N\ge3$ 的另一项检验。条件化只保留两份独立自旋在各点的内积。所需符号在树上成立，在二维内部颜色时对任意图成立，另有任意图的高斯半径版本。固定长度在含圈图上的符号仍然是问题。这个检验不进入[两种二访的无条件下界](chain.md)。

## 任意图上的恒等式

取有限零场铁磁球面图，单位球面先验，边权 $J_{ij}$。撇号表示独立副本，$X=\sqrt2\,s^1,\ Z=\sqrt2\,s^2$。取非负窗 $f$，记 $M=\sqrt2\sum_i f_i s_i$ 为向量，$M_1=X_f$。令
$$
 \begin{gathered}
      \delta=(\mathbb E M_1^2)^2-\mathbb E M_1^4/3,\qquad
      I_i=\mathbb E X_i Z_i M_1 M_2,\qquad
      t_i=s_i\cdot s_i',\\
      L=\tfrac12(M_1^2-{M'_1}^2)({M'_2}^2-M_2^2),
      \qquad L_0=\mathbb E[L\mid (t_i)_i].
 \end{gathered}
$$
则
$$
     \boxed{\qquad \mathbb E L_0=\delta,\qquad
        -\mathbb E[L_0(t_i^2-1/N)]=I_i^2/N .\qquad}                  \tag{1}
$$
第一式用内部旋转。第二式中同一副本的读数与 $t_i^2-1/N$ 相乘后先积分另一份即为零。对交叉项，内部旋转和 $|s_i|=1$ 给
$$
   \mathbb E[M_a^2 s_i s_i^{\mathsf T}]
       =(\mathbb E M_a^2)I/N+I_i(e_a e_a^{\mathsf T}-I/N).
$$
展开 $\mathbb E[M_1^2{M'_2}^2 t_i^2]$ 为两个矩阵的内积即得。

给定 $t$，写
$$
   s_i+s_i'=\sqrt{2(1+t_i)}\,u_i,\qquad
   s_i-s_i'=\sqrt{2(1-t_i)}\,v_i .
$$
$(u_i,v_i)$ 是正交单位二标架，条件先验为各点独立的 Haar 概率。给定 $t$ 的作用为
$$
   \sum_{i<j}(\alpha_{ij} u_i\cdot u_j+\gamma_{ij} v_i\cdot v_j),
   \qquad
   \alpha_{ij}=J_{ij}\sqrt{(1+t_i)(1+t_j)},\quad
   \gamma_{ij}=J_{ij}\sqrt{(1-t_i)(1-t_j)} .
$$
边界 $t_i=\pm1$ 可用连续极限。用 $U=(M+M')/\sqrt2,\ V=(M-M')/\sqrt2$，它们分别为 $u,v$ 的非负线性组合。于是
$$
     L_0=-2\mathbb E[U_1 U_2 V_1 V_2\mid t].
$$
所以足够的有限图符号为
$$
       \mathbb E[(U\cdot V)^2\mid t]\le
                         \frac1N\mathbb E[|U|^2|V|^2\mid t].          \tag{2}
$$
确实两边之差等于 $(N-1)(N+2)\mathbb E[U_1 U_2 V_1 V_2\mid t]$，由四指标旋转不变性。只须在原模型的两列权与耦合上有 (2)，下文的特殊情形允许两列任意非负耦合与非负窗。

## 在三维的意义

取[角访问](visit.md)的周期磁化率端点 $\beta_*$、二荷纪录、归一磁窗和内盒 $D$。允许每个有限周期图上只给定 $D$ 内 $t_i$，或者甚至只给定
$$
                       H=\sum_{i\in D}(t_i^2-1/N).
$$
把所得条件均值继续记为 $L_0$。令 $\varepsilon_R$ 是其负部一阶矩的周期上极限。则
$$
    \boxed{\qquad
               \delta+2\varepsilon_R\gtrsim
                        \frac{R^{3/2} b_R^2}{\sqrt{\log(2R)}} .
           \qquad}                                                   \tag{3}
$$
这里 $\delta$ 已取无限体积极限。若 (2) 成立，则 $\varepsilon_R=0$。这将把[无序对的单次重叠](../discovery/gap.md)推广至任意分量。

证明时先固定 $R$，取充分大周期图。由[两份重叠矩 (1)](../discovery/overlap.md#两份配对)的二荷平方差版本，$2\le k\le R^{1/2000}$ 时 $\|H\|_k\lesssim\sqrt k R^{3/2}$。确实
$$
   t_i^2-\frac1N
     =\sum_{a\ne b} s_i^a s_i^b {s'_i}^a {s'_i}^b
        +\frac1N\sum_{a<b}
              ((s_i^a)^2-(s_i^b)^2)(({s'_i}^a)^2-({s'_i}^b)^2).
$$
非对角项也可转四十五度写成平方差。固定 $R$ 的有界物理矩可以用全格极限上界的常数倍。由 (1)、条件 Jensen 和磁八阶界，
$$
      N^{-1}\sum_{i\in D}I_i^2
       \le \|L_0\|_1^{1-2/k}\|L_0\|_2^{2/k}\|H\|_k
       \lesssim \|L_0\|_1^{1-2/k}\sqrt k\,R^{3/2}.
$$
取周期极限及 $k\asymp\log(2R)$。左侧至少为常数乘 $R^3 b_R^2$，因 $I_i\gtrsim b_R$。纪录保证 $b_R$ 不小于一个固定负幂，故升至 $1/(1-2/k)$ 次只多付常数。右边的 $\|L_0\|_1=\mathbb E L_0+2\mathbb E(L_0)_-$，即得 (3)。

## 树上的符号

对有限森林，任意非负的两列边强，有更强的逐项式
$$
             \mathbb E[u_a^1 u_b^2 v_c^1 v_d^2]\le0                  \tag{4}
$$
若四点不在一个分量，单独反转其中一个分量的一列，或对该分量的两个同列标签用内部旋转，四点矩为零。以下只看同一棵树。点位允许重合。记 $a$ 到 $b$ 与 $c$ 到 $d$ 为两条定向路。

从任意根出发，每条边的转移核为
$$
   \frac1{\mathcal Z_{\alpha,\gamma}}
       e^{\alpha u\cdot u'+\gamma v\cdot v'}\,d\nu(u',v')
$$
其中 $\nu$ 为 Haar 标架律。归一化与父标架无关。故可逐枝积分，单腿 $u'$ 传到父点为非负数乘 $u$，$v'$ 同理。这里只需分别在 $u,v$ 方向反射使相应的点积从负变正。

**不相交的两条唯一路。** 令 $T_u=uu^{\mathsf T}-I/N$，$T_v$ 同理。转移将 $T_{u'}$ 映为 $a T_u-b T_v$，将 $T_{v'}$ 映为 $-c T_u+d T_v$，其中 $a,b,c,d\ge0$。为此给定 $u'$ 后积分 $v'$，所得 $u'$ 密度正比于
$$
          e^{\alpha x}\,\psi_{N-1}(\gamma\sqrt{1-y^2}),
                \qquad x=u\cdot u',\qquad y=v\cdot u' ,
$$
这里 $\psi_m$ 是 $m$ 维单位球面任一坐标的矩母函数，在正半轴递增。令 $z$ 为垂直于 $u,v$ 的一个坐标。算平方均值时首项可换成 $\cosh(\alpha x)$，比对调 $x,z$ 和对调 $y,z$ 前后的积分给 $\mathbb E x^2\ge\mathbb E z^2\ge\mathbb E y^2$。这正是上述两系数的符号，另一列对称。两腿各自先传到其路径距离另一条路最近的点，得到 $T_u$ 与 $T_v$ 的 $12$ 分量。沿中间唯一路继续传递，$T_u$ 始终是非负倍 $T_u$ 减非负倍 $T_v$。最后在 Haar 标架上 $\mathbb E T_u^{12}T_v^{12}\le0$，由给定 $u$ 时 $\mathbb E[T_v\mid u]=-T_u/(N-1)$，故 (4) 成立。

**两路公共一段。** 四臂各自传到这段的端点后，两端都是 $u_i v_j$ 型的读数，此处 $i,j$ 是内部颜色。把无迹矩阵 $u v^{\mathsf T}$ 分成对称部与反对称部。沿一条边，分别乘标量 $\lambda_+,\lambda_-$，并有
$$
                       0\le\lambda_+\le\lambda_- .
$$
确实 $\mathbb E[u'{v'}^{\mathsf T}\mid u,v]=A u v^{\mathsf T}+B v u^{\mathsf T}$，由反射 $u$ 或 $v$ 及其正交补即知。两标量为 $A+B,A-B$，都非负，因转移核对两份标架正定，展开指数即是张量幂的正和。又给定 $u'$ 后，
$\mathbb E[v'\mid u',u,v]=c(y)(v-yu')$，其中 $c(y)$ 偶且非负，故 $B=-\mathbb E[c(y)xy^2]\le0$。这给出所需次序。

令 $p_\pm$ 为沿公共段的特征值乘积，空段取一。若两路方向相同，一端是 $u_1 v_1$，另一端为 $u_2 v_2$，结果为 $p_+\mathbb E[u_1v_1u_2v_2]\le0$。若方向相反，传递 $u_2 v_1$ 得
$$
     \frac{p_++p_-}{2}\,u_2 v_1+
     \frac{p_+-p_-}{2}\,u_1 v_2.
$$
再乘 $u_1v_2$ 积分，两项仍都非正。公共段只有一个点时也成立。这样证明了全部端点排列下的 (4)，求和便给 (2)。

**两个内部颜色。** $N=2$ 时不需图为树。令 $u_i=e^{\mathrm i\theta_i}$，$v_i=\mathrm i\epsilon_i u_i$，$\epsilon_i=\pm1$。对 $\mathbb E[u_a u_b\bar v_c\bar v_d]$ 使用复数记号。去掉显式负号后展开边指数，每条 $v$ 边多出 $\epsilon_i\epsilon_j$，角度因子都是余弦的幂。符号平均后只余偶次，角 Fourier 系数非负。故复数矩非正，求和后取实部即得 (2)。这段不主张 (4) 的逐排列加强。

## 高斯半径和正交约束

另有任意图维数下的软长度结果。令 $A,B$ 为任意实对称正定矩阵。取两列 $N$ 维高斯场 $x_i,y_i$，按格点排列，每色的精度分别为 $A,B$，两列独立。乘非负权
$$
         \prod_i \exp[-(x_i\cdot y_i)^2/(2\eta)]
                    \qquad(\eta>0)
$$
再归一化。对任意实窗 $a,b$，取 $U=\sum a_i x_i,\ V=\sum b_i y_i$，有
$$
                   \boxed{\qquad
                    \mathbb E U_1 U_2 V_1 V_2\le0 .
                   \qquad}                                         \tag{5}
$$
同一结论也适用于 $\eta\downarrow0$ 的逐点正交约束，不要求两列边相同。

确实用实 Fourier 变量 $q$ 展开每个高斯权，$T=\operatorname{diag}(q)$。给定 Fourier 变量，每色高斯积分的精度为
$$
     \begin{pmatrix} A & -\mathrm i T\\ -\mathrm i T & B\end{pmatrix},
$$
行列式为正数 $\det(A)\det(B+TA^{-1}T)$，逆矩阵右上块为 $\mathrm i A^{-1}T(B+TA^{-1}T)^{-1}$。例如先积分第一列再积分第二列即可，不用选复行列式的分支。于是 (5) 左边是
$$
        -[a^{\mathsf T} A^{-1}T(B+TA^{-1}T)^{-1}b]^2
$$
按密度正比于 $e^{-\eta |q|^2/2}[\det(A)\det(B+TA^{-1}T)]^{-N/2}$ 的平均。原积分和 Fourier 高斯均绝对可积。送 $\eta\downarrow0$ 时，可在原变量逐点用 $y_i$ 沿 $x_i$ 的一维坐标作高斯近似单位，剩下垂直坐标。只多出 $\prod |x_i|^{-1}$，与任意多项式乘可积的高斯上界一起在 $N\ge2$ 可积。因而极限就是给各点长度 $r_i,s_i>0$ 配上先验 $r_i^{N-2}s_i^{N-2}\,dr_i\,ds_i$ 和 Haar 二标架，再乘两列原高斯作用。

这项计算允许对原图的总半径作一族正权平均。例如 $A,B$ 只在对角有差别时，极限中可把两列之和与差换回相同长度的两份自旋，对角差提供内积耦合。不能直接从这个平均的不等号推回每个总半径，也未由此得到含圈球面图上的 (2)。尤应留意[分配和差边后可能出现的负项](../../dimer-hit/turn.md)，只按每边使用哪一列分类并逐项求符号还须额外论证。
