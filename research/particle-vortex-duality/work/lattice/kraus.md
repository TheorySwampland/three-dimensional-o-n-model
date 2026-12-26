# 分离小盒的换荷通道精确相加

**研究推导，待复核。** 取[实时间点场强交换](strong.md#结论)的同一 GG 配平点及所有输入。总能量 $H\ge0$，总磁荷 $\boldsymbol Q$，真空 $\Omega$ 的两者均为零。令 $D_1,\ldots,D_n$ 为有限个闭包间留正类空余量的直立双锥。下述公式只要求小时间平移后不同盒中的 Kraus 元及其伴随仍对易，实际可用强交换。

## 结论

每盒取可数个 $K_{ia}\in\mathfrak F(D_i)$，令
$$
           \sum_a K_{ia}^* K_{ia}=1,\qquad
           \mathcal L_i(X)=\sum_a K_{ia}^* X K_{ia}.
$$
和按强拓扑，$\mathcal L_i$ 是正规保幺完全正映射。记
$$
      K_{\mathbf a}=\prod_i K_{i a_i},\qquad
      E_i=\sum_a\|H^{1/2}K_{ia}\Omega\|^2 .
$$
若各 $E_i<\infty$，则
$$
    \boxed{\quad
          \sum_{\mathbf a}\|H^{1/2}K_{\mathbf a}\Omega\|^2
                                       =\sum_i E_i .
          \quad}                                                   \tag{1}
$$
不要求各 $K_{ia}$ 有界能量差商，也不预设合成后在能量型域。

若每个 $K_{ia}$ 有确定整数荷 $q_{ia}$，且 $\sum_a |q_{ia}|\|K_{ia}\Omega\|^2<\infty$，则合成后的期望总荷亦为各自之和，
$$
        \sum_{\mathbf a}(\sum_i q_{i a_i})\|K_{\mathbf a}\Omega\|^2
                         =\sum_{i,a}q_{ia}\|K_{ia}\Omega\|^2 .       \tag{2}
$$
因为每个位置的 Kraus 标号边缘分布保持不变，可先对其它指标作非负求和。各联合读数是确定总荷向量的概率混合，不要求不同盒的标号独立。

## 局部时间移位

写 $U(s)=e^{isH}$，$\alpha_s=\operatorname{Ad}U(s)$，
$$
               D_i(s)=\sum_a K_{ia}^* \alpha_s(K_{ia}).
$$
这是两个等距列算子的配对，强收敛且范数至多一，$D_i(s)^*=\alpha_s(D_i(-s))$。对充分小的 $|s|$，$i\ne j$ 有
$$
      \mathcal L_j(D_i(s))=D_i(s),\qquad
      \mathcal L_j\big((D_i(s)-1)/s\big)=(D_i(s)-1)/s
                                                \quad (s\ne0).
$$
同样固定每份有界 $K_{ia}^*\alpha_s(K_{ib})$ 及其差商。合成的 Kraus 列仍等距，对这些 $s$ 逐项重排，有
$$
     \sum_{\mathbf a}K_{\mathbf a}^*\alpha_s(K_{\mathbf a})
                                            =\prod_i D_i(s).        \tag{3}
$$
可先取有限小矩形和，因两边均有一致有界的强极限而成立。

## 只取真空上的一阶差商

设 $\nu_i$ 是 $\sum_a (K_{ia}\Omega,\mathbf1_{dE}(H)K_{ia}\Omega)$。这是非负半轴上的概率测度，第一矩恰为 $E_i$。由列等距及真空不变性，
$$
 \begin{aligned}
     (\Omega,(D_i(s)-1)\Omega)&=is E_i+o(|s|),\\
       \|(D_i(s)-1)\Omega\|^2&\le
             \int |e^{isE}-1|^2d\nu_i(E)=o(|s|).
 \end{aligned}
$$
后式除以 $|s|$ 时用 $C E$ 支配。伴随在真空上也有同一估计。因而在 (3) 中展开 $D_i(s)=1+(D_i(s)-1)$，凡有两份以上的差，最左端和最右端各付 $o(\sqrt{|s|})$，中间算子范数至多二。给合成后的能量概率测度 $\nu$ 得
$$
      F(s)=\int e^{isE}d\nu(E)
           = 1+is\sum_i E_i+o(|s|).
$$
最后无需假定 $\nu$ 已有一阶矩。对 $\epsilon>0$，
$$
     \int_0^\infty e^{-u}\frac{\operatorname{Im}F(\epsilon u)}
                                     {\epsilon}\,du
                   =\int\frac{E}{1+\epsilon^2 E^2}\,d\nu(E).
$$
左边被积函数按 $C u e^{-u}$ 支配，由零处估计及 $|F|\le1$，右边按正能量单调收敛。送 $\epsilon\downarrow0$ 得 (1)。
