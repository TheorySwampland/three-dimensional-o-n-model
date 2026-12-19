# 两端有效核的对数凹性与二次球谐

## 结论

取任意有限的铁磁 $O(N)$ 球面图，$N\ge2$，零外场，自由单点均匀先验。保留两个指定端点的自旋 $e,f$，积分掉其余自旋。允许把两组点分别锁为同一方向 $e$ 和同一方向 $f$，也允许只给内部各点加 $A_i e+B_i f$ 的场，$A_i,B_i\ge0$。直接端点作用写成 $J_* e\cdot f$，$J_*\ge0$。令 $t=e\cdot f$，$k(t)$ 为这样得到的有效权，归一到
$$
 \int_{-1}^{1}k(t)\,d\nu_N(t)=1,
 \qquad d\nu_N(t)=c_N(1-t^2)^{(N-3)/2}\,dt .
$$
这里 $\nu_N$ 是两个独立均匀方向的内积律，$c_N$ 只作归一化。则

$$
 \boxed{\quad (\log k)'\ge0,\qquad (\log k)''\le0\quad(-1<t<1).\quad}
 \tag{1}
$$

写两端的前两个归一化球谐读数为
$$
 \tau_1=\int t k(t)\,d\nu_N(t),\qquad
 \tau_2=\int\frac{Nt^2-1}{N-1}\, k(t)\,d\nu_N(t).
$$
则
$$
 \boxed{\qquad 0\le\tau_2\le\tau_1^2.\qquad}
 \tag{2}
$$

特别地，两端点的点积二点函数为 $\tau_1$。$\tau_2$ 对应无迹二次张量，若 $S,T$ 是两端自旋，则
$\mathbb E[T T^{\mathsf T}-I/N\mid S]=\tau_2(SS^{\mathsf T}-I/N)$。因转动不变性，左边只能是右侧的常数倍，收缩 $S S^{\mathsf T}$ 即得倍数。

## 两个方向的均值

设 $m_i$ 是给定 $e,f$ 时的内部点自旋均值，$-1<t<1$。由对称性写成
$$
 m_i=x_i(t)e+y_i(t)f .
$$
这里两个系数均非负且都不增。证明如下。

先取 $N\ge4$。选单位方向 $Z$ 正交于 $e,f$，写
$K_{ij}=\langle (Z\cdot s_i)(Z\cdot s_j)\rangle$。
利用 $e,f$ 平面内的方向与 $Z$ 方向间的无穷小旋转得
$x_i=\sum_j K_{ij} A_j$、$y_i=\sum_j K_{ij} B_j$。
确切地，对任意单位向量 $v\in\operatorname{span}\{e,f\}$，作 $v,Z$ 平面的旋转，微分 $Z\cdot s_i$ 的积分，得到
$v\cdot m_i=\sum_j K_{ij}(A_j v\cdot e+B_j v\cdot f)$。
给定其余坐标后，含 $Z$ 的两个未受场坐标是变半径零场 XY，故 $K_{ij}\ge0$。固定 $e$，将 $f$ 在此平面内以单位角速度转动。由[余维二的协方差支配](../../ising-ii/lorentz.md#共同余维二时的全矩阵上界)，
$$
 \left|\frac{d m_i}{d\theta}\right|
 \le\sum_j B_j\|\operatorname{Cov}(s_i,s_j)\|_{\rm op}
 \le\sum_j B_j K_{ij}=y_i .                                      \tag{3}
$$

$N=2,3$ 时以 $e$ 为 $X$ 轴，$f=(\cos\theta,\sin\theta)$，$0<\theta<\pi$。垂直于 $e$ 的平面内均值为 $y_i\sin\theta\ge0$，这也可由保留该轴的符号得到正场 Ising 看出。用[斜场微分比较 (7)](../../ising-ii/semicircle.md#圆周和三分量的另一种微分证明)，取其中的垂直场 $B_j\sin\theta$，除以 $\sin\theta$ 后得到 (3)。部分 $B_j=0$ 可由连续性处理。换 $e,f$ 即得 $x_i\ge0$ 和对应的微分界。该步在 $N=2,3$ 不需要两个额外方向。

以下撇号对 $t$ 微分，$t=\cos\theta$，$\dot f= d f/d\theta$。因为 $\dot f\cdot e=-\sin\theta$、$\dot f\cdot f=0$，直接展开 (3) 得
$$
 (x_i')^2+(y_i')^2+2t x_i' y_i'+2y_i x_i'\le0 .                    \tag{4}
$$
前三项是正定二次型，故 $x_i'\le0$，在 $y_i=0$ 时两个导数均为零。换 $e,f$ 得 $y_i'\le0$。最后固定 $f$ 转动 $e$，对有效权微分，
$$
 (\log k)'(t)=J_*+\sum_i A_i y_i(t)=J_*+\sum_i B_i x_i(t).
$$
从而得到 (1)。

## 球谐估计

令 $\mu= k\nu_N$。取唯一的 $b\ge0$ 使 $d\lambda_b=e^{bt}d\nu_N/\int e^{bt}d\nu_N$ 与 $\mu$ 均值相同。存在唯一性来自指数倾斜的均值严格递增，从零趋于一，而 $k$ 正且不减。由 (1)，似然比 $d\mu/d\lambda_b$ 对数凹。若两律不同，取该比值至少为一的区间 $[r,s]$，则
$$
 (t-r)(t-s)(d\mu-d\lambda_b)\le0 .
$$
积分并用质量与一阶矩相等得 $\int t^2d\mu\le\int t^2d\lambda_b$。

对指数倾斜记 $m=\int t\,d\lambda_b$、$q=(N\int t^2d\lambda_b-1)/(N-1)$。$b>0$ 时分部积分得
$$
 m/b=(1-\textstyle\int t^2d\lambda_b)/(N-1).
$$
右侧不增，因为 $|t|$ 的密度对先验成比例于 $\cosh(b|t|)$，增大 $b$ 时密度比随 $|t|$ 不减。故 $m'=\int t^2d\lambda_b-m^2\le m/b$，即 $q\le m^2$。$b=0$ 时由球面对称性相等。于是 $\tau_2\le\tau_1^2$。

## 保留至少两条跨端链的代价

由[球面配对与两端角权](../../os/vector/angle.md#任意分量数的角度界)，
$$
 k(t)=\sum_{j\ge0} b_j t^j,\qquad b_j\ge0 .
$$
指数展开及各内部点的局部配对中，$j$ 就是两端之间的开放链数，直接端点边也作一条。两端积分后只保留偶数 $j$。记 $m_j=\int t^j d\nu_N$，对偶数 $j$ 有 $m_{j+2}/m_j=(j+1)/(N+j)$。因此
$$
 \tau_2=\sum_{j\ge2,\,j\text{ 偶}} b_j m_j\frac{j}{N+j}
 \ge \frac{2}{N+2}(1-b_0)\ge0.
$$
这也补完了 (2) 的下界，并给出
$$
 \sum_{j\ge2,\,j\text{ 偶}} b_j m_j\le\frac{N+2}{2}\tau_1^2,\qquad
 b_1\le N\tau_1 .                                                  \tag{5}
$$
对于已知 $\tau_1\le1/\sqrt{N+2}$ 的核，$b_0\ge1/2$。由原点的凹切线，$k(t)\le b_0\exp(b_1 t/b_0)$，在 $t=1$ 减去 $b_0+b_1$ 即得
$$
 \sum_{j\ge2} b_j\le C_N\tau_1^2,
 \qquad C_N=N^2\exp(2N/\sqrt{N+2}).
 \tag{6}
$$
因此小传递时全部高阶跨端项的系数和也能控制，(6) 不需要再对两端方向积分。对较大 $\tau_1$，统一的是积分后的 (5)。完全锁定两端时 $k(1)$ 可趋于无穷，不应将 (6) 的范围去掉。

## 条件均值的系数

沿用 (3) 前的分解 $m_i=x_i e+y_i f$。$k x_i,k y_i$ 各自的幂级数系数非负。事实上在带一条 $i$ 腿的未归一化矩中，由该腿出发的开放链必接 $e$ 或 $f$，余下的跨端链每条给一个 $t$。同有效角核的指数展开，在每个有限复盘上可绝对求和。因此令 $b,d$ 表示方向为 $e,f$ 的两个端点，$g$ 表示两端也参与积分的全图点积二点函数，则
$$
 g_{ib}=\int (x_i+t y_i)k\,d\nu_N\ge k(0)x_i(0),
 \qquad g_{id}\ge k(0)y_i(0).                                    \tag{7}
$$

若 $\tau=\tau_1=g_{bd}$ 足够小，由 (5)、(6) 有 $1-k(0)=O_N(\tau^2)$、$\|k-1\|_\infty=O_N(\tau)$，可取 $\inf k\ge1/2$。对 $x=x_i$，
$$
 |k(t)x(t)-k(0)x(0)|\le k(1)x(1)-k(0)x(0)
 \le (k(1)-k(0))x(0).
$$
第一步用非负幂系数，第二步用 $x$ 不增。故 $\|x-x(0)\|_\infty\le C_N\tau x(0)$，同理替换成 $y=y_i$。用 (7) 代回积分，
$$
 |x(0)-g_{ib}|+|y(0)-g_{id}|\le C_N\tau(g_{ib}+g_{id}).
$$
特别地，
$$
 \sup_{e,f}|m_i(e,f)-g_{ib}e-g_{id}f|\le C_N\tau(g_{ib}+g_{id}).
 \tag{8}
$$
在共线方向处均值按连续性读取。另由 $k x_i$ 的非负幂系数及 $x_i$ 不增，$0\le t<1$ 时
$$
 0\le -x_i'(t)\le x_i(t) (\log k)'(t),\qquad
 (\log k)'(t)\le b_1/b_0\le 2N\tau .
 \tag{9}
$$
对 $y_i$ 同样成立。
