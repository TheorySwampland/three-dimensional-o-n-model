# 沿闭迹削弱时的两键协方差差值

[温区判据](../criterion.md)把问题归结到单点响应沿删迹放大的程度。这里用[二访三角界](triangle.md)把它改成两个实际访问点之间的能量协方差问题。可容许的误差乘子超过对数平方，但控制两键差值的假设仍待证明。

## 足够的两点比较

设 $[a,b]\subset(\beta_\chi,\beta_m)$ 是三维假设温带中的正紧区间。取全空间零场点积 $G_b$，写
$$
 h_n=2^{-n},\qquad d_k=2^{-2k}\sum_{x\in Q_{2^k}}G_b(x),\qquad k_n=\lfloor n/6\rfloor .
$$
以下固定 $\beta\in[a,b]$，$h=h_n$，用全空间正场 $M=M_\beta(h)$、$T(x)=\langle Y_0Y_x\rangle_{\beta,h}$、$\chi=M/h$、$B=\sum_x T(x)^2$，以及最近邻点积 $g(t)$。置
$$
 b_* = h M + \beta[g(2h)-g(0)],\qquad q_*=b_* /(h M).
$$
此处从零场起算能量差，场强 $h$ 仍是根闭迹的取样场。

对有限自由立方盒中按 $\nu=\nu_{0,h}^\Lambda$ 取得的闭迹，写剩余半径 $r$、$\ell_v=1-r_v^2$，$s_v(t)=1-t(1-r_v)$。在普通键 $e=xy$ 上记
$$
 C_e=\cos(\theta_x-\theta_y),\qquad
 J_e(t)=\beta s_x(t)s_y(t),\qquad
 A_e(t)=-J'_e(t)\ge0 .
$$
用 $H_t^u(e,f)$ 表示耦合 $J(t)$、各点场 $u s_v(t)$ 下的 $\operatorname{Cov}(C_e,C_f)$。给键 $e,f$ 定义
$$
 K(e,f)=\sum_{x\in e,y\in f}G_b(x-y),\qquad
 N_t(e,f)=\big[H_t^0(e,f)-H_t^{2h}(e,f)\big]_+ .
$$
两个键可相同。若在候选温带中一组正测度的温度上，对所有充分小二进场、所有充分大的自由盒，沿几乎所有闭迹和插值参数有
$$
 N_t(e,f)\le C_\beta d_{k_n}^{-2} b_* K(e,f),                             \tag{1}
$$
则该温带不能存在。实际只需闭迹平均形式。由于 $n d_{k_n}\to0$，(1) 中允许的 $d_{k_n}^{-2}$ 比 $\log^2(1/h_n)$ 高出无界倍数。

更精确地，固定任意 $K_0>0$，仅保留超出 (1) 门槛的部分，
$$
 \mathcal C_{K_0}(h)=\liminf_{\Lambda}
 \int d\nu\int_0^1(1-t)\sum_{e,f} A_e(t) A_f(t) N_t(e,f)
 \mathbf1_{\{N_t(e,f)>K_0 d_{k_n}^{-2} b_* K(e,f)\}}\,dt.
$$
若中间带存在，则在 $[a,b]$ 几乎处处，任意 $0<\epsilon<1/5$ 都有
$$
 \boxed{\quad
 \liminf_{N\to\infty}\frac1N\#
  \{1\le n\le N:\mathcal C_{K_0}(h_n)>\epsilon(\log 2) M_\beta(h_n)^2\}
 \ \ge\ \frac{1/5-\epsilon}{1-\epsilon} .
 \quad}                                                               \tag{2}
$$
可在同一满测集取所有 $K_0$，用整数单调逼近即可。

## 只留下协方差下降的部分

令 $P(t)=\log Z(s(t);2h)-\log Z(s(t);0)$，$D_*=P(0)-P(1)$。逐场的磁化单调性给 $0\le D\le D_*$，其中 $D$ 是从 $h$ 到 $2h$ 的增压损失。Taylor 公式给
$$
 D_*=-P'(0)-\int_0^1(1-t)P''(t)\,dt.
$$
$J''_e=2\beta(1-r_x)(1-r_y)\ge0$，所以 $P''$ 中带此因子的项非负。含至少一条场边的协方差只在大场配分中出现，两份一阶导数同为非正，系数和协方差均非负。故
$$
 D\le -P'(0)+\int_0^1(1-t)\sum_{e,f} A_e(t)A_f(t) N_t(e,f)\,dt.           \tag{3}
$$
起始响应按[一访界](../closed.md)有
$$
 \limsup_\Lambda\int[-P'(0)]d\nu\le C b_* B.
$$
确实，场项至多 $4hM\sum_x\ell_x$，普通键项由各端的 $\ell_x$ 乘未削弱的该键能量差控制。先限在固定盒内取逐点极限，余项用能量差有界和正场横向核平方和的一致小尾，见[有限图损耗](../criterion.md#有限图损耗与两个局部尺度)。

## 沿轨迹的单份点积权

普通键强度导数满足 $A_{xy}\le\beta(\ell_x+\ell_y)$。在 $G_b$ 中将端点沿一条边移动至多损失固定常数，可用[带荷三角乘积](../../infrared/charged.md)及孤边下界。因而
$$
 \begin{aligned}
 \int\sum_{e,f} A_e(t)A_f(t)K(e,f)\,d\nu
 &\le C\int\sum_{x,y}\ell_x\ell_y G_b(x-y)\,d\nu\\
 &\le C\sum_{x,y}T_{0x}^\Lambda T_{0y}^\Lambda T_{xy}^\Lambda G_b(x-y) .
 \end{aligned}                                                        \tag{4}
$$
最后一步来自[正场二访](triangle.md)。每条 $T^\Lambda$ 都取未削弱图。右侧至多是
$$
 C\sum_x(T_{0x}^\Lambda)^2\;
     \sup_x\sum_y T_{xy}^\Lambda G_b(x-y).
$$
无需平移不变性。各行和至多 $\chi$，各项至多 $G_b(x-y)/2$。与[横向平方和的估计](../criterion.md#横向平方和)相同，在 $R=\sqrt{\chi/d_{k_n}}$ 处分段，得到
$$
 \sup_x\sum_y T_{xy}^\Lambda G_b(x-y)
 \le C\big[2^{k_n}+R d_{k_n}^2+\chi d_{k_n}/R\big]
 \le C\sqrt\chi\,d_{k_n}^{3/2}.
$$
初段可吸收是因为 $\chi\gtrsim 2^{2n/3}$，而 $d_k\gtrsim_b 2^{-k/2}$。同一上界适用于 $B$。故 (4) 的盒上极限至多 $C\chi d_{k_n}^3$，一致于插值参数。特别是对按每个访问点 $x$ 计入的增压损失，允许用 $b_* d_{k_n}^{-2}$ 乘 $1+\sum_y\ell_y G_b(x-y)$ 控制，再乘 $\ell_x$ 求和。

## 频率限制

由 (3)、(4) 和[正场损耗下界](../criterion.md#有限图损耗与两个局部尺度)，
$$
 \lambda_n:=\log\frac{M_\beta(2h_n)}{M_\beta(h_n)}
 \le \frac{\mathcal C_{K_0}(h_n)}{M^2}
     + C(1+K_0) q_* d_{k_n}.
$$
这里起始响应的份额至多 $Cq_* B/\chi\le C'q_*d_{k_n}$。按[零场到正场增压的温度积分](../../lee/pressure.md#压强预算)，$\int_a^b q_*\,d\beta\le C(1+n)$。因 $\sum_k d_k<\infty$，
$$
 \sum_n q_* d_{k_n}/n<\infty
$$
几乎处处成立，故最后一项对前 $N$ 个指标的平均趋零。已知 $0\le \lambda_n\le\log2$，而[磁化五次方上界](../field.md)给其下平均至少为 $(\log2)/5$。不满足 (2) 中事件的指标，对下平均的贡献按每项 $\epsilon\log 2$ 另加前述可忽略误差计。其余指标按每项 $\log 2$ 计，得 (2)。

即使背景场趋于零，(1) 仍牵涉已经随闭迹改变的图。单独用 $H_t^0(e,f)\le C K(e,f)^2$ 虽能得到额外一份空间衰减，却丢掉小场因子 $b_*$。反过来，因 $\langle C_e C_f\rangle$ 随场增强，$N_t(e,f)$ 至多是两条键在当前图上的点积增量之和，但该界没有保留 $K(e,f)$。两者尚未合成 (1) 要求的乘积。
