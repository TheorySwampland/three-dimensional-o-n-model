# 两份无迹转动与一份横向协方差的散度

**研究推导，待复核。** 采用[磁极点输运表](variation.md)的四分量和记号。先给有限图恒等式，随后取三维最近邻、偶周期磁化率端点 $\beta_*$、W 和可积牛顿纪录的磁极点图列。在这个极限中，可以对依赖整份振幅的逐点 Lipschitz 选区比较两种概率。用到的导数界对所有点对统一，尚不包括斜率本身的不受控微分。

## 有限图

用列向量 $A_i=(X_i,Y_i)^{\mathsf T},B_i=(Z_i,W_i)^{\mathsf T}$，$M_A=A_f,M_B=B_f$，$U_A=|M_A|^2$，$U_B=|M_B|^2$。第一块写 $z_i=X_i+\mathrm iY_i$，$M=z_f$；第二块同样用撇号。给定 $r_i=|A_i|^2$ 后的均值记为帽。令
$$
 \begin{gathered}
   D^A_{ij}=\widehat{z_i z_j\bar M^2},\qquad
   \Pi^B_{ij}=\widehat{(B_i\wedge M_B)(B_j\wedge M_B)},\qquad
   W_{ij}=D^A_{ij}D^B_{ij},\\
   k_i=\widehat{X_iX_f},\qquad k'_i=\widehat{Z_iZ_f},\qquad
   m_i=k_i k'_i,\qquad d_i=\widehat{X_iX_f U_A},\qquad
   d'_i=\widehat{Z_iZ_f U_B},\\
   R_A=\widehat U_A,\quad R_B=\widehat U_B,\qquad
                      a_i=\widehat{X_iY_i X_fY_f}.
 \end{gathered}
$$
$D^A$ 为实，$0\le D^A_{ij}\le8 k_i k_j$，由[同号两腿](../spur/mixed.md#同号两腿的双线性型)及逐项配对比较。故 $0\le W_{ij}\le64 m_i m_j$。$\Pi^B\succeq0$ 且 $\Pi^B f=0$，不要求它逐项非负。

对任意依赖振幅表的光滑向量 $h_i=h_i(r)$，
$$
 \boxed{\begin{aligned}
       \mathbb E\sum_{ij} \frac18 W_{ij}\partial_j h_i
                &=\mathbb E\sum_i h_i(d_i k'_i-k_i d'_i),\\
       \mathbb E\sum_{ij} \frac14 D^A_{ij}\Pi^B_{ij}\partial_j h_i
                &=\mathbb E\sum_i h_i(R_B a_i-d_i k'_i/2).
 \end{aligned}}                                                     \tag{1}
$$
两个等式也可逐行使用。第一式取转动 $R_{ab}$，其作用是 $R_{ab} A_{i,c}=\delta_{ac} B_{i,b}$、$R_{ab} B_{i,d}=-\delta_{bd} A_{i,a}$。定义
$$
       T_A=2M_A M_A^{\mathsf T}-U_A I_2,\qquad
       T_B=2M_B M_B^{\mathsf T}-U_B I_2 .
$$
对 $(T_A)_{ac}(T_B)_{bd} A_{i,c} B_{i,d}h_i$ 作 $R_{ab}$ 分部并求和 $a,b,c,d$。打在当前位置的两项因无迹而消失。打在振幅上给
$$
    2\sum_j(A_i^{\mathsf T} T_A A_j)(B_i^{\mathsf T}T_B B_j)\partial_j h_i.
$$
两块分别取条件均值后即为 $2\sum_j W_{ij}\partial_j h_i$。打在系数上用
$$
   \sum_{ab} R_{ab}[(T_A)_{ac}(T_B)_{bd}]
                   =4(U_B-U_A)(M_A)_c(M_B)_d .
$$
确实 $\sum_a\partial_{(M_A)_a}(T_A)_{ac}=4(M_A)_c$，且 $T_B M_B=U_B M_B$，另一项同理。由 $\widehat{A_i\cdot M_A}=2k_i$、$\widehat{U_A(A_i\cdot M_A)}=2d_i$ 得第一式。

在[两张输运表](../plateau/rotate.md#一次旋转给两张表)的第二张中多乘 $U_B$。具体取
$$
                L^*_{ij}=\tfrac14 D^A_{ij}\widehat{Z_i Z_j U_B} .
$$
对 $X_i X_f Z_i Y_f U_B h_i$ 作 $Y$ 转向 $Z$ 的分部。由于 $\mathcal R U_B=-2Y_f Z_f$、$\widehat{X_iX_f Y_f^2}=d_i/4$，所得为
$$
        \mathbb E\sum_j L^*_{ij}\partial_j h_i
            =\mathbb E h_i(R_B a_i-k_i d'_i+d_i k'_i/2).
$$
再用
$$
   2\widehat{Z_i Z_j U_B}-D^B_{ij}=2\Pi^B_{ij},\qquad
           L^*_{ij}-W_{ij}/8=D^A_{ij}\Pi^B_{ij}/4
$$
减去第一式即得 (1) 第二式。

## 两份表的秩一极限

仍以 $\mathsf V_{ij}=w_i w_j V_{ij}$ 表加权，$\|\cdot\|_1$ 为全部位置绝对和。有
$$
 \boxed{\qquad
    \|\mathsf W-R_A^2 R_B^2\nu\otimes\nu\|_1\to0,\qquad
                \sum_{ij}w_iw_j D^A_{ij}|\Pi^B_{ij}|\to0 .
    \qquad}                                                        \tag{2}
$$
收敛可取任意固定有限阶平均范数。

确实按[角定向 (3)、(4)](variation.md#定向与一侧比较)的记号，
$$
                   b_2(t) b'_2(t)\,W_{ij}\le 4 K_{ij}(t).
$$
因为 $b_2(t)D^A_{ij}\le\widehat{\operatorname{Re} z_i z_j}_t\le2 G_{ij}(t)$，另一块相同。另一方面 $\|\mathsf W\|_1$ 是
$$
              \left(\sum_i w_i z_i z'_i\right)^2\bar M^2\bar M'^2
$$
的条件均值，故为 $R_A^2 R_B^2+o(1)$。按所引页先取图列极限、再送 $t\to\infty$，上界表按总变差恰逼近所需乘积，得第一式。

由点积余弦的 Ginibre，$L^*_{ij}\ge R_B L_{ij}$。后者的加权表已由[总变差 (1)](variation.md#结论)逼近 $R_A^2 R_B^2\nu\otimes\nu/8$。前者总量是
$$
    2 X_f Y_f U_B \left(\sum_i w_i X_i Z_i\right)
                            \left(\sum_j w_j Y_j Z_j\right)
$$
的条件均值。用[整表 (2)](variation.md#结论)，再取角平均，得 $R_A^2 R_B^2/8+o(1)$。于是 $\|\mathsf L^*-R_B\mathsf L\|_1\to0$，结合 $L^*-W/8$ 的精确式得 (2)。在使用带场上界时先限制 $R_A,R_B$ 于固定正紧区间，最后由真实总量的高矩去掉限制。

还要用
$$
                 \sum_i w_i |d_i-R_A k_i| k'_i\to0 .                \tag{3}
$$
确实 $d_i\ge R_A k_i$ 仍是点积余弦的 Ginibre，而 $\sum_i w_i d_i k'_i$ 为 $U_A X_f Z_f\sum_i w_i X_i Z_i$ 的条件均值，故等于 $R_A^2 R_B/4+o(1)$。减去 $R_A\sum_i w_i m_i$ 即可。

## 逐位置选择不同的 Lipschitz 读数

若 $s_i(r)$ 是任意允许随图改变的一批函数，满足
$$
              |s_i|\le1,\qquad |\partial_j s_i|\le C w_j
                              \quad\text{对所有 }i,j ,
$$
则对任意连续且至多多项式增长的 $g$，
$$
       \boxed{\quad
       \mathbb E\big[g(R_A,R_B)
               \sum_i s_i(r)(\nu_A(i)-\nu(i))\big]\to0 .
          \quad}                                                    \tag{4}
$$
误差对这些选择一致。$\nu_B$ 代 $\nu_A$ 亦成立。

先用 (1) 第二式取 $h_i=w_i s_i$。左边由 (2) 趋零。右边由 (3) 和两种概率的归一常数等于
$$
              \frac18\mathbb E[ R_A^2 R_B
                                (\nu_A(s)-\nu(s))]+o(1) .
$$
这就得到 $g(u,v)=u^2 v$ 的结论。再将 $s_i$ 乘以 $\phi(2F_*,-2G_*)$，其中 $\phi$ 光滑紧支，$F_*,G_*$ 用[磁极点的 Lipschitz 逼近](../plateau/lipschitz.md#秩一增边后)。乘积仍有同类导数界，而 $2 F_*, -2 G_*$ 分别逼近 $R_A,R_B$。因此 (4) 先对 $g(u,v)=u^2 v\phi(u,v)$ 成立。由两份径向量的高矩和极限在正象限内部，普通截断逼近即可。只给出各坐标 Lipschitz 常数时，可先截坐标将函数延拓到全空间，再光滑逼近，结论不变。

若 $s_i=\partial_i F_*/w_i$，(4) 所需的是 $|\partial_i\partial_j F_*|\lesssim w_iw_j$。目前 Lipschitz 逼近只控制一阶和较弱的[多仿导数](../plateau/lipschitz.md#还可令每个坐标至多一次)，故这里没有把 (4) 用于这批斜率。
