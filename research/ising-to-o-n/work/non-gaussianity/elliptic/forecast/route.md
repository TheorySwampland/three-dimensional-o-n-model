# 去掉随机接地常数后的横色电流

**研究推导，待复核。** 用[牛顿能量](gram.md#结论)的图、大窗 $f$ 及 $D$。取含 $f$ 支撑和 $D$ 的整立方盒 $B_*$，边长为二次幂且 $\asymp R$。其外不加磁窗底。$r_i,V$ 条件于全部 $N-2$ 根横轴，$Y$ 是其中第一根。令
$$
         F_i=\mathbf1_D(i) r_i Y_i,\qquad
         Z_*=\sum_i F_i,\qquad
         F_i^0=F_i-\frac{f_i r_i}{V} Z_* .
$$
则 $F^0$ 支于 $B_*$，每份样本的和都为零。

## 结论

任给固定有限 $h>1$，存在 $\rho_h>1$，若[纪录](gram.md#结论)中的 $\rho\le\rho_h$，则在 $B_*$ 的普通最近邻边上有显式随机实流 $j$，满足
$$
  \boxed{\qquad
      \operatorname{div}j=F^0,\qquad
      \sup_e\|j_e\|_{2h}\lesssim_h R b,\qquad
                   \mathbb E[ Z_*^2/V]\lesssim (nb)^2 .
           \qquad}                                                   \tag{1}
$$
此处散度是各出边带号流量之和。构造不需用条件电网的导纳，也不需要估计 $1/V$ 的矩。用它绕开很小的逐点半径，见[局部绕路](bypass.md)。

## 接地项

记 $A_D=\sum_{i\in D}X_iY_i$，$\widehat{\ }$ 给出全部横轴。在固定横轴下
$$
       Z_*^2\le V \widehat{A_D^2},\qquad
       (\textstyle\sum_{i\in U} f_i r_i)^2
                  \le V\widehat{X_{f\mathbf1_U}^2}.
$$
因而 (1) 的末项由[无迹矩](gram.md#两种二荷盒和)成立。对 $B_*$ 内边长 $l$ 的小盒 $U$，任一固定有限 $p\ge2$，
$$
  \left\|\frac{Z_*}{V}\sum_U f_i r_i\right\|_p
            \le \|A_D\|_{2p}\,\|X_{f\mathbf1_U}\|_{2p}
            \lesssim_p l^3 b(R/l)^{\rho/2}.
$$
第二因子用实色矩比较及
$\mathbb E X_{f\mathbf1_U}^2\lesssim (l/R)^6(R/l)^\rho$，
由 $f_i\lesssim1/(n\sqrt{g_R})$ 和[普通盒和](../../twoplane/budget.md#包络和磁化率)。$l>R$ 时各个倍率均为常数。

## 局部和的高阶改进

对 $\sum_U F_i$，由[小盒二阶](gram.md#从小盒到牛顿核)取 $m=3$，及任意 $p\ge2$ 的条件 Jensen，有
$$
 \begin{aligned}
    \left\|\sum_U F_i\right\|_2&\lesssim l^3 b(R/l)^{7\rho/8},\\
    \left\|\sum_U F_i\right\|_p
       &\le \|X_f\|_{2p}\,\|A_{D\cap U}\|_{2p}
                   \lesssim_p l^3 b(R/l)^\rho .
 \end{aligned}
$$
两行对 $F^0$ 仍成立。对第一行和第二行的 $p=4h$ 插值，得
$$
           \left\|\sum_U F_i^0\right\|_{2h}
                         \lesssim_h l^3 b(R/l)^\gamma,\qquad
       \gamma=\rho\left(1-\frac{1}{8(2h-1)}\right)<1
$$
其中取 $\rho_h>1$ 充分靠近一。

## 流的构造

在每个二进父盒中，把八个子盒上的常数密度 $\sum_U F^0_i/|U|$ 摊成父盒上的总平均。具体按三个坐标依次作一维平均，在一条坐标线上用当前值减去该线平均的前缀和作流，不需越过父盒边界。这样每一步的散度等于平均前减平均后的密度。若子盒边长为 $l$，任一边的流量绝对值至多
$$
                    2 l^{-2}\max_{U\ \mathrm{子盒}}
                                        \left|\sum_U F_i^0\right| .
$$
从单点作到 $B_*$ 的总平均为零。层间用三角不等式，流量范数至多
$C_h b\sum_l l(R/l)^\gamma\lesssim_h R b$，即为 (1)。
