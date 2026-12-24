# 严格超过二分之一的共同窗口指数

研究推导，待复核。采用[入口](../../ENTRY.md)的阈值。用[原点格林值及修正积分](shift.md#结论)的 $G_0=U(0),\sigma=J(0)>0$。有绝对常数 $\eta>0$，例如 $\eta=10^{-13}$，使充分大的 $N$ 满足
$$
 \boxed{\qquad
       |\beta_*-(NG_0-\sigma)|+
       \sup_{\alpha\in\partial\{m_*>0\}}
                 |\alpha-(NG_0-\sigma)|
                       \le C N^{-1/2-\eta}.
       \qquad}                                                     \tag{1}
$$
特别有 $0\le\beta_c-\beta_*\le C N^{-1/2-\eta}$。这里仍然没有解决任一固定 $N$ 的阈值重合或排除重入。指数只是用来说明，原来取 $\lambda\uparrow1$ 的界限可以跨过。没有声称在中等分量数上改进可用的数值常数。

事实上在 $|\beta-NG_0|\le C_0,\ \beta\in\mathcal D_N,\ m_*=0$ 有
$$
            \|\beta g-N U+J\|_\infty
                              \le C_{C_0} N^{-1/2-\eta}.             \tag{2}
$$
本页不改变[原来两侧的比较](half.md)在其余温度上的结论。

## 证明

取 $\gamma=10^{-12},\ L=N^{1+\gamma},\ t=N^{-1} L^{-2}$，$e=\beta\mathcal L g-N\mathbf1_0-F$，$U_t=(\mathcal L+t)^{-1}$。以下 $\lesssim_\circ$ 允许任意小固定正幂 $N^\epsilon$。分三段估计 $\|U_t*e\|_\infty$。半径 $A$ 的二进环带在任意平移的 $U_t$ 下总质量至多 $C A^2$。

* $A\le N^{0.499}$ 用[局部常数的抵消](local.md)，代价 $O_*(N^{-0.501})$。
* $N^{0.499}\le A\le N^{0.501}$ 用[平方根环带](annulus.md)的 $O_\circ(1/(N A^{1+1/125}))$，总计 $O_\circ(N^{-0.503})$。环带切分时所有界都允许固定倍数的半径变化。
* 更远处 $F$ 用[三次倒数及对数](shift.md#两个格点核)，$\beta\mathcal Lg$ 用[超过一次幂半径的远端方程](surpass.md)的相对误差 $O_\circ(A^{-2}+L^{-2})$。在 $A\le C L$ 时有 $g\lesssim 1/A$，更远时 $A^{-2}\le L^{-2}$。故合计
  $$
                  \lesssim_\circ N^{-0.501}+L^{-2}\|U_t*g\|_\infty
                          \lesssim_\circ N^{-0.501}+\sqrt N/L.
  $$
  最后用零磁化时的谱红外界 $\|U_t*g\|_\infty\lesssim t^{-1/2}$。

按[逆算子公式](shift.md#逆-laplace-与两端误差)，
$$
   \beta g=N U_t+U_t*F+U_t*e+\beta t\,U_t*g,\qquad
   \|U_t*F+J\|_\infty\lesssim \sqrt t\log(2/t).
$$
最后一项以及用 $U$ 替换 $U_t$ 的费用为 $O(N\sqrt t)=O(\sqrt N/L)$。在 $\lesssim_\circ$ 中取 $\epsilon<\gamma-\eta$ 得 (2)。原点值给 $|\beta-(NG_0-\sigma)|\le C_{C_0} N^{-1/2-\eta}$。由[旧窗口](half.md)及[相界条件](../../input/README.md#哪些温度必须分清)，$\beta_*$ 和有序集每个边界点均满足所需假设，从而得 (1)。
