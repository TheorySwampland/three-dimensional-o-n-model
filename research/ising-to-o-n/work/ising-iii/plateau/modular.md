# 有限态转移对数的 Hilbert–Schmidt 局域性

这里的 Hilbert 空间范数取**归一化 Hilbert–Schmidt 范数**，不是低能态范数。给出一个有限体积一致的准局域性定理。横向相互作用每条边至多 $0.248$，每点至多四条边。包含立方格 Ising 沿一根轴的平面转移在此耦合范围内的情形。没有在这里证明临界点落在此范围内。连续 XY 单点空间与一般较强横键尚未覆盖。

## 设定与结论

在正方格有限子图 $\Lambda$ 上，每点为有限维 Hilbert 空间。取任意严格正的单点矩阵 $V_x$，并取支在横边 $e$ 的两点自伴算子 $D_e$，满足 $\|D_e\|\le1$ 且相互对易。置
$$
V=\bigotimes_x V_x,\qquad B=\sum_{e}J_eD_e,\qquad
T=e^{B/2}V e^{B/2},\qquad H=-\log T .
$$
应用于 Ising 时可取 $D_{\{x,y\}}=Z_xZ_y$，$Z=\operatorname{diag}(1,-1)$，$V_x(\sigma,\sigma')=\exp(\beta_{\rm v}\sigma\sigma')$，$\beta_{\rm v}>0$。标量归一只改变 $H$ 的常数项。

把算子空间看作配有归一化迹内积 $\langle X,Y\rangle=\mathrm{tr}(X^*Y)$ 的 Hilbert 空间，写其范数为 $\|\cdot\|_2$。记 $P_x$ 为把第 $x$ 点换成归一化部分迹乘恒等的正交投影，$Q_x=I-P_x$。令 $\mathbf T X=TXT^{-1}$，定义
$$
M_s=(I-e^s\mathbf T)(I+e^s\mathbf T)^{-1},\qquad s\in\mathbb R.
$$
下文的 $\mathbf T$ 是**相似作用**，不是左右同时乘 $T$ 的转移。

若 $|J_e|\le b=0.248$，则有与体积、单点维数、$V_x$ 谱、$s$ 无关的 $c,C>0$，对任一支在 $A$ 中的 $X$，
$$
\boxed{\quad
 \|Q_x M_s X\|_2\le C e^{-c\,\operatorname{dist}(x,A)}\|X\|_2 .
 \quad}
\tag{1}
$$
此外，若各 $V_x$ 条件数统一有界，则可以分解
$$
 H-\mathrm{tr}(H)I=\sum_{x\in\Lambda} H_x,\qquad
 \|H_x\|_2\le C,\qquad
 \|H_x-E_{B_r(x)}H_x\|_2\le C e^{-c r}.
\tag{2}
$$
这里 $E_U=\prod_{z\notin U}P_z$，常数可依赖条件数上界。对一般有界度四图，(1) 不变，(2) 所用的体积增长在正方格上成立。

## 切去一点的耦合

$\mathbf T$ 在算子 Hilbert 空间上自伴严格正，故 $M_s$ 为自伴收缩。令 $\mathbf D_e X=[D_e,X]$。由于各横键对易，
$$
\partial_{J_e}\mathbf T=\tfrac12(\mathbf D_e\mathbf T+\mathbf T\mathbf D_e),\qquad
\partial_{J_e}M_s=\tfrac12(M_s\mathbf D_e M_s-\mathbf D_e).
\tag{3}
$$
后式由逆算子的微分及 $I+M_s=2(I+e^s\mathbf T)^{-1}$ 得出。这是在算子空间中对所有能量差同时作一次有界变换。单层上的相关 resolvent 公式见[半层表示](../../ward/flux/dual.md)。

令 $\|X\|_2=1$，$f_x=\|Q_x M_s X\|_2$。若 $\operatorname{dist}(x,A)\ge2$，沿边 $e=\{x,y\}$ 有 $\mathbf D_e X=0$。算子 $\mathbf D_e$ 的范数至多为二，并消去 $P_xP_y$ 的像。于是
$$
\begin{aligned}
\|\partial_{J_e}(Q_x M_s X)\|_2
&\le \|(I-P_xP_y) M_s X\|_2\\
&\le (f_x^2+f_y^2)^{1/2}.
\end{aligned}
\tag{4}
$$
这里严格利用了两个迹投影对易且正交。

只将 $x$ 的关联边系数乘 $t\in[0,1]$，其余保持不动。$t=0$ 时 $T$ 在 $x$ 与其余空间间分解为张量积。$X$ 在 $x$ 上是恒等算子，$\mathbf T$ 保持这一子空间，故 $f_x(0)=0$。置
$$
s_x=\sum_{e\ni x}|J_e|,\qquad w_x=s_x/(4b)
$$
表示未乘 $t$ 前的权。由 (4)，
$$
f'_x(t)\le\sum_{y\sim x}|J_{\{x,y\}}|
        \big(f_x(t)^2+f_y(t)^2\big)^{1/2}
\tag{5}
$$
几乎处处成立。直接以 $m$ 上界所有 $f_y(t)$，只能得到 $f_x(1)\le m\sinh(4b)$，在所需范围内未必收缩。

## 保留邻点上尚未加满的那条边

对 $n\ge2$，令 $m_n$ 为 $\operatorname{dist}(x,A)\ge n$ 时 $f_x/w_x$ 的上确界，把 $|J_e|\le b$ 的所有背景都纳入。$w_x=0$ 时该商约定为零，因为 $x$ 已隔离。由 (4) 第一行及 $\|M_s X\|_2\le1$，积分得 $m_2\le4b$。

若 $\operatorname{dist}(x,A)\ge n+1$，在 (5) 右边任意邻点 $y$ 满足
$$
 f_y(t)\le m_n \frac{3+t}{4}.
\tag{6}
$$
事实上 $y$ 的至多四条边中，通往 $x$ 的一条仅为原强度的 $t$ 倍。若 $w_xm_n>0$，用 $f_x(t)=w_xm_n v(t)$ 代入 (5) 得
$$
 v'(t)\le 4b\sqrt{v(t)^2+((3+t)/4)^2},\qquad v(0)=0.
\tag{7}
$$
用到了 $w_x\le1$。若 $w_xm_n=0$，由 (5) 直接有 $f_x(1)=0$。下面给出 (7) 的有理上界 $v(1)\le0.999333$，因此
$$
m_{n+1}\le 0.999333\,m_n .
$$
这就证明 (1)。常数还可按实际耦合上界显著改善。

**有理数计算。** 以 (7) 的等号解 $u$ 夹住 $v$。有 $u(t)\le\sinh(4bt)$，故 $u'(t)\le 4b\cosh(4b)<2$。取 $N=4096$，$L=10^9$，用整数 $f$ 表示 $u(j/N)$ 的上界 $f/L$。在一步内，$u$ 增长至多 $2/N$，平方根对第一参数为一 Lipschitz，第二参数用右端点。以下仅用整数运算向上取整。

~~~python
from math import isqrt

N = 4096
L = 10**9
f = 0

for j in range(N):
    g = ((3 * N + j + 1) * L + 4 * N - 1) // (4 * N)
    d = isqrt(f * f + g * g) + 1 + (2 * L + N - 1) // N
    f += (992 * d + 1000 * N - 1) // (1000 * N)
    if (j + 1) % 1024 == 0:
        print(f)
~~~

四段末端的整数上界依次为 $195793449,418782409,681688309,999332499$，满足所需的严格不等式。

## 返回对数及其局部加和

对支在单点的 $X$，若 $\|X\|_2=1$ 且 $V_x$ 条件数统一有界，则
$\|\mathbf T X\|_2+\|\mathbf T^{-1}X\|_2\le C$。
确实，$e^{\pm B/2}$ 的相似作用每次仅需包含与当前支撑相交的横键，故最多扩大一层格点。$V^{\pm1}$ 的相似作用保持支撑。相应的成本只涉及固定多个点和边。

谱积分给
$$
 [H,X]=\tfrac12\int_{-\infty}^{\infty}
 (M_s X-\tfrac{1-e^s}{1+e^s}X)\,ds.
\tag{8}
$$
这是对 $\mathbf T$ 的每个正谱点积分得到 $-\log\mathbf T$。对于 $s<0$，$\|(M_s-I)X\|_2\le2e^s\|\mathbf T X\|_2$，对于 $s>0$，$\|(M_s+I)X\|_2\le2e^{-s}\|\mathbf T^{-1}X\|_2$。因此积分在 $|s|>\operatorname{dist}(x,\operatorname{supp} X)$ 的部分用指数尾界，其余部分用 (1)，得到
$$
 \|Q_x[H,X]\|_2\le C e^{-c\operatorname{dist}(x,\operatorname{supp}X)}.
\tag{9}
$$
减小 $c$ 已吸收距离的一次幂。$x$ 处于支撑内时只需 (8) 的一致总界。

以单点酉群的概率 Haar 测度平均，有
$$
 Q_x H=\int [H,U_x]U_x^*\,dU_x .
$$
故 $\|Q_xH\|_2\le C$，并由 (9) 得 $\|Q_yQ_xH\|_2\le C e^{-c\operatorname{dist}(x,y)}$。最后取
$$
 H_x=\int_0^1 \prod_{y\ne x}(P_y+tQ_y)\,Q_xH\,dt .
$$
在恰好支于 $S$ 的正交张量分量上，此操作对 $x\in S$ 乘 $1/|S|$，其余给零。故和为 (2) 左式。各因子为对易收缩，因而 $\|Q_y H_x\|_2$ 也有同样的指数界。将 $\sum_{y\notin B_r(x)}\|Q_y H_x\|_2^2$ 按正方格距离求和即得 (2)。

## 尚缺的升级

归一化 Hilbert–Schmidt 范数无法直接控制真空、低能外向量或有界时间间隙的真实磁配对。即使仅在半径 $r$ 的横向箱中，粗略的Hilbert–Schmidt 范数向算子范数比较也会损失随 $r^2$ 指数增长的维数。还需将 (4) 的局部正交性在能量窗口或物理态范数中替代，或为 (2) 取得真正的算子范数版本。连续 XY 的单点迹无有限归一化，横向耦合范围也需要扩大。以上结论未给出应力场或 Ward 恒等式。
