# 用分组实根估计中心化二次谐波的各阶矩

**研究推导，待复核。** 在有真实场的球面图上，单点同号二荷的中心化可以让每个标号都付一次与其它标号的相关。与[未中心化的置换圈](../center/cycle.md#块内的置换圈)相比，下文的块矩估计把不随块长下降的 $M^2$ 改为 $M/\sqrt R$。这里只使用任意两组变量合并后的二元行列式。

## 标号及结论

采用[强平面上的同号与异号荷](../center/product.md#二元行列式)。有限图，$X,W$ 是两根强轴，非负实场沿 $X$，允许与强平面正交的任意实场、负半定单点二次势和受强轴支配的耦合。记
$$
      z_i=X_i+\mathrm i W_i,\qquad m_i=\mu X_i,\quad
       A_i=\mu z_i^2,\quad K_{ij}=\mu W_iW_j .
$$
令 $F_i=X_i^2-W_i^2$。对每个非负权 $b$，$\sum b_i=1$，设
$$
           M=\max_{i:b_i>0}m_i,\qquad
           k=\left(\sum_{ij}b_i b_j K_{ij}^2\right)^{1/2}.
$$
则对每个固定整数 $l\ge1$，
$$
    \boxed{\quad
      \left\|\sum_i b_i(F_i-A_i)\right\|_{2l}
             +\left\|\sum_i b_i X_i W_i\right\|_{2l}
                \le C_l(M\sqrt{k}+k).
           \quad}                                                   \tag{1}
$$
例如在[易平面图](../center/sequence.md)的三维偶周期立方体中，$b$ 是边长在 $R$ 至 $3R$ 之间的长方块上均匀权，按[横核逐项平方的低频估计](../center/sensitive.md#低频)，先固定 $R$ 和正场再送体积至无穷，有 $k\le C/R+o_V(1)$。因此 $F$ 的块平均减去其真实均值后，固定阶范数至多 $C_l(M/\sqrt R+1/R)+o_V(1)$。条件期望的块平均同样成立。

## 两组并根

考虑带编号的有限实矩表 $\mathcal E$，只需各不重复标签的乘积值，$\mathcal E 1=1$，$\mathcal E V_a=0$，且
$$
           \mathcal E\prod_a (x_a+V_a)
$$
是实稳定多项式。这里 $V_a$ 可为复读数，实矩指所用的每个乘积经 $\mathcal E$ 后是实数。设 $c_{ab}=-\mathcal E V_a V_b$，不同标号时由二元实稳定性有 $c_{ab}\ge0$。对实位移 $d_a$ 和正权 $s_a$，在任一标号子集 $J$ 记
$$
            P_J(t)=\mathcal E\prod_{a\in J}(t+d_a+s_a V_a).
$$
它是首一实根多项式，由变量偏导、正倍缩放和实平移得到。若 $J$ 分为两组 $I,H$，则 $P_J$ 的根与 $P_I,P_H$ 的全部根按大小排序后，逐个相差至多
$$
                       \left(\sum_{a\in I,b\in H}
                                           s_a s_b c_{ab}\right)^{1/2}.         \tag{2}
$$

为证 (2)，让两组分别用 $x,y$ 代替 $t$，所得实稳定式顶次项 $x^{|I|}y^{|H|}$。由 [Borcea–Brändén 定理 1.13](https://arxiv.org/pdf/math/0606360#page=7)，它等于 $\pm\det(xA+yB+C)$，其中 $A,B$ 为实半正定矩阵，$C$ 实对称。可先在 $A+B$ 核的正交补上化简，写成
$$
       \det\begin{pmatrix}xI+D&T\\T^{\mathsf T}&yI+E\end{pmatrix}.
$$
说明化简时的次数。先在 $\ker(A+B)$ 上对 $C$ 的压缩作正交对角化，以 Schur 补消去非零块。在所余零块与 $(\ker(A+B))^\perp$ 之间的耦合必为满列秩，否则原行列式恒零。将这个耦合的像取作一组坐标，沿零块的行、列展开，只留下其像的正交补上的压缩行列式乘常数。此时 $A+B$ 正定，合同归一为单位阵，故矩阵阶数由 $x=y$ 的次数给出为 $|I|+|H|$。由顶次项知 $A$ 的本征值全为零或一，$A,B$ 为互补正交投影，常数为一。

分别取 $y^{|H|},x^{|I|}$ 的系数得 $P_I(x),P_H(y)$，故相应的对角块多项式就是这两个式子。取 $x^{|I|-1}y^{|H|-1}$，与 $P_I(x)P_H(y)$ 的相应系数相减，得到 $-\|T\|_{\rm HS}^2=-\sum_{a\in I,b\in H}s_a s_b c_{ab}$。去掉非对角块最多使每个有序特征值移动 $\|T\|_{\rm op}$，由极小极大原理即得 (2)。

## 每个中心提供一个零根

把标号分成 $n\ge2$ 个中心 $I$，每中心为单枚 $a$ 或两枚 $a,b$。不同标号允许同点。置
$$
    U_I=\begin{cases}
                V_a,& I=\{a\},\\
                V_a V_b+c_{ab},& I=\{a,b\},
          \end{cases}
    \qquad
    v_I=\max_{a\in I,b\notin I}\sqrt{c_{ab}} .
$$
有
$$
    \boxed{\qquad
       \left|\mathcal E\prod_I U_I\right|
           \le C_n\prod_I v_I\!
                     \prod_{I=\{a,b\}}(v_I+\sqrt{c_{ab}}) .
          \qquad}                                                  \tag{3}
$$
将 $v_I$ 先增加同一小正数。对每个双枚中心采用
$$
       U_I=(V_a+\sqrt{c_{ab}})(V_b+\sqrt{c_{ab}})
                                 -\sqrt{c_{ab}}(V_a+V_b).
$$
展开后，一次项保留一个单枚中心及系数 $-\sqrt{c_{ab}}$，该中心未使用的标号删掉。把每个保留的线性因子同除以对应的 $v_I$，在每个所得因子上加同一变量 $t$。此时 $s_a=1/v_I$，跨中心的 $s_a s_b c_{ab}\le1$。把这些中心逐个分开，每步用 (2)，两组根合并排序不扩大按序的最大差，故最后各根与完全分开时的相应根相差至多 $C_n$。

单枚中心单独给 $t$，未拆的双枚中心单独给
$t(t+2\sqrt{c_{ab}}/v_I)$。所以在零点取值时每个中心至少有一根只付 $C_n$，若还剩一根则至多付 $C_n+2\sqrt{c_{ab}}/v_I$。还原所有 $v_I$ 与一次项的系数，最后送所增加的小正数至零，即证 (3)。全程只需对两组使用行列式表示，不需要所有标号共用一个矩阵。

## 用于格点

正腿取 $V_a=z_i-m_i$，负腿取 $V_a=-(\bar z_i-m_i)$。由[实稳定荷源的截断](repeat.md#有限图的标签)先取 $\mu\prod_a(1+t_a\sigma_a Z_a)$，其中 $\sigma_a$ 为正负号，$Z_a$ 分别为 $z_i,\bar z_i$。改成 $\mu\prod_a(x_a+\sigma_a Z_a)$ 仍实稳定，因为全部倒数变量落在开下半平面。再平移 $x_a$ 减去各均值，得到 (2) 的输入。不同点或不同编号两枚之间有 $0\le c_{ab}\le2 K_{ij}$，由[两符号的核](../center/product.md#读取四阶项)之和为 $2K_{ij}$。同点同号时更有 $c_{ab}=m_i^2-A_i\le m_i^2$。

取 $n=2l$ 个位置 $i_1,\ldots,i_n$，每处各选 $z_{i_a}^2-A_{i_a}$ 或 $\bar z_{i_a}^2-A_{i_a}$。每个因子是 (3) 中同点同号的双枚中心，加上 $2\sigma_a m_{i_a} V_a$。故乘积期望的绝对值至多
$$
             C_n\prod_{a=1}^n(\sqrt{k_a}\, M+k_a),
       \qquad k_a=\max_{b\ne a}K_{i_a i_b}.
$$

上述最大值的直接求和会遇到同一个标号收到过多入边的问题。保留 (3) 的证明而改选用于归一的数即可解决。具体地，对任意正数 $u_a$ 满足
$$
            u_a u_b\ge K_{i_a i_b}\quad(a\ne b)
$$
时，可用 $\sqrt2 u_a$ 替换该中心的 $v_I$，因为跨中心的归一化协方差仍至多为一。所求乘积的期望绝对值从而至多为 $C_n\inf\prod_a u_a(M+u_a)$。

先把所有核和 $M$ 都增加同一个小正数。在下确界中将 $M+u_a$ 换为 $\max(M,u_a)$，至多损失 $2^n$。取对数，以 $x_a=\log u_a$ 为未知量，所得线性规划的目标为
$$
           \sum_a\max(x_a+\log M,2x_a),\qquad
           x_a+x_b\ge\log K_{i_a i_b}\quad(a<b).
$$
其对偶为在以下多面体上最大化
$$
       \sum_{a<b}y_{ab}\log K_{i_a i_b}
               +\sum_a (2-d_a)\log M,\qquad
       y_{ab}=y_{ba}\ge0,\qquad
            1\le d_a=\sum_{b\ne a}y_{ab}\le2.
$$
事实上将最大值写成一个同时不小于这两项的变量，两个下界的乘子之和为一，第二个乘子正是 $d_a-1$。两侧都可行，故由线性规划强对偶，指数还原后可把对偶最大值换成对这个固定多面体的有限个顶点求和作上界。

令各个 $i_a$ 按 $b$ 独立求和。对任一顶点有
$$
   \mathbb E_b\prod_{a<b} K_{i_a i_b}^{y_{ab}}\le k^{\sum_{a<b}y_{ab}}.
$$
逐个积分标号，用 Hölder 指数 $2/y_{ab}$ 处理该标号上的所有正权边，其倒数和至多一，余量由常数一补足。每条边在两端各作一次平方平均，正好给上式。乘上 $M^{2n-2\sum y_{ab}}$，因 $n/2\le\sum y_{ab}\le n$，每项至多为 $(M\sqrt k+k)^n$。送增加的小正数至零，实部和虚部分别展开，便得 (1)。
