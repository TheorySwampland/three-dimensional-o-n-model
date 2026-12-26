# 单流与三流的配对

**研究推导，待复核。** 本页证明[单流谱阈上正下界](branch.md)中用到的两个转移矩极限。采用该页的窗、质量与矩阵记号。所有平移的四面与六面读数都来自同一 GG 连续聚点。每个窗内部及不同时刻的插入均用源定义，保留重复面。

## 所需矩

记 $Q$ 为 $Y$ 的真实二点，$T_j$ 为真实 $j$ 阶截断量，$Q_{\rm P}$ 为质量一 Proca 二点。取 $T=(n+2)d=\ell/(4\tau)+O(d)$，$x_1=\exp(-d)$，$x_q=\exp(-d\Lambda_q)$。要证对每个固定 $j\ge0$，
$$
\begin{aligned}
\frac{\exp(\tau T)}{4e^2}
\big[K_{X A_\ell}(n+j+1)-x_1 K_{X A_\ell}(n+j)\big]
&\longrightarrow \int x_q^j D(q)g_0(q)\frac{d^2q}{(2\pi)^2},\\
\frac{\exp(2\tau T)}{4e^2}K_{A_\ell A_\ell}(2n+j)
&\longrightarrow \int x_q^j g(q)^\mathsf T B(q)g(q)\frac{d^2q}{(2\pi)^2}.
\end{aligned}\tag{1}
$$
$D(q),B(q)$ 在[式 (4)](branch.md#过滤与极限矩阵)定义。所有含 $g$ 的动量积分只在其支撑上。以下用 $O_*(a)$ 表示 $C(1+\ell)^K a$ 以内的误差，常数与固定次数可依赖窗、$j,\kappa,d$，与允许的连续聚点无关。$e$ 记电荷，在指数里仍写 $e^{-\ell}$ 等。

## 高频与低频

对时间帽 $\psi$ 令
$$
P_b(s)=\int \frac{e^{-b|s-v|}}{2b}\psi(v)\,dv,\qquad
P_b(s)=\frac{L(b)}{2b} e^{-bs}\quad(s>d).
$$
若窗 $f=(f_0(y),f_1(y),0)\psi(s)$，记 $B_f=(1-\Delta)^{-1}\operatorname{curl}f$。则其空间 Fourier 变换为
$$
\left(-\widehat f_1 P_{E_q}'(s),\ \widehat f_0 P_{E_q}'(s),\
i(q_0\widehat f_1-q_1\widehat f_0)P_{E_q}(s)\right).
\tag{2}
$$
高频窗 $h$ 只占 $|q|\ge D_*=\pi/(4d)\ge4\tau$。如[高频窗的估计](radial.md#调制窗)，对 $\gamma=D_*/2$ 有
$$
\|e^{\gamma|s|} B_h\|_{H^1}+\|e^{\gamma|s|} B_h\|_4\le C,\qquad
\|B_h(s,\cdot)\|_{L^2_y}\le C e^{-\gamma|s|}.
$$
对 $P'$ 项求一次时间导数可用 $P_b''=b^2 P_b-\psi$。因而 $A=|B_h|^2$ 满足[径向窗口](residue.md#一份固定的高横动量窗)所需的加权 $L^1_s(L^1_y\cap L^2_y)$ 界，任意 $\gamma'<2\gamma$ 均可作时间指数。$\alpha(0)>0$ 因 $B_h\ne0$。由 $u_0$ 关于 $c_0$ 的对称及高频乘子的偶性，(2) 中第 $1$ 分量为空间偶、时间奇，第 $2$ 分量为空间奇、时间偶，故 $A$ 两种反射皆偶。这里空间反演中心为 $c_0$。

固定充分小 $q_0'>0$，使 $\sqrt{\mu^2+(q_0')^2}<2\tau$，且 $q_0'<D_*/2$。取 $\eta>0$ 使
$$
16\eta<\min(1,\mu,\sqrt{\mu^2+(q_0')^2}-\mu).
$$
再取 $0<R<q_0'$，使 $w\bar\alpha>0$、$w_i\ne0$ 且 $0\le\Lambda_q-\tau\le\eta$ 于 $|q|\le R$。低频表 $g_\ell$ 可按[周期 Gevrey 的估计](residue.md#撤掉时间衰减)处理。它的两列平移系数绝对和均 $O_*(e^{\eta T})$，每个系数有 $C\exp(C\ell-c|z|^{2/3})$ 界。事实上固定阶导数只付多项式乘 $e^{\eta T}$，任意阶用紧支上固定复邻域中的 $\Lambda_q,w/w_i$ 解析性，再乘 $g$ 的 Gevrey 导数界。高频的固定平移系数有同一估计且不含 $\ell$ 因子。

对 $G_\mu=(\mu^2-\Delta)^{-1}$，在 $|q|\le q_0'$ 上有
$$
\widehat{G_\mu A}(s,q)=\alpha(q)e^{-\omega_q s}+O(e^{-2\tau s})\quad(s>d).
\tag{3}
$$
因为时间卷积中唯有 $v>s$ 时把 $|s-v|$ 换成 $s-v$ 产生误差，按 $\int e^{2\tau|v|}\|A(v,\cdot)\|_1 dv\le C$ 即得。另记
$$
I(t,y)=\langle A,G_\mu \tau_{t,y} A\rangle .
$$
同[径向谱权的式 (2)](residue.md#时间在对数尺度时的谱公式)，对所有平移 $y$，
$$
I(t,y)=
\int_{|q|\le q_0'} e^{iq\cdot y}e^{-t\omega_q}r(q)\frac{d^2q}{(2\pi)^2}
+O(e^{-(\mu+8\eta)t}).
\tag{4}
$$
这里只用该式中关于 $A$ 的 Fourier 分解。两个时间方向的误差按 $2\tau$ 控制，超出频率盘时按 $\sqrt{\mu^2+(q_0')^2}$ 控制。

## 平移求和及误差

为说明有限直径展开的使用范围，在 (2) 的矩阵定义即[空间求和](branch.md#零粗格空间动量)中，先把 $|z|_\infty>\ell^2/1000$ 的项丢掉，再在其余项中把每个测试自己的平移限制在此半径。两次总代价都是 $O(\exp(C\ell-c\ell^{4/3}))$。第二次由系数绝对和和局部矩界得到。第一次对每个 $z$ 先把各测试的平移限在 $|z|_\infty/4$，余项按伸展指数尾求和。保留部分在某空间坐标上有正比例空带，左右两组都是奇数次的中心化多项式，由[隙的分组估计](infrared.md#两组分离时直接用净流的矩)给 $C\exp(C\ell-c|z|_\infty)$。扣除的同组常数项也乘了一个奇测试。相同处理允许在计算主项时重新补齐所有测试与无限空间和。对 Proca 二点和[径向交换式](classical.md#连续极限)的四次极化，这用每枚粗窗经 $\nabla(1-\Delta)^{-1}$ 后的指数局域及 $G_\mu$ 的指数核即可，组间分离时至少有一条连线跨越固定比例的距离。对相乘的 Wick 项也一样。

截后对 (1) 的两个时间差 $t=T+jd$ 和 $t=2T+(j-2)d$ 及相邻格步，所用粗格直径都小于 $\ell^2/100$。由[真实聚点展开](classical.md#对真实聚点的推论)及[六面余项](expansion.md#六枚粗面)，以 $b$ 表示所用低频窗 $g_\ell$ 的数目，有
$$
\begin{aligned}
Q&=Q_{\rm P}+O_*(e^{-2\ell+b\eta T}),\\
T_4&=e^2\mathcal T_{\rm pol}+O_*(e^{-3\ell+b\eta T}),\\
T_6&=O_*(e^{-3\ell+b\eta T}).
\end{aligned} \tag{5}
$$
$\mathcal T_{\rm pol}$ 是 $12\langle |B_f|^2,G_\mu |B_f|^2\rangle$ 的四槽完全对称极化。短截断内的平移数只付固定多项式，故可以先逐平移用 (5)，在主项重新补尾后再算。直接含 $e^{-3\ell}$ 的误差即使乘 (1) 的最大前因子 $O(\exp(5\ell/2))$ 与 $e^{2\eta T}$ 仍指数小。

## 三流与三流

这里 $t=2T+(j-2)d$。用 $h',g_\ell'$ 表示平移 $t,y$ 的测试。因高低带不交，全部 $Q(h,g_\ell')$ 和 $Q(g_\ell,h')$ 为零，同侧也一样。用未截尾窗作此消去，之后才使用 (5)。把 $\mathbb E[A_\ell\,\tau_{t,y}A_\ell]$ 展成截断量，
$$
\begin{aligned}
&2 Q(h,h')^2 Q(g_\ell,g_\ell')
 +T_4(h,h,h',h')Q(g_\ell,g_\ell')\\
&\quad+4Q(h,h')T_4(h,g_\ell,h',g_\ell')
 +T_6(h,h,g_\ell,h',h',g_\ell').
\end{aligned}\tag{6}
$$
包含同侧两高窗配对的项恰由 $Y(h)^2-\mathbb E Y(h)^2$ 消去。唯一主项来自第一行的第二项。为见此，按切向 Proca 协方差的时间反演，
$$
\begin{aligned}
|Q_{\rm P}(h,h')|&\le C e^{-D_*t},\\
Q_{\rm P}(g_\ell,g_\ell')&=
-\int e^{iq\cdot y} e^{-E_q t}
  |w(q)|^2 e^{2T(\Lambda_q-\tau)}
  \frac{L(E_q)^2}{2E_q}\,g(q)^\mathsf T(I_2+qq^\mathsf T)g(q)
   \frac{d^2q}{(2\pi)^2}
+O_*(e^{2\eta T-D_*t}).
\end{aligned}\tag{7}
$$
后式已丢弃 $|q|\ge D_*$ 的非零倒格像，其余频率只有 $|q|\le R$。时间帽的端点宽度损失可吸收在常数内，例如对 $t\ge 2d+1$ 把额外的单位距离用来吸收动量因子。由 $D_* t\ge 2\ell-O(1)$、(5) 及 $\eta<1/16$，(6) 其余各项乘 (1) 前因子后消失。

在主项中，
$$
\mathcal T_{\rm pol}(h,h,h',h')=4 I(t,y)+O(e^{-2\gamma t}),
$$
因为另两配对均有 $B_h\cdot B_{h'}$，由 (2) 后面的加权 $L^4$ 界控制。代入 (4) 与 (7)。$I$ 的余项乘低窗主项后至多 $O_*(e^{2\eta T-(\tau+8\eta)t})$，故乘 $\exp(2\tau T)$ 仍指数小。把 (7) 的低频积分与 (4) 的频率盘积分的乘积在 $y=dz$ 上求和，得到 $d^{-2}$ 乘两被积因子在相反频率的积分。没有非零倒格像，因为两盘半径之和小于 $2\pi/d$。这一步的无穷求和也可先用低频积分作 Fourier 级数，其系数有 $C\exp(C\ell-c|z|^{2/3})$ 界，因其频率测试是紧支的 Gevrey 函数乘解析因子。故补回之前丢弃的空间尾合法。

负号由反射再取一次。所有指数合为
$$
\exp[2\tau T+2T(\Lambda_q-\tau)-t\Lambda_q]
=\exp(2d\Lambda_q)x_q^j .
$$
所得正是 (1) 第二行。

## 单流与三流

现在 $t=T+jd$。把单流移到未来，两个时间反射负号相消，(2) 的外部负号仍保留。所有来自内部配对的项都消去，因而
$$
K_{X A_\ell}(n+j)
=-\sum_{z\in\mathbb Z^2}
T_4(\tau_{t,dz} f_0,h,h,g_\ell).
$$
由 (5)，只用计算 $\mathcal T_{\rm pol}$。在求和后的第一槽，平面周期和为常数，因为 $w(2\pi n/d)$ 除原点外全零。由 (2) 其 $B$ 场为 $d^{-2} w(0)e_1 P_1'(s-t)$。于是主项为
$$
-4e^2 d^{-2} w(0)\int P_1'(s-t)\,\mathcal D(s)\,ds,
$$
其中
$$
\mathcal D(s)=\int_{\mathbb R^2}\left[
 (B_{g_\ell})_1(s,y)(G_\mu A)(s,y)
 +2(B_h)_1(s,y)\big(G_\mu(B_h\cdot B_{g_\ell})\big)(s,y)
 \right]d^2y .
$$
式中下标 $1$ 为平面第二个坐标，只有这一个分量与第一槽配对。对 $s>d+1$ 有
$$
\mathcal D(s)
=-\frac12\int
 w(q)\overline{\alpha(q)}\, g_0(q)\,e^{T(\Lambda_q-\tau)}L(E_q)
 e^{-\Lambda_q s}\frac{d^2q}{(2\pi)^2}
+O_*(e^{\eta T-(\tau+8\eta)s}).
\tag{8}
$$
第一项用 (2) 的 $P_{E_q}'$ 和 (3)，低窗高倒格像由 $e^{-D_*s}$ 控制。第二项由 $\|(B_h)_1(s)\|_2\le C e^{-\gamma s}$ 及 $G_\mu(B_h\cdot B_{g_\ell})$ 的逐时间 $L^2_y$ 界 $O_*(e^{\eta T})$ 得到。后一个界只需两个 $B$ 场的 $L^4$ 范数和 $G_\mu$ 的平面间算子界。

关键是**先取离散时间差再使用** (8)。令
$$
\mathcal R(u)=P_1'(u-d)-e^{-d}P_1'(u).
$$
由于 $P_1'(u)$ 在 $u<-d$ 为常数乘 $e^u$，$\mathcal R$ 在此区间恒零。这使所取差的积分只用 $s\ge t-d$ 的远部，(8) 的误差乘 $\exp(\tau T)$ 后为 $O_*(e^{-7\eta T})$。并且
$$
\int_{\mathbb R} e^{-\lambda u}\mathcal R(u)\,du
=\frac{\lambda L(\lambda)(e^{-d\lambda}-e^{-d})}{1-\lambda^2},
\qquad \lambda>1 .
$$
先在 $|\operatorname{Re}\lambda|<1$ 对 $P_1'$ 作双边 Laplace 变换。差核在左侧截断，故可延拓到 $\operatorname{Re}\lambda>-1$，$\lambda=1$ 的奇性消去。代 $\lambda=\Lambda_q$ 即得[过滤因子](branch.md#过滤与极限矩阵)。剩余指数为
$\exp[\tau T+T(\Lambda_q-\tau)-t\Lambda_q]=x_q^j$，系数为 $w(0)/(2d^2)$。这证明 (1) 第一行。
