# 把球面上的读数带回北极

**研究推导，待复核。** 用[逐点移动孔的两条 Ward 式](ward.md)、[一次空间矩](tail.md)和[一张真格图](profile.md)。仍在三维临界自由 XY。目标是把[秩一亏损](deficit.md)中的 $G$ 换成普通的球面磁压强。以下局部估计并不要求三次秩为一。

在一段晚期真实时间上取 $\varepsilon\downarrow0$，设 $H_\nu+\sigma\le C\varepsilon$，图深度 $M$ 超过 $\log(1/\varepsilon)$ 的每个固定幂。各次积分均在原实段内，使用的对数时间偏移先只到 $C\log(1/\varepsilon)$，$C$ 任意固定。后文作较长平均时需要这项上盖在平均窗及该余量中成立。[亏损 (2)–(3)](deficit.md#在峰附近有固定符号)可取 $\varepsilon=m$。原格截断余项记为 $\mathcal R$，在全篇所用的固定参数幂内可小于 $\varepsilon$ 的每个固定正幂。

## 球面单位

用 $t$ 表绝对对数格长。在以 $e^t$ 为单位的真格图上，令 $s>0$ 为曲率，$D_s(x)=1+s|x|^2/4$。在单位三球取北极 $o$，在余纬 $\theta$、方向 $u\in S^2$ 处的点 $p$ 记为
$$
       p=(\sin\theta\,u,\cos\theta),\qquad
       x=x(p)=2s^{-1/2}\tan(\theta/2)u,\qquad
       \lambda(p)=\log D_s(x)=-2\log\cos(\theta/2).
$$
$d\mu$ 为单位概率面积，$V=2\pi^2$，$R_s=Vs^{-3/2}$，故 $dx=D_s^3 R_s\,d\mu$。记
$$
       H_p(t,s)=D_s(x)^3 H_\omega(x),\quad
       P_p(t,s)=D_s(x)^3 P_\omega(x),\quad
       K_p(t,s)[g]=\delta_g P_p(t,s) .
$$
沿用[相位平均的原始定义](profile.md#将网格相位积分掉)，此图的相对时间为零，$\omega(x)=\log D_s(x)$。$g$ 为球面光滑函数，变分令 $\omega$ 增加 $g(p)$，在 $K_p$ 中只对 $P_\omega$ 变分，外面的 $D_s^3$ 不动。尤其 $K_p$ **包含**局部对角项。以后写 $H=H_o,\ P=P_o,\ K=K_o$。用横线表对 $p$ 作 $\mu$ 平均，$W(t,s)$ 为相位平均的对数配分。各位置仍用相应图中的绝对长度作单位修正。

涉及 $t$ 的恒等式可以在长度一的绝对时间图中读取，以其中的相对时间变量求导。重叠图的 $H,P,K,B_R,W$ 相差 $\mathcal R$，这是[格长校正的相邻图比较](step.md#同一时刻任选一张图)在固定次数的参数导数下使用。这里 $s+s^{-1}$ 及各次另用的光滑测试范数允许在 $\varepsilon^{-C}$ 以内。对标量中心移到 $|x(p)|\le\varepsilon^{-C}$ 时，先将源按相应位置平移再作相同比较。跨越 $C\log(1/\varepsilon)$ 的倍率也可在一张图中作，误差只多 $\varepsilon$ 的固定负幂。需要时在各整数原点的重叠图上用单位分解加权，其导数有界。因相邻图差是 $\mathcal R$，只在求一次时间导数的恒等式中另加 $\mathcal R$。后述 $\Pi$ 带有两端截断时仍用[原来的截取](step.md#两端抹去的积分)，不对所选的 $M$ 求导。

## 球面方程

设 $J$ 是单位三球上一个旋转生成元，模长按环境四维矩阵范数至多一。则
$$
 \boxed{\begin{aligned}
       \overline H&=-R_s^{-1}(\partial_t+2s\partial_s)W+\mathcal R ,\\
       \overline P&= R_s^{-1}\partial_t W+\mathcal R ,\\
  \int H_p Jg(p)\,d\mu(p)&=\int (J\lambda)(p)K_p[g]\,d\mu(p)
                                      +\mathcal R\|g\|_{C^k}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $k$ 为某一固定整数。第一行仅用 $(\partial_t+2s\partial_s)\omega=1$。第二行是[伸缩式 (4)](profile.md#单源的两条恒等式)。$P$ 的全空间积分在相位平均后正是以 $p$ 作标量中心的图的平均。第三行用 $J$ 的立体图共形场 $V_J$。它至多二次，$\sigma_J=\operatorname{div} V_J/3=J\lambda$，因为保持 $e^{-3\omega}dx$。在[单源 Ward (1)](ward.md#一份实际源和两种微分)中，$\delta_{V_J}\omega=\sigma_J-J\omega$ 在原剖面为零，沿 $g$ 微分给 $-Jg$。由 $\delta_g W=-R_s\int H_p g\,d\mu$ 及常数 $R_s$ 消去即得。这里没有对 $P$ 在原格的空间位置作微分。

三行的外场截断在 $|x|\asymp e^{b_f M}$，$\partial_t$ 和 $J$ 方向使其变动至多付 $C(1+|x|)$ 及曲率的固定幂。原场衰减为 $4+\alpha$ 次，$0<\alpha<1/4$，所以仍留指数。标量积分截断在更远处，其余项可用下节估计。若使用连续导数的时间图，就取绝对原格不动，相对 $e^t$ 恢复 $H,P,K$ 的体积倍率，如[对调式 (5)](profile.md#单源的两条恒等式)。在方向 $g$ 同时微分时，$g$ 在所求时刻取定。

## 球面尾

下列估计中的 $C,k$ 固定，增加要求的有限次光滑窗导数时可相应扩大。令 $r=\min(1,s^{-1/2})$，$D=1+|x(p)|/r$。在实际积分的外截断以内有
$$
 \begin{aligned}
  |P_p|+|K_p[g]|/\|g\|_{C^k}
    &\le C\varepsilon (1+s^{-1})^C
                   r^{-1}(1+|x|/r)^{-4-\eta}D_s(x)^3,\\
  \int_{D>L}(1+|J\lambda|)(|P_p|+|K_p[g]|/\|g\|_{C^k})\,d\mu
    &\le C\varepsilon (1+s^{-1})^C r^{-1} L^{-\eta} .
 \end{aligned}                                                      \tag{2}
$$
可另加 $\mathcal R$，$\eta>0$。第二行中 $|J\lambda|\le C(1+\sqrt s |x|)$。对于 $s\ge1$，任一固定阶 $l$ 有
$$
       \sup_{\theta\le1/3}|\partial_p^l H_p|\le C_l,\qquad
                          \int |H_p|\,d\mu\le C.                  \tag{3}
$$
$s<1$ 时右边允许 $(1+s^{-1})^{C_l}$。

先看 $s\le1$。用[一点标量及集中源 (7)](tail.md#三份局部估计)的均值上盖及带参数版。$A_0$ 至多为 $1+s^{-1}$ 的固定幂，长度的单位给出的导数由[磁权 (1)](contact.md#尺度和磁单位)控制。为使估计完整覆盖标量的外截断，在超过源支撑的固定倍数以后，标量处没有源，直接用[中心化集中源 (6)](tail.md#三份局部估计)的偶转移，乘远标量壁上的 $C\varepsilon D^{-3+\nu}$。如在最外层先只使用幂 $-3+\nu$ 的粗壁上盖而丢去 $\varepsilon$，该层半径的指数足以支付所丢因子。$H$ 的点腿用[有场点的实际费用](double.md#磁点在有界场中的局部上盖)。平移相位平均后，移中心时只需动源、长度和密度倍率，中央各阶导数用普通体窗，故 (3) 的小曲率版本成立。

在 $s\ge1$ 时先按 $r$ 换到单位球。新源在单位球图中为
$$
         l_{\rm new}(z)=r^{-1}D_1(z),\qquad
      f_{\rm new}(z)=l_{\rm new}(z)^{-3}
          \mathfrak a(t+\log r)/
          \mathfrak a(t+\log r+\log l_{\rm new}(z)).
$$
有 $C r^{2.2}(1+|z|)^{-4-\alpha}$ 的局部 Hölder 界，$g$ 方向的导数亦然。标量多出 $r^{-3}$，但[缩孔 (2)](transfer.md#一枚孔缩短)中的每一处相邻差含一枚近源，固定孔项中裸标量均值为零，故仍保留一枚 $r^{2.2}$。远处的衰减估计也保留这一枚，因[稀源 (5)–(7)](tail.md#三份局部估计)中的 $\xi$ 及每个 $\exp\Phi(F)/Z(F)-1$ 在小场下分别保留一次源。接触项自身含 $f$，$g$ 的变分只对带源项作用。改变长度及包络的 $r^{-C\nu}$ 费用可由 $r^{0.2}$ 吸收。用球面测度即得 (2)。对 $H$ 直接用新单位的 $r^{-3}f_{\rm new}$ 乘磁点均值，后者也保留一枚 $r^{2.2}$。零场均值为零，沿源幅度积分一次，使用[点与体窗的共同估计](double.md#磁点在有界场中的局部上盖)。中心在固定小帽内时，按同一方法把位置导数移给 $f_{\rm new}$，其每阶有相同衰减。得 (3)。对数长度 $|\log r|\le C\log(1/\varepsilon)$ 足够，更远倍率不在 (2)–(3) 中使用。

## 以标量位置作图原点

记 $U_p$ 为 $o,u$ 张成的二维平面内将 $o$ 转到 $p$ 的旋转，正交补上不动。$\theta=\pi$ 的零测集不用选取。设 $L\ge2$，$D\le L$，$A_s=1+s+s^{-1}$。有
$$
 \boxed{\begin{aligned}
     P_p(t,s)&=P(t+\lambda(p),s)+O(\varepsilon^2(A_s L)^C),\\
     K_p(t,s)[g]&= K(t+\lambda(p),s)[g\circ U_p]
                   +O(\varepsilon^2(A_s L)^C\|g\|_{C^k}).
 \end{aligned}}                                                     \tag{4}
$$
可加 $\mathcal R$。$L$ 允许在 $\varepsilon$ 的任意预定负幂以内。

用[固定中心的运动 (2)](diagonal.md#固定点及活动位置)，横坐标取 $x=x(p)$。以 $e^{t+\lambda(p)}$ 为长度的北极图先作该特殊共形运动，再平移 $e^t x$，正好得到当前图，球面上的作用为 $U_p$。这可直接将 $x=2s^{-1/2}\tan(\theta/2)u$ 代入有理式核对。在标量位置的**绝对空间**导数恒为一，故换回两种球面体积单位时恰得到 $D_s^3$。由[第二条 Ward (2)](ward.md#一份实际源和两种微分)积分整个运动，其右边据[一次矩 (2)](tail.md#结论)至多为 $C\varepsilon^2(A_sL)^C$。球面方向 $g$ 在途中的值由相应球面图传输。在中间图的平移中心及尺度下它仍是一枚球面旋转后的 $g$，局部 Hölder 费用及所用固定阶导数只多 $(A_s L)^C$。特别，立体图变换把某些点送到无穷远，不要求这些点附近的方向有欧氏紧支。可以先在每张中间图将源截断，按[运动中的外截断误差](diagonal.md#固定点及活动位置)处理。沿 $\log l$ 变分时固定运动本身，第一项读数的方向为 $g$，第二项为 $g\circ U_p$。一次矩的参数导数保持二次费用，于是得 (4) 末行。这一步始终保留局部对角质量，无需点对点的对角导数。
