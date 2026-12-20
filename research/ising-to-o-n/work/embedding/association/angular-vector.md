# 投影磁化的任意向量测试

采用[振幅混合二阶导数](angular-hessian.md)中有限立方盒、固定外角零、$X_j'=-Y_j$ 的坐标。设
$$
       a=\mathbb E[X_o\mid t],\quad f_j=\mathbb E[X_j\mid t],
       \quad g_j=\mathbb E[Y_j\mid t],\quad t_j=X_j^2,
$$
用 $P_{jk},Q_{jk}$ 记给定振幅后第一、第二色坐标的二点，$C_{oj}=P_{oj}-a f_j$，$D_{jk}=\operatorname{Cov}(X_o,X_j X_k\mid t)$。下标 $a_k$ 是振幅平方偏导，$a_\theta$ 是保持 $t$ 固定时的显式角偏导。上点表示保持自旋固定时的全导数。置
$$
               K=P\circ Q,\qquad U=D\circ Q,
$$
其中 $\circ$ 为矩阵逐项积。$K$ 半正定，$K,U$ 都逐项非负，$U_{jj}=0$。

## 有限盒恒等式

对任意一族 $C^1$ 测试 $H_j(\theta,t)$，逐角有
$$
 \boxed{\begin{aligned}
  2\mathbb E\sum_{j,k}H_j K_{jk} a_k
   &=2\mathbb E\sum_{j,k}U_{jk}\partial_k H_j
     +\mathbb E\sum_j H_j(f_jQ_{oj}+a_\theta f_j g_j)\\
   &\quad-\mathbb E\sum_j(\partial_\theta H_j) C_{oj}g_j
      +\frac d{d\theta}\mathbb E\sum_j H_j C_{oj}g_j .
 \end{aligned}}                                                       \tag{1}
$$
与使用梯度的方式相比，这里既不要求 $\partial_k H_j=\partial_j H_k$，也不要求 $H_j$ 对本点 $t_j$ 的导数有界于统一常数。

事实上令 $Y=\sum H_j X_jY_j$。由给定振幅后的两色独立，
$$
                \mathbb E[(X_o-a)Y]=\mathbb E\sum H_j C_{oj}g_j .
$$
对其直接微分。第一因子微分为 $-Y_o-a_\theta+2\sum a_k X_kY_k$，贡献
$$
       \mathbb E\left[2\sum_{jk}H_j K_{jk}a_k
                     -\sum_j H_j(f_jQ_{oj}+a_\theta f_jg_j)\right].
$$
第二因子的导数中，$\sum H_j(X_j^2-Y_j^2)$ 只读 $t$，与 $X_o-a$ 正交。剩下的贡献为
$\mathbb E\sum (\partial_\theta H_j)C_{oj}g_j-2\mathbb E\sum U_{jk}\partial_k H_j$。
移项即得 (1)。

## 一个固定点的精确读数

对 $H_j=1$ 在固定 $j$、其它位置为零的选择，(1) 说明所有 $a_k$ 投到 $K$ 的一行后恰等于一个端点源和一个角导数。若 $\theta=0$，$g_j=a_\theta=0$。记 $h_x$ 为该盒原外界沿 $e_1$ 产生的场强，即 $\beta$ 乘 $x$ 所接的盒外邻数。则
$$
                   \left.\partial_\theta g_j\right|_{\theta=0}
                          =\sum_x Q_{jx}h_x,
$$
因为第二色此时无场。故对任意非负函数 $B(t)$，对所有 $t_k$、$k\ne j$ 单调不增，在角零处得到
$$
 \boxed{\qquad
    2\,\mathbb E[B(K\nabla a)_j]
       \le\mathbb E\left[B\left(f_j Q_{oj}
                                 + C_{oj}\sum_x Q_{jx}h_x\right)\right].
                 \qquad}                                            \tag{2}
$$
这里先取光滑函数，由 $U_{jj}=0$，不限制 $B$ 对第 $j$ 坐标的变化方向。对有界 Borel 测试，先在其它坐标上作保序平滑，再对第 $j$ 个坐标按有限测度逼近即可。具体地，可将 $B$ 在每个坐标都按区间投影延拓到实轴，用非负光滑核作卷积。内点 Lebesgue 几乎处处收敛，有限盒振幅在内部有密度且端点无质量。无界非负函数再截断。若 $B$ 只读 $t_j$，则 (2) 为等式。

## 归一化后的必要条件

令 $V=(\nabla a)^{\mathsf T}K\nabla a$。取 $w\ge0$ 光滑且非零，支于[角变差判据](angular-cost.md#任意小角区间中的发散)中的开区间 $(0,\theta_*)$。假设该文的强磁化条件，取同一个 $\delta>0$。令 $\psi:[0,1]\to[0,1]$ 光滑，在 $[\delta,2\delta]$ 上为一，在 $[0,\delta/2]$ 上为零。选择
$$
                         H_j=\frac{\psi(a)\,a_j}{\sqrt{1+V}} .
$$
则沿该列有
$$
 \boxed{\quad
 \frac1{m_n}\int w\,\mathbb E\left[
       2\sum_{j,k}U_{jk}\partial_k H_j
                      -\sum_j C_{oj} g_j\,\partial_\theta H_j
                                   \right]d\theta
                         \longrightarrow\infty .
       \quad}                                                        \tag{3}
$$
这里控制不住的只剩测试本身的交叉偏导和显式角偏导，所有无需微分 $H$ 的项都已吸收。

事实上，对任意向量 $H$，令 $\|H\|_K^2=H^{\mathsf T}KH$。给定 $t$ 后，$\sum H_jX_jY_j$ 的二阶矩正是 $\|H\|_K^2$。分别与 $Y_o,1,X_o-a$ 作 Cauchy–Schwarz 得
$$
       \left|\sum H_j f_jQ_{oj}\right|\le\|H\|_K,\qquad
       \left|\sum H_j f_j g_j\right|\le\|H\|_K,\qquad
       \left|\sum H_j C_{oj}g_j\right|\le\|H\|_K .
$$
对所选 $H$ 有 $\|H\|_K\le\mathbf1_{\{a>\delta/2\}}$，其期望至多 $2m_n/\delta$。又在 $w$ 的支撑上 $|a_\theta|\le(\tan\theta)a$，由非负场射线上的 GHS 凹性。把 (1) 乘 $w$ 积分，最末的全导数转给 $w$，便知除 (3) 中两项外，右侧都是 $O_w(m_n)$，常数还可依赖 $\delta$。

左侧是 $2\int w\,\mathbb E[\psi(a)V/\sqrt{1+V}]\,d\theta$。给定振幅后，$\dot a-a_\theta$ 的二阶矩为 $4V$，而 $a_\theta\le0$。所以 $\mathbb E[(\dot a)_+\mid t]\le2\sqrt V$。取 $w$ 有统一正下界的小区间，使用[正变差的发散](angular-cost.md#任意小角区间中的发散)，并用 $V/\sqrt{1+V}\ge\sqrt V-1$，得到左侧除以 $m_n$ 趋于无穷。这就证明 (3)。

只用 $(\partial_\theta H)^{\mathsf T}K(\partial_\theta H)$ 的平方根和 $\sum_{jk} U_{jk}(\partial_k H_j)_+$ 也能上界 (3) 的积分。因而若能在这一强水平带上同时给两项 $O(m_n)$ 的积分上界，就能排除强磁化条件。式 (2) 的递减测试本身没有给出这两个估计。
