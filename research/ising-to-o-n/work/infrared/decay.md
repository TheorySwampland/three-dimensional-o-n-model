# 无限体积的电流谱与点态衰减

## 定理

在三维最近邻零场铁磁 XY 的无限体积自由态，取边 $e=(x,x+e_i)$ 并记 $j_i(x)=\beta\sin(\theta_x-\theta_{x+e_i})$。考虑相位曲率

$$
K_{ij}(x)=\beta G_\beta(e_i)\mathbf1_{\{i=j,x=0\}}-\langle j_i(0)j_j(x)\rangle .
$$

$\widehat K$ 取[环面电流谱](current.md)的边中点约定。对每个有限 $\beta$ 无条件有

$$
|K_{ij}(x)|\le C\beta(1+|x|_\infty)^{-3}.                                    \tag{1}
$$

此外对 $0<\alpha<2$，以下等价。

* $L(t)=K_{00}(te_0)\le C(1+t)^{-3-\alpha}$，$t\ge1$。
* $\|\widehat K(k)\|\le C|k|^\alpha$ 几乎处处。
* $|K_{ij}(x)|\le C(1+|x|_\infty)^{-3-\alpha}$ 对所有 $i,j,x$ 成立。

其中 $\alpha=1$ 恰是横向电流谱一阶消失的判据。本文未在临界点证明正的 $\alpha$，无限体积结论也没有直接给有限周期体积的统一衰减。

## 空间正则化

取任意有限支撑的相位变化。对实相位的 Hessian 在有限自由盒等于 Fourier 整数流协方差，所以 $0\le K\le\beta\mathbf1$ 在 $\ell^2$ 意义下成立。此不等式保留到极限。由平移不变性，$\widehat K$ 是本质有界矩阵函数，并且格点梯度为零模，即几乎处处

$$
\widehat K(k)\,(\sin(k_i/2))_{i=0}^2=0 .                                    \tag{2}
$$

这里只需在有限盒先对梯度作变量平移。自由态对格点平移和立方群不变，并具有每个坐标面和斜面 $x_i\pm x_j=c$ 的反射正性（整数 $c$）。这由[自由盒穷竭](scale.md)得到，斜面反射固定一层格点且不跨越任何最近邻边，可选两半对称的有限穷竭。坐标的半整数面用跨面边因子的正定性。

以下同时证明 (1) 和第二条推出第三条。允许 $0\le\alpha<2$，设 $\|\widehat K(k)\|\le A |k|^\alpha$。记 $s=3+\alpha$，

$$
D(R)=\max_{|x|_\infty\le R,i,j}(1+|x|_\infty)^s |K_{ij}(x)|.
$$

固定大 $r$，取 $|x|_\infty=r$，用坐标变换使 $x=(r,a,b)$，$a,b\ge0$。若变换使边方向倒置，把起点调整一个格步即可。也可不移动起点，允许在下文直接对任意正负方向的边使用同一估计，常数只损失绝对因子。三个向量

$$
v_0=e_0,\qquad v_1=e_0+e_1,\qquad v_2=e_0+e_2
$$

组成整数格基。在 $|y-x|_\infty\le r/8$ 上，对于其中任意 $v$ 有

$$
|K_{ij}(y+v)-K_{ij}(y)|\le C r^{-1-s}D(C_0r).                               \tag{3}
$$

为证 (3)，在法向 $v$、通过原点的反射 $\vartheta$ 下记反射内积为 $(A,B)=\langle\overline{\vartheta A}\,B\rangle$，使用半空间 $v\cdot z\ge0$。沿 $v$ 平移一步在此空间给正压缩 $T$。对称性是反射和平移的交换关系，正性来自通过 $-v/2$ 的反射，压缩性由任意有界局部函数沿正向平移后的反射范数有界且对数凸而得。具体用对称性有 $\|T^k A\|^2\le\|T^{k-1}A\|\|T^{k+1}A\|$，所以 $\|T A\|\le\|A\|$，也保证能对零向量取商。这里斜面平移 $v$ 使 $v\cdot z$ 增二，故所需另一反射面是 $v\cdot z=-1$。

把起点放在 $-v$，取 $A=\vartheta j_i(-v)$，$B=j_j(y-v-mv)$，其中 $m=\lfloor(v\cdot y)/|v|^2\rfloor-3\asymp r$。两者都在正半空间，且离反射面的法向距离有界。原关联为 $(A,T^m B)$。对 $l=\lfloor m/2\rfloor$，谱定理给

$$
|(A,(1-T)T^m B)|
\le \sup_{0\le u\le1}(1-u)u^{m-l}
          (A,T^l A)^{1/2}(B,T^l B)^{1/2}.
$$

两个平方根下均为可能带有方向符号的两条边的实电流关联。边之间相距 $\asymp r$，以 $C r^{-s}D(C_0r)$ 控制。前因子为 $O(r^{-1})$。远离接触项时由此得到 (3)。

取固定光滑非负函数支于单位立方体内、原点附近严格正，按尺度 $m_*=\lfloor\delta r\rfloor$ 在格点取样后归一化为质量一的 $f$。对 $\delta>0$ 足够小及 $r\ge2/\delta$，沿上述三个格基的双向步逐次使用 (3)，有

$$
\left| K_{ij}(x)-\sum_{z,w} f(z)f(w)K_{ij}(x+z-w)\right|
 \le C\delta r^{-s}D(C_0r).
$$

常数与 $\delta$ 无关。这里 $z-w$ 是至多 $C\delta r$ 个格基步的和，中间点仍在 (3) 的范围内。平均项的绝对值至多

$$
 A\int |k|^\alpha |\widehat f(k)|^2\,\frac{dk}{(2\pi)^3}
 \le C A(\delta r)^{-3-\alpha}.
$$

最后一步由 $\|f\|_2^2\lesssim m_*^{-3}$、$\|\nabla f\|_2^2\lesssim m_*^{-5}$ 及插值。对较小 $r$ 用 Fourier 一致界。因而

$$
 D(R)\le C_\delta A+C\delta D(C_0R).
$$

先令 $\delta$ 足够小使 $C\delta C_0^s<1/2$，再迭代，用 $D(R)\le C A(1+R)^s$ 消去余项，得 $D(R)\le C' A$。在 $\alpha=0$ 时取 $A=\beta$ 即 (1)。

还可反向确认第三条推出第二条。对 $\alpha>0$，点态界使谱连续，(2) 从各坐标趋近零即得 $\widehat K(0)=0$。各对角元实偶，用 $|1-\cos u|\le C\min(1,u^2)$ 分壳求和可得 $0\le\widehat K_{ii}(k)\le C|k|^\alpha$，再用半正定性即可。

## 一条直线足够

最后证明第一条推出第二条。以下细节用以避免假设无限体积的谱已在频率零连续。取时间方向 $e_0$，$u=(p,q)$。令 $c_t(u)$ 是 $\widehat K_{00}(\omega,u)$ 关于 $\omega$ 的 Fourier 系数。对几乎处处的 $u$，

$$
 c_{-t}(u)=c_t(u)\ge0,\qquad
 F(u):=\sum_t c_t(u)\le\beta,\qquad
 \widehat K_{00}(\omega,u)=\sum_t c_t(u)e^{\mathrm i\omega t}.
$$

确实，对于 $t\ge1$，两个时间边在中间面对称反射后方向相反，故 $K_{00}(te_0+z)$ 作为横向卷积核半正定。$t=1$ 用通过两条边公共层的格点反射，$t$ 为偶数用半整数面。$t=0$ 由整体正性直接得。于是系数非负，用 Fejér 均值及 $\widehat K_{00}\le\beta$ 得到总和上界。级数公式取沿 $\omega$ 连续的代表。

$F(u)$ 在正象限内按每个坐标单调不减，这里及下文单调性允许忽略零测集。先看 $\widehat K_{00}$。对横向坐标 $e_1$，把 $j_0$ 的协方差核在其余两坐标作部分 Fourier 变换。因 $0\le\widehat C\le\beta\mathbf1$，此时固定任意 $e_1$ 间隔的系数均有有界密度。两个横向反射正性表明对几乎处处其余频率，这些系数形成两个半正定 Hankel 矩阵。为此只需对有限个有理系数的层组合取任意横向三角多项式为测试，再作可数交。用[正压缩的矩表示](scale.md#频率比较)得原谱是 Poisson 核的非负混合，$1$ 处原子因谱有界而消失。故 $\widehat C_{00}$ 随 $|p|$ 单调不增，$\widehat K_{00}$ 反向。$|q|$ 同理。最后取 $\omega$ 的 Fejér 加权平均，再趋于零频，即得 $F$ 的单调性。

对 $\epsilon>0$ 记

$$
M_\epsilon=\operatorname*{ess\,sup}_{|u|_\infty\ge\epsilon}F(u)/|u|_\infty^\alpha .
$$

选正象限中一点 $u$，使 $a=|u|_\infty\ge\epsilon$ 且 $F(u)\ge M_\epsilon a^\alpha/2$，并使对几乎处处的逐坐标更大点有单调比较。$M_\epsilon=0$ 时无需此步。选充分大的固定 $H=H(\alpha)$。若 $2Ha\ge\pi$，则 $M_\epsilon$ 已有统一上界。否则对几乎每个 $v\in[a,2a]^2$ 有 $F(v)\ge M_\epsilon a^\alpha/2$。由 (2)、半正定性及相同的坐标置换，在 $\omega\in[Ha,2Ha]$ 上几乎处处

$$
\widehat K_{00}(\omega,v)\le C(a/\omega)^2 M_\epsilon\omega^\alpha
                           \le \tfrac12 F(v).
$$

这里 $H$ 可选择正是因为 $\alpha<2$。如[有限环面的四阶差分](current.md)中所证，用 $c_t\ge0$ 和 Cauchy–Schwarz，再对 $v$ 积分，有

$$
 c M_\epsilon a^{2+\alpha}\le
 \sum_{t\in\mathbb Z} L(t)(1-\cos(\omega t))^2 .
$$

按第一条假设，右侧至多 $C_\alpha\omega^{2+\alpha}$。故 $M_\epsilon$ 一致有界。令 $\epsilon\downarrow0$ 后，$\widehat K_{00}(\omega,u)\le F(u)\le C|u|_\infty^\alpha$，交换坐标并用半正定性，得到第二条。证毕。
