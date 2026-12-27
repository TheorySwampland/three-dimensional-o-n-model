# 球柱中间一段的归一化损失

**伸缩不动磁聚点上的推导，待复核。** 取[球面强场压强](sphere.md)、[正场球柱](tilt.md)及[时间依赖的热核](heat.md#时间依赖的强度)的记号。球柱的固定角窗取常数一，$p(t)=-\inf\operatorname{spec}(D-tX(1))$。三球面常数场 $T$ 在对数半径 $v$ 的球柱中为
$$
                    q_T(v)=T\operatorname{sech}^d v,\qquad
                 d=3-h,\quad \nu=1/d,\quad \rho=3\nu .
$$
沿任一球极轴作此分解。

## 结论

取 $0<\delta<1/4$。记 $U_\delta$ 为 $[-\delta,\delta]$ 上的有序欧氏热核乘 $\exp(-\int_{-\delta}^{\delta}p(q_T(v))\,dv)$。将左段 $(-\infty,-\delta)$ 带本段源的指数制备在端球面上，除以自己的二阶范数，记为 $\eta_\delta$。两侧按反射识别。置 $z(v)=\operatorname{sech}^{1/2}v$，则
$$
  \boxed{\quad
    -\log\langle\eta_\delta,U_\delta\eta_\delta\rangle
             =\frac{16\pi B_P}{3} T^\nu
                       \int_{-\delta}^{\delta} |z'(v)|^2\,dv+o(T^\nu).
  \quad}                                                           \tag{1}
$$
特别地，主项中 $T^\nu$ 的系数至多 $C\delta^3$，小于[第二奇异值损失](heat.md#时间依赖的强度)中 $\delta$ 一次量级的系数。这里的 $o$ 在固定 $\delta$ 后使用。

## 恒定球柱的第二项

有
$$
             p(t)=4\pi\left(c_P t^{3\nu}
                             -\tfrac13 B_P t^\nu\right)+O(1).
                                                                    \tag{2}
$$
给一个严格正的三球面光滑窗 $a$，使它在 $|v|<1/2$ 内等于 $\cosh^d(v)$，于是相应球柱的源在该段恒为 $t$。按[正窗局部展开 (3)–(4)](curvature.md#去掉源的一阶项)，在 $v=0$ 赤道上 $a=1$，梯度零，球面 Laplace 算子作用为 $d$，因此相应欧氏变换源在原点的二阶迹是 $-d/2$。中心的磁化密度为
$$
             t^{3\nu-1}\left(
                  3\nu c_P-\tfrac{\nu}3 B_P t^{-2\nu}
                              +O(t^{-4\nu})\right).
$$
把 $|v|\ge1/2$ 的场换为任意有限长度恒定柱的其余源，中心磁化的额外误差至多 $C t^{h\nu}e^{-c t^\nu}$。这是[正场真壁估计](heat.md#两端任意非负读数的中央上盖)的同一证明，在固定余量内用比例厚的正场壳和半宽 $c t^{-\nu}$ 的内壁，两次都与只留内部的场比较。故可把上述结果在长柱上平均。两端固定长度的均值上盖为 $Ct^{h\nu}$，用[体源近远估计](pulse.md#把各片摊成体源)即可。以球面积 $4\pi$ 乘中心均值，按凸性给 $p'$ 的同一渐近于几乎处处的 $t$。积分即得 (2)，因为剩余 $O(t^{-\nu-1})$ 在无穷端可积。

## 两份外段接缝

把左段与其镜像沿各自端面直接连接，得到时间剖面 $T\operatorname{sech}^d (|v|+\delta)$。相对于三球面常数场，其窗为
$$
       a_\delta(v)=(\cosh\delta+|\tanh v|\sinh\delta)^{-d}.
$$
这是严格正的 Lipschitz 窗，两个闭半球各自可作全局严格正的光滑延拓。令
$$
 \begin{aligned}
     \mathcal Q(a)&=\int_{S^3}\left(a^\nu
                              +\tfrac43|\nabla a^{\nu/2}|^2\right)d\sigma,\\
     \mathcal L_T(a)&=F_P(T,a)-c_P T^{3\nu}\int_{S^3} a^\rho\,d\sigma .
 \end{aligned}
$$
要用的结论是
$$
                \lim_{T\to\infty} T^{-\nu}\mathcal L_T(a_\delta)
                                          =-B_P\mathcal Q(a_\delta).       \tag{3}
$$
不能在固定 $T$ 误差估计中直接用无界的高阶窗导数。

以 $a_*$ 表 $a_\delta$ 的一份固定光滑逼近，取共同正下界，并令 $a$ 取于两者间的线段。以下先给出对**取极限后**可用的一致估计。以 $m_{T,a}$ 表对应磁化密度，$\epsilon=T^{-\nu}$。在任一点 $x$，取所在半球的光滑延拓 $a^x$，在另一半球中也为正，具体对 $a_\delta$ 把 $\tanh v$ 取相应符号，对 $a_*$ 不变。令 $d_x$ 为到缝的球面距离。则
$$
        T^{-h\nu}|m_{T,a}(x)-m_{T,a^x}(x)|
                          \le C\epsilon e^{-c d_x/\epsilon}.        \tag{4}
$$
确实两份窗均在全球有正下界，沿线段作比较。对位置 $x,y$ 的纵向协方差，以 $l$ 表弦距，在 $x$ 为中心的立体坐标内取宽度 $c_1 l$ 的完整正场壳，按[局部壳估计 (4)](sphere.md#无穷远的源可以先截住)，在 $T^\nu$ 放大后的尺度上得上盖
$$
                        C l^{-2h} e^{-c l/\epsilon}.
$$
即使 $y$ 接近对极点，也只需在 $x$ 邻域内完整的壳，余下因子转回即是球面零场二点。两窗之差只在另一侧，且至多 $Cl$，常数来自 $a_\delta$ 的两份延拓。故 (4) 左边至多
$$
       C T^{1-h\nu}\int_{l\ge c_2d_x}
                         l^{3-2h}e^{-c l/\epsilon}\,dl
                         \le C'\epsilon e^{-c' d_x/\epsilon}.
$$
(4) 的常数与光滑逼近的导数无关。

取 $a_*$ 为将 $|\tanh v|$ 换成 $\sqrt{\tanh^2 v+\beta^2}$，$0<\beta<1$。它在球面的一阶导数一致有界，二阶导数的一阶积分一致有界，因 $\beta^2(w^2+\beta^2)^{-3/2}$ 在实轴上的积分为二。对**固定** $\beta$，在两侧 $a^x$ 上各用[正窗局部展开 (4)](curvature.md#去掉源的一阶项)，只留下首项和二阶项。后者的积分只付一阶导数平方及二阶导数的一阶积分。结合 (4) 的积分 $O(\epsilon^2)$，有
$$
     \limsup_{T\to\infty}\sup_a\, T^{2\nu}
       \int_{S^3}\left|T^{-h\nu}m_{T,a}
                              -3\nu c_P a^{3\nu-1}\right|\,d\sigma
                               \le C
$$
其中 $a$ 遍历当前线段，最后的常数与 $\beta$ 无关。对 $\mathcal L_T$ 沿线段微分，故
$$
  \limsup_{T\to\infty} T^{-\nu}
    |\mathcal L_T(a_\delta)-\mathcal L_T(a_*)|
                                      \le C\|a_\delta-a_*\|_\infty .
$$
送 $\beta$ 到零，因 $\mathcal Q(a_*)\to\mathcal Q(a_\delta)$，由[光滑正窗的第二项](curvature.md#在正窗间积分)得到 (3)。这里只传递了曲率系数，没有将光滑正窗的有限部断言延伸到折痕。

## 两端费用的精确相消

按球面 Markov 分隔及反射，未归一外段向量的范数平方为 $e^{F_P(T,a_\delta)}$。于是
$$
      -\log\langle\eta_\delta,U_\delta\eta_\delta\rangle
             =\int_{-\delta}^{\delta} p(q_T(v))\,dv
                          +F_P(T,a_\delta)-F_P(T,1).               \tag{5}
$$
在柱上写 $z_a(v)=(a^\nu\operatorname{sech}v)^{1/2}$，对这里只依赖 $v$ 的两窗有
$$
      \int_{S^3} a^\rho\,d\sigma=4\pi\int_{\mathbb R} z_a^6\,dv,\qquad
      \mathcal Q(a)=\frac{4\pi}3\int_{\mathbb R}
                                  (z_a^2+4|z_a'|^2)\,dv .
$$
后一式是一次分部积分，Lipschitz 窗按光滑逼近也成立。$z_1=z$，$z_{a_\delta}(v)=z(|v|+\delta)$。在 (5) 中代入 (2)、(3)，体积项恰抵消，曲率项中 $z^2$ 同样抵消，仅余 (1) 所列的导数平方。
