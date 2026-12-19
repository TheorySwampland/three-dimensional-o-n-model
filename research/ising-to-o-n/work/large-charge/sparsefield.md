# 从带场整层行和到统一的质量幂次

三维最近邻 XY 取 $\beta_\chi$。沿第一自旋分量加均匀正场 $h$，取自由盒穷竭极限。记
$$
 K_h(x)=\langle Y_0Y_x\rangle_h,\quad M=\langle X_0\rangle_h,\quad
 \chi=\frac Mh=\sum_x K_h(x),\quad
 m=\sup\{u:\sum_x e^{u|x_1|}K_h(x)<\infty\},
$$
$$
 \xi^2=\frac1{2\chi}\sum_x x_1^2 K_h(x),\qquad
 \rho=hM\xi^2,\qquad A=\chi m,\qquad D=\chi M.
$$
$D$ 是原题质量判据 $A\gtrsim D^{2/3}$ 中的自变量。以下常数只依赖临界模型。先逐个固定 $h>0$ 取全格极限，再令 $h\downarrow0$。

## 统一估计

对所有充分小的 $h>0$ 有
$$
 \boxed{\quad
 m\ge\frac{c}{\sqrt{\log(2/h)}}\left(\frac{h^3}{M\rho}\right)^{1/4},
 \qquad
 \lim_{h\downarrow0}
 \frac{A\sqrt{\log(2D)}}{(D/\rho)^{1/7}}=+\infty .
 \quad}                                                               \tag{1}
$$
特别地，$m\sqrt{\log(2/h)}/h^{3/4}\to\infty$。这给出只用 $h$ 的质量下界，在 $M$ 消失很慢时仍有固定的幂次增益。第二项同时保留了刚度，对 $D$ 直接给出 $1/7$ 次幂再除以根号对数的下界。

**证明。** 采用[整段首达历史 (2)、(12)](../lee/history.md)的两个输入。设 $G$ 为临界零场自由点积，$S_r=1+\sum_{k=1}^r G(k e_1)$，$J=\lceil1/m\rceil$，则
$$
 \frac{\chi}{1+\xi}\le C\sum_{x_1=0} K_h(x)
 \le C (1+A)^2 S_J,\qquad
 A M^{1/3}\sqrt{\log(2/M)}\longrightarrow\infty .                        \tag{2}
$$
前一式必须使用带场整层，若先估计零场贴片再扣面积误差，无法直接把半径取到二阶矩尺度。由[吸收过程 (1)](absorption.md)及 $\chi\to\infty$，有 $A\ge c$ 且 $J\le C\chi$。又 $M\to0$，$M^3\ge c h$ 来自[逐步削弱 (2)](../lee/transverse.md)，故 $D\ge c/M\to\infty$，$\chi=D/M\le C D^2$。因此
$$
 S_J\le C\log(2D)\le C\log(2/h),\qquad \log(2/M)\le C\log(2D).
$$
这里用到了临界红外界 $G(ke_1)\le C/k$。由立方对称及 $K_h\le1$，$\chi\to\infty$ 迫使 $\xi\to\infty$。置 $B=A\sqrt{\log(2D)}$，式 (2) 给出
$$
 B^4\ge c\frac{\chi^2}{\xi^2}
 = c\frac{\chi M^2}{\rho}
 = c\frac{DM}{\rho},\qquad B^3 M\to\infty .
$$
第一式除以 $\chi^4$ 得 (1) 的首式。两式相乘给 $B^7\rho/D\to\infty$。最后用[正场刚度 (3) 前的上界](../lee/stiffness.md) $\rho\le\beta_\chi$ 和 $M\to0$。临界性用于 (2)、$G$ 的衰减及 $M\to0$，这里没有在有序区使用临界自由态的红外点态界。

## 一列场上的改进

对任意 $p<16/89$ 有
$$
 \limsup_{h\downarrow0}\frac{A}{(D/\rho)^p}=+\infty .                    \tag{3}
$$
事实上对 $0<p<16/89$，选 $0<a<16/25$ 使得 $b=a/(1+4a)>p$。由[按球估计开路 (1)](occupation.md)可取 $h_j\downarrow0$ 使 $A M^a\to\infty$。沿此列把 $B^4\ge cDM/\rho$ 取 $a$ 次方后乘 $B M^a$，得到 $B/(D/\rho)^b\to\infty$。因 $D/\rho\ge D/\beta_\chi$，幂差 $b-p$ 吸收根号对数，即得 (3)。$p\le0$ 的情形由 (1) 直接得到。

对原题自由侧壁和真实转移核，[化学势屏蔽 (4)](../lee/screen.md)仍给 $g_{\beta_\chi}(\mu)\le hM/6$ 于 $|\mu|\le m/2$。式 (1) 扩大了可保证的质量下界，但在没有更强的 $\rho$ 控制时，(1)、(3) 给 $D$ 的幂都低于 $2/3$，尚未证明全尺度扭角上界。
