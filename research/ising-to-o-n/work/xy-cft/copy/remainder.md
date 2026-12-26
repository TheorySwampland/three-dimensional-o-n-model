# 一次项的单向收缩只准许两份交换的正平移

**条件定理，研究推导待复核。** 取[固定算子生成光面位移](fixed.md)的假设，进一步要求 $Z_t$ 正是[一次项的极限群](../modulus/criterion.md#同一个楔自同构群)。具体地可用 W、二进压强前缀均值有界、[算子核心](../modulus/sum.md#附加的算子条件)以及[反向曲率](../weakform/return.md#等价条件) $\mathcal R\le H$。最后一条给所需单向收缩，见[单向能量收缩 (1)](stationary.md#非真空不变向量)。这与[反向曲率下界](curvature.md)是不同方向的附加条件。

## 结论

在整个磁空间上有强交换的非负自伴算子 $H_\infty,H_{\rm r}$，均保持真空的零能，满足
$$
 \boxed{\begin{aligned}
     H&=H_\infty+H_{\rm r},\\
     Z_t H Z_{-t}&=H_\infty+e^{-2t}H_{\rm r}\qquad(t\in\mathbb R),\\
     e^{isH_\infty}\mathcal M e^{-isH_\infty}&\subset\mathcal M,\qquad
     e^{isH_{\rm r}}\mathcal M e^{-isH_{\rm r}}\subset\mathcal M
                                                      \qquad(s\ge0).
 \end{aligned}}                                                      \tag{1}
$$
$H_\infty$ 即[平稳极限](stationary.md#另一光向的极限平移)。在[固定代数的并](fixed.md#两个平移作用相同的代数) $\mathcal A$ 中有 $e^{isH_\infty}$，在 $\mathcal A'$ 中有 $e^{isH_{\rm r}}$。所以 $H_{\rm r}$ 与所有光面剖面及其物理平移强交换。若 $H_{\rm r}=0$，则有全阶磁共形。此页没用任何低角谱假设，尚需排除 $H_{\rm r}\ne0$。

## 在固定代数内产生伸缩

记 $G_t$ 为将 $(u,v,y)$ 送到 $(e^{2t}u,v,e^t y)$ 的物理酉群。置
$$
         e^{itL}=G_t Z_t,\qquad Q=P_{y^2}.
$$
两个酉群强交换。由[光面位移及齐性](../action/moment.md)和 $Z_t$ 与 $Q$ 的强交换，
$$
          e^{-itL}Q e^{itL}=e^{2t}Q,\qquad
          e^{-itL}H_\infty e^{itL}=e^{-2t}H_\infty .                 \tag{2}
$$
第二式用 $H_\infty$ 的强预解式定义和 $G_{-t}HG_t=e^{-2t}H$。

以下证明
$$
                         e^{itL}\in\mathcal A .                       \tag{3}
$$
给非零实数 $s$，在下述核心上有算子等式
$$
                 e^{isQ}He^{-isQ}-H=sL+s^2Q .
                                                                    \tag{4}
$$
在正半径部分用[伸缩极限的核心](../modulus/sum.md#正半径上的强极限)，即 $g(p,Y)h(x)w$ 的张成，两个函数光滑紧支，$p$ 远离零，$x=\log R$，$w$ 在所假定的角算子核心中。那里已得 (4) 和对 $L$ 的核心性。该计算固定 $s$ 时只多一个相位，不要求先对 $H$ 取角谱截断。在 $R=0$ 的部分，[正质量单点的排除](../modular/density.md#伸缩轨道)给 $\ker R\subset\ker\mathsf M$，故此部分约化 $H$，$H=-\partial_Y^2/(4p)$，$Q=pY^2$，$L=i(Y\partial_Y+1/2)$。取 $g(p,Y)$ 乘任一零半径标签即得 (4)，横向伸缩在这份光滑核心上本质自伴。另加真空。

为使用 (4) 的右端为自伴生成元，$L+sQ$ 取 $e^{isQ/2}L e^{-isQ/2}$。由 (2) 展开是所写的和。上述紧支核心也是此共轭的核心，因相位在每个紧段上是三个空间变量的光滑函数。乘相位后的函数可在共同紧段内用有限张量和作一阶导数一致逼近，例如乘略大的分变量截止再取 Fourier 展开。故按 $L,Q$ 共同图范数可逼近，在零半径部分同理。

对 $r\ge0$ 定义
$$
       F_s(r)=e^{isQ}\,e^{irH}e^{-isQ}e^{-irH}.
$$
由[固定代数内的正向作用 (1)](fixed.md#两个平移作用相同的代数)，有 $F_s(r)\in\mathcal A$。在所列核心上其零点右导数为 $is(L+sQ)$。于是对 $r\ge0$，
$$
       \lim_{n\to\infty} F_s(r/n)^n=e^{irs(L+sQ)}
                           \quad\text{强收敛}.                       \tag{5}
$$
这里给出所用的乘积论证。设 $F(h)$ 是强连续的酉、$F(0)=1$，$B_h=(F(h)-1)/h$ 在 $iA$ 的核心上趋于 $iA$，$A$ 自伴。$e^{tB_h}$ 是 Poisson 凸组合的收缩，故 $(1-B_h)^{-1}$ 为收缩。在 $(1-iA)$ 作用核心的稠密像上直接比较，得 $(1-B_h)^{-1}\to(1-iA)^{-1}$ 强收敛。对 $\xi\in\operatorname{Dom}A^2$，令 $\xi_h(t)=(1-B_h)^{-1}(1-iA)e^{itA}\xi$。它及其导数在紧时段上一致趋于 $e^{itA}\xi$ 及其导数，且 $B_h\xi_h(t)$ 也趋于后者。积分 $\xi_h'-B_h\xi_h$ 即得 $e^{tB_h}\to e^{itA}$ 强收敛。取 $h=r/n$，在原核心上由 Poisson 变量 $N$ 的 $\mathbb E|N-n|\le\sqrt n$，
$$
       \|(e^{rB_h}-F(h)^n)\xi\|
                 \le\sqrt n\|(F(h)-1)\xi\|\longrightarrow0 .
$$
稠密性给 (5)。由于 $e^{isQ/2}\in\mathcal A$，由 (5) 取逆并去共轭得 (3)。

## 两份正平移

由 (3)、[固定代数内的正向作用](fixed.md#两个平移作用相同的代数)及 (2)，
$$
    e^{irH_\infty}e^{itL}e^{-irH_\infty}e^{-itL}
                 =e^{ir(1-e^{2t})H_\infty}\in\mathcal A
                                     \qquad(r\ge0).
$$
所以 $H_\infty$ 的全部酉群在 $\mathcal A$ 中。再对这份酉群用固定代数内的正向作用，得 $e^{irH}$ 与 $H_\infty$ 强交换，先取 $r\ge0$ 再取逆。由 $(1+H_\infty)^{-1}\ge(1+H)^{-1}$，在共同谱定义 $H_{\rm r}=H-H_\infty\ge0$。恒等式
$$
                     e^{-irH_\infty}e^{irH}\in\mathcal A'
                                   \qquad(r\ge0)
$$
即给其与 $\mathcal A$ 的强交换。两个原平移均对右楔给正向包含，按[相减引理](../action/order.md#相减)得 $H_{\rm r}$ 的正向包含，符号可在对易代数上按该处的负指数使用。

由 $H_{\rm r}$ 与 $L$ 强交换及 $G_t H_{\rm r}G_{-t}=e^{2t}H_{\rm r}$，得 $Z_t H_{\rm r}Z_{-t}=e^{-2t}H_{\rm r}$，给 (1)。若余项为零，则 $Z_t$ 与 $H$ 强交换，因也与 $p,k$ 交换，已与物理质量强交换。用[一枚磁分量的压缩](../modulus/criterion.md#回到一枚磁分量)即可，说明其中的一步。在正半径取 $x=\log R$，$Z_t=e^{-itb}$ 已与质量、$x$ 的乘子及物理伸缩强交换。故它保持[算子笔](../modular/pencil.md)的整份闭形式，在 Fourier 端保持几乎处处的 $A_\tau$，再由形式对 $\tau$ 连续得到保持 $C$。于是用该处的强交换共形判据。
