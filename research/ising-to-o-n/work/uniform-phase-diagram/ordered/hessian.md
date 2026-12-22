# 局部读数扣除一次长波后的完整二次极限

取[固定窗弱场响应](response.md)的三维有序点、$2\le N<\infty$、定向 $e$ 与 $\nu_h$。以 $z$ 表示全部横向分量。对任一固定有限窗的实 $L^2$ 读数 $F$，将
$$
       d(F)=\nabla_S u_F(e),\qquad H(F)=\nabla_S^2 u_F(e)
$$
写在横向标准正交基下，第二个量取球面协变 Hessian。这里 $u_F(n)$ 为磁化沿 $n$ 的零场纯态期望，按一次 Gibbs 更新是光滑的。对光滑 $F$，$d_a(F)=\nu D_a F,\ H_{ab}(F)=\nu D_aD_b F$，由大圆方向二阶导数的极化及交换子均值为零。以下为研究推导，待复核。

## 结论

若 $R\to\infty,\ h_R\ge0,\ R^2 h_R\to a<\infty$，以本态均值中心化，则
$$
 \boxed{\begin{aligned}
    R^{-5/2}\sum_x g_{R,x} z_x&\ \Longrightarrow\ \Phi(g),\\
    R^{-2}\sum_x f_{R,x}\left(F\circ\tau_x-\nu_{h_R}F
                          -\frac1m d(F)\cdot z_x\right)
       &\ \Longrightarrow\
                  \frac1{2m^2}\sum_{b,c}H_{bc}(F)
                                   :\!\Phi_b\Phi_c\!:(f).
 \end{aligned}}                                                      \tag{1}
$$
这里 $\Phi$ 是[联合低频公式](scale.md)中的横向场，各分量独立，单分量协方差 $A(-\Delta+\lambda a)^{-1}$。测试可取格胞延拓后一致有界、支在固定物理盒内且弱星收敛到所示函数的实表。任意有限多组读数及测试联合成立，也可加入该文的角流。若读数有 $p$ 阶矩，整数 $p\ge2$，则至 $p$ 阶的所有混合矩收敛。对有界读数可传全部混合矩。

因而在[任意局部读数的一阶投影 (8)](../../continuity/factorial.md#有序态的系数)下面，全部二次长波也只由定向纯态族的均值决定。一次系数使用零场值，哪怕在正场尺度 $a>0$ 也不用另作调整。$F=T_0$ 时 $H(F)=-mI$，恢复[纵向平方](scale.md#结论)。

## 一　扣除单点多项式

先取光滑 $F$，记 $M=M(h)$，$a_h=\nu_h(T_0^2-z_{0,1}^2)$，$d_h=\nu_h D F$，$H_h=(\nu_h D_b D_c F)_{bc}$。按[两阶相消 (1)、(5)](rotation.md)，从 $F\circ\tau_x$ 中扣掉
$$
          \frac1M d_h\cdot z_x+\frac1{2a_h}z_x^{\mathsf T} H_h z_x
$$
后，任意上述权表的中心化和在 $q$ 阶范数中至多 $C_q R^{3/2}\sqrt{\log(2+R)}$。$a_h$ 一致离零。由[固定窗响应 (1)](response.md)，$d_h/M-d(F)/m=O(\sqrt h)$，乘横向和并除以 $R^2$ 后在所给尺度为 $O_q(R^{-1/2})$。$H_h\to H(F)$。

## 二　单点平方换成块平方

对任意有界实对称矩阵 $H$ 记
$$
      Q(f)=\frac1{2a_h}\sum_i f_i z_i^{\mathsf T}H z_i,\qquad
      G_n(f)=\frac1{M^2}\sum_B\overline z_B^{\mathsf T}H
                         \left(z_f(B)-\tfrac12\overline f_B z(B)\right).
$$
$B$ 为边长 $n\le R$ 的对齐二次幂铺砌，$z_f(B)=\sum_{i\in B}f_i z_i$，横线表示块平均。取 $\|H\|\le1$，$|f_i|\le1$ 支在边长 $R$ 的格立方体。则对每个固定 $q\ge2$，
$$
             R^{-2}\|[Q(f)-G_n(f)]\|_q
                       \le C_q\left(\sqrt{n/R}+\frac{\sqrt R}n\right).
                                                                     \tag{2}
$$
先固定 $R,n,h>0$，在足够大的二次幂环面用该图的 $M,a_h$。$Q,G_n$ 本身只读 $z$。对 $Q$，分部源为 $b_i=m_i f_i H z_i/a_h$。对各边长至多 $s$ 的长方体 $C$，
$$
       \left\|\sum_{i\in C} b_i-\frac1M H z_f(C)\right\|_q
                                                             \le C_q s^2 .
$$
确实 $T_i z_i-(a_h/M)z_i$ 一阶相消，由[两阶旋转 (1)](rotation.md)第二行及给定 $z$ 的条件 Jensen 即得。

减掉 $G_n$ 后在 $B$ 中的源为
$$
    b_i^*=b_i-\frac{m_i}{M^2}H
                      \big((f_i-\overline f_B)\overline z_B
                                              +z_f(B)/|B|\big).
$$
故 $\|b_i^*/m_i\|_q\le C_q$。在 $s\le n$ 的子块中，源和的 $q$ 阶范数至多 $C_q s^{5/2}$，因为新增项至多 $C_q s^3/\sqrt n$。在整个 $B$ 上先将新增项中的 $m_i$ 换为 $M$，其和恰为 $-H z_f(B)/M$。替换的误差至多 $C_q n^2$，用任意模至多二的表对 $m_i-M$ 的块和为 $O_{2q}(n^2)$，这是条件 Jensen 与 $T_i$ 的一阶相消界。再用两种横向平均的 $O_{2q}(n^{-1/2})$ 界。故 $\|\sum_{i\in B} b_i^*\|_q\le C_q n^2$。

[磁窗的分级求和](window.md#三小块上的扣除)于是直接适用。具体地，在 $n$ 以下用子块界给 $C_q R^{3/2}\sqrt n$，从 $n$ 到 $R$ 用每个 $s$ 块至多 $C_q s^3/n$，再往上用总和 $C_q R^3/n$，后两段共付 $C_q R^{5/2}/n$。源只在接触原支撑的 $n$ 块中非零。体极限及固定支撑上撤场给 (2)。

## 三　取极限

对 $H=H_h$ 取 $n$ 为不超过 $\epsilon R$ 的最大二次幂。由 (2) 和[固定块及去块的证明](scale.md#一固定小块)，先沿 $n/R$ 收敛的子列使用横向收敛，再令 $\epsilon\downarrow0$，右边恰为 (1) 的 Wick 二次式。可将矩阵换到固定正交基的有限个平方之和，用极化处理混合项。由于 $\overline f_B$ 项只保留一半，每个块向对角线集中的系数为 $H(F)/(2m^2)$。第一节的误差在每个固定阶范数下趋零，所有极限也有相应的混合矩收敛。

最后对一般 $F$，固定支撑 $D$，用[条件均值为零的部分 (2)](../../continuity/factorial.md#条件均值为零的部分)于 $F-\gamma_{D,h}F$，该独立更新论证不变，给未归一和的 $O_p(R^{3/2})$ 界。$\gamma_{D,h}F-\gamma_{D,0}F$ 的一致范数至多 $C_D h\|F\|_1$，按体积求和再除以 $R^2$ 是 $O(R h)$。$\gamma_{D,0}F$ 是光滑局部读数，有完全相同的 $u_F$，从而给 (1)。这里固定窗的先验及各态边缘在 $L^p$ 范数上等价。对通常的 Schwartz 采样还可按单位物理盒求和，所得二阶界仅用固定 Schwartz 半范数，由[强对偶选择](../../os/field.md#一致矩和强对偶选择)得强对偶上的联合依律收敛。
