# 固定粗格距的弱耦合极限是质量一的 Proca 场强

**研究推导，待复核。** 坚持[共同反项](family.md)的选择，并取满足[粗面比较](coarse.md#末层的输入)的窗口。固定 $\kappa>0$、充分小的 $d=\delta_0>0$，对每个充分大的 $\ell$，先取允许的热力学层族及其任一连续聚点，再令 $\ell\to\infty$。记 $e=e^{-\ell}/\sqrt d$、$c_e=e/(2\pi)$。

**结论。** 对上述任意选择，$Y_\ell=J_\ell/c_e$ 在所有有限组 $L^2$ 向量测试上的联合律及各阶矩收敛到中心实高斯场 $Y_{\rm P}$，其协方差为

$$
\boxed{\quad
Q_{\rm P}(h,h)=
\int_{\mathbb R^3}\widehat h(p)^*
\frac{|p|^2 I-pp^\mathsf T}{1+|p|^2}
\widehat h(p)\,\frac{d^3p}{(2\pi)^3}.
\quad} \tag{1}
$$

这是质量一的自由 Proca 场强的 Hodge 对偶，包含源约定下的全部接触项。单位磁通流 $J_\ell$ 本身在这些固定测试上趋于零。除以 $c_e$ 是读取弱耦合首项的步骤，不能用来重定单位电荷。在每个固定的充分大 $\ell$，真曲率的[分离截断四点](slice.md#固定有限套分离四点测试)仍有非零见证。

## 参考高斯场的连续极限

先看[末层 Hessian 的恒等式](hessian.md#末层-hessian-的磁通部分)右边。在固定 $N$ 的细环面，记细格距 $\epsilon=d5^{-N}$、边长 $n=M5^N$。对细格高斯键场 $B$，$*D_f B$ 的协方差是

$$
* D_f(D_f^*D_f+\epsilon^2 I)^{-1}D_f^* *^{-1}.
$$

键与面都按自身中心作 Fourier 变换。在无量纲格动量 $q$ 上，梯度的符号为 $2i\sin(q_j/2)$，故 $*D_f$ 的符号为 $i\tilde q\times$，$\tilde q_j=2\sin(q_j/2)$。协方差乘子为

$$
\frac{|\tilde q|^2I-\tilde q\tilde q^\mathsf T}{\epsilon^2+|\tilde q|^2}.
$$

该式作为矩阵介于 $0$ 和 $I$。先令 $M\to\infty$，对有限支系数由环面 Fourier 和得到第一 Brillouin 区的积分。再置 $q=\epsilon p$。对紧支有界、分段连续且平方 Riemann 可积的 $h$，第 $i$ 分量的采样变换为

$$
H_i^\epsilon(p)=\epsilon^3\sum_{x\in\mathbb Z^3}
h_i(\epsilon(x+\xi_i))\exp[-ip\cdot\epsilon(x+\xi_i)],
\qquad
\xi_i=\tfrac12\sum_{k\ne i}e_k .
$$

把它在 $[-\pi/\epsilon,\pi/\epsilon]^3$ 外延为零。$\epsilon^{3/2}$ 倍采样和的方差正是将 $H^\epsilon$ 代入上述乘子后以 $d^3p/(2\pi)^3$ 积分。$H^\epsilon\to\widehat h$ 于 $L^2$，因为每个紧动量集上的 Riemann 和收敛给弱收敛，Parseval 与平方 Riemann 和给范数收敛。乘子一致有界且逐点趋于 (1) 中的矩阵，故方差收敛到 (1)。

对[粗格面测试](axis.md#有限个面上的下界) $h_v$，$5^{-N/2}\mathcal Q_N$ 的实际系数与上述面心采样相差 $o(1)$ 于 $\ell^2$。参考高斯的收缩界使此误差在方差极限中消失。因此对每个固定的有限粗格线性组合，高斯参考律沿原极限次序趋于 $Y_{\rm P}(h_v)$。

## 粗格样本

在[比较式 (1)](coarse.md#陈述)中取余弦与正弦。由[式 (1) 的联合高斯恒等式](hessian.md)已知高斯侧粗格平移不变。真实读数 $X$ 的面心误差由[统一高斯支配](source.md#极限和全阶界)控制。于是对每个固定 $v$，

$$
\left|\mathbb E\exp(iY_\ell(h_v))
-\exp\left[-\tfrac12 Q_{\rm P}(h_v,h_v)\right]\right|
\le C_v e^{-c\ell}. \tag{2}
$$

取任意有限个采样窗的线性组合，(2) 给其联合律收敛。$Y_\ell$ 的次高斯常数由[源界](source.md#极限和全阶界)取成与 $\ell$ 无关的常数，故同一组样本各阶矩均收敛。这里没有先让 $d$ 趋于零。

## 从样本到所有测试

$Y_\ell$ 在一组可数 $L^2$ 稠密测试上的字符值可抽取共同收敛子列。方差上界 $\|h\|_2^2$ 使收敛延至全部 $L^2$，由特征泛函正定性和 Schwartz 连续性得到随机分布聚点 $Y$。全部固定阶矩收敛，坐标反射正性、轴向量变换及全平移不变性保留。它与 $Y_{\rm P}$ 在 (2) 的全部粗样本上同律。

核对参考场的反射。在时间 2 下写 $p=(q,\omega)$、$E_q=(1+|q|^2)^{1/2}$。对正时间窗，反射协方差中局部恒等核没有贡献。对其余部分作时间 Fourier 反演，使用轴向量反射 $\operatorname{diag}(-1,-1,1)$，得因子 $e^{-E_q(t+s)}/(2E_q)$ 乘矩阵

$$
\begin{pmatrix}
I_2+qq^\mathsf T & i E_q q\\
-i E_q q^\mathsf T & |q|^2
\end{pmatrix}
$$

或其复共轭，依两槽的 Fourier 顺序而定。左上角正定，其 Schur 补为零。因此线性反射矩阵半正定。高斯字符反射矩阵去掉正的单槽因子后为线性反射矩阵的逐项指数，由 Schur 乘积定理仍半正定。其它坐标同理。

[采样定理](sampling.md)的每个方向上，法向轮廓是 $[0,d)$ 指标，切向轮廓是长度 $2d$ 的帐篷，常数符号和 $d^{-3/2}$ 可吸收。三方向均满足共同正集条件，故 $Y$ 与 $Y_{\rm P}$ 在所有测试上同律。每个子列都可如此再抽取，证明全弱耦合结论。对一般测试，此步给收敛，没有将 (2) 的误差率推广到任意形状的测试。

## 二次响应与可见质量

令 $\Sigma_\ell$ 为未除 $c_e$ 的磁通流的协方差乘子，$\chi_\ell$ 为[低动量二次系数](momentum.md#实解析性与低动量展开)。则

$$
\frac{\Sigma_\ell(p)}{c_e^2}\longrightarrow
\frac{|p|^2 I-pp^\mathsf T}{1+|p|^2}
\quad\text{于 }C^\infty_{\rm loc}(\mathbb R^3),\qquad
\frac{\chi_\ell}{c_e^2}\longrightarrow1 .
$$

事实上 $m/d>0$ 在选 $\ell$ 之前已经固定。[协方差分块解析界](momentum.md#实解析性与低动量展开)给所有导数在紧集上一致有界，任意局部光滑聚点由 (1) 唯一确定。这里的 $C^\infty_{\rm loc}$ 结论针对动量变量。

对[实帐篷窗](slice.md#谱与质量) $\psi$，写 $M_\psi(\ell)$ 为法向切片的最慢谱率。则
$$
m/d\le M_J(\ell)\le M_\psi(\ell),\qquad
\limsup_{\ell\to\infty} M_\psi(\ell)\le1 .
$$

切片的配对沿弱耦合序列收敛，只需在[投影积分](slice.md#切片的构造)中先以时间光滑化统一逼近，$Y_\ell$ 的方差系数上界为一。极限的时间协方差为

$$
\int_{\mathbb R^2}|\widehat\psi(q)|^2\frac{|q|^2}{2E_q}e^{-E_q|t|}\,\frac{d^2q}{(2\pi)^2}.
$$

因 $\widehat\psi(0)\ne0$，谱支撑下端为 $1$。若某子列 $M_\psi(\ell)\ge1+\delta$，则归一化切片协方差在该列被共同常数乘 $e^{-(1+\delta)|t|}$ 控制，与此极限冲突。该论证不排除较低能量处有趋零的谱质量，因而没有证明实际谱隙收敛到一。
