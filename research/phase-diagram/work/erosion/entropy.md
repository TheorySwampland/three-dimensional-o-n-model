# 加权能量方差下降的熵界

研究推导，待复核。考察大场与小场下同一组键的加权能量方差之差。这里直接取**加权求和以后的负部**，允许各个三阶累积量相消。给定能量增量时，只需再乘一份真空中该组能量的标准差上界和一个对数平方根。沿闭迹时，在平均下可支付这一费用。仍缺控制已经削弱的图上的能量增量。

## 有限图

取有限铁磁 XY 图，普通边强 $J_e>0$，两组同向场 $H\ge K\ge0$ 逐点比较。令 $g_e^h=\langle C_e\rangle_h$，$C_e$ 是该键角差的余弦。对非负实权 $a,w$ 定义

$$
 \begin{aligned}
 X^h_a&=\sum_e a_e k_e^h,\qquad
 d_a=\sum_e a_e J_e(g_e^H-g_e^K),\\
 A&=\sum_e a_e J_e C_e,\qquad W=\sum_e w_e J_e C_e,\\
 V_w&=\sum_e J_e w_e^2+
    \sum_{e,f} w_eJ_e w_fJ_f
      \left(\sum_{x\in e,y\in f}G^K_{xy}\right)^2 .
 \end{aligned}
$$

$k_e^h$ 是场 $h$ 下物理 Taylor 流在键 $e$ 上两个方向的总数，$G^K_{xy}=\langle\cos(\theta_x-\theta_y)\rangle_K$。两份流独立，令 $X_a=X_a^H+X_a^K$。逐边乘积权记为 $aw$。则

$$
 \boxed{\quad
 \operatorname{Cov}_K(A,W)-\operatorname{Cov}_H(A,W)
 \le d_{aw}+d_a\left(d_w+
           2\sqrt{V_w\log\frac{\mathbb E X_a^2}{d_a^2}}\right).
 \quad}                                                             \tag{1}
$$

$d_a=0$ 时含它的整项取零。对调 $a,w$ 也成立。对数中的分子可换成 $2\sum_e J_e a_e^2+4(\sum_e J_e a_e)^2$，由两次阶乘降幂直接得出。

## 给出多余场腿的方向

用[两种温度的标记](reveal.md#亲和度)，在共同鬼点的场键上只让第一份流中多出的部分做标记。具体地，按每个位置把场强分为 $K$ 与 $H-K$ 两组，披露全部来自 $H-K$ 的箭头和方向。所有未标普通键及场键的每个副本都在两份中有相同的单支权。再给出未标部分的合计无向重数，按底边给副本编号。给定这些资料，两列符号条件独立同分布，目标散度由已披露箭头抵消。两列符号一致表示属于第一份物理流。特别每个未标普通副本属于第一份和属于第二份的概率之差是单列平均符号的平方。因此

$$
 Y_a=\mathbb E[X_a^H-X_a^K\mid\text{资料}],\qquad
 0\le Y_a\le X_a,\qquad \mathbb E Y_a=d_a .
$$

$X_w$ 可由资料读出。由两份流独立、阶乘降幂有

$$
  \operatorname{Cov}(Y_a,X_w)
       =d_{aw}+\operatorname{Cov}_H(A,W)-\operatorname{Cov}_K(A,W).
                                                                    \tag{2}
$$

这一步将两份物理方差之差写成一个非负权下的偏移。均值为零时已得 (1)。

## 只用小场的负尾

将普通键强改为 $J_e e^{-s w_e}$，两份配分记为 $Z_h(s)$，场强保持不动。由 Ginibre，$\log Z_H(s)-\log Z_K(s)$ 不增。故 $s\ge0$ 时

$$
 \log\mathbb E e^{-s(X_w-\mathbb E X_w)}
        \le 2\log\mathbb E e^{-s(X_w^K-\mathbb E X_w^K)}+s d_w
        \le s^2 V_w+s d_w .                                         \tag{3}
$$

第二步在整个参数段上界 $\partial_s^2\log Z_K(s)$。对角一阶项由 $g_e\le1$ 给出，协方差项用[两键上界](../../../ising-to-o-n/work/embedding/energy.md#精确比较)，穿越的两个点积可用 Ginibre 放回到 $s=0$。鬼点按普通顶点处理。

用 $Y_a/d_a$ 换权，相对熵至多 $\log(\mathbb E X_a^2/d_a^2)$，因为在新律下对密度的对数用 Jensen 即可。将 (3) 用在熵不等式，得到

$$
 -\operatorname{Cov}(Y_a,X_w)
       \le d_a\left(d_w+sV_w+
                  \frac1s\log\frac{\mathbb E X_a^2}{d_a^2}\right).
$$

优化并代回 (2) 即证。

## 沿根闭迹的价格

采用[两键协方差的差值](../../../ising-to-o-n/work/xy-threshold/erasure/curvature.md#足够的两点比较)中的三维紧温带、正场 $h$、闭迹测度 $\nu$、耗时 $\ell_x$、剩余半径 $r_x$、$s_x(t)=1-t(1-r_x)$、$J_{xy}(t)=\beta s_x(t)s_y(t)$、$M=M_\beta(h)$、$\chi=M/h$、$T(x)=\langle Y_0Y_x\rangle_h$ 和 $B=\sum T^2$。本节对每个 $0\le t<1$ 在当前图上取

$$
     K=0,\quad H_x=2h s_x(t),\qquad
     a_e=w_e=-\frac{J'_e(t)}{J_e(t)},\qquad
     L=1+\sum_x\ell_x,\qquad
     U=\sum_{x,y}\ell_x\ell_y G_b(x-y)^2.
$$

$G_b$ 是温带右端的全格零场点积。逐闭迹有

$$
 \begin{aligned}
  d_{w^2}&\le 2d_w/(1-t),&
  V_w&\lesssim L/(1-t)+U,&
  \mathbb E X_w^2&\lesssim L/(1-t)+L^2 .
 \end{aligned}                                                       \tag{4}
$$

确实 $w_{ij}=(1-r_i)/s_i+(1-r_j)/s_j$，且 $J_e w_e\le\beta(\ell_i+\ell_j)$。跨键点积中的端点移一步只付固定倍数。

有以下两个闭迹平均估计，左边均可读作固定场强后自由盒极限的上极限，

$$
                  \int L^2 d\nu\lesssim B\chi,\qquad
                  \int (L+U)d\nu\lesssim B .                          \tag{5}
$$

用[一访](../../../ising-to-o-n/work/xy-threshold/closed.md#闭迹测度)及[二访](../../../ising-to-o-n/work/xy-threshold/erasure/triangle.md)，和式由 $T_{0x} T_{0y}T_{xy}$ 的双和控制。对 $L^2$ 取 $2T_{0x} T_{0y}\le T_{0x}^2+T_{0y}^2$，再用行和上界 $\chi$。对 $U$ 同样处理，余下行和至多 $\frac12\sum_z G_b(z)^3<\infty$，这里用[闭温带的严格幂](../xy/endpoint.md#结论)。上述有限图核只有取极限后才平移不变，送盒时根行平方和可用[正场横向平方和](../../../ising-to-o-n/work/xy-threshold/criterion.md#横向平方和)的一致小尾。

例如取 $0<h<1$，在任意子集上只计满足 $d_w\le z L$ 的记录，$0<z\le1$。由 (1)、(4)、(5)，

$$
 \limsup_\Lambda\int d\nu\int_0^1 (1-t)
    [\operatorname{Var}_0(W)-\operatorname{Var}_H(W)]_+
          \mathbf1_{d_w\le zL}\,dt
  \lesssim zB+z^2 B\chi+z B\sqrt{\chi\log(e/z)}.                    \tag{6}
$$

确实 $d_w\sqrt{\log(\mathbb E X_w^2/d_w^2)}$ 在这部分至多为 $C z L\sqrt{\log(e/z)+\log(1/(1-t))}$，在 $d_w=zL u$ 后用 $u\sqrt{\log(1/u)}\le1$。再对 $L\sqrt{L+U}$ 用 (5) 的 Cauchy，$t$ 的对数可积。

这里测的是加权后方差差值的正部。即使每一项都可用 (1)，也不能把 (6) 当成先在每对键上取正部的结果。沿迹增压的 Taylor 公式只需要加权后的版本。若要据此消去全部曲率，仍须限制 $d_w$ 在**当前图**上的放大。只由 (1) 控制其变化，允许其对数在整条轨迹的插值段上增加约 $\sqrt L$，超过所需范围。
