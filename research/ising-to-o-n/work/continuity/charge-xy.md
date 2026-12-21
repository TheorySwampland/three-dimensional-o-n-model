# XY 有序相的稀荷能量

固定三维最近邻 XY 模型，$\beta>0$。对边长 $L$ 的正方形横截面取自由或周期侧壁，面积 $A=L^2$。写 $g_L(u)=A^{-1}\max_j\{uj-E_L(j)\}$ 为无限时间的单平面增压，$\rho$ 为体刚度。以下为研究证明，待复核。

## 结论

有常数 $C_\beta$，使 $0<u\le1/4,\ Lu$ 充分大时
$$
                \boxed{\qquad
      \frac{2g_L(u)}{u^2}\ge\rho-\frac{C_\beta}{\sqrt{Lu}} .
                       \qquad}                                      \tag{1}
$$
因此在每个固定有序温度，沿任意 $L\to\infty,\ |q|/L\to\infty,\ |q|/L^2\to0$，
$$
 \boxed{\qquad
      E_L(q)\sim q^2/(2\rho L^2),\qquad
          \Delta E_L(|q|)\sim |q|/(\rho L^2).
      \qquad}                                                       \tag{2}
$$
若取整数时间周期 $a$，另有 $a |q|/L^2\to\infty$，则在上述两种侧壁下，
$$
        -\log\Pr(W=q)\ \sim\ -\log\Pr(|W|\ge|q|)
                                \ \sim\ a q^2/(2\rho L^2).           \tag{3}
$$
特别取 $a=L$ 时不需另加时间条件。这补充了[三分量及以上的结果](charge-ordered.md)，无需把单平面转动共轭为负转动。在零磁化温度 $\rho=0$，(1) 本身不给正下界。

## 一　从大平板保留有限面积

先取自由侧壁。记 $Z_n(\alpha)=T^n(\mathbf0,\boldsymbol\alpha)$，两端相隔 $n$ 键，各端上自旋角相同，层内权各计一半。写 $t_n=-(\log Z_n)''(0)$。有
$$
          \rho-C_\beta n/L\le n t_n/A\le\beta
                    \qquad(32\le n\le L/8).                         \tag{4}
$$
上界用角差均摊。下界取不超过 $L$ 的最大 $b=8R+1$，先在边长 $b$ 的子截面使用[周长误差 (1)](../large-charge/rim.md#平板曲率和自由柱曲率的周长误差)。记 $s_n$ 为固定 $n$ 时体面积极限的单位面积曲率，得到
$$
       t_n\ge t_n(B_R)\ge b^2 s_n-C(b/n)\mathcal T_{\lfloor n/8\rfloor}
                         \ge b^2\rho/n-C_\beta b .
$$
第一步是[相位 Rayleigh 比较](../lee/phase/rayleigh.md#任意偏移的比较)。末步用[平板刚度公式 (1)](../large-charge/slab.md#结论)的 $n s_n\ge\rho$，标准短柱的 $\mathcal T_r\le C_\beta r$ 仍由均摊角差。$L-b$ 有界，得 (4)。

## 二　在有偏移的核中只留下少数步

由[角流二次下界](cumulant.md#共同无向图)，
$$
            \log\frac{Z_n(-\mathrm i n u)}{Z_n(0)}
                                     \ge n^2 u^2 t_n/2 .              \tag{5}
$$
两端角差在时间边上等分。相应时间转移 $T_u$ 在第 $j$ 荷为 $e^{u j}T$，仍正自伴。取偶数 $2\le k<n$，有
$$
      Z_n(-\mathrm i n u)\le
                  \|T_u\|^{n-k} Z_k(-\mathrm i k u).
$$
确实把两端点质量各先经过 $k/2$ 步，再用中段算子范数。时间边均摊后逐边取模给
$$
      Z_k(-\mathrm i k u)\le Z_k(0)
                         \exp\{\beta k A(\cosh u-1)\}.
$$
原无偏移首值 $\lambda_0$ 及相应单位正向量 $\psi_0$ 满足
$$
     Z_n(0)\ge\lambda_0^n\psi_0(\mathbf0)^2,\qquad
     Z_k(0)\le\lambda_0^k\psi_0(\mathbf0)^2
                                \exp\{2(\log2)t_k\}.
$$
这是[对齐端的精确归一化 (3)–(4)](../lee/spectrum.md#对齐边界的精确归一化)，证明只用有限连通截面。取 $\|T_u\|=\lambda_0 e^{A g_L(u)}$，合并并用 $g_L(u)\ge0$，得到
$$
    \frac{n t_n}A\le
       \frac{2g_L(u)}{u^2}
          +C_\beta\left(\frac kn+\frac1{u^2 n k}\right).             \tag{6}
$$
取 $k$ 为 $1/u$ 附近的偶数，$n=\lfloor\sqrt{L/u}\rfloor$。只要 $Lu$ 足够大，就能在 (4) 使用，三项误差均为 $O_\beta((Lu)^{-1/2})$。这证明自由侧壁的 (1)。加上横向周期边后，按[纯虚偏移单调性](../lee/potential.md#纯虚偏移的单调性)，$g_L(u)$ 只会增大，故 (1) 保留。

## 三　两种侧壁的上界

在任意 $u_L\downarrow0$ 时，按[角偏移倍增](charge-ordered.md#一同时放大角偏移和单点扰动)将有限截面的 $u_L$ 倍增到固定的 $[s,2s]$ 内。两种侧壁的增压在该区间一致趋于体极限 $g$。因此
$$
   \limsup_L 2g_L(u_L)/u_L^2\le\max_{s\le v\le2s} 2g(v)/v^2
                                 \ \longrightarrow\ \rho .
$$
令 $x=|q|/L^2$，对每个固定 $t$ 有 $g_L(t x)/x^2\to\rho t^2/2$，由 (1) 及偶性即得。有序时 $\rho>0$，按[有限截面取对偶及两侧割线](charge-ordered.md#二有限截面的相对能量)得到 (2)。再用[两层热迹 (1)](heat-cost.md#一不需要控制绕数的热迹上界)在两种侧壁的 $H_L(\delta a)=O_{\beta,\delta}(L^2/a)$。因 $a|q|/L^2\to\infty$，这项为 $o(a q^2/L^2)$，在[绕数比较 (3)](heat-cost.md#二立方体中单个绕数事件)余留 $\delta a$ 步，令 $\delta\downarrow0$，得 (3)。
