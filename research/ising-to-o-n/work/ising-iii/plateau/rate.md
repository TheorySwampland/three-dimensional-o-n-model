# 磁预测和压力的定量局域化

假定 [packing](packing.md) 和 [pressure](pressure.md) 的输入。以下推导只需 [packing](packing.md) 式 (1) 对某个 $\delta>0$ 成立。减小指数可令 $\delta\le1$。设
$$
\kappa=3-2\Delta,\qquad p=2\Delta/\kappa,\qquad
\tau=\frac{2\delta}{\kappa(2+\delta)} .
$$

令 $F_\lambda(x)=\mathbb E|\mathbb E[\Phi(x)\mid Y_\lambda]|^2$，$Y_\lambda=\sqrt\lambda\,\Phi+W$。这里 $\Phi(x)$ 只是记号，先取报告条件均值的空间 $L^2$ 版本。球面任意正 $C^2$ 精度形状 $f$ 满足
$$
\begin{aligned}
\left\|T^{-p} F_{Tf}-L f^p\right\|_{L^\infty(S^3)}
 &\le C T^{-\tau},\\
\left|T^{-1-p}\mathscr P(Tf)-
   \frac{L}{2(1+p)}\int f^{1+p}dV\right|&\le C T^{-\tau}.
\end{aligned}
\tag{1}
$$
其中 $L$ 正是 [pressure](pressure.md) 式 (2) 的常数，等于平坦全空间在单位精度下的一点预测均方。常数 $C$ 可在 $\|f\|_{C^2}$ 和 $\|1/f\|_\infty$ 有统一上界时统一选取。对正 Lipschitz 形状，不消去一次项可将 $\tau$ 改为 $\delta/(\kappa(1+\delta))$。

## 平坦极限与点值

平坦空间常精度 $t$ 下，球内普通报告的预测在任一固定小球上随半径增大收敛到全空间预测 $m_{\infty,t}$，收敛取值于概率与空间的乘积 $L^2$。上界用固定较大球的增强报告预测，收敛用递增条件投影。此处增强指给定球外全部真实磁记录。平移不变性和标度给
$$
\mathbb E|m_{\infty,t}(x)|^2=t^p L_{\rm flat}
$$
几乎处处成立。这个常数有限、严格正，后者由与单位球内光滑磁报告的非零相关得到。

取任一非负积分为一、支在单位球内的光滑近似恒等核 $\rho_\epsilon$，$\epsilon\le1$。用球 $B_R$ 的普通或增强报告条件预测 $\Phi(\rho_\epsilon)$，记对应均方为 $H_{R,t}^-$ 或 $H_{R,t}^+$。全空间预测相应均方为 $H_{\infty,t}$。在精度紧子区间 $0<c\le t\le C_0<\infty$ 内，统一有
$$
H_{R,t}^-\le H_{\infty,t}\le H_{R,t}^+,\qquad
H_{R,t}^+-H_{R,t}^-\le C R^{-\delta}.
\tag{2}
$$
这里 $R$ 充分大。第一式来自条件投影嵌套。为得第二式，任取 $z\in B_1$，用 $B_{R/2}(-z)\subset B_R$ 缩小观测球，均方差只增。再用平移把小球移回原点，核中心随之移到 $z$。对 $z\in B_1$ 平均，核作用的 Jensen 不等式把上界化为 $C Q_{B_{R/2},t}(B_2)$，其中 $Q$ 如 [packing](packing.md) 式 (5) 前所定义。由尺度换元及有限个小球覆盖，后者至多 $C R^{-\delta}$。因平移不变性，$H_{\infty,t}$ 与核中心无关，对中心在单位球内取平均再用 $L^2$ 近似恒等性质，得
$\lim_{\epsilon\downarrow0} H_{\infty,t}=t^p L_{\rm flat}$。此证明对任意收缩的非负概率核同样成立。

## 消去精度的一次项

固定球面一点 $x$。选取立体坐标 $\pi_x$，使 $\pi_x(0)=x$，长度因子为 $(1+|z|^2/4)^{-1}$。预合成
$$
g_b(z)=\frac{z-b|z|^2}{1-2b\cdot z+|b|^2|z|^2},\qquad
b=-\frac1{2\kappa}\nabla\log(f\circ\pi_x)(0).
$$
其长度因子为分母的倒数。记 $\psi=\pi_x\circ g_b$，长度因子为 $\Omega$。在与 $x$ 无关的原点小邻域内，
$$
\Omega(0)=1,\qquad
(\Omega^\kappa f\circ\psi)(z)= f(x)+O(|z|^2),
\tag{3}
$$
其中乘积指 $\Omega(z)^\kappa f(\psi(z))$。这是 $\nabla\log\Omega(0)=2b$ 的直接结果。这个图在紧化空间上是全局共形映射。报告在删去单点后不损失信息，因为条件律在报告坐标上绝对连续于白噪声律。

再置 $h=T^{-1/\kappa}$，在坐标 $w$ 中用 $z=hw$。共形磁场和白噪声的权分别为 $\Delta$ 和 $3/2$，故新报告的精度是
$$
\lambda_h(w)=\Omega(hw)^\kappa f(\psi(hw)).
$$
当 $hR$ 足够小时，在 $B_R$ 上有 $t_-\le\lambda_h\le t_+$，其中 $t_\pm=f(x)\pm C(hR)^2$ 均处在固定正区间。给定整个报告的均方可由精度 $t_-$ 的普通球内报告和精度 $t_+$ 的增强球内报告夹住。下界由球内独立降精度得到，上界还利用真实外部能加噪生成原有球外报告。

对上述夹逼先用平坦坐标中的 $\rho_\epsilon$，再令 $\epsilon\downarrow0$。在球面 $L^2$ 值预测的 Lebesgue 点 $x$，坐标磁权 $(h\Omega(hw))^\Delta$ 给出
$$
L_{\rm flat}\,t_-^p-C R^{-\delta}
\le T^{-p} F_{Tf}(x)
\le L_{\rm flat}\,t_+^p+C R^{-\delta}.
\tag{4}
$$
此处取标准缩放的光滑核，变图后的核在点 $x$ 附近仍是对应尺度上统一有界的近似恒等核。取 $R=h^{-2/(2+\delta)}$，得到 (1) 首式，先以 $L_{\rm flat}$ 代 $L$。取 $f=1$ 并用 [pressure](pressure.md) 式 (2) 确认两常数相同。沿 $t f$ 积分熵的一阶导数即得次式，$0<t<1$ 用有限精度一致界。Lipschitz 情形省去 $g_b$，平衡 $hR$ 与 $R^{-\delta}$ 即可。

## 分离的附加观测

先固定光滑正 $f$，满足
$\operatorname{Hess}_{S^3}\log f\le(1-\eta)\kappa\,g_{S^3}$，
$0<\eta<1$。记 $K_{tf}$ 为后验条件协方差矩阵的 Hilbert–Schmidt 范数平方的期望。由 (1) 和 [pressure](pressure.md) 式 (13)，
$$
\int_T^\infty t^{-p}\iint(1-x\cdot y) f(x)f(y)K_{tf}(x,y)\,dV_xdV_y\,dt
\le C_\eta T^{-\tau}.
\tag{5}
$$

取光滑非负且支撑互离的 $a,b$，在基准观测 $Y_T$ 上再加两份独立白噪声观测，精度分别为 $s a$、$s b$，记为 $U_s,V_s$。置 $s=R^\alpha$，$0\le\alpha<1$。有
$$
\frac1R\int_R^{2R} I(U_s;V_s\mid Y_T)\,dT
\le C R^{2\alpha+p-1}\left(R^{-\tau}+R^{\alpha-1}\right).
\tag{6}
$$
当 $\alpha<(1-p+\tau)/2$ 时，右边为严格负幂。确实 $\delta\le1$ 给 $\tau\le2/(3\kappa)$，而 $1+p=3/\kappa$，故 $3\tau<1+p$。由数据处理，可令 $s$ 依 $T$ 变化且不超过常数倍的 $R^\alpha$。

为证 (6)，取 $b_0=u a+v b,\ 0\le u,v\le1$，$f_T=1+(s/T)b_0$。双重精度积分将条件互信息写成
$$
\frac{s^2}{2}\int_{[0,1]^2}\iint a(x)b(y)K_{T f_T}(x,y)\,dV_xdV_y\,du\,dv .
$$
对 $B(T,f)=T^{-p}\int f F_{Tf}\,dV$，记 $\partial_T$ 表示形状不变时的导数。[pressure](pressure.md) 式 (14) 后的导数估计，在 $R\le T\le2R$ 给
$$
0\le\partial_T B(T,f_T)
\le 2\frac{d}{dT} B(T,f_T)+ C s/T^2,
$$
因为 $|\partial_T f_T|\le C s/T^2$，球面 Hessian 上界可统一取 $\eta=1/2$。对 $T$ 积分，(1) 将右侧估为 $C(R^{-\tau}+s/R)$。两支撑有正间隔，故 [pressure](pressure.md) 式 (12) 将 $\iint a b K_{Tf_T}$ 控制在 $C T^p \partial_T B(T,f_T)$ 以下，代回即得 (6)。

这个正幂改善仍不控制有限环壳两端的完整真实状态。式 (4) 和 (5) 仅用了平坦模型的局部预测差正幂，未使用应力场或其 Ward 恒等式。
