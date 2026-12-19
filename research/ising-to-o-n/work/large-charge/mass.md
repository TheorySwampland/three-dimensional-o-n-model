# 同一尺度上化学势压强与自旋极限的时间衰减

取 $\beta=\beta_\chi$，全格使用自由态。记 $G(x)=\langle s_0\cdot s_x\rangle$，$C(x)=G(x)/2$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G$。取任意整数列 $R\to\infty$（以下均沿此列），设

$$
 \nu_R=X_R^{-1}\sum_x C(x)\delta_{x/R}\ \longrightarrow\ \nu
$$

在紧支撑连续函数上成立。用[自由柱](proof.md)的 $g=g_{\beta_\chi}$。下面的结果允许 $\nu$ 在原点有接触原子。

**定理。** 固定 $s>0$。下列任一情形都推出 $\nu$ 有限，且对每个 $0<b<s$ 有

$$
 \boxed{\int \cosh(b x_1)\,d\nu(x)
 \le\frac{\nu(\mathbb R^3)}{1-b/s}.}                                  \tag{1}
$$

* $R^3 g(s/R)\to0$。
* $R^3 g(s/R)$ 有界，且规范化磁场沿该列高斯，即对所有非负光滑紧支撑 $f$，$(R^3 X_R)^{-1/2}\sum_x f(x/R)\cos\theta_x$ 的四阶累积量趋于零。这一矩条件对高斯子列由[统一矩界](../os/gaussian.md)成立。

特别地，若高斯极限的时间边缘不具有指数率 $b$ 的矩，则对于每个 $s>b$，沿**同一列**必有 $R^3g(s/R)\to\infty$。如果 $\nu$ 不是纯接触项但所有这些指数矩都有限，也不可能对任意大的 $s$ 各有一条压强比有界的子列。否则把 (1) 中 $s$ 送至无穷，就迫使 $\nu$ 集中在 $x_1=0$，再用坐标对称即可。因此对每个非接触高斯子列，存在一个有限 $s_0$ 使所有 $s\ge s_0$ 都有此发散。这个结论把[扭转判据](../os/vector/twist.md)的必要发散直接落实到热力学压强，不需要纪录尺度。

## 倾斜算子的上界

在任意有限自由截面 $B$ 上写 $M_B=|B|$，$A=K/\lambda_0$，$Q$ 为整体旋转荷，$V_h$ 为乘以 $\exp(h\sum_{x\in B}\cos\theta_x)$ 的算子。令
$A_\mu=e^{\mu Q}A$，按扇区定义，它是正有界算子。设

$$
 P_B(h)=M_B^{-1}\log\|V_h^{1/2} A V_h^{1/2}\|,\qquad
 P(h)=\lim_{B\uparrow\mathbb Z^2}P_B(h).
$$

横向均按 $B=B_r$ 平方截面扩大，$P(h)$ 为零场到齐次实场的增压，极限由有限能量边界比较得到。对 $0<\lambda<1$，

$$
 \frac1{M_B}\log\|A_\mu^{1/2}V_h A_\mu^{1/2}\|
 \le \lambda g(\mu/\lambda)+(1-\lambda)P_B(h/(1-\lambda)).             \tag{2}
$$

事实上 $A_\mu\le e^{M_B\lambda g(\mu/\lambda)} A^{1-\lambda}$，逐个共同谱值即见。另有
$A\le e^{M_B P_B(h/(1-\lambda))} V_{h/(1-\lambda)}^{-1}$。对后一式取 $1-\lambda$ 次幂保序，可由 $x^a=(\sin\pi a/\pi)\int_0^\infty t^{a-1}x/(x+t)\,dt$ 及逆算子反序证明。两边夹 $V_h^{1/2}$ 即得 (2)，用到 $B^*B,BB^*$ 范数相等。

给真空柱的连续 $n$ 层加正负荷源，指数为
$\sum_i (x_i z_i+y_i\bar z_i)/2$，其中 $z_i=e^{i\theta_i}$，层号 $t=0,\ldots,n-1$ 上 $x_i=h e^{\mu t},y_i=h e^{-\mu t}$，其余为零。记配分比对数为 $L_B(x,y)$。把 $e^{\mu Q}$ 逐层移过源，得

$$
 e^{L_B(x,y)}=\langle\psi_0,(A_\mu^{1/2}V_h A_\mu^{1/2})^n\psi_0\rangle .
$$

方向约定相反时整体共轭交换 $x,y$，积分值相同。等式也可在每层按源次数展开，源所增的整数荷在后续各步获得相应指数因子，首尾真空总荷为零。非负级数允许逐项求和。故 $L_B/(nM_B)$ 受 (2) 右边控制。

## 反向的正场距离估计

记齐次正场中 $M(h)=\langle\cos\theta_0\rangle_h$，
$K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h$，
$\chi_h=\sum K_h=M(h)/h$。用到[横向单调性](../lee/response.md)与[固定正场下的统一衰减及 Ward 等式](../lee/screen.md)。有

$$
 \frac{h^2}{2}\sum_x K_h(x)\log\cosh(\mu x_1)
 \le\lambda g(\mu/\lambda)+(1-\lambda)P(h/(1-\lambda))-P(h).            \tag{3}
$$

证明在有限自由图按[开路展开](../lee/screen.md)对边及源作幂级数，在每点配对。与同一片层上全取实场 $h$ 相比，每条源到源开放路径多乘 $\cosh(\mu\Delta t)$。在未倾斜测度下取 Jensen 下界。对称权 $u_{ij}$ 的开路和期望为 $\tfrac12\sum_{ij}h_i h_j K_{\rm slab}(i,j)u_{ij}$，因为标记两条源腿改为横向分量后它们必须互连。$K_{\rm slab}$ 不小于加满齐次场的横向核。先令外部时间长度无穷，固定 $B,h$ 再令 $n\to\infty$，同向实场的每点增压趋于 $P_B(h)$，纵向位移 $d$ 的权因子 $(1-|d|/n)_+$ 趋于一。最后横向取极限得 (3)。固定 $h>0$ 的全场核在有限自由图有一致指数尾，内部极限可由两余弦谐波矩分别增边收敛得到，横向边界比例消失。对下界也可仅用有限位移再取 Fatou。

由 $P(u)=\int_0^u M(v)\,dv$、$M$ 递增、$M(v)/v$ 不增，取 $\lambda=1/2$、$\mu=s/(2R)$，用 $\log\cosh w\ge |w|-\log 2$ 得

$$
 \sum_x |x_1| K_h(x)
 \le C_s R(\chi_h+g(s/R)/h^2),\qquad
 \chi_h\le C_s(X_R+g(s/R)/h^2).                                      \tag{4}
$$

第二式将三坐标第一矩相加，在 $Q_{A R}$ 外除以 $A R$，取 $A$ 足够大吸收 $\chi_h/2$。内区用 $K_h\le C$ 和[两尺度界](../infrared/scale.md)的 $X_{\lceil A R\rceil}\le C_A X_R$。上述压强积分可先在有限盒作磁化积分，再由内部点收敛及有界性取极限。

这里已有无条件的临界推论。由[正场下界](../lee/transverse.md) $M(h)\ge c h^{1/3}$，取 $h=\eta X_R^{-3/2}$，$\eta>0$ 足够小，则 $\chi_h\ge2 C_s X_R$。由 (4) 及[化学势压强 (5)](../lee/potential.md)取 $s=1$ 得

$$
 g(1/R)\ge c X_R^{-2},\qquad \mathcal T_R X_R^2/R^3\ge c.              \tag{5}
$$

此处用了 $\beta_\chi$ 的磁化率发散和自由态红外控制。因而目标上界若成立，必有全尺度 $X_R\ge c R^{3/2}$。

## 选择齐次场并取得紧性

选 $h=h_R$，写 $a_R=h^2R^3X_R$。第一种情形取 $a_R\to0$ 且 $R^3g(s/R)=o(a_R)$。第二种情形取 $a_R\to\infty$ 足够缓慢，保持 $h\to0$，并使下文可数个测试的归一化四阶亏损各自乘 $a_R$ 后仍趋于零。对任意固定 $b'>0$，(4) 给出

$$
 \chi_{b'h}/X_R\le C_s+o(1),\qquad
 \sum |x_1| K_{b'h}(x)/(R X_R)\le C_s'+o(1).                            \tag{6}
$$

因而缩放后的 $K_{b'h}/X_R$ 测度紧，且受 $\nu_R$ 支配。现证其弱极限为 $\nu$。

取光滑紧支撑 $0\le f\le1$，$F=\sum f(x/R)\cos\theta_x$，$V=\langle F^2\rangle_0$，$D=-\kappa_4(F)$。在支撑上加 $u f$，令 $u=b'h$，按[Lee–Yang 单方向分解](../lee/response.md)和增场比较，

$$
 M(u)\sum_x f(x/R)\ge \partial_u\log\langle e^{u F}\rangle_0
 \ge u V-u^3 D/6 .
$$

右侧由每个零点用 $(1+w)^{-1}\ge1-w$。固定 $f$ 有 $V=O_f(R^3 X_R)$，且 $0\le D\le3V^2$。故第一种情形的误差除以 $u R^3 X_R$ 趋零，第二种情形由对角取列也如此。Riemann 和给出

$$
 \liminf \frac{\chi_u}{X_R}
 \ge\int\frac{\int f(y)f(y+x)\,dy}{\int f(y)\,dy}\,d\nu(x).
$$

只需取一列 $f$，在边长趋于无穷的立方体上恒为一，向外宽一的区域平滑下降到零。积分中的比值对每个固定 $x$ 趋一。Fatou 和 (6) 给 $\nu$ 总质量有限，且不超过左边。反向由紧性和局部支配得到，故弱极限与总质量分别为 $\nu$ 和 $H:=\nu(\mathbb R^3)$，对每个固定 $b'>0$ 成立。特别地，

$$
 \lim_R\frac{P(b'h)}{h^2 X_R}=\frac{(b')^2}2 H .                         \tag{7}
$$

积分时 $M(th)/(h X_R)$ 在 $0\le t\le b'$ 受 $M(b'h)/(h X_R)$ 控制。这里和下文未对全部测试要求同一个任意发散速率。

## 有限时间区间上的非对称源

固定 $L>0$，令 $n=\lfloor LR\rfloor$，$\mu=b/R$，$0<b<s$，取前述 $x_i,y_i$。先取 $B$ 横向无穷，再沿所选序列。以下记

$$
 [v,K w]_B=\sum_{i,j}v_i K(i,j)w_j,\qquad N_B=n M_B.
$$

若 $w_i=h W(t/R)$ 为该区间上非负有界分段连续轮廓，区间外取零，记柱中实源 $w$ 的磁化为 $m(w)$。对于另一这样的非负测试 $v_i=h V(t/R)$，

$$
 \lim_R\lim_{B\uparrow\mathbb Z^2}
 \frac{\sum_i v_i m_i(w)}{N_B h^2 X_R}
 =\mathcal I(V,W):=\frac1L\int d\nu(\xi)
       \int_{\mathbb R}V(t)W(t+\xi_1)\,dt.                               \tag{8}
$$

事实上取 $D_0>\sup W$，$\alpha>0$。以 $K_u^B$ 记无限自由柱齐次场核。逐点有

$$
 K^B_{D_0h}w\le m(w)
 \le m(w+\alpha h\mathbf1)
 \le K^B_{\alpha h}w + m(\alpha h\mathbf1).
$$

由 Ward 和横向单调性先在有限盒比较即可。固定 $R$ 令 $B$ 扩大，齐次核可用 (3) 的极限论证，磁化由内部 Ginibre 单调极限取平均。两核项再由弱收敛得到相同的 $\mathcal I$。时间平移后的乘积和对位移的一致 Riemann 逼近可先对阶梯函数直接数层，再作上下阶梯逼近。最后一项上极限至多 $\alpha H\|V\|_\infty$，送 $\alpha\downarrow0$。同理积分场强并用有界支配，得 $L_B(w,w)/(N_B h^2X_R)$ 趋于 $\mathcal I(W,W)/2$。

还须控制仅改变正荷源的误差。记 $w=y$，$v=x-y$，则 $0\le v\le C_{L,b}w$。有

$$
 0\le L_B(w,w)+\tfrac12\sum_i v_i m_i(w)-L_B(w+v,w)
 \le C_{L,b}\sum_i w_i\{m_i(w)-m_i(2w)/2\}.                            \tag{9}
$$

证明先在有限图用[稳定多项式截断](moment.md)。固定第二组变量 $w$，第一组为 $w+t v$，所有零点均在负实轴。若 $t$ 不在非正实轴，按 $\arg(t)/2$ 将第一组反向旋转、第二组正向旋转，利用正负总次数相等，配分函数不变，所有非零变量实部为正。零变量由小正逼近与 Hurwitz 处理。在 $t=0$ 常数项正。故沿 $t\ge0$，负对数二阶导数非负且不增，Taylor 损失至多为起点负二阶导数的一半。先送截断阶无穷。起点的一阶导数为 $v\cdot m(w)/2$，负二阶导数为
$v^{\mathsf T}(K_w-C_w^\parallel)v/4$，其中 $C_w^\parallel$ 为纵向协方差。由[横纵逐项比较](../lee/response.md)，可把两个 $v$ 换成 $C_{L,b} w$。置 $P_*(t)=L_B(tw,tw)$，则 $w^{\mathsf T}(K_w-C_w^\parallel)w=P_*'(1)-P_*''(1)$。逐个 Lee–Yang 因子 $\log(1+a t^2)$，该差为 $4a^2/(1+a)^2$，至多为 $\tfrac83$ 倍的 $P_*'(1)-P_*'(2)/2$ 对应项 $6a^2/((1+a)(1+4a))$。这证明 (9)，再送外部时间长度无穷。由 (8) 的线性极限，(9) 的右侧除以 $N_B h^2X_R$ 后趋零。此步骤只需对固定 $L,b$ 成立。

## 结论

应用 (8)–(9)，左右源轮廓分别为 $e^{bt},e^{-bt}$ 乘 $[0,L]$ 指示。因 $\nu$ 对称，

$$
 \lim_R\lim_B\frac{L_B(x,y)}{N_B h^2X_R}
 =\frac12\int(1-|\xi_1|/L)_+\cosh(b\xi_1)\,d\nu(\xi).
$$

严格说此处可把内层极限换成上、下极限，两者的外层极限相同。取 (2) 的 $\lambda=b/s$，则 $g(\mu/\lambda)/(h^2 X_R)\to0$，用 (7) 得右端至多为 $H/(2(1-b/s))$。最后单调送 $L\to\infty$ 得 (1)。全程没有把有限体积的极小质量谱权当成统一的质量隙。上式控制的是极限二点测度的指数矩，未给出临界 $g$ 的三次上界。

## 时间边缘的谱与小压强时的磁化率

还可把 (1) 的右侧改为 $H/(1-(b/s)^2)$。事实上[正场时间谱](../lee/screen.md)表明 $\sum_{y\in\mathbb Z^2}K_h(n,y)$ 是 $r^{|n|}$ 的正混合，$0\le r<1$。将每份核归一为 $(1-r)r^{|n|}/(1+r)$，以 $E=-R\log r$ 把除过 $X_R$ 的质量推到紧化的 $[0,\infty]$，$r=0$ 对应无穷。总质量趋于 $H$，取一弱收敛子列，极限记 $\sigma$。对固定 $\tau\ne0$，单份核在时间坐标 $n/R$ 的特征函数为

$$
 \left(1+\frac{\sin^2(\tau/(2R))}{\sinh^2(E/(2R))}\right)^{-1}
 \ \longrightarrow\ \frac{E^2}{E^2+\tau^2}.
$$

在紧 $E$ 区间用分子分母同乘 $4R^2$ 得一致收敛，在 $E$ 大处误差由 $2\tau^2/E^2$ 控制。由 (6) 的弱收敛取极限，再令 $\tau\to0$，特征函数的连续性排除 $E=0$ 原子。故 $\nu$ 的时间边缘为
$\sigma(\{\infty\})\delta_0+\int_{(0,\infty)}(E/2)e^{-E|t|}\,d\sigma(E)\,dt$。由 (1) 必有 $\sigma((0,s))=0$。逐分量积分即得改进式。这是极限时间边缘的谱隙下界，原格点正场的质量可能受极小权重分量影响。


## 无需标度极限的定量加强

若 $a=R^3g(1/R)\le1$，则

$$
 \boxed{X_{\lfloor R/a\rfloor}\le C X_R,\qquad
        X_R^2/R^3\ge c\,a^{-3}.}                                       \tag{10}
$$

先记录一个一般的电荷比较。对任意有限零场图，令 $C_*(u)$ 表示整数荷向量 $u$ 的 Fourier 期望。由[双定向内积](../infrared/sharpness/flow.md)和 Cauchy–Schwarz，

$$
 C_*(u)C_*(v)\le\sqrt{C_*(u+v) C_*(u-v)}.
$$

确实红蓝两份给总方向与差方向分别为 $u+v,u-v$，固定无向重数时两种方向独立计数。对同一计数向量取平方恰给该向量所对应的单份期望，另一份荷为零。取轴向相距 $n$ 的端点荷 $m,\ell$，以 $n$ 次根取无限柱极限，得

$$
 E_{m+\ell}+E_{m-\ell}\le 2E_m+2E_\ell,\qquad E_{kq}\le k^2 E_q
 \quad(k\in\mathbb N).                                                 \tag{11}
$$

第二式把 $(m,\ell)=(j q,q)$ 逐步代入，先得一阶差至多 $(2j+1)E_q$ 再求和。倍增情形见[环面绕数 (5)](../continuity/winding.md)。代入压强变分式有 $g(k\mu)\ge k^2 g(\mu)$。特别地 $U$ 为 $R$ 的正整数倍时 $g(1/U)\le a/(R U^2)$。也可固定 $s>0$，取 $k=\lfloor s/\mu\rfloor$，由单调性得到 $\lim_{\mu\downarrow0}g(\mu)/\mu^2=\inf_{s>0}g(s)/s^2$。

现取 $S=LR$，其中 $L$ 为二进整数，先限于 $L_0\le L\le c_0/a$，$L_0$ 大、$c_0$ 小。选 $U$ 为 $R$ 的整数倍，使
$u=U/S$ 在 $\max(1/L,(aL)^{1/3})$ 和其两倍之间，例如向上取整。则
$S^3g(1/U)\le aL/u^2\le u$。取 $h^2X_SS^3=u$。将 (4) 第一式在尺度 $U$ 上应用于三坐标，

$$
 \sum_{x\notin Q_S} K_h(x)\le C u(\chi_h+g(1/U)/h^2)\le C u(\chi_h+X_S).
$$

内盒用 $K_h(x)\le C(x)$。取 $L_0,c_0$ 使 $Cu\le1/2$，吸收得 $\chi_h\le C' X_S$。又由增场点积不减及纵向协方差不超过横向核，$G(x)\le2K_h(x)+M(h)^2$。在壳上求和给

$$
 X_{2S}-X_S\le C X_S u,
$$

因为 $S^3 M(h)^2\le C S^3 h^2 X_S^2=C u X_S$。在指定的二进范围，$\sum_L u\le C$。迭代并在初始及终末固定倍率用两尺度界，得 (10) 第一式。取最大的这些 $L$，将 (5) 与 $g(1/S)\le a/(R S^2)$ 合用得 $X_R^2\ge c R S^2/a\ge c' R^3 a^{-3}$。若上述二进范围为空，$a$ 有固定正下界，两式由两尺度界和 (5) 直接得到。

(10) 给出小压强所迫使的磁化率平台。特别地，若临界点有任意固定正幂的全尺度下比界 $X_S/X_R\ge c(S/R)^\epsilon$，则无需另设刚度上界便有 $g(1/R)\gtrsim R^{-3}$。这里仍是三次下界方向。
