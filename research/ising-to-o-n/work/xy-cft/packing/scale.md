# 按位移尺度展开受控方程

**实变量引理，研究推导待复核。** 参考[完整物理表](../extended/flow.md)。取有限维实欧氏空间 $E$ 和 Banach 空间 $X$。在一列有限区间上有绝对连续函数 $Y$ 及 $v$，分别取值于 $X,E$。另有一个绝对连续的实对称矩阵值函数 $S$。写
$$
 \begin{aligned}
   r(t)&=H+\min(t,T-t),\qquad 0\le t\le T,\quad H\to\infty,\\
   x&=\int v\,dt,\qquad k=\int r^{-2}\,dt,\qquad
      w=|v|,\qquad Z=(x,Y,k),\qquad g=w^2+r^{-8}.
 \end{aligned}
$$
$Z$ 用三个范数的最大值。积分原点不影响下文。假设
$$
 \begin{aligned}
   &\sup\big(\|Y-Y_0\|+w+\|S\|\big)\longrightarrow0,\\
   &Y'=U(Y)v+O(g),\qquad v'=-Sv+O(g),\\
   &S'=-B_t(v)+O(g).
 \end{aligned}                                                       \tag{1}
$$
$Y_0$ 固定，$U$ 在所用曲线上及基点一致有界并满足 $\|U(Y(t))-U(Y(u))\|\le C\|Y(t)-Y(u)\|^\theta$，允许一个输入取基点。由[物理表的指数权](../extended/network.md#带算子范数的表空间)可插值得到这个条件。具体取 $\eta_0<\eta_1<\eta_2$，令 $X=X_{\eta_2}$。表在 $X_{\eta_0}$ 有共同界，$U$ 在 $X_{\eta_1}$ 至 $X_{\eta_2}$ 有统一 Lipschitz 界时，$\theta=(\eta_1-\eta_0)/(\eta_2-\eta_0)$ 可任意接近一。$B_t$ 以向量为输入，取值为实对称矩阵，沿列一致趋于完全对称三点张量 $B$。要求
$$
            [B_\cdot]_{p,I}\le C[Z]_{p,I}\quad
               \text{对各子段 }I,\qquad 1<p<1+\theta\le2 .          \tag{2}
$$
例如 $B_t$ 本身是 $Y$ 的 Lipschitz 函数。

## 选取的段

若[比例检验 (1)](young.md#比例检验)出现违反，对每条违例曲线使用该页最小尺度 $h$ 和子段 $I=[a,b]$。在讨论趋零列时总令 $h\to0$，例如原段直径趋零时可取最小 $h$，因为任一违反者均有 $h\le M\operatorname{diam} Z(I)$。固定 $q,p,M$，于是
$$
         \operatorname{diam} Z(I)\le h,\qquad
         [Z]_{p,I}\le C_M h,\qquad
                        \int_I r^{-2}\,dt\le h.                    \tag{3}
$$
最小尺度的存在用 $k'>0$ 及 $\|Y'\|\le C(w+k')$。先把 $M$ 取到充分大使 $N=\lceil M^q\rceil$ 大于下文一切与 $M$ 无关的固定倍 $M$。所有 $o$ 均在固定 $M$ 后取极限。

## 时间不能过短

沿任何这种段列有 $\liminf h(b-a)>0$。先记 $D=b-a$，$V=[v]_{p,I}$，$r_0=\min_I r$。由[积分估计 (5)](young.md#使用的积分估计)，
$$
 \begin{aligned}
        \int_I w^2\,dt&=\int_I\langle v,dx\rangle
                             \le C_M h(\sup_I w+V),\\
        \int_I r^{-8}\,dt&\le h r_0^{-6},\\
        [S]_{p,I}&\le C_M h+C\int_I g,\qquad
       V\le C_M h(\sup_I\|S\|+[S]_{p,I})+C\int_I g .
 \end{aligned}                                                       \tag{4}
$$
这些估计在 $V$ 上的系数可吸收。从而 $V=o(h)$，$[S]_{p,I}=O_M(h)$。

反设 $hD\to0$，则 $D\sup_I w\le h+DV=o(1)$。并有 $D r_0^{-6}=o(1)$。确实若 $D\le2r_0$ 直接成立，否则从较小端值出发至少走 $r_0$，因 $r$ 为一阶 Lipschitz，$\int_I r^{-2}\ge1/(2r_0)$，故 $1/r_0\le2h$。现在冻结 $S(a)$。标量方程 $u'+\lambda u=f$ 有
$$
                   \int_I|u|\le\left|\int_I u\right|+2D\int_I|f|.
$$
这是从齐次解衰减的一端解出，余项的绝对值积分至多 $D\int_I|f|$，齐次部分同号。在 $S(a)$ 的正交基逐个应用，得
$$
 \int_I w\le\sqrt{\dim E}\,h+
         C D\left((C_Mh+\sup_I w)\int_I w+h r_0^{-6}\right).
$$
因此 $\int_I w\le(\sqrt{\dim E}+o(1))h$，$Z$ 的总变差至多 $C h$，$C$ 与 $M$ 无关。这与 (3) 中选出的 $N$ 份端差矛盾。

## 缩放后二次梯度的余项

置 $X_1=(x-x(a))/h$，$\tau=h(t-a)$，$D_0=S(a)/h$，$W=v/h^2$，$W_0=v(a)/h^2$。令 $o_p(1)$ 指上确界和 $p$ 变差均为小量。则
$$
 \boxed{\begin{aligned}
   (Y-Y(a))/h &= U(Y_0)X_1+o_p(1),\\
     S/h &=D_0-B(X_1)+o_p(1),\\
    \partial_\tau X_1=W
           &=W_0-D_0 X_1+\tfrac12 B(X_1)X_1+o_p(1).
 \end{aligned}}                                                      \tag{5}
$$
允许 $D_0,W_0$ 发散。

事实上，$hD$ 有正下界，故 $1/r_0=O(h)$，在 $D\le2r_0$ 时直接用 $1/r_0\le2/D$。于是
$$
            \sup_I w\le h/D+V=o(h),\qquad \int_I g=o(h^2).
$$
按 (4) 及 $\theta>p-1$，在 $Y$ 的积分式中先换 $U(Y(a))$ 再换 $U(Y_0)$，误差依次为 $O_M(h^{1+\theta})+o(h^2)$ 和 $o(h)$，同样控制 $p$ 变差。矩阵积分式先换 $B_a$ 时按 (2) 误差 $O_M(h^2)$，再换 $B$ 时误差 $o(h)$。最后把矩阵式代入 $dv=-S\,dx+O(g)dt$，$o_p(h)$ 的矩阵误差乘 $dx$ 后只余 $o_p(h^2)$，因为 $p<2$。$B(x)dx$ 有原函数 $\tfrac12B(x)x$，得最后一式。没有按绝对路程估计绕回时的二次项。
