# 有限脉冲切出的角区与两个相邻直径

**研究推导，待复核。** 采用[运动图](../armmotion/tube.md)和[极限角区 (3)](../armmotion/end.md#用角坐标同时选两翼)的物理网、标架和符号。这里直接在有限步长上截翼，给出两向的全代数夹逼。直径 $a=2R$ 在固定正紧区间 $I$。取实 Lipschitz 剖面 $f$ 于各紧区间，满足
$$
      1\le f(y)\le f_0(y)=1+y^2,\qquad
      f(y)=f_0(y)\quad (|y|\ge M_0\text{ 或 }|y|\le m_0)
$$
其中 $0<m_0<M_0$，可取 $M_0\ge1$。以下常数对 $f$ 在 $[-M_0-1,M_0+1]$ 的 Lipschitz 常数有共同上界的族统一。

## 同一份有限步图

取 $0<w\ll1$、$0<\epsilon\le1/8$，步长 $h=Rw/4$。用[两种纯脉冲](../screening/repeat.md#每一步的极限费用)中正向一枚，每步两头静肩长 $\epsilon h/4$，中段速度 $(1-\epsilon/(2-\epsilon))/R$，平均速度 $(1-\epsilon)/R$。两侧各用 $n=\lceil 16M_0/w\rceil$ 步，左侧按[向外反读](../armmotion/tube.md#任意字的两种读法)。在 $(Q,X,V)=(q-a,-x,v)$ 坐标取
$$
       d=-Q,\quad s=X/d,\quad H=V-X^2/d,\quad
       A_f=\{(d,X): d>0,\ d f(X/d)<a\}.
$$
$H$ 本页表示光面高度。令 $\mathcal B_a(f)$ 为这张实际图上投影 $A_f$ 的[边界开区代数](../armmotion/tube.md#由边界确定的开区)。$\mathcal A_a(f)$ 表[理想角区](../armmotion/end.md#用角坐标同时选两翼) $\mathcal F(\mathcal S_a(f))$，开区域为
$$
         d>0,\qquad 0<H<a,\qquad
          \frac1d+\frac{(s-y)^2}{H}>\frac{f(y)}a
                                  \qquad(y\in\mathbb R).
                                                                    \tag{1}
$$
则存在 $C_0,C_1>0$，置 $\theta=C_0(\epsilon+w)$，$\eta=C_1(\epsilon+w)$，使所有充分小的 $\epsilon+w$ 上都有
$$
       \boxed{\quad
         \mathcal A_{a-\theta}(f)\subset\mathcal B_a(f)
                    \subset \tau_{-\eta}\cdot\mathcal A_{a+\theta}(f),
             \qquad a\in I .
          \quad}                                                     \tag{2}
$$
其中 $\tau_\eta$ 将 $V$ 加 $\eta$。同一组常数可用于 $f_0$ 及只在任一半轴改为 $f$ 的两份剖面。

在投影的盘外部分，$|s|\le M_0$，$d\ge a/(1+M_0^2)$。写 $W=\sqrt{d(a-d)}$，运动的时长变量记作 $u$，$b(u)$ 为累计速度，$c'=2b$。两翼几何相同，
$$
 \begin{aligned}
       |X|&=W+u+(d-R)b(u),\\
       V&=a-d+2Wb(u)+(d-R)b(u)^2+c(u).
 \end{aligned}
$$
末端 $u=nh$ 时 $b(u)=(1-\epsilon)u/R$，故 $|X|-W\ge (1-\epsilon)u d/R>M_0d$，两翼全在实际臂内。沿任意固定 $d$ 的图，置 $p=b'(u)$，直接求导得
$$
       \frac{dH}{du}
           =-\frac2d\left[(1-Rp)W+
                          (u-Rb(u))(1+(d-R)p)\right].              \tag{3}
$$
由于 $0\le p\le1/R$，导数非正。又在步端有 $u-Rb(u)=\epsilon u$，步内至多另付 $h$，且 $\int_0^{u}(1-Rp)=u-Rb(u)$。由初值 $H=0$、$nh\le C_I(M_0+1)$，翼上及其闭边界均有
$$
                        -C(\epsilon+w)\le H\le0 .
                                                                    \tag{4}
$$
盘内仍为 $V=a-d$。这一步不需要在速度趋向临界时对时间参数求逆。

## 从里面比较

边界由 $(d',X')=(a/f(y),d'y)$ 及一处 $d'=0,X'=0,V'=a$ 的端点组成。写前者高度 $H'=-e(y)$，由 (4) 有 $0\le e(y)\le C(\epsilon+w)$，在未改动角度为零。取 (1) 中直径换成 $a-\theta$ 的点。用 $y=s$ 知它投影严格在 $A_f$ 中，且与端点的间隔平方 $d(a-H)$ 为正。和参数 $y$ 处边界的间隔平方为
$$
         dd'(s-y)^2+(d'-d)(H+e(y)).
$$
当 $e(y)=0$ 时正性由 (1) 给出。当 $e=e(y)>0$ 时令 $y'=(Hy+es)/(H+e)$，有
$$
   \frac1d+\frac{(s-y)^2}{H+e}
     =\frac1d+\frac{(s-y')^2}{H}+\frac{(y-y')^2}{e}
     >\frac{f(y')}{a-\theta}+\frac{(y-y')^2}{e}
     \ge\frac{f(y)}a+\frac{\theta}{a^2}-C e .
$$
最后一步用 $|y|\le M_0$ 下 $f(y')\ge f(y)-C|y'-y|$，超出紧集用 $f(y')\ge1$ 即可。取 $C_0$ 充分大，末式不小于 $1/d'$。故点属于实际边界开区，得到 (2) 左侧。这里比较了全部内区，不只固定的紧内测试。

## 从外面比较

取 $C_1$ 大于 (4) 的常数。将图上的点按 $\tau_\eta$ 平移。盘内点是直径 $a+\eta$ 水平盘发展中的点，由 $f\le f_0$，只要 $\theta\ge\eta$ 就属于目标角区。翼上点的新高度 $H_1$ 在 $(0,\eta]$ 内。此时 $|s|\le M_0$ 且 $1/d>f(s)/a$。对所有 $y$ 有
$$
       f(y)\le f(s)+C|s-y|+C|s-y|^2 ,
$$
远处用 $1+y^2$ 即可。故对于足够小的 $\eta$，
$$
           \sup_y\left[\frac{f(y)}{a+\theta}
                              -\frac{(s-y)^2}{H_1}\right]
                 \le \frac{f(s)}{a+\theta}+C\eta
                 \le \frac{f(s)}a ,
$$
最后按 $I$ 及 $C_1$ 再放大 $C_0$。影点全在更大的角区内，按[类空图传播](../armmotion/graph.md)得到 (2) 右侧。

所有出现的代数都含同一只小开盒的代数，并与另一只固定小开盒对易。前者可取在直径 $\min(I)/2$ 的初盘发展内；后者只需离开固定大双锥，因 $d<a+\theta$，$|X|\le d|s|$，$X^2/d=d s^2$ 由 $f=f_0$ 于远角得共同上界。因而[统一模谱和夹逼估计 (5)](spectrum.md#半径夹逼下的酉群)可在此直接使用。
