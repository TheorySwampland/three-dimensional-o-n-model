# 只多平均一根动量即可作任意固定阶接触减除

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi/2\le b\le\beta_\chi$，$m=m_{\rm ax}(b)$。取时间轴 $0$、切向流 $j_1$，用[完整整数流协方差](sextic.md)的 $x(t)=2-2\cos t,\ x_R=x(1/R)$。平均掉与被测流同向的动量，只留另一根横向动量为零，写
$$
             k^\sharp(t)=\int_{-\pi}^{\pi}
                        \widehat K_{11}(t,p_1,0)\frac{dp_1}{2\pi}.
$$
则有有限正测度和如下比较。对每个固定实数 $s>0$、$R\ge1$，记 $U(l)=\langle j_1(0)j_1(le_0)\rangle$，有
$$
 \begin{aligned}
       k^\sharp(t)&=\int\frac{x(t)}{x(t)+\lambda}\,d\sigma^\sharp(\lambda),
                       \qquad \sigma^\sharp(\{0\})=0,\\
       D_s^\sharp(R)&=\int\left(\frac{x_R}{x_R+\lambda}\right)^s
                                                       d\sigma^\sharp(\lambda),\\
      D_s^\sharp(R)&\asymp_s \sum_{l\ge1}\min(1,(l/R)^{2s})\, l\, U(l).
 \end{aligned}                                                             \tag{1}
$$
这里的和只读真正的**分离点**。比较不需要柱、流矩、磁极限或 $mR$ 的限制。特别有
$$
        \boxed{\quad R^2\sup_{|y|_\infty\ge R,\ i,j}|K_{ij}(y)|
                                                 \le C_s D_s^\sharp(R),
            \qquad
                 D_s^\sharp(R)\ge c_s\,m^2(1+(mR)^2)^{-s}.
               \quad}                                                      \tag{2}
$$
第二项用于充分小的 $m>0$。与[单轴式 (1)](sextic.md)相比，任意大的固定 $s$ 都可以使用。

## 同一张键面与一条线

记
$$
       C_l(y)=\langle j_1(0)j_1(le_0+y e_2)\rangle,\qquad
       S(l)=\sum_{y\in\mathbb Z} C_l(y),\qquad l\ge1.
$$
由[键面折叠的逐点非负性](../shell/oblique.md#穿过同一张键面)，$C_l(y)\ge0$。两轴转移给 $C_l(y)\le U(l)$，$y\ne0$ 时也至多 $U(|y|)$，故 $S(l)\le C l^{-2}$，用了[三次远端上盖](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)。还有
$$
                  c l\,U(2l)\le S(l)
                         \le (2l+1)U(l)+2\sum_{y>l}U(y).                    \tag{3}
$$
为证首项，令 $F_l(p)=\sum_y e^{-ipy} C_l(y)$。按原时间转移这是 $e^{-lE}$ 加权后投至第二动量轴的正谱密度，归一为 $dp/(2\pi)$。由[格点联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，$0\le F_{2l}(p)\le e^{-c l|p|}F_l(p)$。又因各点非负，$F_l(p)\le F_l(0)=S(l)$。积分即得。

$S(l)$ 是正转移矩。可在第二轴取长为 $N$ 的一排流，和除以 $\sqrt N$，由同一行上三次衰减有统一二阶界。其 $l$ 步自配对趋于 $S(l)$。取谱弱极限，得 $S(l)=\int e^{-lE}\,d\nu(E)$。允许转移零点 $E=\infty$，可直接删去，$E=0$ 无原子。由于 $\sum S(l)<\infty$，下式给有限正测度
$$
          \lambda=4\sinh^2(E/2),\qquad
                    d\sigma^\sharp(\lambda)=\coth(E/2)\,d\nu(E).
$$
对 $k^\sharp$，非零 Fourier 系数正是 $-S(|l|)$。可先对第二动量轴用 Fejér 平均，再由逐层绝对求和与离零连续性传入；乘子本身有界。零频 $t=0$ 的值为零，因 $\widehat K_{11}(0,p_1,0)=0$ 于 $p_1\ne0$，且以支配收敛可取 $t\to0$。由[轴向 Fourier 公式 (4)](../current/difference.md#一层只漏掉库仑项)或直接求几何和，得到 (1) 的 Stieltjes 表示。

## 任意正次的权

令 $w_l=\min(1,(l/R)^{2s})$。在 $0<E\le1$，按 $l\asymp E^{-1}$ 的一段给下界，再按倍增段给上界，有
$$
         \tanh(E/2)\sum_{l\ge1} w_l e^{-lE}
                   \asymp_s \min(1,(RE)^{-2s})
                   \asymp_s\left(\frac{x_R}{x_R+\lambda}\right)^s .
$$
在 $E>1$ 两边分别至多 $C_s R^{-2s}$。这些加性误差都可吸收。确实 $U(1)>0$ 在所用温区有共同正下界，也可直接取 $U(2)$。由[原格两种流阈值](../mass/threshold.md)各温度下严格正，而关于温度在亚临界紧段连续，临界由自由耗尽的 Ginibre 单调和有限图连续性得磁角色矩左连续。由 (3) 得 $\sum w_l S(l)\gtrsim R^{-2s}$。同时 $\nu$ 总量一致有界，故由 $S(1)\gtrsim1$ 可取固定 $E_0$ 使 $[0,E_0]$ 内有共同正质量，得 $D_s^\sharp(R)\gtrsim_s R^{-2s}$。所以
$$
                       D_s^\sharp(R)\asymp_s\sum_{l\ge1} w_l S(l).
$$
用 (3)，上界的双和按 $y$ 先固定再求 $l<y$，下界的偶数步由单调性和 $w_{2l}\le 2^{2s}w_l$ 回到全部步数，第一步单列。得 (1)。

于是 $R^2 U(R)\le C_s D_s^\sharp(R)$，用固定倍率较小间距和[法向不超过切向 (1)](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)、中面反射，得 (2) 首式，差分照常可取。若 $R=1/m$ 且 $R^2 D_s^\sharp(R)\to0$，由 $D_s^\sharp(l)\le C_s\max(1,(R/l)^{2s})D_s^\sharp(R)$，每个正距归一法向读数消失且向内仅有 $2s+2$ 次幂损失。这与[真空阈值 (2)–(3)](front.md#结论)冲突。其余 $R$ 直接比较正积分核，得 (2) 第二式。

## 频率检验

取任意固定正整数 $s$，$x_j=x(j/R)$，$R$ 充分大。只须
$$
             (-1)^{s-1} x_R^s\sum_{j=1}^s
               \frac{k^\sharp(j/R)/x_j}
                    {\prod_{l\ne j}(x_j-x_l)}
                 =\int\frac{x_R^s}{\prod_{j=1}^s(x_j+\lambda)}
                                   \,d\sigma^\sharp(\lambda)
                  \asymp_s D_s^\sharp(R).
$$
任意 $x,\ldots,x^{s-1}$ 次的接触在左端全消。$R^2D_s^\sharp(R)$ 一致有界即可给[单流阈值与质量窄窗](front.md)的法向能量结论及[一荷紧性](compact.md)，在 $Rm\to\mu>0$ 只需这个当前温度的检验。这里没有将任意次数的真空谱增长界直接等同于全旋转的连续流。
