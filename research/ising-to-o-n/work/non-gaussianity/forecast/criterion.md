# 由根质量给加倍实验的上界

**研究推导，待复核。** 接[两段根谱的加倍实验](outer.md#结论)的三维最近邻零场、固定有限整数 $N\ge3$、偶周期磁化率端点同温周期态、W 及可积二荷纪录。先在同一固定盒比较。$D$ 和
$$
           \nu_R=\frac1D\sum_j \gamma_j^2
                   \delta_{\gamma_j/D^{2/3}}\longrightarrow\nu
$$
用这个盒的主特征窗。极限在 $[0,\infty]$ 上。取同盒严格正光滑 $f$，也可以直接用主特征窗。令 $V_R(f,c)$ 为 $m=\lfloor c D^{-2/3}\rfloor$ 的加倍实验总变差距离。

## 结论

存在与 $c$ 无关的常数 $C_f$，对每个固定 $c>0$ 都有
$$
 \boxed{\qquad
    \limsup_R V_R(f,c)\le
     2\Phi\left(
        C_f \sqrt{c^3\int_{[0,\infty]}(1+cx)^{-4}\,d\nu(x)}
         \right)-1 .
      \qquad}                                                       \tag{1}
$$
$\Phi$ 为标准正态分布函数。特别地，

* 若 $\nu=\delta_\infty$，则所有同盒实验均渐近无效。在[内端三壳条件](detect.md#结论)下，反向也成立。因此这些尺度上，不可检出的充要条件就是 $D$ 级的四阶根质量全部位于倒根模参数远大于 $D^{2/3}$ 的部分。
* 若 $\nu([0,r])=O(r^3)$，$r\downarrow0$，则每个同盒 $f$ 都有 $\sup_{c>0}\limsup_R V_R(f,c)<1$。若是 $o(r^3)$，则 $\lim_{c\to\infty}\limsup_R V_R(f,c)=0$。这由 $cx\le1$ 及 $2^j\le cx<2^{j+1}$ 分段求和，$j\ge0$ 一段至多付 $C2^{-j}$。
* 若 $\nu$ 支撑在 $[r_0,\infty]$、$r_0>0$，则大 $c$ 时 (1) 中距离的上极限至多 $C_{f,r_0}c^{-1/2}$。因此即使在某一固定次数倍数可检出，继续增大倍数仍可能受一个趋零的上界约束。

若沿[可积回归](outer.md#结论)同时测试各个固定二进放大盒，所有实验均渐近无效等价于每个固定放大盒自己的根质量都逃向无穷。充分性逐盒用 (1)，必要性以任一固定放大盒为起点用[内端或外端](outer.md#内端或外端)。确实内端小球条件不依赖此固定倍率，外端条件中分母只改固定倍数，次数倍数的改变也只需取子列使两盒亏损比收敛到正常数。若盒上的根质量未先取极限，等价说法是每个固定有界谱段的质量都趋零。这里没有将一个盒上的全部根与放大盒逐序作双向比较。

## 对每一终点先用 Cauchy

按[可选窗的对角变换](detect.md#改用一枚固定正盒窗)，将 $f$ 归一成磁方差一，记新主列为 $v'$，新根参数为 $\gamma'_j$，新磁化除以场强为 $u_y$，$a_y=(v')^\top u_y$，$w_y=u_y/a_y$。由[单腿根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，在本页的单实轴单位中有正测度 $\rho_i$ 满足
$$
      (u_y)_i=\int\frac{d\rho_i(z)}{1+yz},\qquad
         \sum_i v'_i\rho_i=\sum_j\gamma'_j\,\delta_{\gamma'_j},
                   \qquad
             \int z\,d\rho_i(z)\lesssim_f D v'_i .
$$
中间一式对共同主窗的配分乘积取导即得。末式由[逐点四阶费用](fourier.md#结论)及上述对角变换。于是
$$
 \begin{aligned}
        \|u_{2m}-u_m\|_2^2
           &\le m^2\sum_i
          \left(\int z\,d\rho_i\right)
          \left(\int\frac{z\,d\rho_i(z)}{(1+m z)^4}\right)\\
           &\lesssim_f m^2D\sum_j
                             \frac{(\gamma'_j)^2}{(1+m\gamma'_j)^4}.
 \end{aligned}
$$
按每个固定 $c$ 取格距充分小，$a_{2m},a_m\ge1/2$ 且 $0\le u_y\le v'$ 逐项成立。由此 $\|w_{2m}-w_m\|_2\lesssim\|u_{2m}-u_m\|_2$。再用[同盒的逐根双向比较](detect.md#四阶费用没有逃逸的情形)，$\gamma'_j\asymp_f\gamma_j$，得
$$
    m\|w_{2m}-w_m\|_2^2\lesssim_f
              c^3\int(1+cx)^{-4}\,d\nu_R(x).
$$
对于固定 $c>0$，被积函数在紧化半轴连续，取极限并用[旧表的总变差公式 (3)](shuffle.md#结论)即证。
