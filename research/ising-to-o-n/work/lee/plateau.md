# 纯接触尺度上的磁场与电荷解耦

在三维最近邻 $XY$ 模型取 $\beta_\chi\le\beta\le\beta_m$。记 $G(x)$ 为自由态零场点积，$X_R=\sum_{Q_R}G$，$h_R=(R^3 X_R)^{-1/2}$。本页假设[标准柱曲率](spectrum.md)一致有界，且沿某列整数 $R\to\infty$，
$$
 X_{\lfloor aR\rfloor}/X_R\to1\qquad\text{对每个固定 }a>0.                 \tag{1}
$$
用非负测度在光滑紧支撑函数上的收敛，(1) 等价于 $X_R^{-1}\sum_x G(x)\delta_{x/R}$ 仅趋向单位接触原子。并未假定这类序列确实存在。

**结论。** 令 $n$ 为偶数、$n/R\to A\in(0,\infty)$。在边长 $n$ 的周期立方体上，每条正时间边的角差加 $z/n$，外加齐次实场 $h=t h_R$，记配分为 $Z_n(z,h)$。对任意固定 $t\ge0$，
$$
 \boxed{\quad
 \frac{Z_n(z,t h_R)}{Z_n(0,0)}
 - e^{A^3 t^2/4}\frac{Z_n(z,0)}{Z_n(0,0)}
 \longrightarrow 0
 \quad\text{在 }z\in\mathbb C\text{ 的紧集上一致}.\quad}                  \tag{2}
$$
进而全空间的正场刚度和[二阶矩体积](volume.md)满足
$$
 \boxed{\quad R\rho(t h_R)\longrightarrow0,\qquad
             Q(t h_R)\longrightarrow0\qquad(t>0).\quad}                    \tag{3}
$$
由此在 $t h_R$ 下横向位移除以 $R$ 后不仅依概率趋零，二阶矩也趋零。后者不由位移概率集中直接得到。

## 正边界与周期二点函数

令 $W_r$ 为立方体 $Q_r$ 的正边界原点磁化。曲率有界给出
$$
 W_r^2\le C G(2\lfloor r/2\rfloor e_1).                                    \tag{4}
$$
简证如下。由[正场次可加性](response.md#正场与分离源)按六面拆分，分别估计单面场的磁化。单面场所在的图可以向整个自由大盒增边，取该面位于 $x_1=r$，并使大盒关于中间面 $x_1=\lfloor r/2\rfloor$ 对称。在零场对该面条件化，原点第一分量条件均值的二范数平方恰为原点与其镜像的单分量二点，因两边条件独立且同分布。单面场对中间面边缘的密度比由[全对齐比较](../ising-ii/annulus/twist.md)在全部对齐时最大，其对数至多两面接线的混合压强，进而至多 $2\log 2$ 乘两面接线曲率。这里施场的有限面可用有界多个半径 $\lfloor r/16\rfloor$ 的小盒覆盖，每片的对面在四倍盒外，由[分片](series.md#串联与分片)与[环带上界](../os/vector/twist.md#把三维环带压到一个标准柱体)控制。故密度比一致有界。Cauchy–Schwarz 和零场增边给 (4)。有限小半径可调常数。

对任意固定 $\epsilon>0$，由 (1)、轴向比较与[反射下界](../infrared/scale.md)有
$$
 W_{\lfloor\epsilon R\rfloor}^2=o(X_R/R^3).
$$
这里可直接对半径为小常数乘 $\epsilon R$ 的真壳求和，该壳上各点积至少是 (4) 右侧轴值，因为各坐标绝对值之和不超过该轴距离。

在普通无偏移立方环面记 $G_n$ 为点积，位移取最短代表。固定 $r=\lfloor n/10\rfloor$，对 $|x|_\infty\le r/2$，在 $Q_r$ 取自由和正边界。环面值和全空间值均夹在两者之间，前者用增边，后者用全对齐比较。正边界点积减去自由点积至多两个正边界磁化之积，因为纵向中心化协方差和横向核都不超过原盒的零场单分量二点。因此差至多 $W_{\lfloor r/2\rfloor}^2$。对 $|x|_\infty\ge\epsilon R$，在两点周围各取半径为 $\min(\epsilon R/4,n/10)$ 下取整的小盒，对外部条件化，条件独立及全对齐界给 $G_n(x)=o(X_R/R^3)$ 一致成立。于是
$$
 \sum_x G_n(x)\sim X_R,\qquad
 \sum_{|x|_\infty\ge\epsilon R}G_n(x)=o(X_R)
 \quad\text{对每个固定 }\epsilon>0.                                    \tag{5}
$$

## 普通环面上的慢变场

时间层号为 $j=0,\ldots,n-1$。对一个有界非负分段连续轮廓 $w(j/n)$，其支撑上允许场方向 $\theta(j/n)$ 分段连续。本文只需有限段的阶梯强度和分段线性相位。在固定有限层上强度任意有界改动也允许。增场指数为
$$
 h_R \sum_{j,y} w(j/n)\cos(\theta_{j,y}-\theta(j/n)).
$$
其在普通环面下的矩母函数趋向
$$
 \exp\left\{\frac{A^3}4\int_0^1 w(v)^2\,dv\right\}.                         \tag{6}
$$
先取方向恒零、强度阶梯。Lee–Yang 和 (5) 给对数上界为右边指数加 $o(1)$，因为方差中宏观不同位置所占质量趋零。下界可对场整体乘 $b\in[0,1]$ 再积分。在强度 $w$ 的恒定段内，距离两端超过 $\delta R$ 时，只保留该点周围半径 $\lfloor\delta R\rfloor$ 立方体 $U$ 内的场，记 $F_U=\sum_{i\in U}X_i$。记 $v=b h_R w$，由非负奇次插入预期及 Lee–Yang 上界，中心磁化不小于
$$
 \frac{\langle X_0 e^{v F_U}\rangle}{\langle e^{v F_U}\rangle}
 \ge v\langle X_0 F_U\rangle \exp(-v^2\langle F_U^2\rangle/2).
$$
这里将所估点平移到原点。由 (5)，$\langle X_0F_U\rangle\sim X_R/2$，而 $v^2\langle F_U^2\rangle\lesssim_w \delta^3$。舍去分段边界的 $O(\delta)$ 比例后积分，再令 $\delta\downarrow0$ 即得。一般非负分段连续强度可单调夹在阶梯轮廓间。有限个层的改动由同一上界和对其余层的下界处理。

现在允许相位。按[开路展开](screen.md#任意源的不等式)，相对于全部对齐的矩母函数，额外因子是所有源间开路的端相位差余弦乘积的平均。其与一之差的绝对值至多
$$
 \frac{h_R^2}{2}\sum_{i,k}w_iw_k K_{h_Rw}(i,k)
                        [1-\cos(\theta_i-\theta_k)].
$$
此式中 $\theta_i,\theta_k$ 指源的方向。用 $K_{h_Rw}(i,k)\le G_n(i-k)/2$ 与 (5)，由连续段的均匀连续性和断点附近所占比例趋零，得到 $o(1)$。这证明 (6)。

## 半柱的算子比较

固定实角 $z$。按层平移角变量，把每步 $z/n$ 偏移集中到首尾接合处，场方向则随时间线性转动，符号依角差约定而定。令 $K$ 为横截面 $n\times n$ 的无偏移传递算子，$\lambda_0=\|K\|$，记 $L=n/2$。把这条转动场分到两个半周期。每一步先乘本层的场因子再乘 $K$，首层计场、末层不计。记两段长 $L$ 的算子各为 $B_1,B_2$。再记 $Z=Z_n(0,0)=\operatorname{Tr}K^{2L}$，$c=\exp(A^3 t^2/8)$。

对 $k=1,2$，有
$$
 \frac{\|B_k-cK^L\|_{\rm HS}^2}{Z}
 =\frac{\operatorname{Tr}(B_k B_k^*)}{Z}
    -2c\frac{\operatorname{Tr}(B_k K^L)}{Z}+c^2
 \ \longrightarrow\ c^2-2c^2+c^2=0 .                                  \tag{7}
$$
第一项是普通环面上前半轮廓接其反向的矩母函数，只有一层可能重计、另一层不计。第二项所用轮廓有一半为零。两者的极限正是 (6)，不需要逐点控制整个平面的条件密度。令 $U_z$ 为整层的角平移，幺正。实角配分分别为 $\operatorname{Tr}(B_1 B_2 U_z)$ 及 $\operatorname{Tr}(K^{2L}U_z)$。由 Hilbert–Schmidt 的 Cauchy–Schwarz 和 (7) 即得 (2) 的实轴结论。

## 复角与无限柱

对 $|\operatorname{Im} z|\le S$ 由 Fourier 正系数，
$$
 |Z_n(z,h)|\le Z_n(-\mathrm i|\operatorname{Im}z|,h).
$$
对齐次实场，后者对数关于实偏移幅度和场强联合凸。事实上令 $X$ 为整层第一分量之和，$\mathcal Q$ 为总电荷算子，则
$$
 Z_n(-\mathrm i s,h)=
 \|K^{1/2}e^{s\mathcal Q/(2n)}e^{hX/2}\|_{2n}^{2n}.
$$
$2n$ 下标指 Schatten 范数。用[联合凸性的三线证明](../continuity/pressure.md#联合凸性)，将算子范数换成 Schatten 范数即可。也可先取有限谱投影，在每个矩阵元与对偶 Schatten 单位球配对的标量函数上用三线定理，再令投影增至恒等。故
$$
 \frac{Z_n(-\mathrm i s,h)}Z
 \le \left[\frac{Z_n(-2\mathrm i s,0)}Z\,
             \frac{Z_n(0,2h)}Z\right]^{1/2}.
$$
前者由[绕数全部固定指数矩](../embedding/cover.md)有界，后者由 (6) 有界。两项在固定 $S,A,t$ 下均可一致控制，故正规族原理与唯一性定理给出 (2)。

取 $\mu=1/n$。由[同号双盖](../embedding/cover.md#同号纯虚双盖)，周期横截面沿任一方向加倍不会增加带场、带偏移的单位体积对数配分。其同号证明在两份均有 $h$ 时只多出 $2h\cos u_i\cos v_i$，仍是同样的正系数比较。对固定横截面，时间周期压强由正传递算子控制无限时间压强。在横截面趋于无穷时，自由截面的带场带偏移对数配分不超过同尺度周期值，因为无偏移配分及纯虚增压均随增边不减。故
$$
 P(h)+D_\beta(\mu,h)
 \le (p_n-p_\infty)+\frac1{n^3}\log\frac{Z_n(-\mathrm i,h)}{Z}.
$$
由[热迹判据](../embedding/cover.md)，$n^3(p_n-p_\infty)$ 一致有界。由 (2)，第二项乘 $n^3$ 后至多 $C+A^3t^2/4+o(1)$，其中 $C$ 与 $A,t$ 无关。由[接触平台的磁化](equation.md#屏蔽与长距离谱重)以及 $M$ 单调，积分给 $R^3 P(t h_R)\to t^2/4$。故 $\limsup_R n^3 D_\beta(1/n,t h_R)\le C'$ 与 $A,t$ 无关。最后用[化学势二次下界](../continuity/pressure.md#联合凸性)，得
$$
 \limsup_R R\rho(t h_R)\le 2 C'/A.
$$
让固定的 $A$ 依次趋于无穷，即得 (3) 第一式。因 $R^3 h M(h)\to t^2/2$，第二式随之成立。

## 仍需排除的情况

在 (1) 下，固定 $t>0$ 有 $hM'(h)/M(h)\to1$，可由 (3) 与[纵向响应下界](goldstone.md)直接推出。这迫使[两个源终点](partner.md)以趋于一的概率为同一副本。上述结论允许零场的周期绕数仍有非平凡波动。尚未排除这种电荷读数与纯接触磁场同时出现。
