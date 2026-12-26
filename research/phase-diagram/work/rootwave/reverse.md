# 用近处的齐次横核与远处的荷代价反向控制表面压强

研究推导，待复核。沿用[对偶表面上界](upper.md)的三维最近邻，固定有限 $N\ge2$，逆温度在任意正紧区间。取 $0<h\le h_0$，$h_0$ 充分小。记
$$
     \mu_h=\min\{1,g^{-1}(P(h))\},\qquad
     E(h)=P(h)/\mu_h,\qquad
     J(h)=\tfrac12 h^2\sum_x |x_1| T_h(x)
$$
其中 $T_h$ 为齐次实场 $hX$ 的一根横核。这里 $E$ 为两种体压强的比较量，$\Sigma$ 为[互补单荷的表面压强](surface.md)。特别地 $\Sigma\le41E$。

## 带余项的反向估计

任意 $0<s\le1$，$B\ge2$，有
$$
 \boxed{\qquad
   \Sigma(h)\le C\left[
       s^{-2}J(sh)+\Sigma(sh/2)
       +E(h)\left(B\frac{P(sh)}{P(h)}
                         +\frac{\log^2(2B)}B\right)\right].
        \qquad}                                                     \tag{1}
$$
因而
$$
   \Sigma(h)\lesssim s^{-2}J(sh)+\sqrt s\log(2/s) E(h).
                                                                    \tag{2}
$$
若 $\Sigma(h)\ge c E(h)$，则 $\Sigma(h)\lesssim_c J(h)$。这一附加条件可以只要求在指定的场序列上。无条件地，任意 $0<\gamma<1/9$ 有
$$
                   \Sigma(h)\lesssim_\gamma
                              J(h)^\gamma E(h)^{1-\gamma}.           \tag{3}
$$
这里用[两组场分别改变 (2)](../pressure/phase.md#结论)的 $J(sh)\le s^{-2} J(h)$，分别取固定小 $s$ 或按 $J(h)/E(h)$ 优化，允许略减指数以吸收对数。下文还给出对数积分版。仍缺在 $E(h)\gg\Sigma(h)$ 时不损失幂的反向比较。

## 远处源的代价

取 $\ell=\lceil B/\mu_h\rceil$。对正荷只保留 $+$ 半盒内离两缝均超过 $\ell$ 层的部分，负荷保留整个 $-$ 半盒，二者强度均为 $h$。对于其对数配分比 $D_{\rm far}$，
$$
                \limsup_{L\to\infty} \frac{D_{\rm far}}{A}
                      \lesssim E(h)\frac{\log^2(2B)}B,
                       \qquad A=L^2 .                               \tag{4}
$$
在[截断实表](surface.md#逐层的粗上界与截断)的两个支撑上分别取
$\alpha_n=\pm 2\log(B+\mu_h d_n)$，$d_n$ 为到本支撑区间最近端层的距离。在空隙线性插值。用[联合增压的有限周期不等式](upper.md#保留逐层偏移的范围)而不取粗上界。若 $B$ 大于固定绝对常数，则每层 $2|v_n|\le\mu_h$，$v_n=\alpha_{n+1}-\alpha_n$。实场项在两支撑各以 $4P_L(h)(B+\mu_h d_n)^{-2}$ 控制。偏移项合计至多
$$
       C \frac{g_L(\mu_h)}{\mu_h^2}\sum_n v_n^2
            \le C \frac{g_L(\mu_h)}{\mu_h}\,
                                 \frac{\log^2(2B)}B .
$$
在支撑内用倒数平方和，空隙内用常斜率。先固定 $h,B$ 再送周期宽度趋于无穷，$g(\mu_h)\le P(h)$，即得 (4)。$B$ 较小时用 $\Sigma\lesssim E$。删去负荷远端时同理。

## 保留近处并补足实场

令 $p_0=h\mathbf1_+,\ q_0=h\mathbf1_-$，分为离缝 $\ell$ 层内的 $p,q$ 和余下 $p_f,q_f$。另置 $l=sh/2,\ d=l^2/h$。考虑
$$
       p_*=h\mathbf1_+ + d\mathbf1_-,\qquad
       q_*=h\mathbf1_- + d\mathbf1_+ .
$$
实场 $2l X$ 下两半反向放大荷源即得这两个表，所需相对虚角大小为 $2\log(h/l)$。由[实场矩阵 (2)](pencil.md#一张矩阵的两次压缩)，
$$
    0\le D(p_*,q_*)-D(l,l)
          \le 2\sinh^2(\log(h/l)) B_L(2l),\qquad
       B_L(2l)=(2l)^2\!\sum_{i\in+,\,j\in-} T_{2l,L}(i,j).
                                                                    \tag{5}
$$
确实左边为
$\frac14\operatorname{Tr}\log[I+4\sinh^2(\log(h/l)) K_{2l}^2]$
的逼近极限，用 $\log(1+x)\le x$。除 $A$ 后 $B_L(2l)\to 2J(sh)$。

将 $p_*,q_*$ 只留远处部分记作 $u,v$。由源系数非负及[异号超模的下界 (5)](surface.md#紧支源和齐次参考)，
$$
          D(p_*,q_*)\ge D(p,q)+D(u,v)-D(p,v).
$$
远处的 $D(u,v)$ 至少为远处实场 $D(l_f,l_f)$。事实上在同强度实场下取每个源单项式并配以两荷互换的单项式，虚角放大贡献为 $\cosh$。近处的 $D(p,q)$ 至少为 $D_L(h)-2D_{\rm far}$，用单表次可加。余下交叉项 $D(p,v)$ 分两类。

* $v$ 的强度 $h$ 部分同 $p$ 隔了 $\ell$ 层，费用至多为 $D_{\rm far}$。
* $v$ 的强度 $d$ 部分在 $+$ 半盒中间。按 $p$ 靠近两条接缝的两段分开，各与该部分相邻。两组不交区间都可由一对平移过的相对半盒覆盖。事实上取两区间之间的切面为新接缝即成。对两种源反向缩放成同一强度 $\sqrt{h d}=l$，故两项合计至多为 $2D_L(l)$。

最后
$$
          D(l,l)-D(l_f,l_f)\lesssim A\ell\, P_L(2l).
$$
用实场凸性以全场梯度估增加量，受影响的层共 $4\ell$ 个，且 $2l M_L(2l)\le2P_L(2l)$。代回 (5)，再用 (4) 得 (1)。

由 $P(sh)\le sP(h)$ 和化学势的[二进比较](upper.md#保留逐层偏移的范围)，有
$$
        E(sh)\lesssim \sqrt{P(sh)/P(h)}\,E(h).
$$
确实当 $\mu_{sh}<\mu_h$ 时，
$P(sh)=g(\mu_{sh})\le C(\mu_{sh}/\mu_h)^2P(h)$，相等时更直接。取 $B=4s^{-1/2}\log(2/s)$ 即得 (2)。

## 对数积分

记 $d\ell_\alpha(h)=h^{-\alpha}dh/h$，$0\le\alpha<2$。任意 $0<a<b\le h_0$，
$$
    \int_a^b\Sigma\,d\ell_\alpha
      \lesssim s^{\alpha-2}\int_{sa}^{sb} J\,d\ell_\alpha
            +\sqrt s\log(2/s)\int_a^b E\,d\ell_\alpha .               \tag{6}
$$
取 $s$ 为常数可在 $\int E\lesssim\int\Sigma$ 的区间上吸收第二项。一般取 $0<\gamma<1/(5-2\alpha)$，则
$$
    \int_a^b\Sigma\,d\ell_\alpha
       \lesssim_{\alpha,\gamma}
          \left(\int_0^b J\,d\ell_\alpha\right)^\gamma
          \left(\int_a^b E\,d\ell_\alpha\right)^{1-\gamma}.
$$
当第一项积分很大时直接用 $\Sigma\lesssim E$ 即可。这里右侧第一项可能发散，此时保留 (6)。对原问题的两个端点，这些比较未给出 $E$ 与 $\Sigma$ 之比的统一上界。
