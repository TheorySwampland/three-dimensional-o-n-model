# 固定二流测试在径向色散面附近的谱权

**研究推导，待复核。** 这是[两次磁通插入](radial.md)的一项加强。保持相同的参数、反射空间与单位。特别地，$\mu=\sqrt{8\kappa}>0$，$d\le\pi/(16(1+\mu))$ 固定，$e=e^{-\ell}/\sqrt d$，$Y=J/(e/(2\pi))$。各 $\ell$ 分别用[反射重构及联合谱锥](../diagonal/spectrum.md#实时间流)，任取允许的连续聚点。

## 命题

存在**与 $\ell$ 无关**的实 $L^2$ 窗 $h$，支在 $[-d/2,d/2]$ 时间带内，只有法向分量。在反射空间取
$$
v_\ell=[\tau_{d/2}(Y(h)^2-\mathbb E Y(h)^2)],\qquad
d\sigma_\ell(E,p)=d\langle v_\ell,\mathbf1_{(H,\mathbf P)\in\cdot}\,v_\ell\rangle .
$$
$E$ 为能量，$p\in\mathbb R^2$ 为空间动量，$\omega(p)=\sqrt{\mu^2+|p|^2}$。记
$$
A(s,y)=|(1-\Delta)^{-1}\operatorname{curl}h(s,y)|^2,\qquad
r(p)=\frac{1}{2\omega(p)}
\left|\int_{\mathbb R} e^{\omega(p)s}\widehat A(s,p)\,ds\right|^2 ,
$$
帽子只对 $y$ 作 Fourier 变换。有固定 $\delta,p_*,c>0$，使得在
$$
\mathcal W=\{0\le E\le\mu+\delta,\quad |p|\le p_*\}
$$
内，$r$ 连续且严格正，$\omega(p)<\mu+\delta$，并且
$$
\boxed{\begin{aligned}
\left.\frac{d\sigma_\ell(E,p)}{4e^2}\right|_{\mathcal W}
&\Longrightarrow
\left.e^{-d\omega(p)}\,r(p)\,\delta_{\omega(p)}(dE)
\frac{d^2p}{(2\pi)^2}\right|_{\mathcal W},\\[2mm]
\frac{\sigma_\ell\big(\mathcal W\cap\{|E-\omega(p)|>e^{-c\ell}\}\big)}{4e^2}
&\le C e^{-c\ell}.
\end{aligned}} \tag{1}
$$
第一行是有限测度的弱收敛。收敛与估计对聚点一致。因右端总量严格正，(1) 给出二流不变质量谱到 $\mu$ 的距离 $O(e^{-c\ell})$，并给这份测试在所选区域内的真实谱权量级。它未判定任一固定电荷具有孤立质量原子。能量窗是低于所选高横动量测试的主要自由配对能量的窗口，不要求 $\mu$ 在两粒子阈值以下。

## 一份固定的高横动量窗

在粗格的二维 Fourier 环面 $[-\pi,\pi]^2$ 上，取实偶非零光滑函数 $a$，支在
$$
|\theta_0-\pi/2|\le\pi/8\ \text{或}\,
|\theta_0+\pi/2|\le\pi/8,\qquad |\theta_1|\le\pi/8,
$$
且 Fourier 系数 $a_z$ 满足 $|a_z|\le C e^{-c|z|^{2/3}}$。这种函数可用半宽 $c_0 n^{-3/2}$ 的概率均匀区间无限卷积构造。半宽总和选得小于 $\pi/8$，Fourier 系数为各 $\operatorname{sinc}$ 的乘积。频率 $k$ 时前 $\lfloor(c_0|k|/2)^{2/3}\rfloor$ 项的模各不超过 $1/2$，因而卷积有光滑密度及所需衰减。两维作张量积再平移相加。

取
$$
h=\sum_{z\in\mathbb Z^2}a_z\, h_{(z,0),01}(\,\cdot+(d/2)e_2)
$$
其中 $h_{(z,0),01}$ 为[单个帐篷窗](axis.md#有限个面上的下界)。其空间变换为两个帐篷因子乘 $a(dp)$ 及常数，故只用 $|p|\ge D_*=\pi/(4d)$，且测试非零。$h$ 只有法向分量，所以 $\operatorname{curl}h\ne0$。记 $B=(1-\Delta)^{-1}\operatorname{curl}h$。由[调制窗的时间估计 (3)](radial.md#调制窗)，有
$$
\|e^{\gamma|s|} B\|_{H^1}+\|e^{\gamma|s|} B\|_4\le C,\qquad
\gamma=D_*/2\ge2(1+\mu).
$$
这里不再有低频余项。特别 $A$ 关于时间偶，且对 $\mu<\gamma'<2\gamma$，
$$
\int e^{\gamma'|s|}
\big(\|A(s,\cdot)\|_{L^1_y}+\|A(s,\cdot)\|_{L^2_y}\big)\,ds<\infty .
$$
所以 $r$ 在零附近连续，$r(0)>0$。

## 时间在对数尺度时的谱公式

记 $C_\ell(t,y)=\operatorname{Cov}(Y(h)^2,Y(\tau_{t,y}h)^2)$。由法向时间反射偶和中心对称，
$$
C_\ell(t,y)=\int e^{-(t-d)E+ip\cdot y}\,d\sigma_\ell(E,p),\qquad t\ge d .
$$
以下取 $t\in d\mathbb Z$ 在 $[\ell/(3\mu),2\ell/(3\mu)]$ 内，$y=dn$，$|n|_\infty\le\ell^2/1000$。存在 $0<q_0<\mu/4$ 和 $\eta>0$ 固定，使得
$$
\boxed{\quad
\frac{e^{\mu t}}{4e^2} C_\ell(t,dn)=
\int_{|p|\le q_0}
e^{-t(\omega(p)-\mu)+id n\cdot p}r(p)\,\frac{d^2p}{(2\pi)^2}
+O(e^{-\eta\ell}).
\quad} \tag{2}
$$

具体地，把两组窗各截到 $|z|_\infty\le\ell^2/1000$，所失的系数绝对和 $O(e^{-c\ell^{4/3}})$。对真实矩用次高斯界，对径向交换用 $L^2\to H^1$ 及 $L^4$ 嵌入，此误差乘任何 $e^{C\ell}$ 仍指数小。截后全组粗格直径小于 $\ell^2/100$。按[真实粗面展开](classical.md#对真实聚点的推论)和[两矢量配对估计](radial.md#交换项与两条矢量线)，有
$$
C_\ell(t,y)
=4e^2\langle A,(\mu^2-\Delta)^{-1}\tau_{t,y}A\rangle
+O\left((e^{-D_*t}+e^{-2\ell})^2+e^2 e^{-2\gamma t}
        +(1+\ell)^K e^{-3\ell}\right).
$$
各误差除 $4e^2 e^{-\mu t}$ 后指数小。再按[式 (6) 之前的平面 Fourier 分解](radial.md#交换项与两条矢量线)，在 $|p|\le q_0$ 内去掉传播时间的绝对值，$|p|>q_0$ 用 $e^{-\omega(q_0)t}$ 控制，$\omega(q_0)=\sqrt{\mu^2+q_0^2}<\gamma'$。时间偶性使留下的积分系数恰为 $r(p)$。上述误差用的是平移相位模为一，因此对所取全部 $n$ 一致。

## 检验色散关系

取 $t_0$ 为 $\ell/(2\mu)$ 最近的 $d$ 的整数倍，令
$$
dw_\ell(E,p)=\frac{e^{-t_0(E-\mu)+dE}}{4e^2}\,d\sigma_\ell(E,p),\qquad
d\lambda_\ell(p)=\mathbf1_{|p|\le q_0}
e^{-t_0(\omega(p)-\mu)}r(p)\,\frac{d^2p}{(2\pi)^2}.
$$
两者为正，质量均 $O(1)$。在 (2) 取 $t=t_0+kd$ 并乘 $e^{-kd\mu}$，得
$$
\int e^{-kd E}e^{id n\cdot p}\,dw_\ell
=\int e^{-kd\omega(p)}e^{id n\cdot p}\,d\lambda_\ell(p)
+O(e^{-\eta\ell}),\quad k=0,1,2 .
\tag{3}
$$
此外在 (2) 取 $t=t_0-b$，$b$ 为 $\ell/(12\mu)$ 最近的 $d$ 的整数倍，得 $\int e^{b(E-\mu)}dw_\ell\le C$。于是 $w_\ell(E>2\mu)\le C e^{-c_1\ell}$。

为处理式 (3) 的有限频率，以下用导数满足 $|\partial^\alpha f|\le C^{|\alpha|+1}(|\alpha|!)^{3/2}$ 的紧支 Gevrey 测试。上面的卷积密度满足此界，由 Fourier 系数逐阶求和即得。用它卷积稍大盒或球的指标可得所需截断，能在指定紧集取一而支于指定开邻域内。该类对有限乘积封闭，紧支上还可乘实解析函数。反向用单坐标分部积分 $k$ 次并选 $k$ 为 $|n|_\infty^{2/3}$ 的充分小固定倍数，周期 Fourier 系数仍有 $C e^{-c|n|^{2/3}}$ 界。因此任意这类固定的周期函数乘入 (3)，舍掉 $|n|_\infty>\ell^2/1000$ 的代价至多 $C e^{-c\ell^{4/3}}$，余下误差总计 $O(e^{-\eta\ell})$。

取周期函数 $G(dp)$，在 $|p|\le2\mu$ 上等于 $e^{-d\omega(p)}$，以此类截断在 $|p|\ge3\mu$ 到基本域边界为零。因 $3d\mu<\pi$，可以这样取。将 (3) 分别乘入 $G^2,-2G,1$ 并相加，右边主项为零，得到
$$
\int (e^{-dE}-G(dp))^2\,dw_\ell\le C e^{-\eta\ell}.
$$
在 $E\le2\mu$ 上，联合谱锥使 $|p|\le2\mu$，故没有倒格混叠。指数函数在所需有界区间内有 Lipschitz 逆。结合高能尾，存在 $c_2>0$ 使
$$
w_\ell(\mathcal D_\ell^{\,c})\le C e^{-c_2\ell},\qquad
\mathcal D_\ell=\{ E\le2\mu,\ |E-\omega(p)|\le e^{-c_2\ell}\}.
\tag{4}
$$

## 撤掉时间衰减

取 $0<\delta<\mu/2$ 足够小使 $\delta t_0\le\min(\eta,c_2)\ell/8$。取 $p_1<q_0$ 使 $|p|\le p_1$ 时 $r(p)>0$ 且 $\omega(p)<\mu+\delta/2$。在 $E\le\mu+\delta$ 上从 $w_\ell$ 恢复 $\sigma_\ell/(4e^2)$ 只付至多 $e^{\delta t_0}$，所以 (4) 已给 (1) 第二行，缩小常数 $c$ 即可。

任取支在 $|p|<p_1$ 的上述 Gevrey 测试 $\varphi$。在 $\mathcal D_\ell$ 上，$E\le\mu+\delta$ 对测试支撑中的谱点自动成立，且去掉时间衰减的因子 $e^{t_0(E-\mu)-dE}$ 可换成
$e^{t_0(\omega(p)-\mu)-d\omega(p)}$，误差至多 $C(1+\ell)e^{\delta t_0-c_2\ell}$。把
$$
g_\ell(dp)=\varphi(p)e^{t_0(\omega(p)-\mu)-d\omega(p)}
$$
在基本域内作周期延拓。其上确界至多 $C_\varphi e^{\delta t_0}$。在 $\mathcal D_\ell$ 外的倒格像和低能其余谱点均由 (4) 吸收。故
$$
\frac1{4e^2}\int_{E\le\mu+\delta}\varphi(p)d\sigma_\ell
=\int g_\ell(dp)\,dw_\ell+O_\varphi(e^{-c_3\ell}).
$$

将 $g_\ell$ 用于 (3) 的 $k=0$。其 Fourier 系数的绝对和至多 $C_\varphi (1+\ell)^4 e^{\delta t_0}$，四次分部积分即可。为控制截尾，在固定复邻域用 $\omega$ 的解析性，指数因子模至多 $e^{C\ell}$。Cauchy 估计乘上 $\varphi$ 的导数界后，所得 Fourier 系数至多 $C_\varphi e^{C\ell-c_\varphi|n|^{2/3}}$。故所弃尾仍为 $O_\varphi(e^{-c'\ell^{4/3}})$，所留误差指数小。由此得到
$$
\frac1{4e^2}\int_{E\le\mu+\delta}\varphi(p)d\sigma_\ell
=\int\varphi(p)e^{-d\omega(p)}r(p)\,\frac{d^2p}{(2\pi)^2}
+O_\varphi(e^{-c_4\ell}).
\tag{5}
$$
取这种非负测试在小闭球上为一，给相应谱质量的一致上界。用卷积近似延拓到开球内连续紧支测试，再取任意固定 $0<p_*<p_1$，边界圆在右侧为零测。以 (4) 撤换能量变量，得 (1) 第一行。最后在该有界窗口中，$|E-\omega(p)|$ 指数小使 $|\sqrt{E^2-|p|^2}-\mu|$ 同样指数小，因为 $\mu>0$。这证明谱距离的加强。

若将 $Y$ 换回单位流 $J$，$v_\ell$ 多乘 $c_e^2$，实际谱权多乘 $c_e^4$。尺度 $4e^2$ 在 (1) 中用于读取该窗的首项，不改变单位电荷。
