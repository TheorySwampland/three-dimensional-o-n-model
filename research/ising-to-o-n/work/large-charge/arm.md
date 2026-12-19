# 固定面与正场块的混合扭角

在最近邻铁磁 XY 模型取固定 $0<\beta<\infty$。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}\langle s_0\cdot s_x\rangle_0$，下标零为全格零场自由极限。记 $W_r$ 为 $Q_r$ 外全固定于零角后的原点纵向磁化。$T=\mathcal T_R$ 始终为题设长 $2R+2$、自由侧壁、横截面 $[-4R,4R]^2$ 的固定端曲率。

在全格自由穷竭取得的齐次正场 $h$ 下，定义
$$
 M(h)=\langle\cos\theta_0\rangle_h,\quad K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \rho(h)=\frac{h^2}{2}\sum_x x_1^2 K_h(x),\quad
 Q(h)=\left(\frac{\rho(h)^3}{hM(h)}\right)^{1/2}.
$$
由 Ward 等式，$Q=hM\xi^3$，其中 $\xi$ 是横向二阶矩长度。这里不同于[方向偏置](bias.md)的指数长度约定。以下常数与 $R,h$ 一致。

## 有限尺度结论

在 $Q_{4R}$ 上取内部场 $u$，支撑在 $Q_R$，$0\le u_i\le h$。外邻居全固定，其等效纵向场为 $v$，每条出盒边贡献 $\beta$。记 $T(u,v)=u^\mathsf T K_{u+v}v$，核在此有限盒中计算。则
$$
 \boxed{\quad T(u,v)\le
 \frac{C T}{1+\log_+^2\!\big(T/(R\rho(h))\big)} .\quad}                 \tag{1}
$$
令 $D(h)=1+\log_+^2(T/(R\rho(h)))$。可得
$$
 \boxed{\quad W_{5R}\le \min\{M(h),\,h X_{2R}/2\}
                  +\frac{C T}{R^3 h D(h)} .\quad}                    \tag{2}
$$
特别取 $h_0=\sqrt{T/(R^3X_R)}$，有**无条件**估计
$$
 \boxed{\quad
 \frac{R^3 W_{5R}^2}{X_R}
       \left[1+\log_+^2\!\left(\frac{T}{Q(h_0)}\right)\right]\le C T.
 \quad}                                                             \tag{3}
$$
这改进[全体积一臂估计 (5)](../os/vector/twist.md)在正场二阶矩体积相对刚度较小时的系数。进一步，若有附加条件 $\sup_{0<h\le1}Q(h)<\infty$，取 $h_*>0$ 唯一满足
$$
 R^3 h_* M(h_*)=\frac{T}{\log^2(2+T)} ,
$$
则
$$
 W_{5R}\le C M(h_*),\qquad
 W_{5R}^2\le C\,\frac{T}{\log^2(2+T)}\,\frac{X_R}{R^3}.                \tag{4}
$$
这里 $C$ 还可依赖所假设的上界。以上都不用选纪录尺度。

## 分隔面两边各作一次反射

取更大自由盒。对不交的两组非负场 $a,b$，以 $F_{ab}(s)$ 表示第一组源的正负荷系数分别乘 $e^{s},e^{-s}$ 后的配分函数除以无场配分函数，第二组不偏移。于是 $F_{ab}(0)$ 为两场同向时的比值。记
$$
 D_{ab}=\log\frac{F_{ab}(0)}{F_{a0}(0)F_{0b}(0)},\qquad
 L_{ab}(s)=\log\frac{F_{ab}(s)}{F_{ab}(0)}.
$$
由[相对角的乘积表示 (1)、(3)](../lee/phase/angle.md)及其正场比较，
$$
 0\le D_{ab}\le 2\log(2)\,T(a,b),\qquad
 \tfrac12 s^2\,T(a,b)\le L_{ab}(s)
 \le(\cosh s-1) T(a,b).                                             \tag{5}
$$
上界用每个因子 $\log(1+p(\cosh s-1))$ 的切线上界及 $\sum p\to T(a,b)$。第二式中的下界另用[整数电流的二倍偏移比较 (1)–(3)](../continuity/cumulant.md)。为清楚起见，取两份独立无偏移电流，边副本统一编号，给定无向重数后两份的和定向及差定向独立同律。源边的外端都不施加守恒，故该表示适用。记 $U$ 为给定重数后两份第一组源净荷之和在参数 $s$ 的条件矩母函数。由和、差的条件独立同律，有
$$
 e^{L_{ab}(2s)}=\mathbb E U^2\ge(\mathbb E U)^2=e^{4L_{ab}(s)} .
$$
反复对半并用 $L_{ab}''(0)=T(a,b)$，得 $L_{ab}(s)\ge s^2 T(a,b)/2$。这一步将单凭相对角零点可得的线性增长改为二次增长。

设两场在一个格点反射面两侧，均不接触该面，盒关于该面反射 $\vartheta$ 对称。将相对偏移均分为两侧的 $s/2,-s/2$，这由无场总荷守恒合法。给定中间面的角，两半盒的内部积分条件独立。用两侧条件积分的 Cauchy 不等式，取模平方时正负荷交换，得
$$
 F_{ab}(s)^2\le F_{a,\vartheta a}(s)F_{b,\vartheta b}(s).
$$
因反射前后单场配分相等，
$$
 2 L_{ab}(s)\le D_{a,\vartheta a}+D_{b,\vartheta b}
          + L_{a,\vartheta a}(s)+L_{b,\vartheta b}(s).                \tag{6}
$$
此处丢掉了 $-2D_{ab}$。还可以**只给软场侧的范数付偏移**。将全部偏移 $s$ 放在 $a$，另一侧按实场读数。相同证明给
$$
 2 L_{ab}(s)\le D_{a,\vartheta a}+D_{b,\vartheta b}
                        +L_{a,\vartheta a}(2s).                     \tag{7}
$$
后面使用 (7)。若两边都保留偏移，强场的指数矩会耗尽对数增益。

## 强场和软场各自的代价

将 $v$ 分成六面。因横向核随非负纵场增加逐项下降，$T(u,v)\le\sum_i T(u,v_i)$。对正第一坐标面，用 $x_1=2R$ 作反射面。先把外面 $x_1=4R+1$、另两坐标绝对值不超过 $4R$ 的所有格点接上强度 $H$ 的场 $b$。$a=u$。在新外面与原盒间只留对应法向边，$H\to\infty$ 即原来的 $v_i$。把图补满至关于反射面对称的大自由盒，由[相位曲率单调性](../lee/phase/rayleigh.md)只会增大两标签曲率。以下估计对有限 $H$ 一致，故允许最后固定 $R,h$ 送 $H\to\infty$。

第一，$b$ 的镜像位于 $x_1=-1$。把强场面分成至多固定数目的贴片，每片含于同面中心的半径 $R$ 盒。每片中心到整个镜像面的距离为 $4R+2$。用横向核单调性分片，再把每片及其对面分别增强至整内盒及半径 $4R$ 盒外全部固定，由[六面比较 (3)](../os/vector/twist.md)得
$$
 T(b,\vartheta b)\le C T .
$$
对软场以下只需 $T(a,\vartheta a)\le C R\rho(h)$。

第二，$a,\vartheta a$ 相距至少 $2R$，支撑都在半径 $5R$ 的盒内。给两组源分别指定速度 $1,0$，补一函数 $f$ 在全格取值于 $[0,1]$，在两组支撑上有这些值，在半径 $7R$ 盒外为零，Lipschitz 常数至多 $1/R$。例如取 $(1-\operatorname{dist}_\infty(x,Q_R)/R)_+$。把全盒的场补到 $h$，各点速度取 $f(x)$。用[相位二次型 (2)–(3)](../lee/phase/rayleigh.md) 后，先取大盒极限得
$$
 \limsup T(a,\vartheta a)
 \le \frac{h^2}2\sum_{x,z} K_h(z)(f(x+z)-f(x))^2\le C R\rho(h).
$$
极限合法因 $f$ 支撑有限及[固定正场下的统一指数尾](../lee/screen.md)。末步对每个 $z$ 只需考虑 $C R^3$ 个起点，再用 Lipschitz 界及立方对称。没有使用正场核对增边的逐项单调性。

由 (5)、(7)，对 $s\ge 2$ 有
$$
 s^2\,T(u,v_i)\le C(T+ e^{2s}R\rho(h)).
$$
另一方面不反射，直接用原盒的两标签单调性和环带估计有 $T(u,v)\le 6T$。当 $T/(R\rho(h))\ge e^4$ 时选 $s=\tfrac12\log(T/(R\rho(h)))$，六面求和，其余情形用粗界，得到 (1)。

## 优化外场与临界意义

取 $u=h\mathbf1_{Q_R}$。由 Ward 等式及横向核随外场下降，
$$
 T(u,v)=u^\mathsf T m(u+v)-u^\mathsf T K_{u+v}u
 \ge h |Q_R| \big[W_{5R}-\min(M(h),h X_{2R}/2)\big].
$$
第一项用了盒的包含关系及固定边界比较，第二项去掉 $v$ 后用 $K_u u=m(u)$，再分别增场增边到全格或降核的场至零。由此得 (2)。

由 $X_{2R}\le C X_R$ 及原有的一臂估计，$M(h_0)\le W_{5R}+h_0 X_{5R}/2\le C h_0 X_R$，参看[状态方程 (1)](../lee/equation.md)。于是
$$
 R\rho(h_0)\le C T^{1/3}Q(h_0)^{2/3}.
$$
在 (2) 用 $h=h_0/\sqrt{D(h_0)}$，因[刚度随正场不减](../lee/stiffness.md)，有 $D(h)\ge D(h_0)$，得到 (3)。若 $Q$ 一致有界，$T\le C_\beta R$ 使 $h_*\le1$ 对充分大 $R$ 成立。定义给 $R\rho(h_*)\le C (T/\log^2(2+T))^{1/3}$，故 $D(h_*)\ge c\log^2(2+T)$，代入 (2) 得 (4) 首式。第二式来自 (3)，有限个小半径并入常数。

对 $\beta_\chi$，由[临界零剩余刚度研究稿](../continuity/onset.md)及[主文 (7)](proof.md) 有 $T=o(R)$，结合[临界红外估计](../infrared/scale.md) $X_R\lesssim R^2$ 和原有一臂界得 $W_{5R}\to0$，从 (2) 还得到更直接的无条件读数。定义 $h_R$ 使 $M(h_R)=W_{5R}/2$，令 $V_R=R^3h_R M(h_R)$。此时 $M(0+)=0$ 由固定边界上界给出，正场磁化连续严格递增，故 $h_R$ 存在且趋零。由 (2) 有 $V_R D(h_R)\le C T$，从而
$$
 \boxed{\quad V_R\,\big[1+\log_+^2(T/Q(h_R))\big]\le C T .\quad}       \tag{8}
$$
事实上 $R\rho(h_R)=V_R^{1/3}Q(h_R)^{2/3}$。若无界纪录上有 $V_R\gtrsim T$，则同列必有 $Q(h_R)\gtrsim T$。反之即使 $Q$ 有界，仍须排除 $V_R/T\to0$ 的情形。一般有序相没有上述零场消失的输入，且 $M(h_R)=W_{5R}/2$ 在大半径未必有解。尚未由此推出刚度一致上界。
