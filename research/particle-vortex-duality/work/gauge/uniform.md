# 无速度条件的长波四阶首项

**研究推导，待复核。** 取[整段质量与共同子列](../diagonal/segment.md#结论)，$t$ 在 $(-\infty,4\kappa)$ 的任意固定紧区间内，$\lambda=\sqrt{1-t/(4\kappa)}$，$\mu=\sqrt{8\kappa}$。$\ell\to\infty$，$e=\exp(-\ell)/\sqrt d$，每次先得连续聚点 $Y=J/c_e,\ T^\circ$，$c_e=e/(2\pi)$。对连续坐标长度 $L\to\infty$ 不加相对 $e$ 的速度条件。写 $h_L(x)=h(x/L)$。

## 结论

对任意固定实光滑紧支或 Schwartz 测试，有
$$
\boxed{\begin{aligned}
-\frac{\operatorname{Cov}(Y(h_L)Y(g_L),T^\circ(\varphi_L))}
 {eL}
 &= \frac{4}{\mu^2\lambda^4}
    \int\operatorname{curl}h\cdot\operatorname{curl}g\,\varphi+o(1),\\
\frac{L}{e^2}\kappa_4(Y(h_L))
 &=\frac{12}{\mu^2\lambda^8}
     \int |\operatorname{curl}h|^4+o(1).
\end{aligned}}\tag{1}
$$
误差对上述紧区间和聚点一致，四点可极化。若 $\chi$ 为 $J$ 的横向二次系数，$Z_L(h)=J(h_L)/\sqrt{\chi L}$，则
$$
\frac{L^3}{e^2}\kappa_4(Z_L(h))
=\frac{12}{\mu^2\lambda^4}\int|\operatorname{curl}h|^4+o(1).
\tag{2}
$$
这里用 $\chi/c_e^2=\lambda^{-2}+O(e^2)$，由[两个时间差的比较](vector.md#命题)及[质量紧集上的换算](../diagonal/uniform.md)得到。

## 三槽极限的界

记 $K_L(h,g;\varphi)$ 为 (1) 第一行左侧。由[逐点负性与齐次乘子 (2)–(3)](conditional.md#逐点负性)，有
$$
|K_L(h,g;\varphi)|\le C\|\operatorname{curl}h\|_2
         \|\operatorname{curl}g\|_2\|\varphi\|_\infty .
\tag{3}
$$
这也允许 $\varphi=1$，用全空间盒和解释。对三份光滑紧支测试先考虑任意同时变化的子列，令 $\lambda\to\lambda_0>0$，取三线性分布极限。由 (3)，把 $h_L$ 改为
$$
h_L'=\lambda^{-2}(\lambda^2-\Delta)h_L
$$
只产生 $O(L^{-2})$ 的误差，$g_L$ 同理。用实际的 $\lambda$ 作此截肢。

另一项输入是[长波上界 (2)](envelope.md#连续窗四阶响应的上界)。按[质量紧集上的重标](../diagonal/exchange.md#上界和子列)，$e'=e/\sqrt\lambda$，$Y(h_L)=\lambda^{-3/2}Y'(h_{\lambda L})$。常数一致，因为固定粗层在新单位中仍处于正紧区间，选择较细的固定层可同时满足所需上界。故
$$
\kappa_4(Y(h_L))\le \frac{e^2}{L}
\left[\left(\frac{12}{\mu^2\lambda^8}+o(1)\right)
  \int|\operatorname{curl}h|^4+O_h(L^{-2})\right].
\tag{4}
$$
同样对 $h_L'$ 一致，因其未伸缩剖面是 $h$ 与 $L^{-2}\Delta h$ 的有界组合，前述估计只用固定的 Schwartz 半范数。

## 支撑与定标

若三窗中一窗与另两窗沿某坐标有固定正距离，则在原坐标中有宽度至少 $cL$ 的空带。使用[共同反射谱隙](../diagonal/segment.md#结论)。以下先把读数放在紧靠各自组的反射面，所得两端范数再乘时间传播的指数衰减。

* 一枚矢量单独在外时，$Y(h_L')$ 的反射范数至多 $C e L^{3/2}$。因为跨镜协方差的自由部分精确为零，剩下的普通乘子误差为 $O(e^2)$。另一侧 $Y(g_L')T^\circ(\varphi_L)$ 的二阶范数至多 $C L^3$，由矢量次高斯界和[标量指数矩 (3)](../diagonal/segment.md#结论)对 $L^{-3/2}\varphi_L$ 使用。除 $eL$ 后只剩 $L$ 的固定幂。
* 标量单独在外时，$Y(h_L')Y(g_L')$ 减去均值的反射范数至多 $C(e L^{-1/2}+e^2 L^3)$。平方中的四阶截断量用 (4) 和[两对正性](duplicate.md#四阶张量及连续极限)，两个跨侧二点各付 $C e^2 L^3$。标量的普通二阶范数至多 $C L^{3/2}$，除 $eL$ 后仍为固定的多项式界。

因此在任何这种构形上 $K_L$ 趋于零。三点不全相同，必有坐标轴使一个最外点能与另外两点严格隔开。三线性极限遂只支在全对角。平移不变性使其为常系数相对导数的和。共同伸缩下 (3) 的代价恰为一次长度幂，故无论放大还是缩小，均只允许总次数二。把导数移到两个矢量上，再用守恒和立方对称，如[局部形式](amputation.md#局部形式)，剩下
$$
c\int\operatorname{curl}h\cdot\operatorname{curl}g\,\varphi .
$$

为确定 $c$，可把 $\varphi$ 换成一。确实取光滑截断，在两矢量窗外仍有固定宽度为一的区域，再于其外裁掉。对漏掉的部分按未伸缩坐标的单位盒求和。第二项的中心化两矢量态反射范数保留因子 $e$，各盒只用标量方差，距原窗至少 $L$ 的尾和乘任何固定多项式仍趋零。截肢前后的差直接由 (3) 控制。

由[齐次导数 (4)–(5)](../diagonal/segment.md#结论)，质量导数乘子与
$$
\Pi_T(p)\frac{|p|^2}{2\kappa(|p|^2+\lambda^2)^2}
$$
之差对 $\mathcal K_e(\cdot,\cdot;1)$ 为 $O_\xi(e^{1-\xi}\min(1,|p|^2))$，任意 $0<\xi<1$。此处取的是两倍物理质量导数。零频的加强由两阶动量导数、反演和守恒得出。代 $p\mapsto p/L$ 并除以 $L$，误差仍为 $o(1)$，主项给 $c=4/(\mu^2\lambda_0^4)$。由子列任意性及 (3) 的稠密延拓，得 (1) 第一行。

## 四阶下界与条件响应

由[整段的标量极限](../diagonal/segment.md#结论)，
$$
\frac1{L^3}\operatorname{Var}T^\circ(\varphi_L)
=\frac{4}{\mu^2}\|\varphi\|_2^2+o(1).
$$
也可只用标量零频率的一致极限以及共同隙给出的乘子等度连续性。取 $\varphi=|\operatorname{curl}h|^2$，应用[条件三倍方差 (4)](amputation.md#模长固定后的正性)及 (1) 第一行，即得与 (4) 一致的下界。旋度零时直接用守恒。这证明 (1)–(2)。

特别地，按[给定模长后的极限顺序](conditional.md#条件二次矩)，令 $Q$ 为真实二次型，$V_\rho$ 为给定全部细模长的条件二次型，有
$$
\frac{\sqrt L}{e}
\big[V_\rho(h_L,g_L)-Q(h_L,g_L)\big]
+\frac{1}{\lambda^4 L^{3/2}}\,
 T^\circ\!\left((\operatorname{curl}h\cdot\operatorname{curl}g)_L\right)
\ \longrightarrow\ 0\qquad\text{于 }L^2 .
$$
对角槽将平方展开，条件方差用 (1) 第二行除三，混合项用第一行，标量项用上式，三者相消。最后极化。$L$ 是弱耦合列上对每个连续理论另取的观察长度，与细粗格距之比没有关系。
