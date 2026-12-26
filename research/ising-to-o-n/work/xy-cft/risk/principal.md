# 真边缘上的有界荷系数及两盒互信息

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，用[真角律展开](../record.md)的前提与记号。假设有非零全格距磁极限、分离磁核共形、标准柱曲率 H 一致界及单盒恢复 (P)。$Q_r$ 上的真实边缘为 $\pi_r$，取
$$
      u_k(n)^2=E[z_0^k\bar z_{ne_1}^k],\qquad
      \Lambda_{k,r}(F)=\lim_{n\to\infty}
                        {E[F\bar z_{ne_1}^k]\over u_k(n)^2}.
$$

## 真边缘上的密度

对每个固定 $k\ge1$ 有
$$
 \boxed{\quad
      B_{k,r}=u_k(r)\overline{{d\Lambda_{k,r}\over d\pi_r}},
      \qquad \|B_{k,r}\|_\infty\le C_k,\qquad
      E_{\pi_r}|B_{k,r}|\ge c_k>0 .
       \quad}                                                        \tag{1}
$$
$B_{k,r}$ 带荷 $k$，只依赖 $\partial Q_r$ 真角。$B_{k,r}/u_k(r)$ 在递增真盒上是鞅。

事实上只须测试带荷 $k$ 的 $F$，因为投影到该荷保持 $\Lambda$ 并收缩真边缘一阶范数。取 $n\ge128r$，以 $0,ne_1$ 为心分别给定半径 $l=\lfloor n/4\rfloor$ 的真壳 $\xi,\zeta$。两内盒条件独立。[任意相对角型 (2)](../wire.md)和[硬壳的两面界 (1)](../record.md)给
$$
 \begin{aligned}
   |E[F\mid\xi]|&\le W_k(r,l)\,E[|F|\mid\xi]
                         \le C_k{u_k(n)\over u_k(r)}E[|F|\mid\xi],\\
   |E[\bar z_{ne_1}^k\mid\zeta]|&\le C_k u_k(n).
 \end{aligned}
$$
相乘取期望再送 $n\to\infty$ 即得真边缘上界。下界用[系数总变差 (2)](../record.md#局部系数)。角变换律、边界可测性和鞅性分别由转角不变性、给定壳后的分隔和 $\Lambda$ 的局部相容性得到。还可直接对任意中心的嵌套盒使用，因更换远点方向不改局部系数。

## 相对转角密度的每一荷

取两份真角 $U,V$，分别支于中心 $x,y$、半径 $r,s$ 的完整盒，$n=|x-y|_\infty\ge128\max(r,s)$，设
$$
   \rho={\max(r,s)\over n},\quad \tau={rs\over n^2},\quad
   D_k={u_k(n)^2\over u_k(r)u_k(s)},\quad
   c_k(x,y)={E[z_x^k\bar z_y^k]\over u_k(r)u_k(s)}\asymp_k D_k .
$$
最后的可比性由[分离二点全格距收敛](../harmonic.md)及有限距离严格正性。联合律为 $P$，边缘积为 $Q=\pi_r\otimes\pi_s$，$p=dP/dQ$，令
$$
  p_0=\int p(e^{\mathrm i\theta}U,V)\,{d\theta\over2\pi},
  \quad p_0 C_k=\int e^{-\mathrm ik\theta}p(e^{\mathrm i\theta}U,V)
                                                   \,{d\theta\over2\pi}.
$$
在零分母处取零。对任一 $1\le q<\infty$ 存在 $\eta_k>0$ 使
$$
 \boxed{\quad
   \|C_k\|_\infty\le C'_k D_k,\qquad
   \big\|C_k-c_k(x,y) B_{k,r}(U)\overline{B_{k,s}(V)}\big\|_{L^q(Q)}
                            \le C'_{k,q}D_k\,\rho^{\eta_k/q}.
       \quad}                                                        \tag{2}
$$
事实上给定上述两壳，再各给定一张真角表模去共同旋转后的轨道。两转角条件独立，它们的第 $\pm k$ 个 Fourier 系数的模分别被 $W_k(r,l),W_k(s,l)$ 控制。因此相对转角的该系数之模至多 $C'_k D_k$。只给定两条轨道时仍成立，由共同旋转不变性这就是 $|C_k|$。

[两盒的荷展开 (3)](../record.md#多盒上各固定非零荷)中 $\mu_{(k,-k)}$ 的密度正是 $p_0\bar C_k$，故 (2) 的第二式在 $q=1$ 且 $C_k$ 换成 $p_0 C_k$ 时成立，幂可取任意 $0<\eta<g_k$。由[两盒半周商](double.md)及进一步圆周平均，
$\|p_0-1\|_1\le C\tau^{2\gamma}$，$\gamma>1/2$。用第一式去掉 $p_0$，再由 (1) 插值即得 (2)。此处未要求完整密度 $p$ 有一致二阶矩。

## 真盒互信息和任意私有报告

下文略去首荷下标，记 $D=D_1$，$c=c_1(x,y)$，$B_r=B_{1,r}$，$b_r=E_{\pi_r}|B_r|^2$。令
$$
               K=2c\Re(B_r(U)\overline{B_s(V)}).
$$
令 $A,H$ 分别由 $U,V$ 通过任意私有通道给出，随机数相互独立。用同一通道扩充 $P,Q$，在 $L^2(Q)$ 中令 $\Pi=E_Q[\,\cdot\mid A,H]$。存在 $\delta>0$，一致有
$$
 \boxed{\begin{aligned}
    I_P(U:V)&=c^2 b_r b_s+O(D^2\rho^\delta),\\
    I_P(A:H)&=\tfrac12\|\Pi K\|_2^2+O(D^2\rho^\delta),\\
    I_P(U:V)-I_P(A:H)&=\tfrac12\|K-\Pi K\|_2^2+O(D^2\rho^\delta).
 \end{aligned}}                                                      \tag{3}
$$
第一式的主项与 $D^2$ 双向可比。若记 $\widehat B_r=E[B_r\mid A]$、$\widehat B_s=E[B_s\mid H]$，则 $\Pi K=2c\Re(\widehat B_r\overline{\widehat B_s})$。只要一侧通道保持共同旋转作用，第二式主项简化为
$c^2 E|\widehat B_r|^2 E|\widehat B_s|^2$，因为该侧二次复矩为零。特别地，无论 $A$ 是否保持转角，
$$
       I_P(U:V\mid A)=c^2 b_s\, E|B_r-\widehat B_r|^2
                                      +O(D^2\rho^\delta).           \tag{4}
$$

为证这些式子，取 $g=2\Re C_1$。由 (1)(2)，
$\|g\|_\infty+\|K\|_\infty\le CD$ 且 $\|g-K\|_2\le CD\rho^{\eta_1/2}$。由[首荷信息式 (2)](harmonic.md#观测只在一个端保持反号)，任意私有通道可取误差 $O(\tau^{3\gamma})$。因 $\Delta<3/4$、$\gamma>1/2$，可选 $\Delta<h'<3\gamma/2$。正规变化给 $D\ge c'\tau^{h'}$，故 $\tau^{3\gamma}\le C D^2\rho^{2(3\gamma-2h')}$。由正交投影收缩可把 $g$ 换为 $K$。恒等通道与相减分别给第一、三式。

## 近似联合律的相对熵

若 $\rho$ 充分小，则 $L=(1+K)Q$ 为正概率律，与 $P,Q$ 有相同的两份边缘，且
$$
                D_{\rm KL}(P\Vert L)\le C D^2\rho^\delta .          \tag{5}
$$
这里及后文可缩小 $\delta$。确实，按[半周商的近似律](interactive.md#独立预测的剩余部分)，$L_0=(1+g)Q$ 满足
$D_{\rm KL}(P\Vert L_0)\le C\tau^{4\gamma}\log^2(2/\tau)$。用熵变分界一次，
$$
 \begin{aligned}
   D_{\rm KL}(P\Vert L)
    &\le 2D_{\rm KL}(P\Vert L_0)+\log\int {dL_0\over dL}\,dL_0\\
    &\le 2D_{\rm KL}(P\Vert L_0)+
                           \int{(g-K)^2\over 1+K}\,dQ .
 \end{aligned}
$$
最后用 (2) 即可。由数据处理，任意联合读数均保留 (5) 的上界。
