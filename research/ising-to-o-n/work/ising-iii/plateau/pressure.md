# 球面高斯报告的共形和规则

本节假定完整磁场律的共形性、二点归一和[信息估计](information.md)式 (1) 的实磁矩界，无碰撞测度且 $0<\Delta<3/4$。不需应力、不需后验屏蔽。把磁场置于单位圆球面 $S^3\subset\mathbb R^4$，通过立体投影换元取其初级标量权 $\Delta$。球面体积测度记 $dV$，总量 $V$，弦距离是 $\sqrt{2-2x\cdot y}$。记
$$
\kappa=3-2\Delta,\qquad p=\frac{2\Delta}{3-2\Delta}\in(0,1).
$$
对正的有界精度函数 $\lambda$ 取 $Y_\lambda=\sqrt\lambda\,\Phi+W$，其中 $W$ 为球面体积白噪声。记 $m_\lambda,C_\lambda$ 为给定全部 $Y_\lambda$ 后的磁场均值和条件协方差核，定义
$$
\mathscr P(\lambda)=D(\mathcal L(Y_\lambda)\Vert\Gamma),\qquad
F_\lambda(x)=\mathbb E |m_\lambda(x)|^2,\qquad
K_\lambda(x,y)=\mathbb E\|C_\lambda(x,y)\|_{\rm HS}^2.
$$
最后的范数只对有限颜色指标求平方和。常精度 $T$ 时，旋转不变性使 $F_T(x)=F(T)$ 为常数。

**结论。** 对每个 $T>0$ 和几乎所有 $x$，
$$
\boxed{\quad
\begin{aligned}
\int K_T(x,y)\,dV_y &= F'(T),\\
\int y\, K_T(x,y)\,dV_y &= p\,\frac{F(T)}{T}\,x,\\
\frac{d}{dT}\big(T^{-p}F(T)\big)
 &= T^{-p}\int (1-x\cdot y)K_T(x,y)\,dV_y\ge0.
\end{aligned}\quad}
\tag{1}
$$
即零次和一次球谐的响应分别由精度导数与磁维数精确给出。$T^{-p}F(T)$ 递增且有正有限极限 $L$，从而
$$
\int_T^\infty t^{-p}\int(1-x\cdot y)K_t(x,y)\,dV_y\,dt
=L-T^{-p}F(T)\longrightarrow0 .
\tag{2}
$$
无条件球谐平均可替代式中的固定 $x$ 以避免代表选择。这里的权 $(1-x\cdot y)$ 是弦距离平方的一半。远距后验平方协方差的这一积分收敛不自动给出真实端点条件总变差。

## 有限精度的光滑性

球面磁矩在局部图上有与欧氏空间相同的最近邻幂界。若输入只在一个平坦图内给定，可用[同步运动的实预测](../../ward/motion.md#实轴条件预测)在球面的统一小球和球面比例先验界上逐点换读。更一般时，可直接假定球面界。由有限个坐标片、固定尺度网格剖分及相邻格体积可比，[逐格积分](information.md#精确阶数的磁矩平方和)给
$$
\|S_n\|_2^2\le C^n (n!)^{p_*},\qquad p_*=\frac{2\Delta}{3}<1 .
\tag{3}
$$
例如可将包围 $S^3$ 的四维立方体的八个三维面按原点射线投影到球面，每个面作近似 $n^{1/3}$ 等分。投影在每面和相邻面上给统一的几何比较，最近邻图与占位阶乘的论证不变。

令 $\Gamma$ 是高斯参照。报告密度 $P_\lambda$ 及条件矩的未归一分子 $N_{j,\lambda}$ 有 Wiener 展开
$$
N_{j,\lambda}(x_1,\ldots,x_j)=
\sum_{n\ge0}\frac1{n!}
 I_n\left(S_{n+j}(x_1,\ldots,x_j,\cdot)
               \prod_{i=1}^n\sqrt{\lambda(\cdot_i)}\right),
\qquad P_\lambda=N_{0,\lambda},\quad j=0,1,2 .
\tag{4}
$$
各附加 $x$ 槽均带磁色，积分 $I_n$ 用空间与颜色的直和 Hilbert 空间。逐坐标高斯指数测试及 (3) 识别出各项。由 $p_*<1$，在 $\|\lambda\|_\infty\le M$ 时，这些函数在 $L^q(\Gamma;L^2(dV^j))$ 中一致有界，对每个有限 $q\ge2$ 成立。确实，第 $n$ 项的平方范数至多为 $M^n C^{n+j}((n+j)!)^{p_*}/n!$，高斯超收缩仅再付 $(q-1)^n$。空间 $L^2$ 值版本由 Minkowski 得到。对 $P_\lambda$ 求任意固定次数高斯方向梯度，在相应 Hilbert 张量范数中也成立，只多 $n$ 的固定次幂。投影到任意有限报告坐标，或让投影递增到全部报告，都有相同的上界及相应强收敛。

**逆密度矩。** 设 $P$ 为任意有限投影密度。它是正指数仿射函数的混合，故 $\log P$ 为凸函数。$\mathbb E_\Gamma P=1$ 和二阶矩上界给 $\Gamma(P\ge1/2)\ge c_M>0$。由梯度的二阶矩上界，取大的固定常数 $D_M$，集合
$$
E=\{P\ge1/2,\ |\nabla P|\le D_M\}
$$
仍有概率至少 $c_M/2$。从该集合中每点取 $\log P$ 的支撑超平面，得
$$
\log P(y)\ge-\log 2-2D_M\operatorname{dist}(y,E).
$$
高斯距离集中给任意固定 $q<\infty$ 的 $\mathbb E_\Gamma P^{-q}$ 上界，与投影维数无关。极限密度也有此界，因而 (4) 的比值
$$
m_\lambda=N_{1,\lambda}/P_\lambda,\qquad
C_\lambda=N_{2,\lambda}/P_\lambda-m_\lambda\otimes m_\lambda
$$
可在任意固定有限矩中取极限，同样保留空间 $L^2$ 范数。$\lambda$ 在有界正区间中依 $L^\infty$ 变化时，(4) 及其固定阶精度导数同样强连续。用逆密度矩和差商即可对比值和熵求导，不必逐数据点指定变动参数的零测集。

## 精度响应

对有界扰动 $b$，实际导数为
$$
\partial_b\mathscr P(\lambda)=\tfrac12\int b(x)F_\lambda(x)\,dV_x,\qquad
\partial_b F_\lambda(x)=\int b(y)K_\lambda(x,y)\,dV_y .
\tag{5}
$$
第二式可在 $L^1(dV_x)$ 中解释。先取有限分区上的正简单精度、同一分区的非负简单方向，加上精度 $s b$ 的独立报告即相当于精度 $\lambda+s b$。在各分区内投影到有限坐标，按[创新方程](information.md#熵与条件协方差)对熵及后验均值的平方范数求导。对后者先按每片的正交坐标求和，这给出与任意同分区简单测试的积分公式。积分过 $s$ 后，用 (4) 的二阶矩和逆密度矩界让坐标穷尽。简单精度及测试一致逼近任意有界精度和方向，差值与一般符号的情形由线性性得到。最后由连续性恢复 (5)。

特别地，$F'(T)=\int K_T(x,y)dV_y$，$\mathscr P(T)'=VF(T)/2$。由 (3) 与式 (4) 的平方范数求和，
$\mathscr P(T)\le C(1+T)^{3/(3-2\Delta)}$。用 $F'(T)\ge0$，在 $[T,2T]$ 上积分得 $F(T)\le C T^p$，$T\ge1$。非零磁二点核与任意非零精度报告有非零线性相关，故 $F(T)>0$。

## 共形精度轨道

设 $g$ 为球面 Möbius 变换，长度因子 $\Omega_g$。按空间位置写
$$
\Phi^g(x)=\Omega_g(x)^\Delta\Phi(gx),\qquad
W^g(x)=\Omega_g(x)^{3/2}W(gx).
$$
联合律不变，搬运整个报告是数据上的可逆等距变换。于是
$$
\lambda^g(x)=\Omega_g(x)^\kappa\lambda(gx),\quad
\mathscr P(\lambda^g)=\mathscr P(\lambda),\quad
F_{\lambda^g}(x)=\Omega_g(x)^{2\Delta} F_\lambda(gx).
\tag{6}
$$
取 $\lambda=T$。单位球面一次球谐 $a\cdot x$ 的球面 Hessian 为 $-(a\cdot x)$ 乘度量，故取 $-\nabla_{S^3}(a\cdot x)$ 的流可得 $\partial_s\log\Omega_{g_s}|_0=a\cdot x$。对 (6) 微分并用 (5)，
$$
\kappa T\int K_T(x,y)\, a\cdot y\,dV_y=2\Delta F(T)\,a\cdot x.
$$
这给出 (1) 第二式，取与 $x$ 的内积再和第一式相减，得其余结论。

## 后果和限度

对分离的两块 $A,B$，由 (2) 得
$$
\int_T^{2T}\int_{A\times B}K_t(x,y)\,dV_xdV_y\,dt=o(T^p).
$$
这比仅用总平方和的 $O(T^p)$ 强。更一般地，设 $\epsilon_T=F'(T)-p F(T)/T$，则球面任意 Lipschitz 函数 $b$ 满足
$$
0\le F'(T)\|b\|_2^2-\langle b,K_T b\rangle
=\tfrac12\iint K_T(x,y)(b(x)-b(y))^2\,dV_xdV_y
\le C V\|\nabla b\|_\infty^2\,\epsilon_T .
$$
因此沿某列 $T\to\infty$，$K_T/F'(T)$ 的作用在每个固定光滑测试上按二次型趋于恒等。事实上 $\int_1^\infty T^{1-p}\epsilon_T\,d\log T<\infty$，而 $T^{1-p}F'(T)\ge pF(T)T^{-p}$ 有正下界。

它仍只控制磁场坐标的平方协方差。转成所有真实端点的条件总变差，或转成对非共形速度的 Fisher 导数，需要额外论证。

## 任意精度形状的局域主项

令 $f$ 为球面上任意有界非负可测函数。以下结论包括带有开空隙的形状及分片常精度。
$$
\lim_{T\to\infty}\frac{\mathscr P(T f)}{T^{1+p}}
=\frac{L}{2(1+p)}\int f^{1+p}\,dV .
\tag{7}
$$

先注意 $b\ge0$ 时 (5) 给 $F_\lambda$ 随精度逐点单调。对于含零的精度形状，取小正底后由 (4) 的强收敛通过极限。常精度界因而给
$$
|\mathscr P(T f)-\mathscr P(T g)|
\le C_M T^{1+p}\|f-g\|_{L^1(dV)}
\qquad(0\le f,g\le M,\ T\ge1).
\tag{8}
$$

先设 $f$ 连续且有正下界。给定点 $x$ 和小数 $\delta>0$，取一个在 $x$ 取最大值的 Möbius 长度因子 $\Omega$。$a\Omega^\kappa$ 可选得在 $x$ 取值 $f(x)-\delta$，同时在全空间都不超过 $f$。确实，以 $x$ 为立体坐标原点取大倍数 $b$ 的伸缩，长度因子除以其最大值后为 $(1+|z|^2)/(1+b^2|z|^2)$，在任何原点邻域外一致趋零。由单调性及 (6)，
$$
\liminf_{T\to\infty} T^{-p} F_{Tf}(x)\ge L f(x)^p .
\tag{9}
$$
为处理几乎处处的版本，可对每个 $\delta$ 取有限个峰，使每点处至少有一峰的值达到 $f-2\delta$，再取 $\delta$ 的可数序列。对任意趋于无穷的精度列同时应用即可。对 $s$ 从零至 $T$ 积分并用 Fatou，得到 (7) 的下极限不等式。由 (8) 与有界连续正函数的 $L^1$ 逼近，这一下界延至所有有界非负 $f$。

现取一个有限分割 $E_1,\ldots,E_k$。以均匀精度 $T$ 观测各片，因参照白噪声按各片独立，
$$
\mathscr P(T)-\sum_j\mathscr P(T\mathbf1_{E_j})
=D\left(\mathcal L(Y_T)\,\middle\Vert\,
    \bigotimes_j\mathcal L(Y_T|_{E_j})\right)\ge0 .
\tag{10}
$$
这是相对熵的链式分解。常精度 (7) 已由 (1) 积分得出。各片下极限相加恰为常精度的全空间极限，故每片均取等，且 (10) 右侧为 $o(T^{1+p})$。对分片常数的任意形状 $0\le f\le M$，各片上的观测均可从 $MT$ 观测独立降精度得到。由数据处理，形状 $f$ 相应的跨片相对熵至多为均匀 $MT$ 的相应量，故仍为 $o(T^{1+p})$。各片自身的主项已知，证明了 (7) 的简单函数情形。最后使用 (8) 即得完整结论。

还有一个推论。$f\ge0$ 固定时，$T\mapsto\mathscr P(T f)$ 凸，二阶导数是条件协方差核的加权平方积分。由 (7) 及两侧差商夹逼，
$$
T^{-p}\int f(x) F_{Tf}(x)\,dV_x\longrightarrow L\int f^{1+p}\,dV .
\tag{11}
$$
对连续且正的 $f$，结合 (9) 与一致上界得 $T^{-p}F_{Tf}\to L f^p$ 在 $L^1(dV)$ 中成立。

## 非均匀精度的和规则

对光滑正 $f$，设 $A_f(T)=\int f F_{Tf}\,dV$。记 $K=K_{Tf}$ 和 $c=x\cdot y$。对 (6) 用四个流 $-\nabla x_j$ 求导，乘以 $x_j$ 再求和。等式右侧来自 $F(gx)$ 的输运项消失，因为 $\sum_j x_j\nabla x_j=0$。若 $F$ 只知可积，可先作分布微分，乘光滑系数相加仍给同一消去。于是
$$
\kappa T\int K(x,y)f(y)
 \left[c-\frac{x\cdot\nabla\log f(y)}{\kappa}\right]dV_y
=2\Delta F_{Tf}(x).
$$
与 $A'_f$ 比较并对称化，
$$
\begin{aligned}
\frac{d}{dT}\left(T^{-p}A_f(T)\right)
=T^{-p}\iint f(x)f(y)K(x,y)
\left[
1-c+\frac{x\cdot\nabla\log f(y)+y\cdot\nabla\log f(x)}{2\kappa}
\right]\,dV_xdV_y .
\end{aligned}
\tag{12}
$$
这里的梯度是嵌入 $\mathbb R^4$ 的球面切向量。令 $\theta$ 为两点夹角，沿从 $x$ 到 $y$ 的单位速大圆弧写 $\ell=\log f$，最后两个梯度项的分子等于 $\sin\theta\,(\ell'(0)-\ell'(\theta))$。由 $\theta\sin\theta\le2(1-\cos\theta)$，若
$$
\operatorname{Hess}_{S^3}\log f\ \le\ (1-\eta)\kappa\, g_{S^3},\qquad
0<\eta<1,
$$
则方括号至少为 $\eta(1-c)$。在这样一个条件下，
$$
\begin{aligned}
&\int_T^\infty t^{-p}\iint (1-x\cdot y) f(x)f(y)K_{t f}(x,y)\,dV_xdV_y\,dt\\
&\qquad\le\eta^{-1}
\left(L\int f^{1+p}\,dV-T^{-p}A_f(T)\right)\longrightarrow0 .
\end{aligned}
\tag{13}
$$

## 两端可达到临界附加幂

取球面上两支撑互离的非负光滑窗口 $a,b$，在基准 $Y_T$ 外分别测量信号 $\sqrt{s a}\,\Phi$ 和 $\sqrt{s b}\,\Phi$，各加独立标准白噪声，记报告为 $U_s,V_s$。则
$$
s(T)=T^{(1-p)/2}
\quad\Longrightarrow\quad
\frac1R\int_R^{2R} I(U_{s(T)};V_{s(T)}\mid Y_T)\,dT\longrightarrow0.
\tag{14}
$$
还可将任意固定常数乘在 $s(T)$ 前。

确实，取 $\alpha,\beta\in[0,1]$，$f_T=1+T^{-(1+p)/2}(\alpha a+\beta b)$。由[双重精度积分](information.md#两个附加观测)，互信息等于
$$
\tfrac12 T^{1-p}\int_0^1\!\!\int_0^1
\iint a(x)b(y)K_{T f_T}(x,y)\,dV_xdV_y\,d\alpha d\beta .
$$
因两支撑互离，$a(x)b(y)\le C (1-x\cdot y) f_T(x)f_T(y)$。使用 (12) 时要处理 $f_T$ 的变化。写 $B(T,f)=T^{-p}A_f(T)$，则对固定方向 $l$，
$$
\partial_l B(T,f)=T^{-p}\int l F_{Tf}\,dV
 +T^{1-p}\iint f(x)l(y)K_{Tf}(x,y)\,dV_xdV_y.
$$
当 $|l|\le d f$ 时，
$$
|\partial_l B|\le d\left[(1+p)B+T\,\partial_T B\right]
$$
其中 $\partial_T$ 是保持 $f$ 不变的偏导。对当前路径 $|\partial_T f_T|\le C T^{-1-(1+p)/2}f_T$。当 $T$ 大时 (12) 的方括号统一至少为 $(1-c)/2$，从而
$$
0\le\partial_T B(T,f_T)
\le 2\frac{d}{dT}B(T,f_T)+ C T^{-1-(1+p)/2}.
$$
常数可对 $\alpha,\beta$ 统一，因为 $B$ 由常精度上界一致控制。由精度单调性，$B(T,f_T)$ 夹在 $f=1$ 和 $f=1+C T^{-(1+p)/2}$ 两种常精度形状之间，故一致趋于 $LV$。在 $[R,2R]$ 上积分得 $\int_R^{2R}\partial_T B(T,f_T)\,dT=o(1)$。由 (12)，将此式乘 $T/R\le2$ 即得 (14)。

与只用[总信息估计](information.md)相比，式 (14) 允许的附加精度恰达到端点幂次。但仍要求基准精度在两支撑处都存在。球面上基准报告在整个球面，不能据此把有限环带两端的附加报告直接当作完整真实记录。
