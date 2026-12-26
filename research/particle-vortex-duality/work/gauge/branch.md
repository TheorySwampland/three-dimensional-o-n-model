# 单流谱在矢量加径向质量以上的正下界

**研究推导，待复核。** 在[二流径向谱权](residue.md)的同一 GG 区间内固定 $\kappa,d$，令 $Y=J/c_e,\ c_e=e/(2\pi),\ e=\exp(-\ell)/\sqrt d$，$\mu=\sqrt{8\kappa},\ \tau=1+\mu$，$d\le\pi/(16\tau)$。每个 $\ell$ 先取任意允许的热力学层族和连续聚点。按[单流谱](../diagonal/spectrum.md#谱测度)用**质量** $M$ 而非质量平方表示
$$
\Sigma_Y(p)=(|p|^2 I-pp^\mathsf T)\int_0^\infty \frac{d\rho_\ell(M)}{|p|^2+M^2}.
$$

## 定理

存在固定 $\delta>0$，对每个非负连续 $f$ 紧支于 $(\tau,\tau+\delta)$，有
$$
\boxed{\quad
\liminf_{\ell\to\infty}\frac{1}{e^2}\int f(M)\,d\rho_\ell(M)
\ \ge\
\int f(M)\,
\frac{1+E(M)^2}{2\pi(M^2-1)^2}\,dM,\qquad
E(M)=\frac{M^2+1-\mu^2}{2M}.
\quad} \tag{1}
$$
[两个时间差的谱集中](vector.md#命题)已给该区间原谱质量 $O(e^2)$。故每个固定非空开子区间内的质量是 $\Theta(e^2)$，且除以 $e^2$ 后的局部弱极限都支配 (1) 的正密度。用单位磁通流 $J$ 时，谱权再乘 $c_e^2$。这没有断定固定 $e$ 的谱含绝对连续部分，亦未排除 $\tau$ 以下的其它谱。

下面给出证明，具体转移矩计算在[单流与三流的配对](transfer.md)。关键是保留流的六阶源接触项，三流态内再扣掉一项同侧配对。

## 空间波与时间窗

记时间为 $s=x_2$，空间为 $y=(x_0,x_1)$，$\psi(s)=(1-|s|/d)_+$，
$$
L(a)=\int_{\mathbb R} e^{as}\psi(s)\,ds,\qquad
u_i(y)=d^{-3/2}\mathbf1_{[0,d)}(y_i)(1-|y_{1-i}/d-1|)_+,\quad i=0,1.
$$
$e_i u_i(y)\psi(s)$ 是[粗面窗](axis.md#有限个面上的下界)整体向过去移 $d$，第 $1$ 分量另取负号校正面定向。写 $w_i(q)=\widehat u_i(q)$，Fourier 核用 $e^{-iq\cdot y}$。则
$$
w_i(q)=\sqrt d\, e^{-i c_i\cdot q}
\operatorname{sinc}(dq_i/2)\operatorname{sinc}^2(dq_{1-i}/2),\qquad
(c_i)_i=d/2,\quad (c_i)_{1-i}=d .
$$
特别地，$w_i(0)=\sqrt d$，且 $w_i(2\pi n/d)=0$ 对 $0\ne n\in\mathbb Z^2$。记 $w=w_0$。

取如下三份实窗。

* $f_0=e_0 u_0\psi$ 给外部单流 $X=Y(f_0)$。
* 高频窗 $h$ 为 $f_0$ 的平面 $d\mathbb Z^2$ 平移和，离散乘子取实、非负、偶、非零的 Gevrey 函数，支在 $|dq_1\mp\pi/2|\le\pi/8,\ |dq_0|\le\pi/8$，按 $2\pi/d$ 延拓。作法见[固定高横动量窗](residue.md#一份固定的高横动量窗)，此处改用**切向**分量。记
  $$
  \begin{aligned}
  B_h&=(1-\Delta)^{-1}\operatorname{curl}h,\quad A=|B_h|^2,\\
  E_q&=\sqrt{1+|q|^2},\quad \omega_q=\sqrt{\mu^2+|q|^2},\quad \Lambda_q=E_q+\omega_q,\\
  \alpha(q)&=\frac{1}{2\omega_q}\int e^{\omega_q s}\widehat A(s,q)\,ds,\qquad
  r(q)=2\omega_q|\alpha(q)|^2 .
  \end{aligned}
  $$
  $A$ 关于时间偶，关于空间点 $c_0$ 中心对称。[高频衰减估计](transfer.md#高频与低频)使 $\alpha$ 在零附近存在且连续，$\alpha(0)>0$，$w(q)\overline{\alpha(q)}$ 在零附近实偶且严格正。
* 低频窗 $g_\ell$ 为两份切向粗窗的平面 $d\mathbb Z^2$ 平移和。取任意实偶的二分量 Gevrey 测试 $g(q)$，支在充分小的固定球 $|q|<R$。置
  $$
  T=(n+2)d=\frac{\ell}{4\tau}+O(d)
  $$
  取最近的整数 $n$。在第一 Brillouin 区选择第 $i$ 个离散乘子为
  $$
  m_i(q)=\frac{w(q)}{w_i(q)}g_i(q)\exp[T(\Lambda_q-\tau)],
  $$
  球外取零并作周期延拓。球内分母非零。所得窗为实，因为 $m_i(-q)=\overline{m_i(q)}$。在主频带上的空间 Fourier 向量恰是 $w(q)g(q)\exp[T(\Lambda_q-\tau)]$ 乘时间帽，第三分量为零。这里只让 $R$ 固定地小，毋需随 $\ell$ 缩小。

记
$$
A_\ell=(Y(h)^2-\mathbb E Y(h)^2)Y(g_\ell).
$$
$X,A_\ell$ 均关于时间反射奇，且各自按时间中心对称地取窗。高、低频相离，故高窗与低窗的任意平移协方差为零。因而 $A_\ell$ 是按真实二点作了所有内部配对扣除的三流多项式。

## 零粗格空间动量

对 $F,G\in\{X,A_\ell\}$ 定义
$$
K_{FG}(j)=-\sum_{z\in\mathbb Z^2}
\mathbb E[F\,\tau_{(j+2)d,dz}G],\qquad j=0,1,\ldots .
\tag{2}
$$
这给一份正半定的二乘二矩阵测度 $d\mathcal M_{FG}$ 在 $0\le x\le1$ 上的 $j$ 次矩。把各向量移到时间 $[0,2d]$，时间反射的负号正是 (2) 的负号。以两维格点方盒中平移和除以点数平方根作态，时间算子取 $x=e^{-dH}$。有限和的矩阵谱测度为正。空间求和由[分离聚簇](infrared.md#两组分离时直接用净流的矩)与离散系数的伸展指数衰减绝对收敛，故极限矩存在。紧区间上的多项式稠密性给正矩阵测度。这里用的是空间平均的极限，无需把动量恰为零的平面波当成原 Hilbert 空间内的向量。

$X$ 的对角测度可以直接按质量写出。它是
$$
W(M)d\rho_\ell(M),\qquad
W(M)=\frac{|w(0)|^2}{d^2}\,\frac M2 L(M)^2 e^{-2dM}
\tag{3}
$$
按 $x=\exp(-dM)$ 的推前。事实上，切向第零分量在平面动量 $q$、正时间距离 $s$ 的协方差，取负号后对质量 $M$ 给
$(M^2+q_0^2)e^{-\sqrt{M^2+|q|^2}s}/(2\sqrt{M^2+|q|^2})$。空间平移求和只留下 $q=2\pi n/d$，$w$ 消去所有非零像。时间帽积分给 $L^2$ 因子。$j=0$ 的端点可先增大时间间隙再趋零，采样求和由空间指数衰减控制。$W$ 有界，因为 $L(M)=O(e^{dM}/M^2)$ 当 $M\to\infty$。

## 过滤与极限矩阵

在这份谱测度上，按下式在两边各乘所列标量，
$$
X'=\frac{x-x_1}{2e}X,\qquad x_1=\exp(-d),\qquad
A'=\frac{\exp(\tau T)}{2e}\,x^n A_\ell.
$$
由 (3) 及[谱集中 (1)](vector.md#命题)，$X'X'$ 测度的总量一致有界。因 $|x-x_1|\le C\min(1,|M^2-1|)$，这一步在过滤后仍保留所有离质量一有正距离的 $e^2$ 阶谱权。

写 $x_q=\exp(-d\Lambda_q)$，
$$
\begin{aligned}
D(q)&=\frac{w(0)}{2d^2}\,w(q)\overline{\alpha(q)}\,L(E_q)
\frac{\Lambda_q L(\Lambda_q)(x_q-x_1)}{1-\Lambda_q^2},\\
B(q)&=\frac{|w(q)|^2}{d^2}
\frac{L(E_q)^2}{2E_q}\, r(q)\exp(2d\Lambda_q)\,(I_2+qq^\mathsf T).
\end{aligned}\tag{4}
$$
$D$ 实偶，$B$ 严格正定。由[配对的矩公式](transfer.md#所需矩)，对所有固定整数 $j\ge0$，
$$
\begin{aligned}
\lim_{\ell\to\infty}\int x^j\,d\mathcal M_{X'A'}
&=\int_{|q|<R}x_q^j D(q)\,g_0(q)\frac{d^2q}{(2\pi)^2},\\
\lim_{\ell\to\infty}\int x^j\,d\mathcal M_{A'A'}
&=\int_{|q|<R}x_q^j g(q)^\mathsf T B(q)g(q)\frac{d^2q}{(2\pi)^2}.
\end{aligned} \tag{5}
$$
特别地两条测度总变差有界，第一条用矩阵正性。因此 (5) 也适用于任意连续 $\varphi(x)$ 代替 $x^j$。

## 消去测试与粗格因子

对任意 $\varphi\ge0$ 连续，由 $X'-A'$ 测度的正性，
$$
\liminf\int\varphi(x)\,d\mathcal M_{X'X'}
\ge\int_{|q|<R}\varphi(x_q)\big[2D(q)g_0(q)-g(q)^\mathsf T B(q)g(q)\big]
\,\frac{d^2q}{(2\pi)^2}.
$$
左侧不依赖 $g$。用实偶 Gevrey 窗在球内逼近 $B(q)^{-1}D(q)e_0$，即得方括号可换为 $D(q)^2(B(q)^{-1})_{00}$。可先取内紧球再以卷积逼近，矩阵与逆在所选闭球上有界。

取 $0<\delta<\sqrt{1+R^2}+\sqrt{\mu^2+R^2}-\tau$。对 (1) 所用的测试，取
$$
\varphi(e^{-dM})=\frac{4 f(M)}{W(M)(e^{-dM}-x_1)^2},
$$
在测试支撑外延为零。则左端恰为 (1) 左端。右端的标量因子中，利用 $r=2\omega_q|\alpha|^2$，所有帐篷因子、径向源因素及时间差分均相消，
$$
\frac{4D(q)^2(B(q)^{-1})_{00}}
     {W(\Lambda_q)(x_q-x_1)^2}
=\frac{2 E_q\Lambda_q}{\omega_q(\Lambda_q^2-1)^2}
 \left(1-\frac{q_0^2}{E_q^2}\right).
$$
角平均将末项化为 $(1+E_q^2)/(2E_q^2)$。由 $M=\Lambda_q$ 得
$|q|\,d|q|=E_q\omega_q\,dM/M$，并有 $E_q=E(M)$。积掉角度即得 (1)。

该下界使用一个外部切向分量，同时优化两个内部切向分量。没有假设弱极限的谱具有预先给定的散射态分解。
