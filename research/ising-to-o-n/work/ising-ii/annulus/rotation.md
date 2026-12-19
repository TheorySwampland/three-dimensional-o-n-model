# 多个任意端点网络的平方根比较

## 结论

沿用[接缝问题](../seam.md)的记号。存在绝对常数 $\varepsilon>0$，使下述有限图满足
$$
\frac{\int A_z(m) A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le
\frac{\int B_z(m) B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}.\tag{1}
$$

* 每个隐藏平面点 $x$ 在半图中以若干边强 $c_j\ge0$ 接共同记录 $m_j$，且 $\sum_j c_j\le\varepsilon$。
* 另有一张独立的铁磁 XY 网络，其对外端点恰为 $x$ 和任意一组外部记录 $Z_x$。内部边强、大小和形状任意。在这张网络内将 $Z_x$ 合为一个端点，与 $x$ 的零场自由关联 $a$ 不超过 $\varepsilon$。
* 不同的 $x$ 可共用任意记录，但不共用内部自旋，没有其他邻接。其余区域允许任意有限铁磁背景。

此处 $z,z'$ 均可在全部外部端点独立取角。不要求 $a$ 相对于任一 $c_j$ 更小。此结论把[单个多端网络](response.md)推广到同时出现任意多个，代价是常数只在充分小的范围内给出。下文的 $O$ 和 $o$ 都有一致含义，常数与网络、共同记录数、端点及取值无关。该结论还不覆盖三维格上各隐藏点共享内部自旋的情形。

## 端点响应

取一个 $x$，将该点专属网络的内部自旋积分，再令 $x$ 上角密度的 Haar 均值为一。对 $z,z'$ 所得的函数记为 $F,G$，全对齐时记为 $T$，以 $f_n,g_n,\kappa_n$ 记它们的 $e^{in\theta}$ 系数。略去的归一化因子在 (1) 两侧以相同次数出现。由[角响应](response.md)，
$$
|f_n|,|g_n|\le\kappa_n\le a^{|n|},\qquad a=\kappa_1.
$$
若 $a=0$ 则两者均恒为一，以下可直接令所有转角为零。先设 $0<a\le1/32$。写
$$
f_1=a(1-\delta)e^{i\alpha},\quad
g_1=a(1-\delta')e^{i\beta},\quad
h^2=2a^2-|f_1|^2-|g_1|^2.
$$
当系数为零时任取相位。取纯相位参照
$$
F^*(\theta)=T(\theta+\alpha),\qquad
G^*(\theta)=T(\theta+\beta).
$$
星号表示取参照值，不表示复共轭。记 $d_n=f_n-g_n$，$d=d_1^*$，$D=|d|$。有
$$
\|F-F^*\|_\infty+\|G-G^*\|_\infty=O(h),
\qquad
|d_2-d_2^*|\le 0.9 h.\tag{2}
$$

证明如下。记 $e_n=|f_n-f_n^*|$。由[双角矩阵估计](response.md)，
$$
e_1=a\delta,\qquad
e_n\le a e_{n-1}+\sqrt{2a\delta}\,s_n,\qquad
s_n=\frac{\sqrt{\kappa_{2n-1}}}{\kappa_{n-1}}\quad(n\ge2).
$$
零分母以后各项直接取零。由[实根逼近](junction.md)，$\kappa_3\le0.17a^3$，且 $s_{n+1}\le0.51s_n$。具体地，对充分大的有限逼近，以 $E_k$ 记根参数的初等对称函数，$b=E_1\le0.04$。未归一化系数 $u_k$ 在 $[E_k,e^{b^2}E_k]$ 内，因而
$$
\frac{u_3 u_0^2}{u_1^3}\le\frac{e^{3b^2}}6<0.17.
$$
由 $k!E_k$ 的对数凹性，
$$
\sqrt{\frac{u_{2n+1}}{u_{2n-1}}}\frac{u_{n-1}}{u_n}
\le e^{3b^2/2}\frac{n}{\sqrt{2n(2n+1)}}<0.51.
$$
取极限即得所需两界。故 $e_2\le(a+\sqrt{0.34})a\sqrt\delta$，以及 $\sum_{n\ge1}e_n=O(a\sqrt\delta)$。对 $G$ 同理，用 $a^2(\delta+\delta')\le h^2$ 得 (2)。

## 可迭代的上界

取 $\sum_j c_j e^{im_j}=r e^{i\gamma}$。定义
$$
V_F=\int e^{r\cos(\theta-\gamma)}F(\theta)\,d\theta,
\qquad
P_F(\gamma)=\int e^{2r\cos(\theta-\gamma)}F(\theta)^2\,d\theta,
\qquad A_F=\sqrt{P_F}.
$$
对 $G,T$ 同样定义。写
$$
J_{FG}=\int e^{2r\cos(\theta-\gamma)}F(\theta)G(\theta)\,d\theta,\quad
\Delta=F-G,\quad
\lambda=0.7,\quad \rho=0.3,\quad t=0.55.
$$
以下构造一个只依赖网络和 $z,z'$ 的角 $\tau$，使得对所有 $m$，
$$
\begin{aligned}
A_F A_G\le Q(m)
&=\lambda J_{FG}+\frac\rho2\left[P_F(\gamma+\tau)+P_G(\gamma-\tau)\right]\\
&\quad+\frac\lambda2 I_0(2\sqrt t r)\int\Delta^2+0.75h^2.\tag{3}
\end{aligned}
$$
全对齐时 $Q=P_T$。对任意 $\tau$，
$$
P_T(\phi-\psi)Q(\phi+\psi)
$$
都是关于共同记录角向量 $\phi,\psi$ 的半正定核。在此表达式中 $P_T$ 视为 $m$ 的函数。事实上 $J_{FG}$ 和两个转角项均对应沿 $x$ 合并两份图，并分别移动各份端点角。可以对两个网络副本使用不同的端点值，因为此时端点已固定。第三项对应只在第二个图中删去该点专属网络、将 $c_j$ 减弱为 $\sqrt t c_j$。第四项对应第二个图删去全部边。用[双角公式](twist.md)及第一份图单有的边给出的非负 Fourier 核即得正性。因而各点使用 (3) 后，其余点仍有逐谐波比较。

## 反向微转

写 $\overline P=(P_F+P_G)/2$。将 $r$ 暂时固定，按 $\gamma$ 展开，
$$
Q-\overline P
=0.75h^2-\frac\lambda2[I_0(2r)-I_0(2\sqrt t r)]\int\Delta^2
 +2\Re\sum_{n\ge1} I_n(2r)L_n(\tau)e^{in\gamma},
$$
其中
$$
L_n(v)=-\frac\lambda2\widehat{\Delta^2}_n+
\frac\rho2\left[(e^{inv}-1)\widehat{F^2}_n+(e^{-inv}-1)\widehat{G^2}_n\right].\tag{4}
$$
目标是把 $L_1$ 平行于 $d$ 的分量留给 $A_F-A_G$ 的平方，消去其垂直分量。需要先对纯相位参照精确消去 $L_1^*$，否则即使很小的线性 $r$ 误差，在 $r$ 趋零时也会超过二次余量。

### 参照的转角

有 $|d_n^*|\le n a^{n-1}D$（$n\ge1$），因此
$$
W^*=\frac12\widehat{(\Delta^*)^2}_1
=\sum_{n\ge1}\overline{d_n^*}d_{n+1}^*
=O(a D^2).
$$
若 $D>0$，每项均在实直线 $i d\mathbb R$ 内，因为 $d_n^*=2i\kappa_n e^{in(\alpha+\beta)/2}\sin(n(\alpha-\beta)/2)$。同时
$$
L_1^*(v)=-\lambda W^*+
\frac\rho2\widehat{T^2}_1
 [e^{i(\alpha+v)}+e^{i(\beta-v)}-e^{i\alpha}-e^{i\beta}]\in i d\mathbb R.
$$
这里 $\widehat{T^2}_1=2a+O(a^3)$。该实直线上的导数在零点为 $i\rho(1+O(a^2))d$，二阶导数的模为 $O(a)$。取足够大的固定 $K$，在 $[-KaD,KaD]$ 上，导数相对于 $i d$ 的系数在充分小的 $a$ 时至少为 $\rho/2$。由介值定理可取
$$
\tau_0=O(aD),\qquad L_1^*(\tau_0)=0.
$$
若 $D=0$ 取 $\tau_0=0$。

### 实际记录的校正

记 $b_2=d_2-d_2^*$。若 $D>0$，置
$$
\eta=\frac\lambda\rho\Im\left(\frac{\bar d b_2}{d}\right),
\qquad
v_1=\Re\left(\frac{\bar d b_2}{d}\right).
$$
若 $D=0$，二者均取零。令 $\tau=\tau_0+\eta$，则 $|v_1|\le0.9h$，$|\tau|=O(aD+h)$，并且
$$
L_1(\tau)=-\lambda v_1 d +O(a D h+h^2).\tag{5}
$$

为证 (5)，首先由 $\Delta^*(\theta)=d e^{i\theta}+\bar d e^{-i\theta}+O(aD)$ 及 (2)，
$$
\tfrac12\widehat{\Delta^2}_1-W^*
=\bar d b_2+O(aDh+h^2),
$$
因为 $\Delta-\Delta^*$ 的均值为零。其次 (4) 的转角项从 $F^*,G^*$ 换成 $F,G$ 引入 $O(|\tau|h)$ 误差。最后 $L_1^*(\tau)-L_1^*(\tau_0)=i\rho d\eta+O(aDh+h^2)$，由前述两阶导数估计得到。合并即得 (5)，包括 $D=0$ 时的情形。

### 二次余量

记 $u=\Re(d e^{i\gamma})$。由 (2) 和 $\Delta^*$ 的展开，
$$
\begin{aligned}
\int\Delta^2&=2D^2+O(aD^2+Dh+h^2),\\
L_n(\tau)&=-\frac\lambda2 d^2\mathbf1_{n=2}
 +O\left(n^2(aD^2+Dh+h^2)\right)\quad(n\ge2).
\end{aligned}
$$
第二式中的转角部分用 $\|F^2-G^2\|_\infty=O(D+h)$，其线性项为 $O(n|\tau|(D+h))$，余项为 $O(n^2\tau^2)$。故以 $r+a\to0$ 统一计，
$$
Q-\overline P=
0.75h^2+\lambda(t-1/2)r^2D^2-\lambda r^2 u^2
-2\lambda r v_1 u +o(r^2 D^2+h^2).\tag{6}
$$
这里用了 $I_1(2r)=r+O(r^3)$，$I_2(2r)=r^2/2+O(r^4)$，$\sum_{n\ge2}n^2 I_n(2r)=O(r^2)$，以及 $\Re(d^2e^{2i\gamma})=2u^2-D^2$。被略去的误差绝对值由常数倍
$$
r(aDh+h^2)+r^2[(a+r^2)D^2+Dh+h^2]
$$
控制，确实有上述一致小量性质，也覆盖 $r=0$。

由[二端角斜率](network.md)，$|A_{F^*}-A_{G^*}|\ge1.84 r |u|$。又
$$
|A_F-A_{F^*}|+|A_G-A_{G^*}|=O((r+a)h).
$$
这是因为 $F-F^*$ 均值为零，而 $e^{2r\cos(\theta-\gamma)}(F+F^*)=2+O(r+a)$，且平方根的分母远离零。于是
$$
\overline P-A_F A_G=\frac12(A_F-A_G)^2
\ge1.69 r^2 u^2-o(r^2D^2+h^2).
$$
结合 (6)，$Q-A_F A_G$ 至少为
$$
0.035 r^2 D^2+0.99r^2u^2-1.26r|u|h+0.75h^2-o(r^2D^2+h^2).
$$
中间三项是关于 $r|u|,h$ 的正定二次型。故可取绝对 $\varepsilon>0$ 使 (3) 成立。若 $r^2 D^2+h^2=0$，所用余项也为零。

## 任意多个网络的还原

取 $C=9/8$。沿用[多邻点比较](junction.md)的 Fourier 多指标 $\nu$，记
$$
N=\sum_j\nu_j,\qquad k=\sum_j|\nu_j|,\qquad
p_l=\Pr\left(\sum_j Y_j=l\right),\qquad
\Pr(Y_j=b)=\frac{I_b(c_j) I_{\nu_j-b}(c_j)}{I_{\nu_j}(2c_j)}.
$$
去掉零强度边，$Y_j$ 独立。要证
$$
\begin{aligned}
\widehat{Q-CV_FV_G}(0)&\le \widehat{P_T-CV_T^2}(0),\\
|\widehat{Q-CV_FV_G}(\nu)|&\le \widehat{P_T-CV_T^2}(\nu)\quad(\nu\ne0).\tag{7}
\end{aligned}
$$

除以共同因子 $\prod_j I_{\nu_j}(2c_j)$。当 $N\ne0$ 时左侧对应的系数为
$$
\sum_l \left[(\lambda-Cp_l)f_lg_{N-l}
+\frac\rho2(e^{iN\tau}f_l f_{N-l}+e^{-iN\tau}g_l g_{N-l})\right].
$$
因 $k>0$ 时 $p_l\le1/2$，故 $\lambda-Cp_l\ge0$。取绝对值后用 $|f_l|,|g_l|\le\kappa_l$ 即得 (7)。

当 $N=0$ 时，令
$$
b_\nu=\prod_j\frac{I_{\nu_j}(2\sqrt t c_j)}{I_{\nu_j}(2 c_j)}.
$$
系数变为
$$
\sum_l (1-Cp_l)\frac{|f_l|^2+|g_l|^2}{2}
+\frac12\sum_l[Cp_l-\lambda(1-b_\nu)] |d_l|^2
+\mathbf1_{\nu=0}\frac{0.75h^2}{\prod_j I_0(2c_j)}.\tag{8}
$$
所有 $l\ne0$ 均满足 $Cp_l\le\lambda(1-b_\nu)$。用[多邻点证明](junction.md)中的卷积估计即可分三种情形核对。

* $k\ge4$ 时 $p_l\le0.43$，而 $\lambda(1-b_\nu)\ge0.7(1-t^2)>0.43C$。
* $k=2$ 时两个指标为一正一负。对 $l\ne0$，相应二项分布的单点质量至多 $1/4$。将每个 $Y_j$ 的中间部分和外尾分开，得 $p_l\le e^{\sum c_j^2/2}/4+2(e^{\sum c_j^2/4}-1)=1/4+o(1)$，而 $\lambda(1-b_\nu)\ge0.7(1-t)=0.315$。
* $k=0$ 时，由对称性及方差界，$p_l\le\sum_j c_j^2/4$。Bessel 级数给出 $1-b_0=(1-t+o(1))\sum_j c_j^2$，因而足够。

因 $d_0=0$，(8) 的第二项非正。第一项的 $l=0$ 部分与端点无关，其余项权重非负，均不超过全对齐值。当 $k=0$ 时只取 $l=\pm1$，已有 $(1-Cp_1)h^2\ge0.9h^2$ 的余量，覆盖最后一个常数项。当 $k>0$ 时还需绝对值，(8) 用 $l=0$ 的贡献 $1-Cp_0\ge7/16$ 和第二项绝对值 $O(a^2)$ 可知为正。此即 (7)。

对每个 $x$ 先作 (3)。再逐个以 $V_FV_G$ 替代 $Q$，相应对齐图以 $V_T^2$ 替代 $P_T$。其余因子给出的归一化背景 $\mu,\mu_0$ 仍服从双角比较，由 (7) 得
$$
\mu(Q-CV_FV_G)\le\mu_0(P_T-CV_T^2),\qquad
\mu(V_FV_G)\le\mu_0(V_T^2).
$$
后一式只用逐谐波绝对值比较。又 $\mu_0(P_T)=1+O(\varepsilon)$，$\mu_0(V_T^2)=1+O(\varepsilon)$，所以充分小时 $\mu_0(P_T-CV_T^2)<0$。由此
$$
\frac{\mu(Q)}{\mu(V_FV_G)}\le
\frac{\mu_0(P_T)}{\mu_0(V_T^2)}.
$$
全部还原即得 (1)。
