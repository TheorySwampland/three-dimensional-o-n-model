# 无序侧和有限横向系数侧的同一长波极限

**研究推导，待复核。** 将[固定温度与深 Higgs 的比较](../gauge/infrared.md)扩到近临界自由 XY 的有质量流极限及原 GG 的整条有限横向系数区间。只比较带全部接触的真空流正律。没有把规则化参数或两侧物理质量直接设成相等。

## 输入

自旋侧 $\mathcal I_{\rm X}$ 取下列两者之一。

* 格距一，固定 $0<\beta<\beta_\chi$ 的全格自由净流，取 $\chi_{\rm X}=\Xi_\beta$ 为[横向二次系数](../gauge/susceptibility.md)。读数沿每条格边积分。
* 格距 $1/R$，全格自由净流的连续极限，$\beta_\chi/2\le b_R\le\beta_\chi$，$Rm_{\rm ax}(b_R)\to\mu\in(0,\infty)$。假设临界标准柱曲率一致有界，令 $\chi_{\rm X}=a_2$ 为[连续流的正系数](../insertion/maxwell.md#连续真空的正系数)。此处不需要极限磁场可见。

规范侧 $\mathcal I_{\rm G}=J$ 取单位电荷约定的[连续单侧真空](../gauge/unique.md#两份单侧律与折点)，含任一压强可微点。要求
$$
        0<\chi_{\rm G}=c_e^2\int_{[0,\infty)}M^{-2}\,d\rho(M)<\infty,
                  \qquad c_e=e/(2\pi).
$$
这包括[连续质量边界](../current/coulomb.md#两个有限的质量边界) $t_{\rm fin}$ 以下全部质量的单侧真空。还可在 $t_n<b,\ t_n\to b$、$\chi_{b-}<\infty$ 时逐次取任意周期连续聚点并同时送长波，此时取 $\chi_{\rm G}=\chi_{b-}$。

## 换算与唯一性

取两侧的长度 $L_{\rm X},L_{\rm G}\to\infty$，令 $h_L=h(\cdot/L)$，固定有限组光滑紧支向量窗。采用相同的附加增益 $b>0$，容许随尺度变化，定义
$$
                     V_i(h)=\frac b{L_i}\,\mathcal I_i(h_{L_i}),
                                \qquad i=\mathrm X,\mathrm G .
$$
要使任一给定有旋窗的两个方差趋于相同的有限正数，充要条件是存在 $v\in(0,\infty)$ 使
$$
          \frac{b^2\chi_{\rm X}}{L_{\rm X}}\to v,\qquad
          \frac{b^2\chi_{\rm G}}{L_{\rm G}}\to v .
                                                                    \tag{1}
$$
此时全部窗的联合律均在二阶 Wasserstein 距离下趋于
$$
                        h\longmapsto\sqrt v\,W(\operatorname{curl}h).
                                                                    \tag{2}
$$
因而两侧有限组的联合律在该距离下互相逼近。特别取 $L_i=\lambda\chi_i$，$b=\sqrt\lambda$，$\lambda\to\infty$ 即有 $v=1$。若只定长度比例而留整体单位自由，唯一的比例为 $L_{\rm G}/L_{\rm X}\to\chi_{\rm G}/\chi_{\rm X}$。使用 $b=1$ 直接送长波时，两侧在均方中都退化为零。

**证明。** 给定 $i$，先取 $Z_i(h)=\mathcal I_i(h_{L_i})/\sqrt{\chi_i L_i}$。离散自旋的情形由[固定参数公式 (1)](../gauge/infrared.md#共同极限)。连续自旋侧由[小剂量估计 (2)](../insertion/maxwell.md#有隙真空的固定小剂量-maxwell-增压)在实参数 $s/\sqrt{\chi_{\rm X}L_{\rm X}}$ 上取值，对任一实线性组合有
$$
    \log\mathbb E e^{s Z_{\rm X}(h)}
          =\tfrac12 s^2\|\operatorname{curl} h\|_2^2
                               +O_h(s^2 L_{\rm X}^{-2}
                                             +s^4 L_{\rm X}^{-3}).
$$
$s$ 取任意固定紧段。指数矩一致有界给出全部矩、有限维分布及有限组复源的局部一致收敛。规范侧由[有限横向系数的中心极限](../guard/normal.md#结论)及[从左侧同时逼近](../guard/normal.md#从较小质量同时趋近)，得到同一高斯极限及联合二阶矩。于是 $V_i=b\sqrt{\chi_i/L_i}\, Z_i$ 直接给 (1)。有限维弱收敛及二阶矩收敛等价于二阶 Wasserstein 收敛，给 (2)。

若规范侧在原有隙区，还可按[深 Higgs 的长波界](../gauge/infrared.md#共同极限)比较全部固定阶矩。一般 $\chi_{\rm G}<\infty$ 时这里未给高阶矩的一致可积性。式 (2) 的分布核支在对角，所以该对应没有比较非零距离的结构函数，调到有限 $\mu$ 后也还缺 $L$ 有限的联合对应。
