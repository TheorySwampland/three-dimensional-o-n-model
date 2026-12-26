# 点阵的稀释、二次费用和高密度

**研究定理，推导待复核。** 用[宏观散度费用](transport.md#结论)的 $D_t$，$A(B)=A(t,B)$，$G(H)=G(t,H)$，$c_e=e/(2\pi)$。$f$ 为紧支中性实测度，$|f|(B(x,r))\le C r^2$。先固定密度系数 $\alpha>0$，按 $L^{-2}q(\,L\cdot\,)\rightharpoonup\alpha f$ 实现 $D_t(\alpha f)$，再变 $\alpha$。各密度均可[只用单位荷](transport.md#只用单位荷实现任意面积增长极限)。

## 结论

记 $T(f)$ 为将 $f^+$ 运至 $f^-$ 的最小总欧氏距离，即两份等质量测度的 $W_1$，不先除其总质量。记
$$
   u_f=-\nabla(-\Delta)^{-1} f,\qquad
   E(f)=\|u_f\|_2^2
       =\iint \frac{df(x)\,df(y)}{4\pi|x-y|}.
$$
由[面积增长估计](../insertion/frost.md#两种散度解)，$E(f)$ 有限，$u_f$ 是散度为 $f$ 的唯一最小 $L^2$ 范数场。取 $f\ne0$，则
$$
 \boxed{\begin{aligned}
      \lim_{\alpha\downarrow0}\frac{D_t(\alpha f)}{\alpha}
                         &=h_*(t)T(f),\\
      \lim_{\alpha\downarrow0}\frac{D_t(\alpha f)}{\alpha^2}
                         &=\frac{E(f)}{2c_e^2 W(t)},\\
      \lim_{\alpha\to\infty}\frac{D_t(\alpha f)}{\alpha^2}
                         &=\frac{E(f)}{2c_e^2}.
       \end{aligned}}                                              \tag{1}
$$
$h_*(t)=\inf_{b\ge1}m_b/b$ 是[恒磁源平台半径](width.md#结论)，$W(t)$ 是[恒源在零点的二次系数](../guard/physical.md#结论)，由[开盒比较](../guard/equality.md#结论)恰为右侧真空的零质量原子 $w_{t+}$。$W(t)=0$ 时第二行表示正无穷。三式使用同一质量 $t$，可在热折点。$f=0$ 时费用恒为零。$t$ 增大时费用不增。对任意两份允许的测度 $f,g$ 还有
$$
  D_t(f+g)+D_t(f-g)\le 2D_t(f)+2D_t(g),
$$
只需在 $f\pm g$ 处用两份最优场的和与差，逐点应用[密度代价的双副本式](../insertion/burden.md#同时的曲线聚点)。

对 $D_t(\alpha f)$ 取任意最优场 $v_\alpha$，以下强收敛与集中都不要求最优场事先唯一。

* 当 $\alpha\to\infty$ 时，以及 $W(t)>0$ 且 $\alpha\downarrow0$ 时，有 $v_\alpha/\alpha\to u_f$ 强收敛于 $L^2$。
* 当 $h_*(t)>0$ 且 $\alpha\downarrow0$ 时，$v_\alpha\,dx/\alpha$ 在有限向量测度的弱星拓扑相对紧，任一极限散度为 $f$、总变差为 $T(f)$，总变差的质量也收敛。

这里对尺度的结论限于宏观最优场。全场 $Y$ 在固定 $\alpha$ 的实际规律由[点阵大偏差](transport.md#结论)给出。特别在前两种二次情形，依次送 $L$ 和 $\alpha$，$Y/\alpha$ 的各固定光滑窗依概率趋于 $u_f$ 的读数。

## 距离费用

由[压强零集为球](large.md#结论)，$A(B)\ge h_*|B|$ 且 $A(\alpha B)/\alpha\to h_*|B|$，后者是凸函数在原点的单侧方向导数。还需
$$
     T(f)=\min_{\operatorname{div}m=f}|m|(\mathbb R^3)
         =\inf_{\substack{\operatorname{div}u=f\\u\text{ 有界紧支}}}
                                        \int |u| ,                 \tag{2}
$$
首个极值遍历有限向量测度。给出简证，亦见[定层点荷稀释](../bound/dilute.md#稀释上界)。

正负部分的耦合在共同紧集上弱紧，最小距离达到。沿最优耦合的每条线段从正端走向负端，按耦合权平均定向线元得一份 $m$，散度为 $f$，变差至多为 $T(f)$。反向用一切 $1$-Lipschitz 实函数 $\phi$，有
$$
               \int\phi\,df\le |m|(\mathbb R^3).
$$
先卷积，在原点减常数后乘半径为 $R$ 的光滑截断，截断额外梯度只读外环且一致有界，故可先送 $R$ 再撤卷积。而左端上确界恰为 $T(f)$。确实把紧集量化到网距 $\delta$ 的有限集，按正负部分分别推前。有限运输线性规划的对偶势可取 $\phi,-\phi$，因为若 $a_i+b_j\le |x_i-y_j|$，则 $\phi(x)=\min_j\{|x-y_j|-b_j\}$ 同时抬高两侧势且是 $1$-Lipschitz。量化两边的误差均至多 $C\delta\|f\|_{\rm TV}$，将有限耦合按单胞边缘条件分配回去即可。

最后取紧支最优 $m$，以及一份有界紧支散度解 $w$。对光滑紧支逼近单位 $\xi_\delta$，令
$$
                 u_\delta=\xi_\delta*m+w-\xi_\delta*w .
$$
右边有界紧支，散度为 $f$，且校正项趋零于 $L^1$。这证 (2)。用 $\alpha u_\delta$ 作试场，先送 $\alpha$，再送 $\delta$。下界直接用 (2) 和 $A$ 的线性下界，即得 (1) 第一行。若 $h_*>0$，极小场的 $L^1$ 范数除以 $\alpha$ 必趋于 $T(f)$，弱星极限仍有正确散度，又由 (2) 不可能损失质量。

## 两次二次极限

记 $\beta_0=(2c_e^2)^{-1}$，$\beta=(2c_e^2 W)^{-1}$。对小密度，在[散度的梯度对偶式 (1)](transport.md#结论)中取 $\psi=\alpha\theta$，由[恒源二次项](../guard/physical.md#平行四边形)，
$$
   \liminf_{\alpha\downarrow0}\alpha^{-2}D_t(\alpha f)
      \ge \sup_{\theta\in C_c^\infty}
                   \{\langle f,\theta\rangle-c_e^2 W\|\nabla\theta\|_2^2/2\}
      = \beta E(f).
$$
末式由 $u_f$ 在梯度闭包中及 $\langle f,\theta\rangle=-\langle u_f,\nabla\theta\rangle$，对 $W=0$ 直接放大任意配对非零的 $\theta$。$W>0$ 时 $G(H)\ge c_e^2 W|H|^2/2$，故 $A(B)\le\beta |B|^2$，用 $\alpha u_f$ 就得到上界。

若 $W>0$，$z_\alpha=v_\alpha/\alpha$ 在 $L^2$ 有界，因 $A(B)\ge\beta_0 |B|^2$。对任一弱收敛子列，极限记为 $z$。取 $\eta_\alpha=\sqrt\alpha$，置 $z_\alpha^\circ=z_\alpha\mathbf1_{\{|v_\alpha|\le\eta_\alpha\}}$。删去的集合体积为 $O(\alpha)$，故 $z_\alpha^\circ\rightharpoonup z$。由 $A$ 的[小密度等价式 (3)](../guard/physical.md#平行四边形)，
$$
      \beta E(f)+o(1)
          \ge(\beta-o(1))\|z_\alpha^\circ\|_2^2
                       +\beta_0\|z_\alpha-z_\alpha^\circ\|_2^2.
$$
而 $\|z\|_2^2\ge E(f)$。故 $z=u_f$，删去项趋零，弱收敛也是强收敛。

最后对大密度，仍用 $\beta_0$ 给下界。取有界紧支 $u$，$\operatorname{div}u=f$，$\|u-u_f\|_2$ 任意小。这次 $u_f$ 本身可有无限 $A$ 积分，只需 $L^2$ 逼近。确实从上面的 $w$ 出发，将 $u_f-w$ 在散度零的 $L^2$ 子空间内由光滑紧支闭场逼近。后一类在该子空间稠密，因为其正交补的场与所有紧支旋度正交，故旋度为零，在 Fourier 侧只能纵向。由[大密度等价式](../insertion/burden.md#结论)，$\alpha^{-2}\int A(\alpha u)\to\beta_0\|u\|_2^2$。
这给出 (1) 最后一行的上界。由正交分解
$$
    \|v_\alpha/\alpha-u_f\|_2^2
         =\|v_\alpha/\alpha\|_2^2-E(f)
         \le \alpha^{-2}D_t(\alpha f)/\beta_0-E(f)
$$
亦得强收敛。
