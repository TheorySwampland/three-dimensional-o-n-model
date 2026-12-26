# 离散应力的可见余项决定磁二点有效指数的变动

**条件推导，待复核。** 沿用[相消散度的双向纪录](exact.md)，$n=n_k$，$u=u_k>0$，$c=c_n$，$Y=D+cF$，$c_*$ 如该文 (2)。令
$$
        g(l)=\langle s^1_0 s^1_{le_1}\rangle,\qquad
        \Delta_l=\frac{l(g(l-1)-g(l+1))}{4g(l)} .
$$
由分离差商 $\Delta_l\to\Delta$。这里取到下一阶。对每个固定 $t>0$，
$$
 \boxed{\quad
       \lim_k\frac{w_D(n)}{u}
           (\Delta_{\lfloor tn\rfloor}-\Delta_n)
                     =-\frac{8\pi}{5}\,c_*\log t .
 \quad}                                                             \tag{1}
$$
特别若普通磁二点有效指数在固定倍率上的变动有任一幂次速率，或沿本纪录该变动为 $o(u/w_D(n))$，则整个 $W\Phi\Phi$ 必为零。这里不要求已知 $g(l)l^{2\Delta}$ 的极限。两个单独有效指数的误差并未各自估到 $u/w_D(n)$ 量级。

## 纪录上的全尺度上盖

记 $m_j$ 为[自由盒预测](fourth.md)，$z(j)=\sqrt{g(j)}$。对任一小 $\epsilon>0$，
$$
                m_j(Y)\le C_\epsilon u\,j^{-4}
                       \max(j/n,n/j)^\epsilon                        \tag{2}
$$
对 $k$ 充分大、所有容纳固定模板的整数 $j$ 成立。确实在二幂 $l$ 处由[原纪录 (5)](residue.md#在相消的组合自身上取纪录)和[双向选择](exact.md#在过去和未来同时选峰)，
$$
       l^4 m_{l/128}(D+c_l F)\le u \max(l/n,n/l)^{\rho_k},
       \qquad |c_{2l}-c_l|w_F(2l)\le C u\max(l/n,n/l)^{\rho_k}.
$$
沿中间二幂求和，用 $w_F$ 的任意小幂比值界和 $l^4 m_{l/128}(F)\le C w_F(l)$ 即得 (2)，取 $\rho_k<\epsilon/4$，对数因子由多留的幂吸收。任取一个早期 $d_{l_0}>0$ 的二幂，尚有 $u\ge d_{l_0}(l_0/n)^{\rho_k}$。因 $c_n$ 至多次幂以下增长，底部固定有限个尺度也可并入。特别 $u/w_D(n)$ 及其倒数均为 $n^{o(1)}$。

## 两磁点的精确总和

固定 $N/n\to t>0$，取 $y=N e_1$，定义
$$
     G_j(x;N)=E[Y_j(x)s^1_0 s^1_y]/g(N).
$$
这是任取一个 $k$ 的真实格点读数。由于中心反演和磁腿交换，
$G_j(y-x;N)=-G_j(x;N)$。又有
$$
               \sum_{x,j}(x_j-y_j/2)G_j(x;N)=0 .                    \tag{3}
$$
这是 $Y$ 的原格散度定义和 $V$ 的逐点无迹性。

说明取无限和。设 $L=|x|_\infty\ge C_0 N$，则
$$
         |G_j(x;N)|\le C m_{\lfloor L/32\rfloor}(Y)
                                         \frac{z(L)^2}{g(N)} .      \tag{4}
$$
事实上在原格把磁乘积换成半个点积再中心化。它在半径 $L/32$ 的自由盒预测至多 $C z(L)^2$。为证这一点，在半径 $L/32$ 的内盒记自由点积均值 $g_0$，全对齐外边界时的均值 $g_+$。由[任意角和对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)及[横轴真空界](../arm/vacuum.md)，任意外角时的条件点积均值都不超过
$$
                      g_+\le g_0+C m_0^+m_y^+
                                    \le g_0+C z(L)^2 .
$$
这里全对齐磁化用正边界一臂界，取 $C_0$ 大使两点离内盒壁有固定余量。内盒自由均值不大于全格均值，也不大于预测所用四倍自由盒均值，二者都不超过 $g_+$。故先控制正部再用均值控制负部，得到所说一阶预测。对两处四倍盒删边即得 (4)。

由 (2)、(4) 及正则变化，(3) 在半径 $\ge B N$ 的总绝对尾至多 $C_{t,\epsilon}u B^{-2\Delta+2\epsilon}$。用同一式把 $Y$ 换成 $V$，其 $m_{\lfloor L/32\rfloor}(V)\le C_{k,\epsilon}L^{-3+\epsilon}$。故先给 (3) 加外截断，在求和分部时求导落在外截断上的误差随截断半径趋无穷而消失。这才取得精确的 (3)。

## 从两处小球读出真实有效指数

用[离散平移和伸缩通量](translation.md)中的 $P_r(c),B_r(c),\chi$。固定充分小 $\alpha>0$，$r=\alpha N$。置
$$
    I(N,\alpha)=\sum_{x,j}
       (1-\chi(x/r)-\chi((x-y)/r))(x_j-y_j/2)G_j(x;N).
$$
则有某个 $\eta'>0$ 使
$$
      2\big(B_r(c)-\Delta_N P_r(c)\big)
                        = I(N,\alpha)+O_t(u\alpha^{\eta'}).          \tag{5}
$$
在误差中允许先对固定 $\alpha$ 取归一后的上极限。

确实两小球之和由反演正好等于原点一球的两倍。在原点一球内，把 $\chi(x/r)$ 按 $l=r,r/2,\ldots$ 的差分割为固定比例环，余下一个固定格宽底球。每个环的窗为 $\chi_l$，考虑
$$
           A_l=\sum_{x,j}\chi_l(x)x_jY_j(x)s_0,\qquad
           H_{l,j}=\sum_x\chi_l(x)Y_j(x)s_0 .
$$
在半径 $C_1 l$ 的自由盒中，$A_l$、$lH_l$ 的预测各至多
$C_{\epsilon,t}u(n/l)^\epsilon z(l)$。这是在两处换预测、再用 (2) 并加 $O(l^3)$ 项所得。固定格宽底球直接用同一上盖。分别由[零阶](magnetic.md)和[一阶](dipole.md)定标，取第一个内部颜色，
$$
 \begin{aligned}
     E[A_l^1 s_y^1]/g(N)
                &=\lambda(A_l)+O_t\big(u(l/n)^{\eta-\epsilon}\big),\\
     \frac N2 E[H_{l,1}^1 s_y^1]/g(N)
                &=\Delta_N \lambda^\partial(H_l)
                        +O_t\big(u(l/n)^{\eta-\epsilon}\big),
 \end{aligned}
$$
其中 $\eta$ 是两个幂降中的较小者。$\alpha$ 取小保证 $N\ge KC_1 l$。选 $0<\epsilon<\eta$ 后逐环求和，格点分部积分恰把两系数之和化为 $-B_r(c)$ 和 $-P_r(c)$。由 (3) 即得 (5)。保留第二式的 $\Delta_N$ 而不提前换成 $\Delta$ 是此处的要点。

## 在两个尺度相减

对固定 $\alpha$，$I(N,\alpha)/u$ 的极限存在，且**与 $t$ 无关**。事实上先在固定 $B$ 内用分离极限取 Riemann 和，外端用 (4) 送 $B\to\infty$。在极限中 $W$ 的两磁腿响应是次数恰为四的[同一形状 (3)](exact.md#相同两腿能测到的部分)，故将位置再除以 $t$ 时，体积和一次权正好抵消四次幂。另取 $N=n$ 有同一极限。于是两式 (5) 相减并除以 $2u$，上极限的误差只余 $O_t(\alpha^{\eta'})$。

最后用[平移与伸缩漂移 (3)](translation.md#只在余项单位下取尺度差)在半径 $\alpha n,\alpha N$ 的差；该文的两次计算各对固定比例成立，$N/n\to t$ 的微小变化也只改动极限的光滑窗。平移项的差除以 $u$ 趋零，伸缩项给 $(8\pi/5)c_*\log t$。又 $P_{\alpha n}(c)/w_D(n)\to-1$。将 $\Delta_N-\Delta_n$ 解出，再送 $\alpha\downarrow0$ 即得 (1)。
