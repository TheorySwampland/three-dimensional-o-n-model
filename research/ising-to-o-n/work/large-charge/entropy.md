# 正场相对熵密度与自由柱的强一臂区间

取三维最近邻铁磁 XY，先在全格自由穷竭下取齐次场 $h>0$ 的增压 $P(h)$ 与磁化 $M(h)=P'(h)$。取 $\beta=\beta_\chi$，用[正场层](layer.md)的记号
$$
 A=hM(h),\quad \chi=M(h)/h,\quad
 \rho=\frac{h^2}{2}\sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_h,
 \qquad \xi^2=\rho/A,\qquad Q=A\xi^3 .
$$
本页还使用
$$
 D=hM(h)-P(h),\qquad \delta=D/A,\qquad
 L=\sqrt{\rho/D}=\xi/\sqrt\delta.
$$
$D$ 等于正场相对于零场的相对熵密度。在同一有限自由盒中取两种场的 Gibbs 测度，其相对熵除以体积正是该盒的 $h$ 倍平均磁化减去增压，再取热力学极限即可。$D>0$ 来自磁化在正轴严格增加，且 $\delta\le1/2$，因为 $M(t)/t$ 不增。以下 $T_R=\mathcal T_R$ 用原题长度、自由侧壁及两固定端，$g$ 为[化学势增压](../lee/potential.md)。常数与 $R,h$ 一致。

## 结论

对任意 $\mu\in\mathbb R$，
$$
 \boxed{\quad g(\mu)\ge\frac{2}{27}\rho(h)\mu^2-D(h).\quad}              \tag{1}
$$
故对小场和所有整数 $1\le R\le L/6$，
$$
 \boxed{\quad T_R\ge c R\rho(h).\quad}                                   \tag{2}
$$
特别在 $R=\lfloor L/6\rfloor$ 处有
$$
 T_R\ge c\frac{Q(h)}{\sqrt{\delta(h)}}.
$$
当 $D=o(A)$ 时，较 $R\asymp\xi$ 处的 $cQ$ 下界，这一结论同时放大了读取半径和曲率下界。

写 $X_r$ 为全格零场点积在 $Q_r=[-r,r]^3\cap\mathbb Z^3$ 上的和，$X_r^{\rm f}$ 是只在该自由盒内取原点行和，$W_r$ 为盒外固定零角时的中心磁化。则对任意 $r$ 有
$$
 \boxed{\quad (M(h)-W_r)_+^2\le D(h) X_r^{\rm f}.\quad}                 \tag{3}
$$
尤其，当 $D X_{5R}^{\rm f}\le M^2/4$ 时有强一臂信号 $W_{5R}\ge M/2$，并有
$$
 \boxed{\quad
 T_R\ge c\frac{R^3 M^2}{X_{2R}}
 \left[1+\log_+^2\left(
      \frac{R^2 M^2}{X_{2R}\rho(M/(2X_{2R}))}\right)\right].\quad}        \tag{4}
$$
若只用 $X_{5R}$ 代替 $X_{5R}^{\rm f}$ 检验条件也足够。相较于由 $M\le W_r+hX_r^{\rm f}/2$ 直接要求 $X_r^{\rm f}\le\chi$，(3) 允许 $X_r^{\rm f}$ 达到 $\chi/(4\delta)$。当 $\delta$ 很小时有实质增益。

## 压强比较

由[联合凸性与二次下界 (1)](../continuity/pressure.md)，对 $0<t<1$ 有
$$
 P((1-t)h)+\tfrac12 t^2\mu^2\rho((1-t)h)
 \le t g(\mu)+(1-t)P(h).
$$
对 $P$ 在 $h$ 处取下支撑线，得 $(1-t)P(h)-P((1-t)h)\le tD$。由横向核随场下降，$\rho((1-t)h)\ge (1-t)^2\rho(h)$。代入后取 $t=1/3$ 即给 (1)。在 $R\le L/6$ 时 $D\le\rho/(36R^2)$，故 $g(1/R)\gtrsim \rho/R^2$。用[主文 (7)](proof.md)的 $g(1/R)\le C T_R/R^3$ 得 (2)，有界个小半径也可用 $\rho\le\beta_\chi$ 处理。

在临界点，$\chi\to\infty$。由 $2K_h\le G$、$X_s\lesssim s^2$，$K_h$ 的质量至少一半在小常数乘 $\sqrt\chi$ 的盒外。因此 $\xi\gtrsim\sqrt\chi$，$L\to\infty$，上述取整合法。这里 $G$ 为全格零场点积，$K_h$ 为场下横向核。由此还得到
$$
 \rho(h)^{3/2}/\sqrt{D(h)}\le C\sup_R T_R.
$$
这比直接以 $A$ 为分母多读出磁化的场响应。

## 保留有限自由盒的行和

在[有限半径比较 (1)](../lee/equation.md)的证明中，去掉正边界所剩的均匀场响应可直接用同盒零场核控制。故对任意 $0<t\le h$ 有
$$
 M(t)\le W_r+\tfrac12 t X_r^{\rm f}.
$$
置 $b=(M(h)-W_r)_+$，则 $2b/X_r^{\rm f}\le h$。利用 $M$ 的单调性，
$$
 D(h)=\int_0^h [M(h)-M(t)]\,dt
 \ge\int_0^{2b/X_r^{\rm f}}
      (b-\tfrac12 t X_r^{\rm f})\,dt
 = b^2/X_r^{\rm f}.
$$
这证明 (3)。在 (4) 的条件下取 $t=M(h)/(2X_{2R})$，由[软硬混合扭角 (2)](arm.md)得
$$
 \frac M2\le W_{5R}\le\frac M4+
  \frac{C T_R}{R^3 t[1+\log_+^2(T_R/(R\rho(t)))]}.
$$
先去掉对数平方项，得 $T_R\ge cR^3 M^2/X_{2R}$，再代回该项即证 (4)。这里对任何固定 $c>0$ 有 $1+\log_+^2(c x)\asymp_c1+\log_+^2 x$。

## 两种半径的合并

取 $r=r(h)$ 为满足 $X_{5r}\le M^2/(4D)$ 的最大正整数。临界 $X_j\to\infty$，且 $M^2/D=\chi/\delta\to\infty$，故小场时 $r$ 存在且趋于无穷。[倍增与压缩](../infrared/scale.md)给 $X_{2r}\asymp M^2/D$。写 $z=r/L$，则
$$
 \boxed{\quad
 \max\{T_{\lfloor L/6\rfloor},T_r\}
 \ge c\frac{Q}{\sqrt\delta}
     \max\{1,\ z^3[1+\log_+^2 z]\}.\quad}                               \tag{5}
$$
事实上 $M/(2X_{2r})\lesssim D/M=\delta h$，由 $\rho$ 随场不减及横向核随场下降，$\rho(M/(2X_{2r}))\lesssim\rho(h)$。在 (4) 中代入并用 $D L^3=Q/\sqrt\delta$ 得第二项，第一项来自 (2)。

因此，若某小场序列上这两个尺度的曲率之和至多为固定常数乘 $Q$，则 $\delta$ 一致离零，且 $r\lesssim\xi$。例如当 $Q$ 与某个既有刚度纪录同阶、且这两个半径都不晚于该纪录时，不能同时有 $P(h)/(hM(h))\to1$。反过来，对于 $A(h)=T_R/R^3$ 的指定场，(3) 只在 $X_{5R}^{\rm f}\le\chi/(4\delta)$ 时证明了所需的强一臂信号。尚未证明所有无界纪录都满足这个条件，也未排除 $Q\to\infty$ 但 $\delta$ 一致离零、$r\lesssim\xi$ 的情形。一般有序相的磁化不趋于零，临界零场红外上界不适用，(1)–(3) 本身不会排除有序相。
