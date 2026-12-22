# 放大一次以后仍有界的误差

**研究推导，待复核。** 用[条件横向响应](projection.md)的记号及条件。先在单一 Yukawa 核 $G(x)=c e^{-m|x|}/|x|$ 上，$m\ge0$，令 $L=(-\Delta+m^2)/(4\pi c)$。固定实光滑紧支 $q$，支在 $\{f>0\}$ 内，取
$$
    h=L(p q),\qquad \theta=h/f,\qquad u=L(p q^2),\qquad
    A=f\theta^2,\quad D=f(\theta-q)^2,\quad B=A-u-D .
$$
在 $f=0$ 处 $\theta$ 取零。$h,u$ 光滑受控且 $q=(G*h)/p$。[乘积法则](energy.md#磁线性投影的记法)给 $B=p|\nabla q|^2/(2\pi c)$。这些量与 $\theta,q$ 的极化允许有号。记
$$
 \begin{gathered}
      R=W_a(h,h)-X^\circ_u,\qquad S_g=t(X_g-\widehat X_g),
           \qquad \lambda=2/N,\qquad T=P_{XY}-\lambda I,\\
      B_g=\frac{D_T^\circ(g/p)}{\alpha(1-\lambda)}-tX_g^\circ,
                         \qquad \widehat B_g=B_g+S_g .
 \end{gathered}
$$
此处带下标的 $B_g$ 是随机误差，不带下标的 $B$ 是确定窗。$D_T$ 用二荷单位 $m_R^{-1}$。以下等式在每个固定 $t>0$ 先取热力学和格距极限的任一共同聚点成立。范数为整图带场二阶范数，内积不另中心化。

## 固定场强的平方等式

令 $\ell=(\theta-q)^2$，$Z=3A-D-3u=3B+2D$。则
$$
 \boxed{\begin{aligned}
 3\|t R\|^2+2\langle B_Z,tR\rangle
         &+\tfrac12\mathbb E_t\operatorname{Var}_n
                         (V_n(\theta)-N(\ell))\\
      &=3\|S_A\|^2-2\langle S_A,S_D\rangle+\|S_D\|^2 .
 \end{aligned}}                                                       \tag{1}
$$
特别有
$$
   \sup_{t\ge1}\limsup_{\rm 格距}
       \left(t^2\mathbb E_t|R|^2
                 +\mathbb E_t\operatorname{Var}_n
                          (V_n(\theta)-N(\ell))\right)<\infty .     \tag{2}
$$
若将 $q^2$ 和 $\theta^2$ 等二次项极化成 $q_1q_2$ 和 $\theta_1\theta_2$，分别对 $q_1\pm q_2$ 用 (2) 后相减即可得有号双线性上界。

为证 (1)，先记[原场磁链](../longitudinal/response.md#条件三阶响应)给出的三式
$$
   \langle B_g,Y_h^2\rangle=G(g,u),\qquad
   \langle B_g,X_k^\circ\rangle=0,\qquad
   \|B_g\|^2=
       \frac{\operatorname{tr}(T^2)}
             {4\alpha^2(1-\lambda)^2}(g/p,g/p)_K .
                                                                    \tag{3}
$$
在格点用真实中心量，$D_T^\circ$ 只读振幅，所以 $\widehat B_g=B_g+S_g$。由条件期望及 $X_g^\circ$ 与 $Y_h^2$ 在整图的极限协方差为零，
$$
 \begin{aligned}
      t\mathbb E_t\operatorname{cum}_a(X_g,Y_h,Y_h)
             &=-\langle W_a(h,h),X_g^\circ\rangle ,\\
      \langle R,X_g^\circ\rangle
             &=-t^{-1}\langle B_g,R\rangle .
 \end{aligned}                                                       \tag{4}
$$
具体地，$\langle B_g+S_g,Y_h^2\rangle=t^{-1}\langle B_g,W_a(h,h)\rangle$，再用 (3) 即为第二式。这里先固定 $t$，尚未丢掉任何 $1/t$ 阶项。

在[计数读数的恒等式 (4)](current.md#源边上的任意有号测试)的右边，保留[四次项](projection.md#角流的四次项)计算中全部纵向条件协方差及三阶响应。若写 $W=W_a(h,h)$，则
$$
 \begin{aligned}
 \mathbb E_t Q(\theta)
    &=t^2\int fp(\theta^4-4\theta^3 q)
               +3\|S_A\|^2+6t^2\langle W,X_A^\circ\rangle
                                     -3t^2\|W\|^2,\\
 \mathbb E_t\partial_z K_z(\theta)|_0
    &=t^2\int Dp(\theta^2-2\theta q)
               +\langle S_A,S_D\rangle+t^2\langle W,X_D^\circ\rangle.
 \end{aligned}                                                       \tag{5}
$$
余下源边计数的一半方差为 $t^2\int fp\ell^2+\|S_D\|^2$。把 $W=R+X_u^\circ$ 代入。含 $t^2$ 且不含 $R$ 的确定项由[无跳跃的恒等式](energy.md#能量恒等式)相消。剩下的交叉项是 $2t^2\langle R,X_Z^\circ\rangle$，按 (4) 即得 (1)。

对 (1) 配方还可写成
$$
   3\|tR+B_{Z/3}\|^2+
            \tfrac12\mathbb E_t\operatorname{Var}_n(V_n(\theta)-N(\ell))
       =3\|S_{A-D/3}\|^2+\tfrac23\|S_D\|^2+3\|B_{Z/3}\|^2 .
$$
(3) 和条件收缩 $\|S_g\|\le\|B_g\|$ 于是给 (2)。用条件均值代替第一项里的随机量时可扣去 $\|S_{u+Z/3}\|^2$，得到
$$
  3\|\mathbb E[tR\mid a]+\widehat B_{Z/3}\|^2+
        \tfrac12\mathbb E_t\operatorname{Var}_n(V_n(\theta)-N(\ell))
       =\tfrac23\|S_D\|^2+3\|B_{Z/3}\|^2 ,                            \tag{6}
$$
因 $u+Z/3=A-D/3$。

## 一条转角曲线的似然

取两轴场
$$
                tX_{L(p\cos(sq))}+tY_{L(p\sin(sq))}.
$$
两窗都光滑紧支，因为第一窗等于 $f+L(p(\cos(sq)-1))$。给定 $a$ 的角配分在零点的对数二阶导数为 $t^2 C_a(h,h)-t\widehat X_u$，一阶导数恒为零。故整图振幅边缘的对数似然在 $s=0$ 的二阶导数恰是 $\mathbb E[tR\mid a]$。由 (2)，其二阶范数有与 $t$ 无关的界。这个结论只在零点读二次导数，没有对有限 $s$ 的整份似然给统一界。
