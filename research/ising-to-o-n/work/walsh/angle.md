# 四个相对角给出的有限图判据

这里把[条件字符切换](character.md)与四个角的符号比较合并。所得判据不假设标度极限已经存在，结论是对两类格点估计的归约。尚未得到这些估计在三维临界点的一致界。

## 量与尺度

取独立零场 XY 副本 $z=e^{i\theta},z'=e^{i\theta'}$，按[条件字符页](character.md)定义 $u,p,v,q$，相应线性读数为 $U,P,V,Q$。固定有限多个非负权 $f_j$。记

$$
A=\sum_j U(f_j)P(f_j),\qquad B=\sum_j V(f_j)Q(f_j),\qquad
H=\sum_x w_x H_x,\qquad H_x=\sin(\theta_x+\theta'_x),\qquad w_x\ge0.
$$

$A+B$ 是双副本乘积的非局部近似，$A-B$ 则来自同一副本的平方。具体有

$$
A+B=\operatorname{Im}\sum_j z(f_j) z'(f_j),\qquad
A-B=\tfrac12\operatorname{Im}\sum_j \big(z(f_j)^2+z'(f_j)^2\big).
\tag{1}
$$

记 $h=\|H\|_2>0$，$e=\|H-(A+B)\|_2/h$，$c=\mathbb E AB/h^2\ge0$。若只有一个 $f$，则 $c=-\kappa_4(X_f)/(6h^2)$。一般情形也有
$$
0\le \mathbb E AB\le -\kappa_4(X_{\sum_j f_j})/6.
$$
因为展开后的每一项都是四种不同坐标各一次的期望，逐项非负。$h,e$ 只依赖点积二点函数 $G$。写 $W_{xy}=w_x\mathbf1_{x=y}$，$F_{xy}=\sum_j f_j(x)f_j(y)$，则
$$
h^2=\tfrac12\sum_{x,y}w_x w_yG_{xy}^2,\qquad
e^2 h^2=\tfrac12\operatorname{tr}[(W-F)G(W-F)G].
\tag{2}
$$
这由副本独立以及 $\mathbb E X_x X_y=\mathbb E Y_xY_y=G_{xy}/2$ 得到。取小盒平均可在平方核有足够控制时使 $e$ 小。若直接取每点一个单点测试使 $e=0$，总测试 $\sum_j f_j$ 的方差通常过大，不能据此宣布归一化四阶间隙。

## 条件判别

固定四坐标的逐点绝对值 $m$。写 $a_x=\langle A H_x\rangle_m$，$b_x=\langle B H_x\rangle_m$，$d_{xy}=\langle H_xH_y\rangle_m$，$c_{xy}=\langle AB H_xH_y\rangle_m$，均非负。置

$$
r=h^{-2}\sum_x w_x\mathbb E_m\min(a_x,b_x),\qquad
L=h^{-2}\sum_{x,y}w_xw_y\mathbb E_m\frac{d_{xy}c_{xy}}{(a_x+b_x)(a_y+b_y)}.
$$

分母零时把对应项定义为零，允许 $L=+\infty$。由[条件字符切换 (3)](character.md)，在每个环境中用 $w_x/(a_x+b_x)$ 作权，分母零时取零。先按 $A,B$ 的正系数展开，随后对外腿和环境分别用 Cauchy–Schwarz 得
$$
r\le 2\sqrt{cL}\qquad (L<\infty).
\tag{3}
$$
这里使用 $\min(a,b)\le 2ab/(a+b)$。也可对分母加预定正则量 $\eta_x$，此时右端再加 $h^{-2}\sum_x w_x\eta_x$，并在 $L$ 中使用正则分母。确实 $\min(a,b)-2ab/(a+b+\eta)\le\eta$。

令 $\sigma_x=1$ 当 $a_x\ge b_x$，其余为 $-1$，令 $J=\sum_x w_x\sigma_xH_x$。因 $d_{xy}\ge0$，
$$
\|J\|_2\le h,\qquad
\mathbb E[J(A-B)]=\mathbb E[H(A+B)]-2rh^2.
$$
故
$$
\|J-(A-B)\|_2^2
\le h^2(e^2-4c+4r).
\tag{4}
$$
这是一个必要的恢复性质。若乘积近似误差小、四阶亏损小且 $L$ 受控，纯粹依赖幅度的符号重着色必须几乎恢复同副本平方。

## 相对旋转

对 $t\in\mathbb R$ 将 $(\theta,\theta')$ 变为 $(\theta+t/2,\theta'-t/2)$，记变换后的各量为 $m_t,J_t,T_t=A_t-B_t$。$H$ 不变，两份自旋的联合分布也不变。由 (1) 以及每份自旋各自的旋转对称性，恰有
$$
\mathbb E T_t T_s=\cos(t-s)\|T_0\|_2^2 .
\tag{5}
$$
令 $\mathcal M$ 为 $m_t$ 在 $t=0,\pi/2,\pi/4,-\pi/4$ 四角共同生成的 $\sigma$ 代数，置
$$
V_*=h^{-2}\sum_{x,y}w_xw_y\mathbb E\,\big|\mathbb E[H_x H_y\mid\mathcal M]\big|\ge1.
$$

对任意四角读数 $Y_t$ 写
$$
\mathcal B(Y)=\mathbb E\big[ Y_0(Y_{\pi/4}+Y_{-\pi/4})+Y_{\pi/2}(Y_{\pi/4}-Y_{-\pi/4})\big].
$$
由四个 $\pm1$ 数的对应括号绝对值等于 $2$，先条件于 $\mathcal M$ 再对 $x,y$ 求和，有 $|\mathcal B(J)|\le 2 V_* h^2$。另一方面 $\mathcal B(T)=2\sqrt2\|T_0\|_2^2$。对两组参数 $(0,\pi/2)$ 和 $(\pi/4,-\pi/4)$ 作 Hilbert 直和，和差矩阵的算子范数为 $\sqrt2$。因此由 (4)

$$
|\mathcal B(T)-\mathcal B(J)|
\le 2\sqrt2\,h^2(2+e)\sqrt{e^2-4c+4r},
$$

这里 $\|T_0\|_2\le\|A+B\|_2\le(1+e)h$。在 $e\le1$ 时还可用 $\|T_0\|_2^2=\|A+B\|_2^2-4ch^2\ge h^2((1-e)^2-4c)$。合起来得到

$$
\boxed{\displaystyle
(1-e)^2-4c\le \frac{V_*}{\sqrt2}+(2+e)\sqrt{e^2-4c+4r}.}
\tag{6}
$$

如果 $L$ 一致有界，$e$ 有一致小上界，且 $V_*/\sqrt2<1-4e$ 留有固定正余量，(3) 与 (6) 即迫使 $c$ 有一致正下界。因 $c\to0$ 时 (3) 给 $r\to0$，代入 (6) 得 $1-4e\le V_*/\sqrt2+o(1)$。若 $\operatorname{Var}(X_{\sum f_j})/h$ 也有一致上界，即给出相应总测试的归一化四阶间隙。

## 正性限制

单独固定 $m_t$ 时 $d_{xy}\ge0$，不能直接推出 $V_*=1$。四个角的共同资料包含逐点的完整相对相位 $e^{i(\theta-\theta')}$，因为 $m_t$ 给出 $\cos(\theta-\theta'+t)$，取其中两个角已够。此时对和角的条件模型含取正负两种符号的边耦合，原来的字符展开不再直接适用。式 (6) 为总变差保留了余量。估计 $L$ 与 $V_*$ 仍为两个未完成的步骤。

## 从平方核到有限个测试

这里说明在实际格点上如何使 (2) 的 $e$ 小而不损失总测试的归一化。设 $\Lambda_R=\{0,\ldots,R-1\}^3$，只在此盒内取 $w_x=1$。在单位立方体上令 $K_R$ 的积分核在面积元 $C_x\times C_y$ 上恒等于 $R^3G_{xy}/a_R$，$C_x=x/R+[0,1/R)^3$，其中 $a_R>0$。假设所取序列的核在 $L^2$ 中相对紧，且范数有一致正下界。此假设只涉及二点函数。

给定任意 $\varepsilon>0$，先固定一个有限的等边立方分割，再按 $x/R$ 把格点分成相应小盒 $B_j$，取 $f_j=\mathbf1_{B_j}/\sqrt{|B_j|}$。格点上 $F$ 是正交投影。把它在分块常值函数空间中的实现记为 $P_R$。则
$$
e^2=\frac{\|(I-P_R)K_R(I-P_R)\|_{\rm HS}^2}{\|K_R\|_{\rm HS}^2}.
$$
这是 (2) 和投影的幂等性。对任意固定分割，格点盒的归一化指示函数在 $L^2$ 下趋于对应连续盒的归一化指示函数，因此 $P_R$ 在算子范数下趋于有限分割的平均投影。逐次二等分形成的投影强趋于恒等，在紧的 Hilbert–Schmidt 核集上左乘后也是一致收敛。故可先选足够细的固定分割，再令 $R$ 足够大，得到 $e\le\varepsilon$。同时若分块数为 $m$，有
$$
\operatorname{Var}(X_{\sum_j f_j})/h
\le \frac{m\,\|G\|_{\rm op}}{\sqrt2\,\|G\|_{\rm HS}}\le m/\sqrt2 .
$$
各块大小与 $R^3/m$ 可比，所以 $\mathbf1_{\Lambda_R}\ge c_mR^{3/2}\sum_j f_j$，逐外腿使用负累积量的非负性即可换回整个固定形状的盒。若需光滑测试，同理用在单位盒上至少为一的固定非负光滑紧支测试作上包络。为在其自身标准差下保留间隙，还要该测试方差与盒方差可比。在平移不变态下把其支撑覆盖以有限个盒的平移，利用非负二点函数与 $L^2$ 三角不等式即得上界。

因此在上述二点紧性假设下，如果已有 $V_*\le \sqrt2-\rho$，$\rho>0$，并且 $L$ 对每个固定分割在该序列上一致有界，则只需选一次分割就能得到固定窗口结论。分割数不必随格距发散。这里没有从二点紧性推出后两个条件。
