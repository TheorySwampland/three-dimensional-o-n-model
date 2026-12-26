# 全分量的磁化率倒数与逐项绝对温度响应

研究推导，待复核。取任意固定有限 $N\ge2$，记
$$
                k_N=2/N+4/\sqrt N .
$$
三维最近邻零场模型用[问题定义](../../ENTRY.md#研究问题)的偶周期点积磁化率 $\chi_L$，记 $\chi$ 为零场周期极限中点积二点之和，约定 $1/\infty=0$。则任意 $\beta>0$ 及 $L$ 有
$$
   \boxed{\qquad
       -6(2/N+4/\sqrt N)\ \le\
                 \frac{d}{d\beta}\frac1{\chi_L(\beta)}
           \ \le\ 6(4/\sqrt N-2/N).
          \qquad}                                                   \tag{1}
$$
同样的两常数夹住 $\chi^{-1}$ 在任意两个正逆温度之间的割线斜率。因而 $\chi_L^{-1}$ 在正紧温区间上一致收敛到 Lipschitz 函数 $\chi^{-1}$，其零集为 $\mathcal D_N$。特别不必假设该集合连通。对 $N=3,4$，[倾斜投影的倒数比较](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#二倒数界)已有更好的常数。这里覆盖了此前[有限 $4/3$ 次变差](../pressure/level.md)的其余分量，还可在任何求和前取每条边、每对测试点的绝对值。

## 任意图及任意非负权

有限图，非负标量边强，$g_{xy}=\langle s_x\cdot s_y\rangle$。可对图中未出现的点对取零边强处的导数。给两张非负表 $d=(d_y)$ 与 $\lambda=(\lambda_e)$，定义
$$
       S_d=\max_i (gd)_i,\qquad
       l_i=\sum_{e\ni i}\lambda_e,\qquad
       R_x^e=g_{xi}+g_{xj}\quad(e=ij).
$$
则
$$
 \boxed{\quad
   \sum_{e,y}\lambda_e d_y
      \left|\partial_{J_e} g_{xy}-\tfrac1N R_x^e R_y^e\right|
        \le \frac4{\sqrt N} S_d (gl)_x .
      \quad}                                                       \tag{2}
$$
去掉绝对值内的乘积项，把右侧的 $4/\sqrt N$ 换成 $k_N$ 即可。两式都没有度数限制。

取[两个独立端窗 (6)](twin.md#一条真实边)中的 $u=e_x,f=e_y$ 为单位点窗，$w=e_i+e_j$。把该页的 $G$ 换成 $2g/N$，再用 $m_w\le4$，得
$$
       \left|\partial_{J_e}g_{xy}-\tfrac1N R_x^e R_y^e\right|
                   \le\sqrt{8/N}\, R_x^e\sqrt{R_y^e g_{xy}} .
$$
直接对 $y$ 用 Cauchy，
$$
      \sum_y d_y\sqrt{R_y^e g_{xy}}\le
        \sqrt{\big((gd)_i+(gd)_j\big)(gd)_x}\le\sqrt2\,S_d .
$$
最后 $\sum_e\lambda_e R_x^e=(gl)_x$，故 (2) 成立。被扣的乘积项总和不超过 $2 S_d(gl)_x/N$。

令 $d=\mathbf 1$，$S=S_{\mathbf1}$。取绝对值再加总所得矩阵
$A_{xy}=\sum_e\lambda_e|\partial_{J_e} g_{xy}|$ 实对称且逐项非负。所以对全部 $1\le p\le\infty$，
$$
               \|A\|_{p\to p}\le k_N \|l\|_\infty S^2.              \tag{3}
$$
更一般地，若 $l_i\le d_i$，则 (2) 给同一行中 $(gd)_x$ 的绝对应变总和至多 $k_N S_d(gd)_x$。沿可微的非负边强路径取 $\lambda_e=|\dot J_e|$，只要逐点有 $l\le d$，便得
$$
             \left|\frac1{S_d(t)}-\frac1{S_d(0)}\right|\le k_N t
                   \qquad (d\ne0,\ t\ge0).                         \tag{4}
$$
确实有限个可微函数的最大值在各点的左右斜率由取到最大值的行给出，倒数正且可用对应的单侧导数界。

## 周期图的符号及极限

立方周期图取 $d_y=1$，$\lambda_e=1$，则 $l_i=6$，$S=\chi_L$。此时 $\sum_y R_y^e=2\chi_L$，乘积项总和精确为 $12\chi_L^2/N$。故
$$
          |\chi_L'-12\chi_L^2/N|\le24\chi_L^2/\sqrt N ,
$$
这就是 (1)。还可将 $x$ 行的 $y$ 限于任一窗口，在体极限前始终保留逐项绝对值界。

按[周期阈值与可和性](../../input/README.md#哪些温度必须分清)，在 $\mathcal D_N$ 上 $\chi=\infty$，局部收敛及二点非负给 $\chi_L\to\infty$。在其余点用[周期尾的一致指数界](../response/summable.md)得 $\chi_L\to\chi$。点态收敛加上 (1) 的等度连续即得所述极限与割线界。相同证明也给 $\inf_L\chi_L^{-1}$ 的割线界，不必就此将它与极限混同。

对每个 $\beta\in\mathcal D_N$，任取 $0<b<\beta<c$，都有
$$
     \chi(b)\ge\frac1{6 k_N(\beta-b)},\qquad
     \chi(c)\ge\frac1{6(4/\sqrt N-2/N)(c-\beta)} .
$$
若任一侧也发散，该侧自动成立。上式没有给出 $\chi^{-1}$ 的单调性，亦未排除在某个逆温度之后重新变正。要判定阈值与重入，仍需比 (2) 更有方向的比较。
