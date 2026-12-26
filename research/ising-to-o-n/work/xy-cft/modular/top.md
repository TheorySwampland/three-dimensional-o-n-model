# 固定开角势正部的有限前缀界

**原格定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$，用[固定两处切点的圆周扫掠](anchor.md)给出 Ising II [固定开角上界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/Upper.lean)在实际压强下的版本。先对正部求和，容许最后再选择时间卷积。这个上界不需要保留直臂的下界，也不需要无条件的连续磁场识别。

## 对单个开角

记 $\ell=\log2$，$t\in\mathbb R$，$\xi,\zeta\in[-a,a]$，其中 $a\ge1$ 固定。置
$$
       m_b(t;\xi,\zeta)=M_b(e^{t+\xi},e^{t+\zeta}),\qquad
       w_b(t;\xi,\zeta)=W_b(e^{t+\xi},e^{t+\zeta})
                         + W_b(e^{t+\zeta},e^{t+\xi})
$$
采用[两种变分](fillet.md#公式)的记号，$0<b\le 5\cdot10^{-7}$。对 $n\ge1$，
$$
 \boxed{\begin{aligned}
  \int_0^{n\ell}\big(w_b+|\partial_t m_b|\big)(t;\xi,\zeta)\,dt
                 &\lesssim_a P_n ,\\
  \int_0^{n\ell}[m_b(t;\xi,\zeta)]_+\,dt
                 &\lesssim_a P_n .
 \end{aligned}}                                                       \tag{1}
$$
这里 $P_n$ 为[实际加权压强](mean.md#共同的尺度代价)，常数对两标签一致，包括相等标签。特别是额外取任何固定的标签概率仍成立。

首先由[两端不动的旋转](pivot.md)及 $D_*'=(\pi/r)(Y-X)(\log r)$，在 $0\le t\le n\ell$ 有 $|m_b|\lesssim_a P_n$。端点向正半轴固定右移只付固定常数，负时间段的有界长度可用单点界。由[半径方向 (3)、(4)](angle.md#半径方向)，
$$
    \big|\partial_t m_b-\pi w_b\big|
      \lesssim \sum_{\tau=t+\xi,t+\zeta}
                      (X+Y+U_{2b})(\tau) .
$$
右侧由[全部角带](solo.md#误差)及[直臂积分](sweep.md#圆盘)在本段只付 $C_a P_n$。积分后用 $w_b\ge0$ 得 (1) 第一行。

现在先在 $[0,\ell]^2$ 上对标签积分。用[圆周不等式 (1)](anchor.md#结论)估计 $m_b$。其中 $[D_*(r)-D_*(R+2r)]_+\le\pi\int_{\log r}^{\log(R+2r)}X$，作功用刚证的第一行，$V(\log T)$ 只涉及 $t+[\ell,2\ell]$ 上固定几阶代价。余下 $A_b$ 项换元
$$
   r=e^{t+\xi},\quad R=e^{t+\zeta},\quad T=r+R,\qquad
    d\xi\,d\zeta=\frac{dr\,dT}{rR}\lesssim\frac{dr}{T}\frac{dT}{T}.
$$
利用同一不等式第二行，
$$
 \int_{[0,\ell]^2} A_b(r,R)\,d\xi\,d\zeta
     \lesssim b^{-2}\int_{t+\ell}^{t+2\ell}
        [E(v-3\ell)+V(v+\log(1-\cos b))]\,dv .
$$
将 $t$ 积分后此项至多为 $C b^{-2}P_n$。平移 $V$ 只向左，负时间取一，故没有 $\log(1/b)$ 的额外代价。由此得 $C_a b^{-2}P_n$ 的标签平均上界。

最后按一个标签、再按另一个标签从任意比较点走到指定点。每次在 $[-a,a]$ 内，[单半径导数](fillet.md#公式)的绝对值不超过上述 $|\partial_t m_b|$ 所用的共同上盖，即 $\pi w_b+C\sum (X+Y+U_{2b})$。先对时间积分、再对所走标签积分，得
$$
 \int_0^{n\ell}
        |m_b(t;\xi,\zeta)-m_b(t;\xi',\zeta')|\,dt\lesssim_a P_n .
$$
这里变化的是 $m_b$，因此未用原始 $I_b$ 在标签方向的偏导数。将比较点在前面小方形上平均，得任意标签的 $C_a b^{-2}P_n$ 上界。最后只对固定的 $b_0=5\cdot10^{-7}$ 使用这一上界。因 $I_b$ 随 $b$ 递增，有 $m_b\le m_{b_0}$，所以 (1) 第二行对较小开角同时成立。

## 全部较小的开角

令 $\epsilon,p$ 满足[双半径角输运](angle.md#真实格点读数)的参数限制，$\Lambda=e^{2a}$。固定标签对，或在 $[-a,a]^2$ 上另给任意固定概率，在该概率下取期望，记
$$
     H(t)=\mathbb E\widehat H_\epsilon(t+\xi,t+\zeta),\qquad
     W(t)=\mathbb E W_\epsilon^*(t+\xi,t+\zeta).
$$
则
$$
\boxed{\begin{aligned}
 \int_0^{n\ell}\mathbb E\sup_{0<b\le\epsilon}
                    [U_b(e^{t+\xi},e^{t+\zeta})]_+\,dt
                  &\lesssim_a P_n,\\
 \int_0^{n\ell}\big([H(t)]_++W(t)+|H'(t)|\big)\,dt
                  &\lesssim_a P_n.
\end{aligned}}                                                       \tag{2}
$$

由[开角加倍 (5)](angle.md#开角方向)及 (1) 第一行，
$$
 \int_0^{n\ell}
    [U_b-U_{b/2}](e^{t+\xi},e^{t+\zeta})\,dt\lesssim_a P_n .
$$
上式左边用本页的双半径势 $U_b$，加倍代价中的单肩用[单肩和加倍的差](solo.md#误差)。两者可由自变量个数区分。由单调性，
$$
       0\le U_\epsilon-M_\epsilon
          \le \sum_{j\ge0}2^{-j}
                   [U_{2^{-j}\epsilon}-U_{2^{-j-1}\epsilon}]
$$
在每对半径成立，直接把 $M_\epsilon$ 的积分按二进角段拆开即可。用 (1) 得 (2) 第一行，故缩小角度时不必再对 $b^{-2}$ 用幂密度积分。

对 (2) 第二行的前两项，用 $M_b\le M_\epsilon$、[有号项的原始函数](variation.md#幂平均)中修正量至多 $C E$ 以及 (1)。$H$ 的局部绝对连续性来自[角输运 (2)](angle.md#真实格点读数)的有限区间式。该式可以对标签积分，因为任一紧半径段上 $X,Y$ 有界，$U_{2b}$ 的单肩读数有单点熵上盖，$W_b$ 有力上界，修正项也有[局部导数上界](variation.md#单个开角)。取速度零，负导数部分在所用区间只付 $C_a P_n$。另取 $v\in[n\ell,(n+1)\ell]$ 使两标签处的 $E$ 总量的期望至多 $C_a P_n$，用 $E\le Y$ 和前缀积分即可。这时 $H(v)-H(0)\le C_a P_n$。把负导数估计用到 $v$，得到全部绝对导数的界。

## 时间平均的上界

若仅有[压强前缀均值下极限有限](selection.md#前缀和尺度)，沿该页 $P_{N_i}\lesssim N_i$ 的前缀，(2) 给
$$
  \liminf_{m\to\infty,\ m\in\mathbb N} H(m)\lesssim_a 1
$$
常数可另依赖所用前缀上界。事实上整单位区间左端的正部至多为该段的正部积分加绝对导数积分。对任意 $\alpha>0$，改用
$$
          H_i(t)=\int_0^{N_i\ell}
                    \tfrac{\alpha}{2}e^{-\alpha|t-s|} H(s)\,ds
$$
也可在 $[N_i\ell/4,3N_i\ell/4]$ 中取到满足同一上界的整数。只须在正部积分中将平移后的指数核按整数求和。这里未要求截断之外的代价可积。

若有[二进压强均值有界](../entropy/mean.md)，则对所有前缀 $P_n\lesssim n+1$，可改用全实轴卷积 $\bar H=K_\alpha*H$，其中 $K_\alpha(s)=\alpha e^{-\alpha|s|}/2$。确实 $m_b$ 的绝对值上界在正半轴为 $O_a(1+t)$，修正的局部积分不超过同阶，负半轴用单点熵和力上界。故卷积绝对收敛。对 $[0,n\ell]$ 内全部整数取 $\bar H$ 的正部相加，段内仍用 (2)，其余按时间距离分整段求和，用指数尾乘以各段的前缀上界。总和至多为
$$
                       C_{\alpha,a}\,(n+1) .
$$
这里常数包含压强均值上界。因此不论多晚开始，仍能找到整数使 $\bar H$ 有相同的上界。对同一标签律，所有 $\epsilon$ 可用同一列整数，因为 $H(t)$ 统一由 $\mathbb E [m_{b_0}(t;\xi,\zeta)]_+$ 加上两标签处 $C E$ 的平均控制，这份非负上盖本身有相同的前缀界。因修正非负，去掉修正的幂平均势也满足这一结论。尚须控制同一条势在晚期的下降并识别达到等式的场。
