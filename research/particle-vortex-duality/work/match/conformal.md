# 一个小源幂律与全部宏观带荷检验

**条件定理，研究推导待复核。** 原齐次 GG，固定电荷、质量与逐点定标。记
$$
      G(H)=G(t,H),\qquad a(b)=A(t,b e_0).
$$
令 $\lambda$ 表[观察长度](sheet.md#与普通磁窗比较)，即在比较坐标中一个单位对应 $\lambda$ 物理长度。固定 $a_0>0$，记 $c_0=4/(27a_0^2)$。

## 极限和命题

对紧支中性面积增长测度 $f$，按[单位荷分配](../current/transport.md#只用单位荷实现任意面积增长极限)取阵列，要求
$$
       L^{-2}\sum_j b_j\delta_{x_j/(\lambda L)}\longrightarrow f,\qquad
       Y_\lambda(F)=\frac{1}{\lambda L^3}J_N(F(\cdot/(\lambda L))).
$$
使用[带散度阵列](../current/transport.md#结论)的条件，常数可随固定的 $\lambda$ 变化。每层先取热力学极限。在每个固定 $\lambda$，先去格距、后送 $L\to\infty$，或两者同时送。这一份内极限简记为 $\lim_L$。最外面最后才送 $\lambda\to\infty$。

以下四个条件等价。

1. $G(H)\sim c_0|H|^3$ 于 $H\to0$。
2. 一种固定正面密度的[宽板费用](sheet.md#与普通磁窗比较)在送 $\lambda\to\infty$ 后等于 $a_0 b^{3/2}$。
3. 下文 (1) 的全部实窗及散度压强公式成立。
4. 下文 (2) 的未归一大偏差上下界对全部此类阵列成立，包含空表。

对实光滑紧支向量 $F$，压强公式为
$$
 \boxed{\begin{aligned}
   \lim_{\lambda\to\infty}\lim_L
         L^{-3}\log\Xi_q[\exp(L^3Y_\lambda(F))]
      &=\max_{\operatorname{div}v=f}
             \left\{\langle F,v\rangle-a_0\int|v|^{3/2}\right\}\\
      &=\inf_{\psi\in C_c^\infty}
          \left\{c_0\int |F+\nabla\psi|^3+\langle f,\psi\rangle\right\}.
 \end{aligned}}                                                     \tag{1}
$$
最大化在 $L^{3/2}$ 上。以 $I_f(v)=a_0\int|v|^{3/2}$ 当 $v\in L^{3/2}$ 且 $\operatorname{div}v=f$，其余为无穷。在强缓增分布空间中，对任意闭集 $\mathcal C$ 和开集 $\mathcal O$，
$$
 \boxed{\begin{aligned}
    \limsup_{\lambda\to\infty}\limsup_L
        L^{-3}\log\Xi_q[Y_\lambda\in\mathcal C]
                             &\le -\inf_{\mathcal C} I_f,\\
    \liminf_{\lambda\to\infty}\liminf_L
        L^{-3}\log\Xi_q[Y_\lambda\in\mathcal O]
                             &\ge -\inf_{\mathcal O} I_f .
 \end{aligned}}                                                     \tag{2}
$$
在 (1) 的实倾斜后归一，率换成 $I_f(v)-\langle F,v\rangle$ 再减最小值。极小场唯一。

## 两个长度单位

用 $L'=\lambda L$，则 $Y_\lambda=\lambda^2 Y$，在 $L'$ 单位下的散度为 $\lambda^{-2}f$。由[真实磁通大偏差](../current/transport.md#结论)，固定 $\lambda$ 的所有公式只需将
$$
       a_0 |v|^{3/2},\ c_0 |H|^3
            \quad\text{换成}\quad
       a_\lambda(v)=\lambda^3 a(|v|/\lambda^2),\quad
       g_\lambda(H)=\lambda^3G(H/\lambda)
$$
且域先用 $v\in L^2$。这是速度用 $L^3$ 而非物理体积的换算。条件 1、2 都等价于 $a(x)\sim a_0x^{3/2}$ 于 $x\downarrow0$，见[两次一维共轭](../current/concentric.md#远壳的两种读数)。

设条件 1 成立。对 $\lambda\ge1$，由[全密度双边界](../insertion/burden.md#结论)及原点的渐近，
$$
     c|v|^{3/2}\le a_\lambda(v)
               \le C(|v|^{3/2}+\lambda^{-1}|v|^2),\qquad
            0\le g_\lambda(H)\le C|H|^3.                            \tag{3}
$$
两份函数在各固定紧集上一致收敛到 (1) 的两份幂函数。给 $I_{\lambda,f}$ 记固定 $\lambda$ 的费用。对任何 $I_{\lambda,f}$ 一致有界的列，(3) 给出 $L^{3/2}$ 弱相对紧性，因而在强缓增分布空间中亦相对紧。在有界费用的弱收敛子列上，极限 $v$ 的散度仍是 $f$，且
$$
      \liminf_{\lambda\to\infty} I_{\lambda,f}(v_\lambda)
           \ge \sup_{F\in C_c^\infty}
                   \{\langle F,v\rangle-c_0\|F\|_3^3\}=I_f(v).
$$
相反，取一份有界紧支场 $w$ 满足 $\operatorname{div}w=f$。每份有限 $I_f$ 的 $v$ 可用 $w+\xi_\epsilon*(v-w)$ 强逼近于 $L^{3/2}$，$\xi_\epsilon$ 为紧支光滑逼近单位。每份逼近场都在 $L^2$，因卷积后有界且在 $L^{3/2}$。固定逼近时 (3) 给积分收敛，再对角取列即可。这比紧支截断更直接，散度也始终正确。

以上两个方向加共同紧性给 (2)。具体在闭集内取有界费用近极小列，对子列用下极限不等式。开集内用任一有限费用点的逼近。加上 $-\langle F,v\rangle$ 后仍有同样的上下逼近及共同紧性，由 (3) 和 Hölder。故极值也收敛，即 (1) 首行。最后一式在 $L^3$ 商去梯度的闭包，应用[相同的对偶论证](../current/transport.md#两边合并)，将其中的线性修正场取为 $w$，连续性由三次上界。严格凸性给费用极小点唯一。

事实上固定 $\lambda$ 的任何近极小场在 $\lambda\to\infty$ 时强趋于这个极小点。其未倾斜费用也趋于相应极小点的未倾斜费用。将 $|v_\lambda|>\lambda$ 的部分删去，删去集测度为 $O(\lambda^{-3/2})$，不改弱极限。小值部分的 $a_\lambda$ 与 $a_0|\cdot|^{3/2}$ 一致相对接近。
下半连续性迫使大值部分费用趋零，小值部分的 $L^{3/2}$ 范数趋于极限的范数。以 (3) 及一致凸性即得。

## 反向与共形变换

条件 3、4 的任一个单取总质量，便给 $F=0$ 的极限。对 $f=b(\sigma_r-\sigma_R)$ 用[同心球公式](../current/concentric.md#径向散度)，这里 $0<r<R$，$\sigma$ 表均匀球面概率。在单元方向上写 $a_\lambda(x)=a_\lambda(x e_0)$，有
$$
       4\pi\int_r^R u^2 a_\lambda\left(\frac b{4\pi u^2}\right)du
             \longrightarrow
                   \frac{a_0 b^{3/2}}{\sqrt{4\pi}}\log(R/r).
$$
任取 $r=1$ 向右缩区间，或取 $R=1$ 向左缩区间，依 $a_\lambda$ 不减，夹住 $a_\lambda(b/(4\pi))$ 的上下极限。这给 $a(x)\sim a_0 x^{3/2}$，证毕。前两项中任一项失败，则不可能有上述全部阵列公式。

对 Möbius 变换 $T$，设支撑在有限图中不碰其极点，推前取
$$
     f'=T_\# f,\qquad v'(Tx)=|\det DT(x)|^{-1} DT(x)v(x),
                   \qquad F'(Tx)=DT(x)^{-\mathsf T}F(x).
$$
则 $\operatorname{div}v'=f'$，$\int|v'|^{3/2}=\int|v|^{3/2}$，配对不变。确实散度先在变换的正常点由链式法则成立。若漏掉一点，用在半径 $\delta^2,\delta$ 之间按对数半径线性变化的截断，梯度三次积分为 $O(|\log\delta|^{-2})$，故等式可补到全空间。
所以极限值、最优场和完整率都有共形协变性。这里是大偏差的函数和极小场，不给有限剂量真空律的共形性。

若 $c_0=c_*$ 为[临界 XY 的平面压强系数](../current/stereo.md)，则 (2) 的率正是[磁点阵流的闭集上界](../thermal/sheet.md#上界)中那一份，且真空圆环窗已有[精确取等](../insertion/vortex.md)。这并未证明实际规范侧满足条件 1，亦未在 XY 的一般带荷阵列上得到对应的开集下界。
