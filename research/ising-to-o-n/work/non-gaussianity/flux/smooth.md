# 保持高斯混合的光滑分组

**研究推导，待复核。** 在[有限盒](../nullcone/local.md#定量的有限区域条件)固定外界及割参数，$A=L^2$，实记录维数 $n\le C A$，$Y=X+\xi$，$|X|\le C_0 L$，$\xi$ 为独立标准正态，$p$ 为 $Y$ 的条件律。这里说明[低 Fisher 分解](../nullcone/refine.md#有限维引理)能在保持原报告密度的同时，使好组由有界位移和方差不太小的高斯卷积给出。这便于使用[异号导数的抵消](cancel.md)和条件协方差。

## 结论

任给固定 $D>0$，存在固定 $B>0$，以及 $p=\int q_z\,d\lambda(z)$ 的可测分解，有下述性质。

* 每个好组 $q_z$ 是半径 $C L$ 球内某概率与 $\mathcal N(0,\tau I)$ 的卷积，$\tau=L^{-4}$，且 $C_P(q_z)\le C L^B$。特别密度光滑严格正，$\|\nabla^2\log q_z\|_{\rm op}\le C L^{10}$。
* 坏组的 $\int (1+\mathbb E_{q_z}|Y|^2)\,d\lambda(z)$ 至多 $C e^{-c A}$。
* 对 $h_z=q_z/p$，有
$$
 \int_{\rm 好}\mathbb E_{q_z}\left[
    |\nabla\log h_z|^2+\|\nabla^2\log h_z\|_{\rm HS}^2
                  +|JY\cdot\nabla\log h_z|^2\right]d\lambda(z)
                                 \le C L^{-D}.                       \tag{1}
$$
因此好组的负对数角导数平方平均至多
$2\mathbb E_p|JY\cdot\nabla\log p|^2+C L^{-D}$。在实际整色割和双报告上，第一项由[真实旋转得分](ode.md#反向输运)至多付 $C L\log(2L)$。

## 先少加一小份噪声

取 $L$ 充分大。写 $Y=Z+\sqrt\tau\,\xi'$，$Z=X+\sqrt{1-\tau}\,\xi''$，两份标准噪声独立，$Z$ 的密度记为 $p_0$。以一份径向光滑截断 $\chi$ 满足 $0\le\chi\le1$，在半径 $C_1 L$ 内为一，半径 $C_1 L+1$ 外为零，梯度有界，$C_1$ 足够大。先将 $p_0$ 分成 $\chi^2p_0$ 与 $(1-\chi^2)p_0$ 两份，分别按质量归一。后一份作为坏组，恢复最后噪声后仍有结论中的指数尾。前一份 $p_*$ 相对 $p_0$ 的 Fisher 信息为 $O(e^{-c A})$。

仅对 $p_*$ 继续使用[逐步两分](../nullcone/refine.md#一枚二值记录)。对每个违反 $C_P\le L^B$ 的当前组，用该文的二值标签分裂。比较每组与 $p_0$，记全部相对熵和相对 Fisher 信息的组平均为 $\mathcal H,\mathcal I$。在每一步
$$
      \Delta\mathcal I \le 3 L^{-B}\Delta\mathcal H,
                  \qquad \mathcal H\le C\mathcal I+C A .
$$
首式与参考律无关，因为分裂时交叉项相消。后式用方差 $1-\tau$ 的高斯对数 Sobolev 界，$p_0$ 相对这份高斯的对数梯度模至多 $C L$，而 $p_*$ 到 $p_0$ 的相对熵指数小。于是所有有限前缀均有 $\mathcal I\lesssim A L^{-B}+ e^{-c A}$。同该文按可数测试和有理门槛取极限，得可测分解
$$
      p_*=\int w_z p_0\,d\nu(z),\qquad
      C_P(w_zp_0)\le L^B,\qquad
      \int I(w_zp_0\mid p_0)d\nu(z)\lesssim A L^{-B}+e^{-cA}.
$$
这里 $w_z$ 几乎处处支在截断球内，因为重心为 $p_*$。逐组补回方差 $\tau$ 的噪声，把 $w_zp_0$ 变成好组 $q_z$，其权为 $\nu$ 乘最初好分支的概率。独立卷积的 Poincaré 常数至多两项之和，由方差分解即可。二阶对数导数由条件协方差公式控制。

## 二阶导数也只付多项式

给定 $Y=y$，比较 $Z$ 的两个后验，基准先验为 $p_0$ 时记为 $P_y$，先验为 $w_zp_0$ 时记为 $Q_{z,y}$。则
$$
      h_z(y)=P_y w_z,\qquad
      \frac{dQ_{z,y}}{dP_y}=\frac{w_z}{h_z(y)}.
$$
$P_y$ 的负对数 Hessian 至少是 $(\tau^{-1}-C A)I\succeq(2\tau)^{-1} I$，因为 $p_0$ 仍为有界位移的高斯混合。故
$$
    \int\left(\sqrt{dQ_{z,y}/dP_y}-1\right)^2dP_y
       \le 2\operatorname{Var}_{P_y}\sqrt{dQ_{z,y}/dP_y}
       \le C\tau\ \frac{P_y|\nabla\sqrt{w_z}|^2}{h_z(y)} .
                                                                    \tag{2}
$$
用的是[一致凸势下的分部](convex.md#正密度与导数界)给出的 Poincaré 界。第一步由密度积分为一得到。

固定充分大的 $C_2$，在 $|y|\le C_2L$ 时两个后验的四阶矩均至多 $C L^4$。对 $Q_{z,y}$ 用有界支撑，对 $P_y$ 只需再给真实 $X$，此时 $Z$ 是均值 $(1-\tau)y+\tau X$、方差 $\tau(1-\tau)$ 的正态。用两份密度的平方根之差及 Cauchy，可得两后验的均值差平方至多 $CL^2$ 乘 (2) 左端，而协方差差的 Hilbert–Schmidt 平方至多 $CL^4$ 乘该数。又
$$
      \nabla\log h_z
           =\tau^{-1}(Q_{z,y}Z-P_y Z),\qquad
      \nabla^2\log h_z
           =\tau^{-2}(\operatorname{Cov}_{Q_{z,y}} Z-
                                  \operatorname{Cov}_{P_y} Z).
$$
按 $q_z=h_z p$ 积分，故 (1) 左边限于此球时至多
$$
           C L^4\tau^{-3}
                           \int I(w_zp_0\mid p_0)\,d\nu(z).
$$
球外两式的右边均至多按 $L+|y|$ 的固定多项式增长，所有好组的尾积分均为指数小。于是取 $B>D+20$ 即得 (1)。

这里 (1) 对组和报告共同平均。用各组旋转投影 $v_z$ 去夹二阶导数时，因子 $|v_z|^2$ 可依赖同一组和报告，不能只据 (1) 把该项略去。
