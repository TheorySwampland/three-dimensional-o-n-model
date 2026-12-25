# 有序相的两窗联合密度及任意阶温度导数

三维最近邻单位球面，任意 $N\ge2$，$\beta$ 在有序集内任意紧区间。沿用[一枚单腿](reading.md)的 $D=\partial_\beta$、$h=R^{-2}$、$A=m^2/\rho$、$\lambda=m/\rho$ 以及 $Y_\lambda(u)=e^{-\sqrt\lambda |u|}/(4\pi |u|)$。固定两个有限窗 $B,C$，以 $\pi_{B,C+x}$ 表示正场 $hT$ 的联合边缘，第二份坐标平移回 $C$。写 $\pi_B,\pi_C$ 为相应单窗边缘。对每根横轴 $Y$，以 $\ell_{B,Y}$ 表示零场纯态 $\nu_T$ 在 $B$ 上向 $Y$ 转动时的导数测度。以下推导待复核。

## 结论

若 $x/R$ 属于 $\mathbb R^3\setminus\{0\}$ 的任一固定紧集，对任意固定整数 $k\ge0$、$\epsilon>0$，有
$$
 \boxed{\quad
  \left\| D^k\left[
       \pi_{B,C+x}-\pi_B\otimes\pi_C-
        \frac{Y_\lambda(x/R)}{R\rho}
                \sum_{Y\perp T}\ell_{B,Y}\otimes\ell_{C,Y}\right]\right\|_{\rm TV}
                        \le C_{k,\epsilon}R^{-2+\epsilon}.
 \quad}                                                            \tag{1}
$$
和按横向正交基取，$D$ 保持 $x,h$ 不变。也可在相对各点先验乘积的密度上取任意固定阶的 $C^a$ 范数。此处要求外场及距离按给定比例同时变化。

证明先对 $B,C$ 上两个任意绝对值至多一的实测试 $F,G$ 得到低频谱公式。以[旋转系数](reading.md#结论) $c_{F,Y}(h)$ 为记号，在 $R|q|\le R^\delta$ 时，
$$
  \left|D^k\left[\Gamma_h(F,G;q)
        -\sum_{Y\perp T} c_{F,Y}(h)c_{G,Y}(h) Q_h(q)\right]\right|
                                        \le C_\epsilon R^{1+\epsilon}.
                                                                    \tag{2}
$$
$\delta>0$ 可随温度导数阶数和所需精度缩小。常数可依赖固定窗口。

## 两枚读数的起始界

在[有界测试的累积量](restriction.md#在当前窗口尺度以上传递)中将表改成
$$
       \mathcal I=(U_F(q),U_G(-q),X_{n_1},\ldots,X_{n_{r-2}}),
                                      \qquad r\ge2 .
$$
$U_F(q)=\sum_x e^{-\mathrm i q\cdot x}F_x$，$U_G$ 类似。其余记号保持，$C_{\mathcal I}=V^{-r/2}\kappa(\mathcal I)$、$P_{\mathcal I},Q_{\mathcal I}$ 为增加一、两枚单腿的归一化累积量，$V=L^3$，$L\asymp R^{1+\eta}$。体量 $F_{\mathcal I}=V^{-1}\kappa(\mathcal I)$ 的估计用 $R^{-3(r-2)/2}$ 归一。有限盒到体量及额外场微分时，允许两枚有界测试，因为[实轴插值 (3)](restriction.md#有界测试的实轴插值)可先展开各个平移位置。在同一份矩中把两枚测试的乘积视为一枚支在点集并上的有界函数，再作先验多项式逼近；点数固定，与两窗距离无关。成积的不同矩分别如此做。体量比较则把两窗仍视为带独立位置的不同标签。

对任意固定 $k,j$，下标 $j$ 表示另作 $j$ 枚实际场波微分，所用频率均在 $c R^\delta$ 的缩放范围。先证明
$$
   \begin{aligned}
      |(D^k C_{\mathcal I})_j|&\le C_\epsilon R^{2+\epsilon},\\
      |(D^k P_{\mathcal I})_j|&\le C_\epsilon R^{5/2+\epsilon},\\
      |(D^k Q_{\mathcal I})_j|&\le C_\epsilon R^{3+\epsilon}.
   \end{aligned}                                                    \tag{3}
$$
说明相对于[单测试递推 (5) 至 (9)](restriction.md#在当前窗口尺度以上传递)的各处改动。照旧对 $k$ 归纳，较低阶使用 (3)，$k=0$ 时无需这些输入。用两份 $V$ 直接估两枚有界平移和，初始 $C$ 的指数可取 $3+3k/2+\epsilon$，与表长无关。若第一行暂用 $\alpha\ge2$ 代替二，第二、三行由[单腿递推](velocity.md#加一枚或两枚自旋)可分别取 $\alpha+1/2,\alpha+1$。这里及以下暂略任意小损失，降温度阶数时的 $\delta/2$ 损失同[高阶单腿 (11)](smoothness.md#本阶的单腿界)，可预先缩小低阶损失及 $\delta$。

插入 $H_l^\circ$ 时，两枚单腿在同组的费用为 $R^{\alpha+1}$，分开时若两枚原读数在同组，另外一组用纯 $X$ 的 $P$ 界 $R^{1/2}$，仍为 $R^{\alpha+1}$。若两枚原读数分属不同组，两边都用[单测试 (3)](reading.md#保留外部动量)，费用为 $R^4$。故与[大块 (7)](restriction.md#取出大块并返回原阶)相同的归一化下费用为
$$
              C_\epsilon\sqrt V l^{-3}
                        (R^{\alpha+1}+R^4)R^\epsilon ,
                     \qquad l\ge R^{1-\delta}/2,\quad l\le R .
$$
取出一份这样的 $X_l$，多除 $\sqrt l$，得到 $O_\epsilon((R^{\alpha-1}+R^2)R^{4\delta+\epsilon})$。在[场微分 (9)](restriction.md#取出大块并返回原阶)中乘 $h\sqrt V$，得到相同上界。显式中心项由 $A_n\mathcal V a$ 的幅度 $R^{-3/2+\delta/2+\epsilon}$ 及 $P$ 界支付 $R^{\alpha-1+\delta/2+\epsilon}$，交换项由低温度阶数支付 $R^{2+\epsilon}$。最后的下一阶和仍将暂定费用乘 $O(R^{-\delta/2})$，如前逐次应用[频率传递](motion.md#频率小的时候减去零频)的增长界，即得 (3)。此处固定的 $q$ 在积分时不动，两枚读数的动量相抵。增长指数严格正，不需要零频相消。

## 在一侧扣掉全部线性旋转项

将表中第一枚读数改为
$$
                  F^\circ=F-\sum_{Y\perp T} c_{F,Y}(h)Y .
$$
作空间变化的场波微分时保持 $c_{F,Y}(h)$ 不动，作温度或齐场微分时读作当前的系数。固定阶温度导数后的系数一致有界；再乘 $h\partial_h$ 时至多 $C_\epsilon R^{-1+\epsilon}$，见[推前律微分 (6)](reading.md#非光滑测试的旋转)。

对于只含 $U_{F^\circ}(q)$ 和任意多枚 $X$ 的表 $\mathcal A$，无需场波微分时有
$$
                        |D^k P_{\mathcal A}|
                             \le C_\epsilon R^{1+\epsilon}.          \tag{4}
$$
确实没有 $X$ 时，该式是[一枚单腿 (1)](reading.md#结论)除以 $h$。有 $X$ 时用[单腿递推 (3)](velocity.md#加一枚或两枚自旋)，其左侧由[单测试 (3)](reading.md#保留外部动量)至多 $C_\epsilon R^{1/2+\epsilon}$。除以 $h\sqrt V$，即得 $R^{1+\epsilon}$。删项上的额外相位系数按相同方式，$\delta$ 充分小即可。$P_{\mathcal A}$ 的单腿动量只能是 $q$，否则为零。

现在重做两枚读数大块的 $j=0$ 估计，不再要求额外场微分。两枚单腿在同组时用 (3) 末行，分开时两枚原读数在同组用 (3) 第二行乘纯 $X$ 的单腿估计，分属不同组时用 (4) 乘另一组的 $R^{2+\epsilon}$。三种情况都只需 $R^{3+\epsilon}$。于是取出大块和在场微分中插入大块，都只付 $R^{1+4\delta+\epsilon}$。

为说明这里没有多出一个交换项，先在齐次场把 $c_{F,Y}$ 固定，再按
$$
  M h\partial_h C_{\mathcal I}
       =-h\sqrt V\left[
           V^{-(r+1)/2}\kappa(\mathcal I,H_l^\circ)
                       +\sum_{n<l}\sqrt n C_{\mathcal I,X_n}\right]
$$
计算单独的场导数。各 $X_n$ 中的均值为齐次常数，与零行和相乘消失。恢复 $c_{F,Y}$ 的场导数时多出的项至多 $C_\epsilon R^{1+\epsilon}$，因为 $h\partial_h c$ 乘 (3) 首行。在右边先除以 $M$ 再作 $D^k$。当 $\beta$ 导数命中 $1/M$，下一阶项中的温度阶数严格减小。故按 $k$ 归纳，保留 $D^k$ 本身的下一阶和，其余项已可用低阶的 $R^{1+\epsilon}$ 界。由 $M$ 一致离零，这个和的传递系数仍为 $O(R^{-\delta/2})$。从 (3) 首行的指数二起步，齐次场上逐阶积分，得任意 $r\ge2$ 的
$$
                  |D^k C_{\mathcal I}|\le C_\epsilon R^{1+\epsilon}
                        \qquad(\mathcal I\text{ 含 }F^\circ,G).
$$
用到的低阶小幂在确定频率范围前预先缩小。本次只在 $j=0$ 迭代，更高场微分已在 (3) 中完成。取 $r=2$ 后体量正是 $\Gamma_h(F^\circ,G;q)$。对余下的 $\Gamma_h(Y,G;q)$ 用[单腿式 (1)](reading.md#结论)，即得 (2)。

## 位置和联合密度

对任意两枚固定窗的有界测试，在 (2) 用[任意阶温度导数的低频公式](smoothness.md#结论)和[三个方向平滑](endpoint.md#频率与空间)。两端都允许固定局部读数，反射差分中高阶步长的方向与原来相同，在两窗之间足够远时才使用，温差插值在每个固定位置用能量矩即可。因此
$$
   D^k\operatorname{Cov}_h(F_0,G_x)=
       \frac1R D^k\left[
           A Y_\lambda(x/R)
                          \sum_{Y\perp T}c_{F,Y}(0)c_{G,Y}(0)\right]
                                +O_\epsilon(R^{-2+\epsilon}).
$$
为得到联合密度，将两窗内的自旋分别给定为 $u,v$。两窗没有相邻边，故密度差恰为两份单窗条件密度核在外邻点上的协方差。对温度取 $k$ 阶导数，按乘法法则处理显式核导数。各自的 $C^a$ 范数都一致有界，换成零场的核时误差至多 $C h$，在主项中作此替换不影响精度。最后在零场用旋转后的纯态仍满足同一 Gibbs 规格，故该核对外邻点的转动期望导数正是各单窗密度的推前导数。$A/m^2=1/\rho$，这给出 (1) 的密度版本，积分即得全变差版本。
