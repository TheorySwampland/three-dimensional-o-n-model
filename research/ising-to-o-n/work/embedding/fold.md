# 负余弦区间的折叠

沿用[逐点端角力矩](../continuity/torque.md)的有限图及端点 $A,B$。令
$$
 \varphi_j(\theta)=Z_j(\theta)/Z_j(0),\qquad
 H(\theta)=\varphi_F(\theta)-\varphi_P(\theta)
          =\varphi_F(\theta)(1-e^{-F_B(\theta)}).
$$
由[实相位比较](../lee/phase/rayleigh.md)，$H\ge0$。取各端角在 $[-\pi,\pi]$ 中的代表。下文先比较未除以 $\varphi_F$ 的差，再对单一端角给出已归一化的压强估计。

## 多端

记 $\psi_i=\min(|\theta_i|,\pi/2)$，则
$$
 \boxed{\quad
 H(\theta)\le H(|\theta|)\le\frac{2}{1-e^{-1}}H(\psi)
 \le C\varphi_F(\psi)\sum_i t_i\psi_i^2 .
 \quad}                                                       \tag{1}
$$
最后一步用力矩上界。这里 $t_i=-\operatorname{Cov}_P(Q_i,Q_B)$ 在全部端角为零时读出。

用[双角配对](../ising-i/return.md#两个端角配分之比)，原来的 $F,P$ 两份角分别写作 $\alpha+\delta,\alpha-\delta$。$B$ 端先在 $P$ 上用有限正场，故只出现竖边 $v\cos(\alpha-\delta)$。$A$ 点在两层各保留同样多的半边，其指定角为两份原角的半和、半差。固定端点上用半和与半差没有二重覆盖的歧义，因为两层在同一点有相同的半边数。对每条原边展开
$\exp(2J\cos\nabla\alpha\cos\nabla\delta)$，内点两层分别按圆周偶矩配对，沿开迹得到两端方向向量的点积，沿闭迹取迹。所有零角权均非负，按 $Z_F(0)Z_P(0)$ 归一。

记 $c_i=\cos(\theta_i/2)$、$s_i=\sin(\theta_i/2)$，对端点为 $i,k$ 的开迹 $e$ 写
$$
 d_e=c_i c_k+s_i s_k,\qquad b_e=c_i c_k-s_i s_k .
$$
不论两端是否同号，精确表示为
$$
 H(\theta)=\mathbb E\left[
 \prod_{e\text{ 同层}}d_e
 \left(\prod_{e\text{ 跨层}}d_e-\prod_{e\text{ 跨层}}b_e\right)
 \right].                                                      \tag{2}
$$
这是因为第一项两端角的分配是 $F$ 给 $\theta$、$P$ 给零，第二项交换这两种分配。把乘积展开成 $c_i,s_i$ 的单项式，跨层部分只保留选取奇数个 $s_i s_k$ 的项，所有系数非负。又每个 $c_i\ge0$，所以换成 $|\theta|$ 后不减。

现取 $0\le\theta_i\le\pi$。截断后的对应量加撇。对任意一条开迹，
$$
 |b_e|\le d_e\le d'_e,\qquad
 0\le b'_e\le d'_e,\qquad
 0\le d_e-b_e=2s_i s_k\le 2(d'_e-b'_e).
$$
第二个不等号用截断不增角差，末式用 $s_i\le\sqrt2\sin(\psi_i/2)$。置 $u_e=1-b'_e/d'_e\in[0,1]$，这里只对跨层开迹求和。原跨层乘积差可直接估为 $2\prod d'_e$，也可按各因子望远镜化估为 $2(\sum u_e)\prod d'_e$。截断后的跨层乘积差则至少为
$$
 (1-e^{-\sum u_e})\prod d'_e\ge
 (1-e^{-1})\min(1,\textstyle\sum u_e)\prod d'_e .
$$
乘上同层因子后取期望。最后将 $B$ 的正场强度送到无穷，便是固定端点的 (1)。若 $B$ 本来是只在 $P$ 加场的标签，无须作此极限。

## 一个共同端角

取 $I\subset A$，给 $I$ 共同的角 $\theta$，其余角仍固定到零。用 $H(\theta),\varphi_j(\theta)$ 简记这些读数，置
$$
 S=-\varphi_F''(0),\qquad t_I=\sum_{i\in I}t_i,\qquad
 D_I=\varphi_F''(0)-\varphi_P''(0).
$$
从 (2) 直接读出
$$
 \varphi_F(\theta)=\mathbb E(\cos(\theta/2))^K,\qquad
 \varphi_P(\theta)=\mathbb E(\cos(\theta/2))^K(\cos\theta)^L,
                                                                    \tag{3}
$$
其中 $K$ 计一端在 $I$ 的开迹，恰有一端在 $I$ 才计。$L$ 计两端都在 $I$ 的跨层开迹。于是 $D_I=\mathbb E L\in[0,t_I]$。最后一个上界也可由[全部端角的下降矩阵](release.md#一整板的望远镜化)逐项非负及行和为 $t_i$ 得到。由 $1-(\cos\theta)^L\le2\mathbf1_{L>0}$，
$$
 0\le H(\theta)\le 2 H(\pi/2)
   \le C t_I e^{-S}\qquad(\pi/2\le|\theta|\le\pi).             \tag{4}
$$
后一不等式用了[端荷弦长下界](phase.md)及逐点力矩。若正场送到无穷，(3) 的右边可用有限场极限理解，(4) 是直接的有限图量。

因此放开这一个共同端角的实际损失 $\delta_I$ 满足
$$
 \boxed{\qquad
 0\le\delta_I=\log\frac{\int\varphi_F(\theta)d\theta}
                           {\int\varphi_P(\theta)d\theta}
 \le C\log\left(1+\frac{t_I}{1+S}\right).
 \qquad}                                                      \tag{5}
$$
小角区间有 $H(\theta)\le C t_I\theta^2 e^{-S(1-\cos\theta)}$，合并 (4) 后 $\int H\le C t_I(1+S)^{-3/2}$。由[实角两侧界](phase.md)，$\int\varphi_F\asymp(1+S)^{-1/2}$，$\int\varphi_P\asymp(1+S+D_I)^{-1/2}$。当 $t_I/(1+S)$ 充分小时，先估 $1-e^{-\delta_I}$ 再取对数，其余情形直接用两侧估计比值即可。负余弦部分对 $1-e^{-\delta_I}$ 的贡献至多 $C t_I\sqrt{1+S}e^{-S}$，没有独立的尾概率项。此处无须限制 $B$ 上的度数、总场强或点数。

当 $I$ 只有一个点时，(5) 真正放开该自旋。$I$ 有多个点则仍保留共同角约束。对许多彼此独立的端角直接积分 (1) 时，$\varphi_F(\psi)$ 的积分与 $\varphi_F(\theta)$ 的积分之比尚未控制。逐个使用 (5) 又会改变剩余各端口的 $t_i$。
