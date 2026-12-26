# 两次磁通插入可见径向质量尺度

**研究推导，待复核。** 取[真实聚点的粗面展开](classical.md#对真实聚点的推论)中同一 GG 反项和连续聚点，写 $Y=J/c_e$，$\mu=\sqrt{8\kappa}>0$。固定 $\kappa$，把 $d$ 的允许上界再缩到 $\pi/(16(1+\mu))$，随后取 $\ell$ 充分大。记[曲率生成的反射空间](../diagonal/spectrum.md#实时间流)的哈密顿量与两维空间动量为 $H,\mathbf P$。以下给的是二流态，不引入未经构造的连续标量模长算符。

## 结论

在中心化二次磁通多项式的闭线性张成中，存在归一向量 $\xi_\ell$，满足
$$
\boxed{\quad
\|(H-\mu)\xi_\ell\|\le C\frac{\log\ell}{\ell},\qquad
\||\mathbf P|\xi_\ell\|^2\le C\frac{\log\ell}{\ell}.
\quad} \tag{1}
$$
常数对所有可容许聚点一致。联合谱锥 $|\mathbf P|\le H$ 使得
$$
\operatorname{dist}\left(\mu,\operatorname{spec}_{2}
  \sqrt{H^2-|\mathbf P|^2}\right)\le C\frac{\log\ell}{\ell}
$$
其中谱取上述两流子空间，闭包按正时间平移与空间平移保持，故约化其联合谱。特别是全反射空间的真空隙上极限至多 $\min(1,\sqrt{8\kappa})$，另一个上界用[单流弱耦合极限](weak.md#二次响应与可见质量)。本页没有证明质量原子、稳定单粒子、旋转自旋为零或实际谱底等于 $\mu$。也没有要求 $\mu<2$。

## 调制窗

令 $z\in\mathbb Z^2$，把[粗面窗](axis.md#有限个面上的下界)的时间区间平移为 $[-d/2,d/2]$，取法向 $e_2$，
$$
h_\ell=\sum_{|z|_\infty\le \ell^2/1000}
\ell^{-1}e^{-|z|^2/(2\ell^2)}
\cos(\pi z_0/2)\, h_{(z,0),01}(\,\cdot+(d/2)e_2).
$$
系数绝对和 $O(\ell)$，$h_\ell=e_2 u_\ell(y)\mathbf1_{[-d/2,d/2]}(s)$，$y\in\mathbb R^2$ 为平面变量，$s$ 为时间。令
$$
p_*=\pi/(2d),\qquad D_*=\pi/(4d)\ge4(1+\mu).
$$
有
$$
\|u_\ell\|_2\le C,\qquad
\|\widehat u_\ell\,\mathbf1_{\{|q|<D_*\}}\|_2\le C e^{-c\ell^2},\qquad
\int_{|q-(p_*,0)|\le 1/(d\ell)}
|\widehat u_\ell(q)|^2\,dq\ge c .
\tag{2}
$$
第一式用帐篷有限重叠与系数平方和。后两式先去掉截断，所改 $L^2$ 范数至多 $C e^{-c\ell^2}$。由 Poisson 求和，变换等于固定帐篷因子乘以两个高斯梳之和，
$$
C_d\ell\sum_{\pm}\sum_{m\in\mathbb Z^2}
\exp[-\ell^2|d q\pm(\pi/2,0)-2\pi m|^2/2].
$$
帐篷因子在所取中心非零，低频盘到所有中心有固定间隔。这证明 (2)。

写 $B=(1-\Delta)^{-1}\operatorname{curl}h_\ell$，$A=|B|^2$，$G_\mu=(\mu^2-\Delta)^{-1}$。把 $B$ 按平面 Fourier 频率 $|q|\ge D_*$ 或 $|q|<D_*$ 分为 $B_>,B_<$。由 (2) 和 $H^1$ 到 $L^4$ 的嵌入，
$$
\|B_<\|_{H^1}+\|B_<\|_4\le C e^{-c\ell^2},\qquad
\|e^{\gamma|s|} B_>\|_{H^1}+\|e^{\gamma|s|} B_>\|_4\le C,\quad
\gamma=D_*/2 .
\tag{3}
$$
第二式在每个 $q$ 上只需估计
$$
\frac{i(q,0)\times e_2}{2E_q}\widehat u_\ell(q)
\int_{-d/2}^{d/2}e^{-E_q|s-v|}\,dv,\qquad E_q=\sqrt{1+|q|^2}.
$$
乘时间权后把 $E_q$ 改为 $E_q-\gamma\ge E_q/2$ 并付常数。求一阶导至多再乘 $C E_q$，时间卷积核的 $L^1$ 范数给回该因子。由 (2) 最后一式及有界时间频率上的指标变换，另有 $\|B\|_2^2\ge c$。

## 交换项与两条矢量线

令 $\tau_{t,y}$ 为向未来平移 $t$ 与平面平移 $y$，记
$$
I(t,y)=\langle A,G_\mu\tau_{t,y}A\rangle,\qquad
K(t,y)=\langle B\cdot\tau_{t,y} B,G_\mu(B\cdot\tau_{t,y}B)\rangle .
$$
取 $t$ 在
$$
\ell/(3\mu)\le t\le 2\ell/(3\mu).
\tag{4}
$$
则有
$$
\begin{aligned}
c\ell^{-3} e^{-\mu t}&\le I(t,0)\le C e^{-\mu t},\\
0\le K(t,y)&\le C(e^{-2\gamma t}+e^{-c\ell^2}),\\
|Q_{\rm P}(h_\ell,\tau_{t,y}h_\ell)|&\le C(e^{-D_*t}+e^{-c\ell^2}).
\end{aligned} \tag{5}
$$
先证 $I$ 的下界。$A$ 的质量有固定正下界。其中固定比例在 $|s|\le C$、$|y|\le C\ell$ 内，时间尾用 (3)，空间尾可把 $h_\ell$ 截在半径 $C\ell/2$，所失 $L^2$ 先取 $C$ 大时任意小，再用旋度 Green 核的可积指数尾。将所留盒按单位立方体分成 $O(\ell^2)$ 块，块质量为 $a_i$。仅保留同块与其平移之间的配对，核 $e^{-\mu|x|}/(4\pi |x|)$ 至少 $c(1+t)^{-1}e^{-\mu t}$，且 $\sum a_i^2\ge c/\ell^2$。得到下界。

上界与后续估计中，可将 $A$ 改为 $A_>=|B_>|^2$，由 (3) 及标量算子的 $L^2$ 有界性所失为 $O(e^{-c\ell^2})$。任取 $\mu<\gamma'<2\gamma$，有
$\int e^{\gamma'|s|}\|A_>(s,\cdot)\|_{L^2_y}\,ds\le C$。$G_\mu$ 在相隔 $s$ 的平面间的算子范数至多 $e^{-\mu|s|}/(2\mu)$，故得 $I$ 上界。$K$ 用 $|s|+|s-t|\ge t$ 和 (3) 估计两因子乘积的 $L^2$ 范数。最后，法向 Proca 协方差的时间反演是 $|q|^2 e^{-E_q |s|}/(2E_q)$。对两个宽 $d$ 的时间窗积分，高频部分至多 $C e^{-D_* t}$，低频用 (2)。以上各上界均不依赖平面平移。

还需要 $y=de_j$，$j=0,1$ 时的比较
$$
|I(t,y)-I(t,0)|\le C(\log\ell)/\ell\ I(t,0).
\tag{6}
$$
在 $A_>$ 的公式中用空间 Fourier 变量 $q$。$A_>$ 在时间上偶，令 $m_q=\sqrt{\mu^2+|q|^2}$。固定 $q_0>0$ 足够小使 $m_{q_0}<\gamma'$。在 $|q|>q_0$，用上面的算子界改为 $e^{-m_{q_0}|s|}/(2\mu)$，贡献为 $O(e^{-m_{q_0}t})$。在剩余频率，把核内
$e^{-m_q|t+s'-s|}$ 换成 $e^{-m_q(t+s'-s)}$，只在 $s-s'>t$ 有误差。此处
$$
e^{m_q(s-s'-t)}
\le e^{-\gamma' t}e^{\gamma'(|s|+|s'|)}.
$$
由上述时间积分界与平面 Plancherel，误差至多 $C e^{-\gamma't}$。因此除指数小误差外 $I(t,y)$ 是 $e^{iq\cdot y}$ 对正偶密度
$$
\frac{e^{-m_q t}}{2 m_q}
\left|\int e^{m_q s}\widehat A_>(s,q)\,ds\right|^2\,
\mathbf1_{\{|q|\le q_0\}}\frac{d^2q}{(2\pi)^2}
$$
的积分。去掉 $e^{-m_qt}$ 后总量有界。对 $|q|\ge C_0\sqrt{(\log\ell)/\ell}$ 用 $m_q\ge\mu+c|q|^2$，取 $C_0$ 充分大即可把尾压到 $O(\ell^{-6}e^{-\mu t})$。其余用 $1-\cos(q\cdot y)\le |q|^2|y|^2/2$，与 (5) 下界合并即得 (6)。

## 真实反射内积

取
$$
C_\ell(t,y)=\operatorname{Cov}
\big(Y(h_\ell)^2,Y(\tau_{t,y}h_\ell)^2\big).
$$
当 $t$ 为 $d$ 的整数倍且在 (4) 内，$y=0,de_0,de_1$，各组窗的粗格直径小于 $\ell^2/100$。由[粗面展开 (5)](classical.md#对真实聚点的推论)的极化及系数绝对和，
$$
C_\ell(t,y)
=2\big[Q_{\rm P}(h_\ell,\tau_{t,y}h_\ell)+O(\ell^2e^{-2\ell})\big]^2
+e^2\big[4 I(t,y)+8 K(t,y)\big]
+O((1+\ell)^K e^{-3\ell}) .
\tag{7}
$$
$K$ 作误差指数时表示某个固定有限数，$e^2=e^{-2\ell}/d$ 为电荷平方。三个配对中按两组原样配对的一个给 $4 I$，跨组的两个给 $8 K$。式 (4) 和 $D_*\ge4(1+\mu)$ 保证
$$
2D_* t-2\ell-\mu t\ge \ell/3,\qquad
3\ell-2\ell-\mu t\ge\ell/3,\qquad
(2\gamma-\mu)t\ge\ell .
$$
所以 (7) 中 $4e^2 I$ 之外的项，与 $e^2 I(t,0)$ 相比均指数小。特别有
$$
c\ell^{-3} e^{-2\ell-\mu t}
\le C_\ell(t,0)\le C e^{-2\ell-\mu t},\qquad
\frac{C_\ell(t,de_j)}{C_\ell(t,0)}=1+O\big((\log\ell)/\ell\big).
\tag{8}
$$

## 谱集中

令 $v_\ell$ 为中心化 $Y(h_\ell)^2$ 向未来移 $d/2$ 后的反射向量。端点可由内部 $L^2$ 测试逼近。法向磁通在时间镜面为偶，窗在中心处对称，故对 $t\ge d$ 有
$$
C_\ell(t,y)=\langle v_\ell,e^{-(t-d)H}e^{i\mathbf P\cdot y}v_\ell\rangle .
$$
令 $t_0,b$ 分别为 $\ell/(2\mu),\ell/(12\mu)$ 最近的 $d$ 的整数倍。取
$$
\xi_\ell=C_\ell(t_0,0)^{-1/2}e^{-(t_0-d)H/2}v_\ell .
$$
由 (8) 对 $t_0\pm b$ 与 $t_0$ 取比，能量谱概率 $\nu_\ell$ 满足
$$
\int e^{b|E-\mu|}\,d\nu_\ell(E)\le C\ell^3 .
$$
用 Markov 后从 $C_1 (\log\ell)/\ell$ 起作尾积分即得 (1) 的能量界。由 (8)，空间动量上每个 $1-\cos(dP_j)$ 的期望为 $O((\log\ell)/\ell)$。在 $H\le2\mu$ 上，谱锥使 $d|P_j|<\pi$，故控制 $P_j^2$。$H>2\mu$ 的部分由能量指数矩及 $|\mathbf P|\le H$ 给指数小贡献。此谱锥用[反射空间中的实时间重构](../diagonal/spectrum.md#实时间流)。得到 (1)。

最后 $H-\sqrt{H^2-|\mathbf P|^2}\le |\mathbf P|^2/H$ 在正能量谱上成立。$H\ge\mu/2$ 部分用 (1)，更低能量用上面的指数矩，故不变质量到 $\mu$ 的绝对差在 $\xi_\ell$ 上均值为 $O((\log\ell)/\ell)$。这给所称谱距离。构造中的相反大横动量只用于降低非相互作用配对的贡献，极限见证本身总动量趋零。
