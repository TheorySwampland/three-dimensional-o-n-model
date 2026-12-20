# 纵向正定比较在零场的集中项

取[远场谱](clipped-spectrum.md#普通自由中心)中的自由盒、有限削弱及远场列 $D=D_L$。以下允许 $D$ 的零区包含任意预先固定的有限窗。取支撑在该窗的非负列 $b$，$X_b=\sum b_i s_i^1$。以下的 $\eta_p,\pi_p$ 已包括固定的有限削弱。写
$$
 m_b(h)=\langle X_b\rangle_h,\qquad
 f_\omega(x)=\frac1x\partial_x\log\omega(e^{x X_b})
       \quad(\omega=\eta_p,\pi_p).
$$
左式下标是整个实场列。右式在零点取连续值。定义偶函数
$$
   F_L(x)=\frac{m_b(x(b+D))-m_b(x b)}{x},
       \qquad S_L(x)=\frac{m_b(xD)}{x}.
$$
两式都可在零点连续定义。若
$$
             I_L(b)=\int_0^1 S_L(x)\,dx
$$
沿子列收敛到有限的 $I(b)$，则在缓增分布意义下
$$
      \boxed{\qquad
         F_L\longrightarrow
              2 I(b)\,\delta_0+f_{\pi_p}-f_{\eta_p},
             \qquad\text{右侧为正定分布。}                          \tag{1}
$$
$I_L(b)$ 是以各点 $b_i$ 加权的[单点纵场积分](../embedding/association/center.md)，使用本页的远场和削弱。只要沿同一列各点积分收敛，$I(b)$ 便是 $b$ 的线性函数。

确实，由[纵向正定核](../dimer-hit/cubic/pencil-angle.md#纵向的正定核)，
$$
       F_L(x)=\int_0^1
         \operatorname{Cov}_{x(b+tD)}(X_b,X_D)\,dt
$$
正定，因对 $t>0$ 可把第二组窗先取成 $tD$。有限盒中可以直接积分。对每个固定 $x\ne0$，由正场选择及有限重权，
$F_L(x)\to f_{\pi_p}(x)-f_{\eta_p}(x)$，$S_L(x)\to0$。另一方面
$$
                |F_L(x)-S_L(x)|\le 2\left(\sum_i b_i\right)^2 .
$$
分别在空背景和 $xD$ 背景添加 $xb$，沿程的导数都是方差。又 $0\le S_L(x)\le \sum b_i/|x|$，非负性由同向场符号条件得到。故 $S_L$ 的有限集中只在零处，支配收敛给出 (1)。特别地，对于恰在零处消失的 Schwartz 试验，$F_L$ 的极限右侧去掉 $\delta_0$ 后仍成立，无需假设 $I_L$ 有界。

## 局部零点的定量比较

取 $b\ne0$，用 $\mathrm i\rho_{\omega,j}$ 表示 $\omega(e^{x X_b})$ 的全部上半平面零点，重复计数。两态都能从有限铁磁图取极限，故由[锥管定理](../continuity/cone-source.md)，$\rho_{\omega,j}$ 为正实数。整个函数为偶函数且指数型有限，原点值一，因此
$$
      \sum_j \rho_{\omega,j}^{-2}<\infty,\qquad
      f_\omega(x)=2\sum_j (x^2+\rho_{\omega,j}^2)^{-1}.
$$
这是偶函数的 Hadamard 分解。用 Fourier 约定 $\widehat f(\xi)=\int e^{-\mathrm i\xi x}f(x)\,dx$，(1) 给任意 $\xi>0$
$$
  \boxed{\quad
    \liminf_L I_L(b)\ge
        \pi\left(\sum_j\frac{e^{-\rho_{\eta_p,j}\xi}}{\rho_{\eta_p,j}}
                 -\sum_j\frac{e^{-\rho_{\pi_p,j}\xi}}{\rho_{\pi_p,j}}\right).
       \quad}                                                        \tag{2}
$$
若下极限有限，先取实现它的子列。两个 $f_\omega$ 的 Fourier 变换各为有限正测度，在零点以外有上式所给级数乘 $2\pi$ 的连续密度。总质量收敛由倒数平方和给出。于是正定性逐点给出所求界。

在 $X_b=X_i+X_j$ 且 $\eta_p(C_{ij})>\pi_p(C_{ij})$ 时，(2) 右侧作为 $\xi$ 的函数必在某处为正，因为从零到无穷积分得到
$$
                 \tfrac\pi2(f_{\eta_p}(0)-f_{\pi_p}(0))
                   =\frac\pi N(\eta_p(C_{ij})-\pi_p(C_{ij})) .
$$
这里 $C_{ij}=s_i\cdot s_j$。以上是正集中量的下界，不能单凭有限图纵向正定性将该量去掉。
