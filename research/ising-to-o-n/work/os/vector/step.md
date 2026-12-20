# 单标号导数的次线性方差和局部耗散

沿用[单标号导数](share.md)的有序态、$m,c,\mathbb P_m,M_n,d(p),\ell_p$。写
$$
 H_i(p)=\ell_p(X_i)/m_i^p,\qquad F_i(p)=d(p)+H_i(p).
$$
有 $|H_i(p)|\le c$，$M_n=F_{i_n}(p(n))$。以下结论允许纵向振幅非零。

## 方差

有
$$
    \lim_{n\to\infty}n^{-1}\mathbb E_m M_n^2=0 .                      \tag{1}
$$
证明取[双标号导数](trail.md)的 $R_n$，初始点取相同的 $i$。在该文的 $\mathbb Q$ 下，$R_n/\sqrt n\to0$ 依概率。确实将过程停于半径 $\lceil\delta n\rceil$，则到时间 $n$ 已到达该半径的概率趋零，因为[速度为零](trail.md#速度为零)。由停时二阶界，停后绝对值超过 $\epsilon\sqrt n$ 的概率上极限至多 $C\delta/\epsilon^2$，再送 $\delta\downarrow0$ 即可。限制到不配完事件，按[两路径律等价性](splice.md#两个端点都不返回)转回 $\mathbb P_m$，同样依概率收敛。此时 $R_n$ 始终读未完成式。

在 $\mathbb P_m$ 下记 $l=i_n,p=p(n)$，则
$$
          R_n-d(p)=\ell_p(X_i X_l)/\nu_p(X_i X_l).
$$
分子由[两轴估计](energy.md#仿射单点权)及 $A_j^p=c m_j^p$ 一致有界，分母倒数[一致依概率紧](trail.md#任意固定的末端改动)。故由 $|M_n-d(p)|\le c$，$M_n/\sqrt n\to0$ 依概率。单标号过程每步增量有统一确定上界，Azuma 不等式给 $M_n/\sqrt n$ 的一致高斯尾，证得 (1)。同样，对任何固定有限指数 $a>0$，
$$
                 n^{-a/2}\mathbb E_m\max_{j\le n}|M_j|^a\to0.
$$
这可先对二阶矩用 Doob 不等式，再用最大值的 Azuma 尾。

## 在移动点修改任意固定窗

对固定有限 $S\subset\mathbb Z^3$ 记 $\mathcal P(S)$ 为在 $S$ 外恒一的点削弱。以 $q^{(l)}_x=q_{x-l}$ 记平移。对每个 $v\in\mathbb Z^3$ 及 $a\in(0,1)$，有
$$
 \boxed{\quad
 \lim_{T\to\infty}\frac1T\sum_{n<T}
 \mathbb E_m\sup_{\substack{q\in\mathcal P(S)\\q\ge a}}
       |F_{l+v}(p q^{(l)})-F_l(p)|^2=0 .
 \quad}                                                             \tag{2}
$$
这里 $p,l$ 始终取第 $n$ 步的状态。特别对每个固定有限 $S$，
$$
 \lim_{T\to\infty}\frac1T\sum_{n<T}\mathbb E_m
   \left[\sup_{q\in\mathcal P(S)}
          |d(p q^{(l)})-d(p)|-2c\right]_+^2=0 .                         \tag{3}
$$
(3) 中的 $2c$ 与 $S$ 无关。

事实上，由 (1) 和鞅的增量正交，对每个固定 $b$ 有
$T^{-1}\sum_{n<T}\mathbb E_m|M_{n+b}-M_n|^2\to0$。现在预先指定从 $l$ 出发长度 $b$ 的延伸，限制每步参数在 $[a,1]$。由[移动窗的局部重数比较](trail.md#任意固定的末端改动)及单标号转移，给定已有前缀时，该指定延伸的条件密度在整个参数立方体的下确界具有依概率紧的倒数。因而在 $n$ 于 $0,\ldots,T-1$ 中等概率抽取、延伸参数独立均匀抽取时，增量仍依概率趋零。

改为参数上确界时，$d$ 关于每一有限点削弱的导数一致有界，见[单步界](share.md#单步界)。对 $H_{l+v}$ 的导数，用商法则后只需控制
$$
       \ell_w(X_{l+v}),\quad \ell_w(G),\quad \ell_w(X_{l+v}G),
                       \qquad (m_{l+v}^w)^{-1},
$$
其中 $w$ 为改后的削弱，$G$ 是有界系数的固定多条局部边点积之和。前三项由[两轴单项式界](energy.md#仿射单点权)一致有界，后一项在参数立方体上一致依概率紧，仍用有限重数比较。故 Lipschitz 常数紧，参数上确界依概率趋零。取遍访 $l+S$、每点至少离开一次而在 $l+v$ 结束的延伸，在额外步上取参数一，即得 (2) 的依概率版本。整个上确界还有确定上界，只需用 $|H|\le c$ 和有限次改动 $d$ 的一致导数界，所以也有 (2) 的二阶收敛。最后用 $|H|\le c$，并按 $d$ 的导数界将每个小于 $a$ 的参数改成 $a$，误差 $O(|S|a)$。先固定 $S$ 再送 $a\downarrow0$，得到 (3)。

## 一步充分条件

给定状态 $(i,p)$，以 $P_{i,p}(j,du)$ 记[单标号转移](escape.md#无限路径上的绝对连续性)，令 $p^u$ 为把 $p_i$ 乘 $u$。记
$$
 \begin{aligned}
 V(i,p)&=\sum_j\int |F_j(p^u)-F_i(p)|^2 P_{i,p}(j,du),\\
 B(i,p)&=\sum_j\int (d(p^u)-d(p))P_{i,p}(j,du).
 \end{aligned}
$$
后一项只需测试一个星形邻域。令 $C_i=\beta p_i\sum_{k\sim i}p_k s_i\cdot s_k$，则
$$
 B(i,p)=-\int_0^1 P_{i,p}\{u\le t\}\,\ell_{p^t}(C_i)\,dt .             \tag{4}
$$
由 $d$ 的导数公式和 Fubini 直接可见。对任意 $T$，
$$
 \begin{aligned}
   \sum_{n<T}\mathbb E_m V(i_n,p(n))
                  &=\operatorname{Var}_m M_T,\\
   \left|\sum_{n<T}\mathbb E_m B(i_n,p(n))\right|
                  &=|H_i(\mathbf1)-\mathbb E_m H_{i_T}(p(T))|
                  \le 2c .
 \end{aligned}                                                       \tag{5}
$$
所以只要对某个固定实数 $b$，满足
$$
       \sum_{n\ge0}\mathbb E_m[ V(i_n,p(n))-b B(i_n,p(n)) ]_+
                                      <\infty ,
$$
便有单腿导数的二阶一致上界，从而由[单标号判据](share.md)得 $a_L=0$。取 $b$ 的任一符号均可。反过来，若 $a_L>0$，则 (5) 首式左端随 $T$ 趋于无穷，同时由 (1) 为 $o(T)$。这里未证一步漂移的符号或所需的可和估计。
