# 从三荷下指数小于六选出真实投影

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，取偶周期磁化率端点原温度的周期热力学极限 $\pi$。沿用[不借 W 的投影](positive.md#假设与结论)中的 $g_R,b_R,k_R,f$。

## 结论

若
$$
              \kappa_*=\liminf_{s\to\infty}
                             \frac{-\log k_s}{\log s}<6 ,
$$
则对任意 $\max\{1,\kappa_*\}<\sigma<6$ 和 $\max\{3/2,(\sigma-1)/2\}<\rho<3$，有一批正对数上密度的二进 $R$ 同时满足
$$
  \boxed{\begin{aligned}
           k_l&\lesssim (R/l)^\sigma k_R,&
           b_l&\lesssim (R/l)^\rho b_R \qquad(1\le l\le R),\\
           \pi[z_0^3\bar z_f^3]&\asymp \sqrt{k_R}\,g_R^{3/2}.
        \end{aligned}}                                             \tag{1}
$$
对数上密度按二进指数集合的上密度计。若有三荷全尺度上指数小于 $\sigma$，可取正对数下密度。特别在[最小二荷增长 $p=9/8$](../fock/row.md)下，允许 $\sigma>45/8,\ \rho>37/16$ 且 $\sigma<\min(6,1+2\rho)$，得到正下密度。这里并未把外端 $\rho$ 降到二以下，未由 (1) 导出磁 Wick 式的矛盾。

## 只惩罚极少的内档

取 $\kappa_*<\kappa<\sigma$，固定 $\nu>6$，再取 $\rho'$ 足够大使 $\nu\kappa/(3\rho')<\sigma-\kappa$。按[分离高矩](visibility.md#按标记分格)先选 $m$ 和充分大的二幂整数 $L$。令 $r_j=L^j$。若
$$
                \rho' j+\log_L b_{r_j}
$$
达到历史最大值，称为好档。它满足[内层纪录 (1)](turn.md)，常数可用 $L^{\rho'}$。记 $(0,J]$ 中的坏档个数为 $E_J$。取 $s\to\infty$ 使 $k_s\ge s^{-\kappa}$，向下取整到 $r_J$，由轴向单调及[同号对数凹](../../phase-diagram/charge.md)有
$$
              k_{r_J}\gtrsim_L L^{-\kappa J},\qquad
              b_{r_J}\gtrsim_L L^{-\kappa J/3}.
$$
后一项用 $k_l\lesssim b_l^3$。上述历史最大值只可能在好档上升，每步至多 $\rho'$，故 $E_J\le\kappa J/(3\rho')+O_L(1)$。

取
$$
                 D_j=\sigma j+\log_L k_{r_j}-\nu E_j .
$$
在所选大下标 $D_J\gtrsim J$，每步上升至多 $\sigma$。因此严格刷新 $D$ 的下标有正上密度。若原来的 $\kappa$ 界在所有充分大尺度成立，同理有正下密度。每个刷新处 $R=r_J$ 都有
$$
      k_{r_j}/k_R \le
         L^{\sigma(J-j)-\nu(E_J-E_j)}\qquad(0\le j\le J).
$$
由轴向单调得 (1) 的三荷比较。用[两端逐对冻结 (1)](ratio.md#两尺度上界)便知该 $R$ 自动满足 (1) 的二荷比较。于是[外端及两个一次系数](positive.md)所需的全部条件成立，得 (1)。内档用 $\rho'$ 只是为了小的坏档比例，不能直接用它支付裸普通桥时间。
