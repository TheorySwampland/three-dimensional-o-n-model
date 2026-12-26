# 分块开路的共同方向与单点连续剂量

**研究推导，待复核。** 将[一个共同方向](star.md)中的对角部分换成任意分块完全正阵。这里完全正指存在逐项非负的实阵 $B$ 使 $C=BB^\top$，可以奇异。各物理点允许有任意多个重复槽。代价是只在块间的一份共同方向上改开路，不能把多个重叠方向逐个削弱后直接迭代。

## 矩阵结论

取整数 $N\ge2$，$\alpha=N/2$。沿用[保留真空的路径和 (1)](../onset/slot.md#两种开路权)。取 $C=\bigoplus_j C_j$ 完全正，$u$ 逐项非负，$v$ 在每个块 $j$ 上等于 $w_j u$，$0\le w_j\le1$。置
$$
           G=C+uu^\top,\qquad F=C+vv^\top,\qquad G_{ii}>0 .
$$
定义 $H(F),H(G)$ 时都用 $G$ 的真空圈。则
$$
 \boxed{\quad
     H(F)(I+vv^\top H(F))^{-1}
       \succeq H(G)(I+uu^\top H(G))^{-1} \succeq0 .
       \quad}                                                       \tag{1}
$$
特别可令所有比例相等。不失一般性设 $C$ 正定、$u$ 严格正。否则先将各块加上小的正对角阵，再把 $u$ 同时移入正象限，最后取连续极限。路径和各项非负，分母 $P(I)$ 至少有全不动点项为正。

## 固定真空后的秩一更新

记 $D=\operatorname{diag}z$，$[I]$ 指取 $\prod_{i\in I}z_i$ 的系数。使用形式幂级数
$$
 R_M=D(I-MD)^{-1},\quad R=R_C,\quad
 [A]_G=[I]\det(I-GD)^{-\alpha}A,\qquad P=[1]_G=P(I).
$$
按[高斯槽的展开](../onset/slot.md#一套高斯槽同时读两份二点)，$H(M)=[R_M]_G/P$。令
$$
          \Phi_v(b)=\left[\frac{e^{b^\top R v}}{1-v^\top Rv}\right]_G .
$$
用 $R_F=R+Rvv^\top R/(1-v^\top Rv)$ 逐项比较，在 $b=0$ 有
$$
  \Phi_v=P(1+v^\top H(F)v),\quad
  \nabla\Phi_v=P H(F)v,\quad
  \nabla^2\Phi_v=P(H(F)-H(C)).
$$
因此
$$
   H(F)(I+vv^\top H(F))^{-1}
           =H(C)+\frac{\Phi_v(0)}P\,\nabla^2\log\Phi_v(0).           \tag{2}
$$
同理 $v=u$ 时为 (1) 中项。该项半正定可直接看出。令 $X_i$ 为 $N$ 维高斯向量，每色协方差 $G/2$，不同色独立。写 $Z_i=X_i^1+\mathrm iX_i^2$，$q_i=|X_i|^2$。在 $\mathbb E\prod_i((Z_i+a_i)(\bar Z_i+b_i)+q_i-|Z_i|^2)$ 取 $a_i b_l$ 系数，得 $P H(G)_{il}$。这是相反荷两端沿同一配对路相接，其余均为真空圈。故 $P H(G)$ 是以 $\prod_i q_i$ 加权的 $Z_i/q_i$ 的 Gram 矩阵，再加对角 $\mathbb E[(1-|Z_i|^2/q_i)\prod_{k\ne i}q_k]\ge0$。

设 $X,Y$ 是独立的率一 Gamma 变量，形状各为 $\alpha,1$。令 $u_j,b_j$ 表在块 $j$ 的限制，定义
$$
 M_j(a)=[I_j]\,\det(I-C_jD_j)^{-\alpha}
                       e^{a^\top R_{C_j} u_j}.
$$
由 $\det(I-GD)=\det(I-CD)(1-u^\top R u)$，
$$
       \Phi_v(b)=\mathbb E_{X,Y}\prod_j
                   M_j\big((X+w_j^2Y)u_j+w_j b_j\big).             \tag{3}
$$
这里取有限次数即可，无需收敛半径的一致性。

## 每块只需一条有号方向

$M_j(a)$ 正是将上面的平面荷平移多项式改用 $C_j/2$ 为协方差、负荷平移取 $u_j$、正荷取 $a$ 得到的多项式。可先对 $q_i$ 和平移后的平方作指数生成，再完成平方，即得所写的取系数式。由[起点的切线中所用的波算子论证](../onset/slot.md#起点的切线)，它是非负系数实稳定多项式。该论证只用逐项非负 Gram 分解。

固定任意实列 $f$。每个块有正数 $a_{ji}$ 和实对称矩阵 $B_j$，使
$$
        M_j(su_j+t f_j)=c_j\det\big(\operatorname{diag}(a_{ji})+s I+t B_j\big),
                  \quad c_j>0 .                                    \tag{4}
$$
确实，左边沿 $s$ 的最高项次数为该块大小，系数 $\prod_{i\in I_j}(u_j)_i^2>0$。固定实 $t$ 时全部 $s$ 根为实，齐次化后三元式沿 $s$ 方向双曲，齐次化变量为零时用连续性。按[两枚磁读数](../skew/triple.md#两枚磁读数)中的 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1) 写成实对称行列式并将 $s$ 的系数化为单位阵。$t=0$ 时全部根严格负，故常数阵可正交对角化为上式。表示可以依赖 $f$。

## 保留非对角元的曲率费用

依[一元积分中的曲率](star.md#一元积分中的曲率)令 $r=X+Y,\ p=X/r$。记
$$
   l_j=p+(1-p)w_j^2,\qquad d_{ji}=a_{ji}+l_jr,\qquad
   M(r)=\frac{r^\alpha e^{-r}}{\Gamma(\alpha+1)}
             \prod_j\left(c_j\prod_{i\in I_j} d_{ji}\right).
$$
末项表示各块乘积。$p$ 的密度是 $\alpha p^{\alpha-1}$。对任意 $h\in C_c^\infty(0,\infty)$，
$$
 \begin{aligned}
 -\Phi_v(0)\partial_f^2\log\Phi_v(0)
   \le \mathbb E_p\int M(r)\bigg[
       (h')^2+\frac{\alpha h^2}{r^2}
       &+\sum_{j,i}\frac{(w_j B_{j,ii}-l_j h)^2}{d_{ji}^2}\\
       &+\sum_j\sum_{i\ne k}\frac{w_j^2 B_{j,ik}^2}{d_{ji}d_{jk}}
                       \bigg]\,dr .
 \end{aligned}                                                       \tag{5}
$$
在 $v=u$ 时，对右边取下确界有等式。事实上先在 (3) 对 $p$ 的混合用 Cauchy，取定 $p$ 后，(4) 的对数一阶导为 $\sum_{j,i}w_j B_{j,ii}/d_{ji}$，而负对数二阶导另含所有 $i\ne k$ 的平方项。前者控制的方差和后者的对角项仍恰好匹配[变分式 (5)](star.md#一元积分中的曲率)。额外的非对角项与试函数无关。

设 $M_1$ 是所有 $w_j=1$ 时的密度。用[同一个试函数 (6)](star.md#同一个试函数)逐点比较 (5) 前三项，每个槽取 $s_{ji}=r/(a_{ji}+r)$、方向 $B_{j,ii}$，同块槽共用 $w_j$。额外一项则有
$$
       M(r)\frac{w_j^2}{d_{ji}d_{jk}}
              \le \frac{M_1(r)}{(a_{ji}+r)(a_{jk}+r)}
                               \qquad(i\ne k).
$$
因为约去这两个因子后，其余因子都不超过未削弱的值。将右边各项均换成 $v=u$ 时的表达式后，对 $h$ 取下确界，得到
$$
       -\Phi_v(0)\partial_f^2\log\Phi_v(0)
             \le-\Phi_u(0)\partial_f^2\log\Phi_u(0).
$$
代回 (2) 证明 (1)。

## 原图的一点软势

取任意正定逆 $M$ 矩阵 $G$，固定一点 $y$，$T=t e_y e_y^\top$，$t\ge0$。令
$$
       u=G_{\cdot y}/\sqrt{G_{yy}},\quad C=G-uu^\top,\quad
       v=(1+tG_{yy})^{-1/2}u.
$$
$C$ 去掉零行列后，正是 $G^{-1}$ 的余主子矩阵的逆，故完全正。由 (1) 如[共同方向的取逆](star.md)所得，$F=(G^{-1}+T)^{-1}=C+vv^\top$ 满足
$$
             H(F)\succeq H(G)(I+(G-F)H(G))^{-1}.
$$
在[高斯槽逼近 (4)](../onset/slot.md#一套高斯槽同时读两份二点)中先于物理顶点上作上述分解，再把 $C,u,v$ 同时复制到每个顶点的全部槽。复制保留完全正性及同一比例。按该页取限，任意有限零场铁磁单位球面图都有
$$
      \boxed{\quad
          V_{t e_y}\succeq V-\frac{t}{1+t V_{yy}}
                                V_{\cdot y}V_{y\cdot}
                      \qquad(0\le t<\infty).
       \quad}                                                       \tag{6}
$$
$t=0$ 的切线与[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)相合。令 $t\to\infty$ 得[硬避开单点](../continuation/ising/pair.md#固定方向后留下的空轴)。这里证明的是整个剂量区间，未比较一般多点势。若此前已经避开一组点，再从该处加入一枚软势，则 (6) 不能一概保持，因为其硬势极限已有[逐点反例](leaf.md#逐点迭代不能推广)。
