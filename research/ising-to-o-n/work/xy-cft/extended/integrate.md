# 在全部中间高度积分去掉磁速度前的负幂

**研究推导，待复核。** 在[一步增益](gain.md)中固定一套参数，$\epsilon,\theta>0$ 固定。记 $a=a(t)$，$Y=|P_{\rm m}v(t)|$，$z_0=a+\Lambda(t)$。这里 $Y\le C a$。在[全格真边缘的估计](small.md)中，同一套参数允许在 $z_0$ 与一之间任选高度基数。

## 结论

只需把 $1<\rho<2$ 取到 $\rho-1<\theta/\epsilon$。有
$$
 \boxed{\qquad
 d_{\rho,B_L}(p_{t+\ell},p_t)^\rho
         \le C(1+L)^{4\rho}
                     \left(a\,Y^{\rho-1}+a\,z_0^\theta\right).
       \qquad}                                                      \tag{1}
$$
可减小 $\theta$。特别，当 $\rho-1<\theta$ 时，若 $Y=O(z_0^{1+\tau})$，$\tau>0$，则两步的整个多项式折扣距离为 $O(z_0^{1+\tau'})$，某个 $\tau'>0$。不要求 $\theta$ 与 $\rho$ 的关系在预选通道前满足。

令 $L_1=1+L$，$g=(p_{t+\ell}-p_t)/(p_{t+\ell}+p_t)$，$\mu$ 为两步盒律的平均。由[一步变分比较 (2)](gain.md#结论)的证明，固定常数 $C_*$ 充分大，对 $z_0\le z\le1$ 均有
$$
               \int (|g|- C_* L_1^4 Y z^{-\epsilon})_+\,d\mu
                              \le C_* L_1^4 a z^\theta .           \tag{2}
$$
前项阈值大于一时仍成立。$z_0$ 有固定正下界时直接用[一步总变差](variation.md#结论)即可。否则取 $U=2 C_* L_1^4 Y$。当 $U<s\le 1$，令 $z=\max(z_0,(U/s)^{1/\epsilon})$。则
$$
        \int_{|g|>s}|g|\,d\mu
             \le 2 C_* L_1^4 a\left(z_0^\theta+(U/s)^{\theta/\epsilon}\right).
$$
当 $0<s\le U$ 用总变差 $C L_1^4 a$。把两式乘 $(\rho-1)s^{\rho-2}$ 从零积到一，第二份幂在 $U$ 的上侧只付 $C U^{\rho-1}$。因此有 (1)，也包括 $U=0$。这里分解可随每个 $z$ 变化，不必把各个有界项辨认为同一随机变量的截幅。
