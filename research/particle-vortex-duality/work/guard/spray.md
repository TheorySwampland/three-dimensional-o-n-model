# 任意正场中平滑净流的四阶余项与远处加场

**研究推导，待复核。** 三维最近邻 XY 在 $\beta_\chi$，只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。采用[长开路平滑积分](../../../ising-to-o-n/work/xy-cft/smoothing/traverse.md)与[齐次角流线性谱界](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md)。本页从逐路结论给出实净流增压的统一余项，并保留任意强的非齐次正背景。

有限子图，任意 $0\le J_e\le\beta_\chi$，任意非负第一轴场 $h$。普通边整数流 $I$，实边表 $A$，置
$$
    P_h(A)=\log E_h e^{A\cdot I},\qquad
    V_h(A)=E_h(A\cdot I)^2 .
$$
$A$ 是支在最大范数半径 $R\ge1$ 的 $Q_R$ 中的[平滑测试](../../../ising-to-o-n/work/xy-cft/smoothing/amplify.md)，即全格上各分量至二阶差分的上界是 $R^{-1-l}$，$l=0,1,2$，再限制到图上。允许固定常数倍。令 $u$ 为距 $Q_R$ 至少 $cR$ 的另一非负第一轴场，$c>0$ 固定。对任一固定 $T<\infty$、实数 $|t|\le T$，
$$
 \boxed{\begin{aligned}
       0\le P_h(tA)-\tfrac12t^2 V_h(A)&\le C_T t^4,\\
       0\le V_{h+u}(A)-V_h(A)&\le C_c,\\
       0\le P_{h+u}(tA)-P_h(tA)&\le C_{c,T} t^2.
 \end{aligned}}                                                     \tag{1}
$$
所有常数与场强、图和 $R$ 无关。例如可在测试上给场，另将全壁硬钉。对 $A\cdot I$ 的四阶累积量特别有 $0\le\kappa_4\le C$。结论不要求 $V_h(A)$ 本身有界。也没有声称把第一行直接延拓到一条包含实角的复带上。

## 按开路直径计四阶

记 $\omega$ 是[实色配对](vapor.md#一条开闭路的长度)中对全部开路、闭路逐条计数的平均测度，$A_\gamma$ 是沿路有向和，方向任取。由该处 (4) 及[双定向二阶比较](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，
$$
  0\le P_h(tA)-\tfrac12t^2V_h(A)
     \le \int [\cosh(t A_\gamma)-1-t^2 A_\gamma^2/2]\,d\omega .
                                                                    \tag{2}
$$
闭路按[逐路撤场](../../../ising-to-o-n/work/xy-cft/smoothing/amplify.md#加远场的增量)受同图零场支配。其贡献至多
$$
          C_T t^4\int_{\rm closed}(\cosh((T+1)A_\gamma)-1)
                              \,d\omega_0\le C_T' t^4 .
$$
末步在零场的整份 $\cosh$ 乘积减一中只留一次项，再用[零场体积流](../../../ising-to-o-n/work/xy-cft/smoothing/volume.md)。直径至少 $R$ 的开路按[长路积分 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/traverse.md)也只付 $C_T t^4$。

对 $1\le d\le R$ 的二幂，考察直径在 $[d,2d)$ 的开路。把 $Q_R$ 盖以 $C(R/d)^3$ 个半径 $d$ 的盒。对每个小盒，把 $A$ 乘固定倍 $d$ 邻域的光滑截断，使所选路从碰到小盒起，整条路上的测试都不变。所得测试是 $C d/R$ 乘一枚半径 $6d$ 的标准测试。每盒使用一次长路积分，直径门槛改为测试半径的 $1/6$，仍是所引估计的固定比例版本。于是这一档付
$$
                C_T t^4 (R/d)^3 (d/R)^4=C_T t^4 d/R .
$$
按档求和即得第一行。这里四阶高于空间维数，故不需给 $h$ 指定磁尺度。

## 只增加远端标签

相位曲率、实净流增压均随加场不降。用 $\omega$ 的二次表示比较两份曲率。闭路及原来 $h$ 两端之间的每条开路，在加场后计数测度都不增。确实沿指定路径抽掉所用振幅，显式端权不变，余下配分比 $Z_p(h+u)/Z(h+u)$ 随 $u$ 不增，由正场磁化单调性。故
$$
       0\le V_{h+u}(A)-V_h(A)
         \le\int_{\text{至少一个端点来自 }u} A_\gamma^2\,d\omega_{h+u}.
$$
有贡献的每条路直径至少 $cR$，故按长路积分至多为 $C_c$，得第二行。第三行直接合并前两行即可。远端场的硬极限在原有限图上作，再用无偏移及有偏移的配分比即可。因而同一份实际带场角流在给定 $Q_{(1+c)R}$ 外全部真角后的条件均值，按[条件均值的二阶估计 (1)](../../../ising-to-o-n/work/xy-cft/channel/current.md#准许任意方向的边试验)，真实二阶矩至多为 $C_c$。

## 齐次场和远处硬壁

在全格补齐普通边，令第一轴场为常数 $h>0$。用实际[刚度](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)
$$
              \rho(h)=\frac{h^2}2\sum_x x_1^2 K_h(0,x).
$$
置 $\rho(0)=0$。则对 $h\ge0$、$|t|\le T$，全格自由极限满足
$$
   \boxed{\begin{aligned}
      V_h(A)&=\rho(h)\sum_e A_e^2+O(1),\\
      P_h(tA)&=\tfrac12 t^2 \rho(h)\sum_e A_e^2+O_T(t^2).
   \end{aligned}}                                                     \tag{3}
$$
同样适用于距 $Q_R$ 至少 $cR$ 的完整硬壁所包围的内域，常数再依赖 $c$。确实，[任意齐次场中的线性谱界 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)给
$$
   \left|V_h(A)-\rho(h)\sum_e A_e^2\right|
            \le C\|A\|_2\|\nabla A\|_2\le C' ,
$$
因为两范数至多为 $C\sqrt R$ 与 $C/\sqrt R$。加壁的情形用 (1) 第二行，内部由硬壁隔离。再用 (1) 第一行给出 (3) 的次式。若图内原有缺边或场强只知不超过 $h$，仍有同样的**上界**，用[净流增压的增边性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)补齐即可。上述全格极限可在固定测试后取自由耗尽，方差按接触项及两角流，实增压按单调性和逐边裸上界。

例如设 $h>0$ 随 $R$ 变，$R\rho(h)\to\infty$。取 $A_e=R^{-1}F_i((x+e_i/2)/R)$，$F$ 光滑紧支。允许其它固定倍率支撑。取 $t=1/\sqrt{R\rho(h)}$，(1)、(3) 给
$$
       \log E_h e^{t A\cdot I}
                   =\tfrac12\int |F|^2+O_F((R\rho(h))^{-1}).
$$
误差包括 $O_F(1/R)$ 的 Riemann 和差，用 $\rho\le\beta_\chi$。于是净流以 $1/\sqrt{\rho(h)R^3}$ 作单位时，各方向在尺度 $R$ 上趋标准白噪声。取模和正规族给出任意有限组复源的紧集一致收敛，不要求 $R m_T(h)\to\infty$。
