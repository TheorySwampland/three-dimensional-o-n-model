# 自旋二点函数对电流平面和的控制

## 平面不等式

沿用[电流谱](current.md)和[零动量刚度](stiffness.md)的记号。$K_{ij}(x)$ 为 Fourier 整数流协方差，$g(t)=\langle s_0\cdot s_{te_0}\rangle$。三维最近邻铁磁 XY 的零场无限体积自由态满足

$$
 \boxed{\qquad
 \sum_{z\in\mathbb Z^2}|K_{00}(te_0+z)|\le\beta g(2t)
 \qquad(t\ge1).\qquad}                                                       \tag{1}
$$

偶数边长 $n\ge4$ 的立方环面则满足

$$
 \boxed{\qquad
 \sum_{z\in(\mathbb Z/n\mathbb Z)^2}
  \big(|K^{[n]}_{00}(te_0+z)|+
       |K^{[n]}_{00}((n/2-t)e_0+z)|\big)
 \le\beta g_n(2t),\qquad 1\le t<n/2 .\qquad}                                 \tag{2}
$$

这里 $g_n$ 是同一环面的二点值。由守恒，每个整面的有符号和为 $\operatorname{Var}W_n/n^2$，所以 $2\operatorname{Var}W_n\le\beta n^2 g_n(2t)$。这是直接由折叠正性得到的绝对和界。另一种保留二次触面概率的判据见[触面迹](sharpness/terminal.md#应用到立方环面)。

**证明。** 取反射 $\vartheta(t,z)=(1-t,z)$，把层一所在的一半称作右半。先在对称有限自由盒，或在偶周期立方体中工作。环面有两个接缝 $H_1,H_2$，穿过接缝的键一律从左半向右半定向。按[单键旋转流的折叠](../ising-iii/current.md#有限盒中的正性与总和)，令

$$
 U_x=(s_x+s_{\vartheta x})/2,\qquad
 V_x=-J(s_x-s_{\vartheta x})/2,\qquad J(s_1,s_2)=(-s_2,s_1).
$$

本段以 $j_b=\beta\det(s_{b^-},s_{b^+})$ 为角流，和本目录其它页相差整体反号，不改变两个角流的乘积。对每条穿缝键 $b$ 和任意右半两点 $u,v$，有

$$
 \langle j_b U_u\cdot V_v\rangle\ge0,\qquad
 \sum_{b\text{ 穿缝}}\langle j_b U_u\cdot V_v\rangle
         =\tfrac12\langle s_u\cdot s_{\vartheta v}\rangle .
$$

在环面上右半取 $1,\ldots,n/2$，同一证明成立。两侧成对内边仍给 $U\cdot U+V\cdot V$ 的正权展开，两个接缝的自镜像边都只依赖 $|U|^2$。右减左的总角变分在两个接缝上同样产生上述从左到右的角流。

取 $u=(t,0)$、$v=(t+1,0)$。内部角流展开中 $\det(U_u,U_v)$ 与 $\det(V_u,V_v)$ 在镜面对换下为偶，乘 $j_b$ 后消失。余下恰为

$$
 \langle j_b j_{uv}\rangle
 =\beta\langle j_b(U_u\cdot V_v-V_u\cdot U_v)\rangle .
$$

取绝对值再求和，两个非负项各给 $\beta g_n(2t)/2$。该式无接触项，故得 (2)。在自由盒先对有限个 $b$ 作此估计，取无限体积极限，再取所有有限子和的上确界，得到 (1)。

## 对零动量刚度的后果

由[电流两点主项](stiffness.md)及 (1)，

$$
 \boxed{\qquad \frac{2}{3\sqrt3}\rho
       \ \le\ \beta\liminf_{t\to\infty}t g(2t).\qquad}                         \tag{3}
$$

只需把 (1) 左端乘 $t$，先限制 $|z|\le At$，用紧环带上的一致渐近作 Riemann 求和，再令 $A\to\infty$。得到的积分为

$$
 \frac{\rho}{4\pi}\int_{\mathbb R^2}
   \frac{|2-|u|^2|}{(1+|u|^2)^{5/2}}\,du=\frac{2\rho}{3\sqrt3}.
$$

最后一步用 $(r^2/(1+r^2)^{3/2})'=r(2-r^2)/(1+r^2)^{5/2}$。实际上平面和乘 $t$ 也收敛到此积分，其尾项由[三次衰减](decay.md)控制。

因此只要 $\liminf_{R\to\infty} X_R/R^2=0$，其中 $X_R=\sum_{x\in Q_R}G_\beta(x)$，就有 $\rho=0$ 且 $K_{ij}(x)=o(|x|^{-3})$。这用到 $g(2t)\le C X_{2t}/t^3$。由[全部内壳温度估计](../os/temperature.md)，结论特别在每个 $\beta<\beta_m$ 成立，无须两阈值相同。结合[正场刚度的极限识别](stiffness.md#与正场的对接)，还得到 $\rho_\beta(h)\to0$。

更一般地，任意固定 $\beta>0$ 都有

$$
 \boxed{\displaystyle\lim_{\mu\to0} 2g_\beta^{\rm chem}(\mu)/\mu^2=\rho.}
$$

这里用 $g_\beta^{\rm chem}$ 专指纯虚偏移的体压强增量。由[两侧屏蔽估计](../lee/stiffness.md#正场刚度)，先固定 $h>0$，令 $\mu\to0$，有

$$
 \limsup_{\mu\to0}g_\beta^{\rm chem}(\mu)/\mu^2
 \ \le\ \rho_\beta(h)/2.
$$

反过来，固定正场，记增压为 $D_\beta(\mu,h)$。由[整数电流的纯虚比较](../continuity/cumulant.md)有 $D_\beta(\mu,h)\ge 4D_\beta(\mu/2,h)$，因有限图可把正场接至同一鬼点。迭代并用正场的二次首项得到 $D_\beta(\mu,h)\ge\rho_\beta(h)\mu^2/2$。对固定 $\mu$，由[增压比较](../lee/stiffness.md#开口和周期的极限)有 $0\le D_\beta(\mu,h)-g_\beta^{\rm chem}(\mu)\le h$。令 $h\downarrow0$，即得 $g_\beta^{\rm chem}(\mu)\ge \rho\mu^2/2$。因此上面所有 $\rho=0$ 的情形均有 $g_\beta^{\rm chem}(\mu)=o(\mu^2)$。

若 $\beta=\beta_\chi$ 且 $\rho>0$，则由 (3) 和[滑动红外界](scale.md)有 $X_R\asymp R^2$。由[红外二分](../os/vector/infrared.md)，这将迫使磁化场收敛到高斯自由场。结合[镜像质量层](barrier.md)和[两流解耦](../continuity/decouple.md)，可进一步排除这个正刚度分支。反之，$\rho=0$ 也未得到三次化学势压强上界。

## 从自旋异常指数到电流增益

若存在 $0<\eta<2$ 使 $g(t)\le C(1+t)^{-1-\eta}$，则

$$
 \|\widehat K(k)\|\le C' |k|^\eta,\qquad
 |K_{ij}(x)|\le C''(1+|x|)^{-3-\eta}.                                        \tag{4}
$$

事实上沿用[一条直线的谱证明](decay.md#一条直线足够)，令 $c_t(p,q)$ 为沿时间的部分反变换，$F(p,q)=\widehat K_{00}(0,p,q)$。由 (1)，$0\le c_t(p,q)\le\beta g(2|t|)$ 对 $t\ne0$ 成立。因此

$$
 0\le F(p,q)-\widehat K_{00}(\omega,p,q)
   \le 2\beta\sum_{t=1}^\infty g(2t)(1-\cos(\omega t))
   \le C|\omega|^\eta .
$$

而 $F$ 逐坐标单调不减。记 $f(a)=F(a,a)$。由格点守恒和另两方向的纵向单调性，对 $0<a\le\omega\le1$，

$$
 f(a)\le C |\omega|^\eta+C'(a/\omega)^2 f(\omega).
$$

取 $\omega=H a$，其中 $H$ 足够大使 $C'H^{\eta-2}<1/2$。迭代至 $\omega\asymp1$，便有 $f(a)\lesssim a^\eta$。用坐标对称和半正定性得第一式，再用[空间正则化](decay.md#空间正则化)得第二式。故在有异常指数增益时，电流的三次点态上界同步改善。不过临界电流四次衰减要求比小的 $\eta$ 更强的信息。

## 正刚度排除任意无界的好尺度列

若 $\rho>0$，则在立方周期环面上沿**全部**偶整数 $n\to\infty$，

$$
 \operatorname{Var}W_n\to\infty,\qquad
 \Pr(W_n=0)\to0,\qquad
 D_n(\pi/2)\to\infty .
$$

事实上由 $g_\beta^{\rm chem}(\mu)\ge\rho\mu^2/2$ 和[切层比较 (5)](../lee/potential.md#切成接线层)，取 $L=8R,\mu=1/L$ 得固定端曲率 $\mathcal T_R\ge c\rho R$。另一面 $\mathcal T_R\le C\beta R$，由固定端相位差在全部时间层均摊，取零点二次项并丢掉非负的实角流方差即可。

若三个断言有一个不成立，存在某个统一的 $B$，无界的偶数 $n$ 满足[单尺度谱引理](sharpness/sparse.md)的三种好条件之一。固定任意大整数 $L_*$，取 $R=L_*n$。由该文 (3) 及其零绕数原子版本，

$$
 c\rho R\le \mathcal T_R
 \le C_B L_*^{-1}\mathcal T_{\lfloor R/8\rfloor}+C_{B,L_*}
 \le C'_B L_*^{-1}R+C_{B,L_*}.
$$

先沿该列令 $n\to\infty$，再令 $L_*\to\infty$，得矛盾。这个推论使用的好尺度条件比要求正密度弱，但结论也只排除正的极限刚度。
