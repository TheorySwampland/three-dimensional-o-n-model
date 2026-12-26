# 无序 XY 的横向二次系数

**研究推导，待复核。** 三维最近邻余弦 XY，$0<\beta<\beta_\chi$，取无限自由态。用[真空整数净流](../current/start.md#扭转响应与角流的区别) $I_b$，记协方差为 $K$，谱采用键中点。用 $m=m(\beta)$ 记[磁质量](../mass/threshold.md)，$r=\lceil\max(1,m^{-1})\rceil$。写 $\Xi_\beta$ 为流的横向二次系数，与自旋磁化率区分。

## 结论

固定 $0<\beta_0<\beta_\chi$。在 $\beta_0\le\beta<\beta_\chi$ 上，
$$
\begin{aligned}
\widehat K(p)&=\Xi_\beta\big(|p|^2I_3-pp^\mathsf T\big)+O_\beta(|p|^4),\\
0\le\widehat K(p)&\le C\Xi_\beta|p|^2 I_3,\qquad p\in[-\pi,\pi]^3,\\
c\,r\exp(-C\sqrt{\log(2r)})&\le\Xi_\beta\le C r^{2-\epsilon}
\end{aligned} \tag{1}
$$
其中 $\epsilon>0$ 固定。若 $r\to\infty$ 时在一个固定 $d_*>0$ 有 $g(3d_*r)\gtrsim g(d_*r/8)$，则下界可换为 $c r$。这里 $g(k)=\langle s_0\cdot s_{k e_0}\rangle$，取整只改变固定倍率或常数。例如[热场二阶矩可见](../mass/limit.md#一个二阶矩与一个层谱检验)时这一加强成立。

## 定标和低阶正性

由[格点隙](../mass/threshold.md#谱的下限)及扭转接触公式，固定温度时 $K$ 指数可和。梯度方向精确消失，故 $\widehat K(p)$ 消去 $\tilde p=(2\sin(p_i/2))_i$。在 $p=0$ 处 Taylor 展开，立方群的反演、坐标置换与横向性给 (1) 第一行，和[连续情形](momentum.md#实解析性与低动量展开)一样。

对每个有限支撑的实键表 $A$，有
$$
\mathbb E(I,A)^2\ge\frac{v_\beta}{12}\sum_p|(DA)_p|^2,\qquad
v_\beta=\frac{\sum_{k\in\mathbb Z} k^2 I_k(\beta)^4}{\sum_{k\in\mathbb Z} I_k(\beta)^4}>0 . \tag{2}
$$

这里 $D$ 是格外差分，$I_k(\beta)$ 是修正 Bessel 函数。按面方向和面内两坐标的起点奇偶，把全部面分为十二类。每一类的方环顶点互离。只留同一类的环，净流独立绕各环，绕数平方均值为 $v_\beta$。用[相位曲率的 Rayleigh 单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)加回其余键，最后对十二类平均。先在大自由盒作此运算再取自由极限，得 (2)。傅里叶变换即给 $\Xi_\beta\ge v_\beta/12$，在所取温度区间下一致为正。

## 轴向到全部动量

记 $k_\beta(t)=\widehat K_{00}(0,t,0)$，$u(t)=2-2\cos t$。由[横向正转移表示](../../../ising-to-o-n/work/ward/step.md#单步控制与泡图)与[无序态偶部的隙](../mass/threshold.md#谱的下限)有
$$
k_\beta(t)=\int_{\lambda\ge 2\cosh(2m)-2}
\frac{u(t)}{u(t)+\lambda}\,d\sigma_\beta(\lambda),\qquad
\Xi_\beta=\int\frac{d\sigma_\beta(\lambda)}{\lambda}. \tag{3}
$$

具体地，与流垂直方向的实角流二点沿转移时间为 $v^{|n|}$ 的正混合，$0\le v\le e^{-2m}$。两侧几何和为 $(1-v^2)/[(1-v)^2+v u(t)]$。从实角流改到净流时减去该和并加同键项，$k_\beta(0)=0$。作差后 $v=0$ 项消失，其余以 $\lambda=(1-v)^2/v$ 换元即得 (3)。横向零频用大方块归一平面波取极限，因固定温度下指数可和而合法。同一证明在固定其余动量时，横向频率上的 $\widehat K_{00}$ 为 $u(t)$ 的非负递增凹函数。沿流自身轴反射时，实角流翻向，非零法向间隔上的净流部分 Fourier 系数非负，因此法向零频给上确界。

为保证 (1) 第二行的常数不随温度恶化，补充[面对角比较](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)中的移频误差。写 $F(s,t)=\widehat K_{00}(0,s,t)$。对 $0\le u\le\pi/4$，限制到 $x_1+x_2$ 为偶的子格，沿 $(0,1,-1)$ 的转移有正性。反射平面 $x_1-x_2=0,1$ 分别给整层和半层，均不改变第零方向键。故子格上的横向净流谱沿该法向递增，比较 $(u,u)$ 和 $(2u,0)$ 得
$$
F(u,u)+F(\pi+u,\pi+u)\le F(2u,0)+F(\pi+2u,\pi).
$$

由于 $0\le F\le\beta$，沿各坐标用相对于 $2-2\cos t$ 的凹性，在 $2-2\cos t\ge2$ 处斜率至多 $\beta/2$。故两项含 $\pi$ 者之差为 $O(\beta u^2)$。由 (2)–(3) 有 $F(2u,0)\le 4\Xi_\beta u^2$，且 $\beta\lesssim\Xi_\beta$。用横向逐坐标递增、法向取零及正矩阵的迹界得 (1) 第二行。远离零时直接用 $K\preceq\beta I$。

由 (3) 在 $t=1/r$ 的值有 $\Xi_\beta\lesssim r^2 k_\beta(1/r)$。增边至临界，用[角流谱与泡图界 (1)–(2)](../../../ising-to-o-n/work/ward/step.md#谱量与结论)及[临界普通二点的严格幂](../../../ising-to-o-n/work/large-charge/magneticpower.md#结论)，得 $k_\beta(1/r)\lesssim r^{-\epsilon}$。此处只在非零频率使用连续代表，Rayleigh 的卷积算子序在这些频率逐点成立。故得上界。

## 近临界下界

令 $\Phi_\beta(Q_l)$ 为[首次越界总权](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)。若小于一，每一步位移的最大范数不超过 $l+1$，迭代即得 $m\ge-\log\Phi_\beta(Q_l)/(l+1)$。因此无论其是否小于一，都有
$$
e^{-m(l+1)}\le\Phi_\beta(Q_l)\le3\beta(2l+1)^2 g(l).
$$
特别对 $1\le l\le4r$，$g(l)\gtrsim l^{-2}$。

取[六片转角中的一片](../current/rectangle.md#六片与四个像)，格距一，$R\in16\mathbb N$，$A$ 为 $R^{-1}u(\cdot/R)$ 的逐键积分。由 (1) 第二行与 Parseval，$\mathbb E(I,A)^2\le C\Xi_\beta/R$，因为各方向的一阶差分为 $O(R^{-2})$，非零位置 $O(R^3)$。而[固定相位下界](../current/rectangle.md#两次反射)给
$$
\frac{\Xi_\beta}{R}\gtrsim 1-\mathbb E\cos(\pi(I,A))
\gtrsim\left(\frac{g(3R)}{g(R/8)}\right)^4 . \tag{4}
$$

令 $k=\lceil\sqrt{\log r}\rceil$，$r$ 足够大，取 $R_0=16\lfloor r/(16\cdot32^k)\rfloor$，$R_j=32^jR_0$。区间 $[R_j/8,3R_j]$ 互离且包含在 $[1,4r]$。由单调性，$0\le j\le k$ 上所有 $g(R_j/8)/g(3R_j)$ 的对数之和至多 $2\log r+O(1)$。至少一项至多 $C\sqrt{\log r}$，该尺度本身至少为 $c r e^{-C\sqrt{\log r}}$，代入 (4) 即得所需下界。固定半径段用 (2) 补齐。若在某个固定正倍率已有磁比值下界，用相邻的 $16$ 倍数直接代 (4) 即可，整数错位由单步铁磁下界 $g(n+1)\ge g(n)g(1)$ 吸收。
