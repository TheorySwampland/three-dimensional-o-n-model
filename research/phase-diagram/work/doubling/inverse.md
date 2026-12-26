# 逐项绝对响应的三点乘积界

研究推导，待复核。有限零场铁磁图，任意固定有限 $N\ge2$，记 $g_{xy}=\langle s_x\cdot s_y\rangle$。对边 $e=ij$，写 $R_x^e=g_{xi}+g_{xj}$。点对未出现在图中时也可在零边强处取右导数。

## 单边及求和

有
$$
 \boxed{\quad
       \left|\partial_{J_e}g_{xy}-\tfrac1N R_x^e R_y^e\right|
                   \le\sqrt{8/N}\sqrt{R_x^e R_y^e g_{xy}} .
        \quad}                                                     \tag{1}
$$
直接取[双窗式 (6)](twin.md#一条真实边)的 $u=e_x,f=e_y$ 为单位点窗，$w=e_i+e_j$。把该页的 $G$ 换成 $2g/N$，再用 $m_w\le4$ 及 $D(f)\le2G_{wf}G_{uf}$。

给非负表 $d=(d_y)$，设 $S_d=\max_i(gd)_i$。因 $\sum_y d_y R_y^e\le 2S_d$，用 Cauchy 得
$$
    \sum_y d_y
      \left|\partial_{J_e} g_{xy}-\tfrac1N R_x^e R_y^e\right|
        \le \frac4{\sqrt N}\sqrt{R_x^e S_d (gd)_x} .                \tag{2}
$$
特别对三维立方周期图，
$$
   \left|\chi_L'-12\chi_L^2/N\right|
       \le \frac{4\chi_L}{\sqrt N}\sum_e\sqrt{R_0^e}.
$$
若在大小为 $n$ 的边集上求和，根号和至多 $\sqrt{6n\chi_L}$。这里保留了短键的空间分布。

## 一次倒数仍缺的估计

此前一版在 (1) 中误将 $\sqrt{R_x^e}$ 当成 $R_x^e$，应撤去由此推出的全分量 $\chi^{-1}$ 一致 Lipschitz 及逐项绝对响应的磁化率平方界。由 (2) 直接求和会多出根号和，不能以 $\sum_e R_0^e=6\chi_L$ 代替。对 $N=3,4$ 可继续用[倾斜投影的倒数比较](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#二倒数界)。全分量另见[有限 $4/3$ 次变差](../pressure/level.md)。
