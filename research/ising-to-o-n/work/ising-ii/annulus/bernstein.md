# 单个隐自旋的平方根比较

考察[接缝问题](../seam.md)的逐对比较。这里给出一个可严格解决的情形和推广时遇到的有限阶反例。单位圆上的各积分一律用归一化 Haar 测度。

## 单点命题

设时间零平面未观测区 $X$ 只有一个自旋 $x$，且它在上半图中的邻点全在已知的 $M$ 和 $Z$ 中。除了这一限制，$M,Z$ 和上半图内其他未观测顶点的几何与边权任意。于是

$$
\Psi_z(m,x)=C_z(m)\exp(h_z(m)\cdot x).
$$

$C_z$ 为删去 $x$ 后的上半配分，$h_z(m)$ 为相邻自旋的非负线性组合。用

$$
A_z(m)=C_z(m)\sqrt{I_0(2|h_z(m)|)},\qquad
B_z(m)=C_z(m)I_0(|h_z(m)|).
$$

则任意一对角记录 $z,z'$ 满足

$$
\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le
\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}.\tag{1}
$$

此结论不假设 $z=z'$。它是全图问题的局部检验，三维缓冲几何中的 $X$ 内会有相互耦合，且 $X$ 还会有未观测的邻点。

### 一条逆向 Cauchy 不等式

令

$$
c_n=\frac{4^n}{\binom{2n}n}
=1+\frac12\int_0^1\frac{1-t^n}{(1-t)^{3/2}}\,dt.
$$

第二式对 $n\ge1$ 用分部积分及 Beta 积分得到。特别地，当有限支撑的实序列 $d_k$ 满足 $\sum d_k=0$ 时，

$$
\sum_{k,l} d_k c_{k+l}d_l
=-\frac12\int_0^1\frac{(\sum_kd_k t^k)^2}{(1-t)^{3/2}}\,dt\le0.
$$

因此对两个概率序列 $a,b$，记 $C(a,b)=\sum a_k c_{k+l}b_l$，就有 $C(a,b)\ge(C(a,a)+C(b,b))/2\ge\sqrt{C(a,a)C(b,b)}$。齐次化后对任意非负可和序列成立，只要各式有限。可先截断再用单调收敛。取 $a_k=(r^2/4)^k/(k!)^2$，$b_l=(s^2/4)^l/(l!)^2$，得

$$
\sqrt{I_0(2r)I_0(2s)}
\le W(r,s)=\sum_{k,l\ge0}c_{k+l}\frac{(r^2/4)^k(s^2/4)^l}{(k!l!)^2}.\tag{2}
$$

对角等式 $W(r,r)=I_0(2r)$ 来自 $\sum_k\binom nk^2=\binom{2n}n$。还可写成 $W(r,s)=\int\cosh|r+e^{i\varphi}s|\,d\varphi/(2\pi)$，展开偶次幂即可。

### 利用减弱耦合的比较

记

$$
Z_t(z,z')=\int C_z(m) C_{z'}(m)
 I_0(\sqrt t |h_z(m)|) I_0(\sqrt t |h_{z'}(m)|)\,dm .
$$

这正是两份 $x$ 不粘合时的图上配分函数，其中所有与两份 $x$ 有关的边都乘以 $\sqrt t$。由[无场增边比较](twist.md)的双角证明，

$$
\frac{Z_t(z,z')}{Z_1(z,z')}\ge \frac{Z_t(0,0)}{Z_1(0,0)}
\qquad (0\le t\le1).
$$

对 (2) 使用 $c_n$ 的积分公式，Tonelli 交换非负级数与积分，得

$$
\begin{aligned}
\frac{\int A_z A_{z'}\,dm}{Z_1(z,z')}
&\le 1+\frac12\int_0^1
\frac{1-Z_t(z,z')/Z_1(z,z')}{(1-t)^{3/2}}\,dt\\
&\le 1+\frac12\int_0^1
\frac{1-Z_t(0,0)/Z_1(0,0)}{(1-t)^{3/2}}\,dt
=\frac{\int A_0^2\,dm}{Z_1(0,0)} .
\end{aligned}
$$

最后一步使用对角等式。因 $Z_1(z,z')=\int B_zB_{z'}\,dm$，即证 (1)。

## 共同场下的正积分表示

令 $r=|u+v|,s=|u+w|$，$u,v,w\in\mathbb R^2$。对单位向量 $\omega$ 写 $A=(2u+v+w)\cdot\omega$，$b=(v-w)\cdot\omega^\perp$。还有

$$
W(r,s)=\int d\omega\left[
 e^A+\int_0^1 e^{\sqrt y A}
    \frac{b I_1(\sqrt{1-y}\,b)}{2\sqrt{y(1-y)}}\,dy\right].\tag{3}
$$

为证，写 $P(t)=I_0(\sqrt t r)I_0(\sqrt t s)$，取两独立均匀单位向量。其半和与半差垂直，半和方向 $\omega$ 均匀，长度平方有密度 $1/(\pi\sqrt{x(1-x)})$，半差方向的符号对称。故

$$
P(t)=\int d\omega\int_0^t
\frac{e^{\sqrt y A}\cosh(\sqrt{t-y}\,b)}{\pi\sqrt{y(t-y)}}\,dy.
$$

由 Beta 积分，$c_n=\partial_\lambda\int_0^\lambda t^n(\lambda-t)^{-1/2}dt\vert_{\lambda=1}$。所以对 $P$ 作相同变换即为 $W$。先交换两个积分再按 $t$ 的反正弦密度平均，得

$$
\int_0^\lambda\frac{P(t)}{\sqrt{\lambda-t}}dt
=\int d\omega\int_0^\lambda e^{\sqrt y A} I_0(\sqrt{\lambda-y}\,b)\frac{dy}{\sqrt y}.
$$

在 $\lambda=1$ 求导就得到 (3)，积分项非负。$v=w$ 时只剩第一项。该表示适用于两份响应有相同可变部分 $u$ 时。

## 为何不能逐点重复插入

若在所有点上分别用 (2)，得到的是多个 $W$ 的乘积。第二次应用增边比较时需要此前的插入仍允许双角证明。下面排除对这个问题的一种充分条件。它不排除 (1) 的多点版本。

取四个角变量，记 $u(m)=c\sum_{j=1}^4 e^{im_j}$，$c>0$。两份外部向量用 $K$ 和 $-K$（$K>0$ 沿实轴）。按照[双角比较](twist.md)令

$$
H(\phi,\psi)=I_0(2|u(\phi-\psi)+K|)
 W(|u(\phi+\psi)+K|,|u(\phi+\psi)-K|).
$$

若该核是半正定的，则以任意有限个 Fourier 模式作压缩仍为半正定。对于 $\epsilon,\eta\in\{\pm1\}^4$，在基 $e^{i\epsilon\cdot\phi}$ 中，矩阵元等于

$$
c^4 I_{\sum_j(\epsilon_j+\eta_j)/2}(2K)\,b_{p,q}+O_K(c^5),\tag{4}
$$

其中 $p=\#\{j:(\epsilon_j,\eta_j)=(+,-)\}$，$q=\#\{j:(\epsilon_j,\eta_j)=(-,+)\}$，$b_{p,q}$ 为 $W(|u+K|,|u-K|)$ 在 $u=0$ 的 $\partial_u^p\partial_{\bar u}^q$。确实，每个坐标至少出现一次，最低阶时同号只能来自 $\phi-\psi$，异号只能来自 $\phi+\psi$。第一因子的相应导数通过 $I_0$ 的角积分即得所写的 $I_n$。

取三指标 $(+,+,+,-),(+,+,-,+),(-,-,-,+)$。先令 $c\downarrow0$，除去公共 $c^4$，再用共同对角项 $I_2(2K)b_{0,0}$ 归一化。由 (2) 展开，

$$
b_{0,0}\to1,\qquad b_{1,1}\to1,\qquad
b_{2,0}=-K^2/6+O(K^4),\qquad b_{3,1}=-K^2/10+O(K^4).
$$

例如 $b_{p,p-2}$ 的 $K^2$ 项来自 $k+l=p$，系数为
$\frac{p!(p-2)!}{(2p)!}\sum_{k=0}^p\binom pk^2\frac{(2k-p)^2-p}{2}$。
于是令 $K\downarrow0$，由 $I_2(2K)\sim K^2/2$ 得极限矩阵

$$
\begin{pmatrix}
1&1&-1/5\\
1&1&-1/3\\
-1/5&-1/3&1
\end{pmatrix},
$$

行列式为 $-(2/15)^2$。所以对某些严格正的小 $K,c$，该核并不半正定。这个现象限制的是把 $W$ 作为任意双角正核使用的证明路径，不是原 Gibbs 模型中的反例。
