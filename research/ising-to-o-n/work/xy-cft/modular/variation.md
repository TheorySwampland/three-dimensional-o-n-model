# 有号双臂项的原始函数

**原格定理，研究推导待复核。** 在 $\beta_\chi$ 自由 XY，改写[双臂的有号比较](arm.md#两臂共同进入的有号代价)。把其中可写成导数的误差预先保留，既不用无限时间的卷积，也不用假设压强有界。这一步允许在[角输运](angle.md)中把误差放回同一个势函数。

## 单个开角

取 $r=e^t,\ 0<\lambda\le10^{-6},\ 0<b\le\lambda/4$，记
$$
 \begin{aligned}
     \Delta_{\lambda,b}(r)&=S(P)+S(R)-S(Q)-S(D_r),\\
     C_\lambda(t)&=4\int_0^{\lambda/4}\Delta_{\lambda,b}(e^t)\,db,\\
     N_\lambda(t)&=\int_0^{\lambda/4}\theta^{1/12}
                                         J_\infty(e^t,\theta)\,d\theta,\\
     V_*(t)&=V(t-4\log2)+\int_0^\infty e^{-z/6}V(t-z)\,dz .
 \end{aligned}
$$
用[双臂](column.md#量和界)的区域、[单位臂](sweep.md#直臂)的 $E(t)=E_r(r)$ 和[矩形代价的延拓](arm.md#角段远处与直臂)。有
$$
 \begin{gathered}
        0\le C_\lambda(t)\lesssim\lambda^{2/3} E(t),
        \qquad \int_0^{n\log2} V_*(t)\,dt\lesssim P_n ,\\
 \boxed{\quad
   0\le D_\lambda\le U_\lambda\le
          C_\lambda'+C\left(F_\lambda+N_\lambda+\lambda^{1/8}V_*\right).
 \quad}                                                             \tag{1}
 \end{gathered}
$$
$D_\lambda,U_\lambda,F_\lambda$ 是[开角加倍的差、单肩误差和远处读数](solo.md#误差)。末式对每个 $\lambda$ 在几乎处处 $t$ 成立，$C_\lambda$ 局部绝对连续。

由[有号双臂 (2)](arm.md#两臂共同进入的有号代价)中的估计，
$$
           0\le\Delta_{\lambda,b}(r)\le 8 b^{-1/3} E(t).
$$
其在对数半径上的导数绝对值至多 $C b^{-2/3}e^{2t}$。事实上各区域随 $r$ 位似嵌套，面积至多是这个量的常数倍，熵差用单点界乘面积差。故有局部绝对连续性，关于 $b$ 积分后仍可取导。区域随 $\lambda,b$ 在正参数处依面积对称差连续，故 $\Delta$ 联合连续，$C_\lambda(t)$ 也联合连续。可用差商极限给导数选取联合可测版本。

对[有号进入 (2)](arm.md#两臂共同进入的有号代价)的任意区间取微分，再用该页 (3) 得
$$
       L_{\lambda,b}\le 2b B_{\lambda,b}(e^t)
                 + 2b\,\partial_t\Delta_{\lambda,b}(e^t)
                 +\frac{12b}{\lambda}F_\lambda .
$$
代入[单肩比较 (2)](solo.md#平均选择角段的下端)，第二项正给 $C_\lambda'$。第一项的积分由[端面价](column.md#量和界)控制在常数乘
$$
        \lambda^{2/3} V(t-4\log2)
       +\int_0^{\lambda/4}
           b^{1/4}V(t-14\log2+\tfrac34\log b)\frac{db}{b}
       \ \lesssim\ \lambda^{1/8}V_*(t).
$$
最后先提取 $b^{1/8}\le\lambda^{1/8}$ 再换元。$V_*$ 的前缀界由 $V$ 的前缀界和负时间上恒为一直接得到。

## 幂平均

记 $\langle f\rangle_\epsilon=\int_0^1 p u^{p-1}f_{\epsilon u}\,du$，$p$ 在本页表示幂指数。设 $0<p\le1/12,\ 2\epsilon\le10^{-6}$，置
$$
 \begin{aligned}
       c_\epsilon(\theta)&=\min\{(\theta/\epsilon)^p,\epsilon/\theta\},\\
       Z_\epsilon(t)&=\int_0^{\pi/2} c_\epsilon(\theta)
                                    J_\infty(e^t,\theta)\,d\theta,\\
       L_\epsilon^*(t)&=\left\langle b\mapsto C_b(t)+C_{2b}(t)
                                             \right\rangle_\epsilon .
 \end{aligned}
$$
则
$$
 \begin{aligned}
     &0\le L_\epsilon^*\lesssim p\epsilon^{2/3} E,\qquad
        |\partial_{\log\epsilon} L_\epsilon^*|
                              \lesssim p\epsilon^{2/3} E,\\
     &\boxed{
        \langle b\mapsto U_b+U_{2b}\rangle_\epsilon
        \le \partial_t L_\epsilon^*
            + C\left[(p+\epsilon^{1/12})Z_\epsilon
                            +p\epsilon^{1/8} V_*\right].}
 \end{aligned}                                                       \tag{2}
$$
第一行由积分及
$\partial_{\log\epsilon}L_\epsilon^*=p(C_\epsilon+C_{2\epsilon}-L_\epsilon^*)$。
第二行只需对 (1) 平均。$N_b,N_{2b}$ 用
$$
   \theta^{1/12}\mathbf1_{\theta\le\epsilon/2}
                        \le\epsilon^{1/12} c_\epsilon(\theta).
$$
对 $F_b,F_{2b}$ 取较宽的共同上界。每个角度的权平均至多
$$
       \frac{2p\epsilon}{\theta}
              \min(1,128\theta/\epsilon)^{1+p}
          \lesssim p\,c_\epsilon(\theta) .
$$
其余两项直接幂积分即得。由 (1) 的局部导数支配及 Fubini，可对几乎所有 $t$ 同时对每个 $\epsilon$ 采用 (2) 的幂平均导数。特别是 $\epsilon$ 随 $t$ 在紧段上作正的光滑变化时，复合导数多出的只是 $\partial_{\log\epsilon}L_\epsilon^*$ 乘相应的对数速度。对这一点也可在幂积分中用 $b=\epsilon u$ 换元，将变上端和内部导数分别计算。
