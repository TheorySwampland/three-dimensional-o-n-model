# 双圆周分配上的一对伴随算子

研究推导，待复核。取[两块分量](reveal.md)的四轴版本，$N\ge4$。真实场 $h$ 沿 $(X+Z)/\sqrt2$，$H=h/\sqrt2$。固定四轴 $X,Y,Z,W$ 外的全部资料，令 $d_i$ 为各点剩余半径。第一圆周的平方半径是 $a_i=X_i^2+Y_i^2$，第二圆周的是 $b_i=d_i^2-a_i$。记
$$
   \lambda(da)=\mathrm{const}\cdot Z_X(a) Z_Z(b)\prod_i da_i ,
   \qquad x_i=\langle X_i\rangle_a,\quad y_i=\langle Z_i\rangle_b ,
   \qquad f=\sum_i x_i,\quad g=\sum_i y_i .
$$
两块各沿自身第一轴加场 $H$。两个配分不含球面分割的常数。规定 $\partial_i$ 是对 $a_i$ 微分，因此作用在第二块时多一个负号。

## 传输与反向

在半径和一个标记点的联合空间上写
$$
       \pi(F)=\int\sum_i x_i y_i F_i\,d\lambda ,
       \qquad k_i=H/x_i,\quad l_i=H/y_i .
$$
对光滑实表 $F$ 置
$$
 \begin{aligned}
       (S_X F)_i&= 2\partial_i F_i+
                   k_i F_i+\sum_j J_{ij}\frac{x_j}{x_i}(F_i-F_j),\\
       (S_Z F)_i&=-2\partial_i F_i+
                   l_i F_i+\sum_j J_{ij}\frac{y_j}{y_i}(F_i-F_j).
 \end{aligned}
$$
则
$$
                \boxed{\qquad
         \pi(F S_X G)=\pi(G S_Z F).
                     \qquad}                                     \tag{1}
$$
这一式在有限图上对闭矩形上的光滑表成立，无需在边界上对测试作限制。确实由[角路径的一步递推](bridge.md#两个方向上的总量)，
$$
   2\partial_i(Z_X x_i)=Z_X\Big(H+\sum_jJ_{ij}x_j\Big),\qquad
  -2\partial_i(Z_Z y_i)=Z_Z\Big(H+\sum_jJ_{ij}y_j\Big).             \tag{2}
$$
第一式只需把削弱后的平方半径当成积分变量，第二式用 $b_i$。在 (1) 左侧第一项分部，两个端点分别有 $x_i=0$ 或 $y_i=0$。用 (2) 去掉密度导数，剩余非对角项交换 $i,j$ 即得。例如
$$
   2\pi(F S_X F)=
      \pi((k+l)F^2)+
         \int\sum_{i<j}J_{ij}(x_i y_j+x_j y_i)(F_i-F_j)^2d\lambda.
                                                                    \tag{3}
$$
特别地，对实表 $\alpha$，$x_i(S_X\alpha)_i$ 和 $y_i(S_Z(1-\alpha))_i$ 中的 $\partial_i\alpha_i$ 在除回 $x_i,y_i$ 后相消。若要求
$(S_X\alpha)_i=(S_Z(1-\alpha))_i$，则 $\alpha$ 逐表唯一地最小化
$$
        H\sum_i\left[x_i(1-\alpha_i)^2+y_i\alpha_i^2\right]+
              \sum_{i<j}J_{ij}(x_i y_j+x_j y_i)(\alpha_i-\alpha_j)^2 .
$$
这是比较两份一阶作用的一种选择。它给 $0<\alpha_i<1$，尚未给出这两个一阶作用各自的符号。

## 条件磁化的导数

令
$$
    e_i=1-H\partial_H\log x_i,\qquad
    e'_i=1-H\partial_H\log y_i,\qquad
    q_i=2H\partial_i f,\qquad q'_i=-2H\partial_i g .
$$
每个场导数只在相应角模型中取。由[单点角响应](../disorder/average.md#角模型的局部导数)，$e,e'\in[0,1]$，且 $q,q'$ 非负。有
$$
 \boxed{\qquad
       S_X e=q,\qquad S_Z e'=q',\qquad
                     \pi(q e')=\pi(q'e).
        \qquad}                                                     \tag{4}
$$
确实，对 (2) 第一式除以 $Z_Xx_i$ 再取 $H\partial_H$，左侧成为 $q_i-2\partial_i e_i$，右侧为
$k_i e_i+\sum_jJ_{ij}x_j(e_i-e_j)/x_i$。第二式同理。有限图上 $x_i/a_i$ 和 $y_i/b_i$ 光滑且严格正，可直接由 (2) 的积分式及正场看出，故 (1) 适用于 $e,e'$。另一方面，(1) 和共同转动给
$$
 \begin{aligned}
    \pi(q)&=H\int\sum_i x_i e_i\,d\lambda
          =H^2\operatorname{Cov}_\lambda(f-g,f),\\
    \pi(q')&=H\int\sum_i y_i e'_i\,d\lambda
          =H^2\operatorname{Cov}_\lambda(g-f,g).
 \end{aligned}                                                       \tag{5}
$$
这里用 (1) 取常数一，以及 (2) 求和后的
$2\int\sum_i x_i y_i\partial_i F\,d\lambda=H\operatorname{Cov}_\lambda(f-g,F)$。

为了说明 (4) 的方向，在第一块从 $i$ 出发的[场腿路径](bridge.md#两个方向上的总量)上，每步以速率二连续减少所在点的 $a$，减下的长度同时归到第二块。设步初为 $a$，以 $v\in[0,a_i]$ 表示该点还余的平方长度，$a(v)$ 为新表。走到 $v$ 尚未跳出或终止的条件概率是
$$
             \frac{Z_X(a(v))x_i(a(v))}{Z_X(a)x_i(a)}.
$$
由 (2)，在此表终止与跳到 $j$ 的瞬时率分别是 $k_i,J_{ij}x_j/x_i$。对应的带终止生成元即为 $-S_X$。第二块反向操作是 $-S_Z$。$e_i$ 是到终止为止 $q$ 的时间积分的条件均值，见[放大角场时的余路](dilate.md#给定当前位置)，因为一步的积分正是该步 $\kappa$。同理 $e'_i$ 读另一方向。因此 (4) 的末式涉及两个**不同时刻**的读数。

## 同一时刻的费用

下式用 $\mathbb E$ 平均四轴外的资料，$M$ 是原齐次周期图磁化，$V$ 是体积。有
$$
 \boxed{\begin{aligned}
     \mathbb E\pi(q+q') &\le C V M^{16/5},\\
     \mathbb E\pi(\sqrt{q q'})&\le C V M^{10/3},\\
     \mathbb E\pi(q q')&\le C V M^4.
 \end{aligned}}                                                      \tag{6}
$$
记带半径的第一块二次、三次谐波为 $A_i,C_i$，第二块二次为 $B_i$。由[单点角配分导数](../disorder/average.md#微分后的路径传播)，
$$
                q_i\le C A_i/a_i^2,\qquad q'_i\le C B_i/b_i^2 .
$$
若把这些界代入 (6)，可在单点平均后去掉 $a_i,b_i$ 的分母。确实，固定其它点的长度，$x_i,A_i,y_i,B_i$ 的分子关于本点相应半径有非负幂级数，分别至少含 $a_i,a_i^2,b_i,b_i^2$。将该块半径改成一所得读数乘这些幂给出统一常数倍上界，下界在两块半径都离零时成立。理由同[一处的费用](reveal.md#一个阈值上的总通量)，这里先验改成四轴总半径和均匀分割。两处同时改成一只为分别给各角模型取参照。

用 $x_i A_i\le A_i^{4/5} C_i^{1/5}$ 以及 $x_i y_i\le(A_i B_i)^{1/4}$，
$$
 \begin{aligned}
    x_i y_i A_i&\le(y_i A_i)^{4/5}(y_i C_i)^{1/5},\\
    x_i y_i\sqrt{A_i B_i}
                &\le(x_i y_i)^{1/3}(A_i B_i)^{2/3}.
 \end{aligned}
$$
给定两块半径后的独立性和[两平面的同号荷](../center/turn.md#速度的四阶矩)表明，$x_i y_i,y_i A_i,y_i C_i,A_i B_i$ 的全平均分别至多为 $M^2,M^3,M^4,M^4$。依次使用 Hölder 即得前两式。第三式用 $x_i y_i\le1$ 即可。

由 (5) 和 (6)，两份非负费用在同一点同时大时比各自的总量上界有额外正幂。尚未把这一增益传到 (4) 的不同时刻或 (5) 里的实际交叉协方差上。
