# 两层自旋律的亲和与三个方向的净绕数

沿用[层磁化与原子](atom.md)的三维零场最近邻铁磁 XY 偶周期立方体，$n\ge4$。本页给出实角代价在有序区的双边界，以及临界点上必须控制的两层数据。用 $\mathbf W=(W_1,W_2,W_3)$ 表示三个方向的整数净绕数，记
$$
 \Phi_n(a)=\mathbb E\exp(i a\cdot\mathbf W),\qquad
 a\in[-\pi,\pi]^3.
$$
它是相应实扭角与零扭角的配分之比，严格正。

## 一个有限体积等式

令 $\omega,\eta$ 为沿第一方向相距 $n/2$ 的两层自旋，$\mu$ 为两者在无扭角环面的联合律。记 $R_\alpha$ 为将一整层转角 $\alpha$ 的变换，$\mu_\alpha$ 为仅对第二层实施此变换的推前。则
$$
 \boxed{\quad
 \Phi_n(\alpha e_1)=\int\sqrt{d\mu\,d\mu_\alpha}.
 \quad}                                                       \tag{1}
$$
右边是在共同参考测度下两个密度的平方根乘积之积分。确实，写 $T=K^{n/2}$，则 $\mu$ 相对于两层积 Haar 的密度为 $T(\omega,\eta)^2/\operatorname{Tr}K^n$。将第二个因子换成 $T(\omega,R_{-\alpha}\eta)$，积分恰给一条扭转接缝的配分比。这也适用于保持耦合的整体正交变换以及一般球面自旋。三个方向的旋转扭角彼此对易，故
$$
 0<\Phi_n(a)\le \min_i\Phi_n(a_i e_i).
                                                               \tag{2}
$$
事实上保留另两个方向上的实扭角，在尚有一个扭角的第三方向用 (1)。带横向扭角的半层势仍实且整体旋转不变，传递核对称且逐点正，亲和不超过一。逐次去掉两个扭角即得 (2)。

在任意固定 $\beta$，[单角判据](../ising-ii/winding.md)现在等价于二进立方体中
$$
 \sup_n\sup_E|\mu(E)-\mu_{\pi/2}(E)|<1 .                        \tag{3}
$$
这是因总变差在此约定下介于 $1-\Phi_n$ 与 $\sqrt{1-\Phi_n^2}$ 之间，直接用两个密度的差分解即得。若判据失败，可沿一列从两层自旋以趋于零的错误率判别是否将第二层旋转了直角。这个判别允许用两层的全部微观记录，未限制为有限个磁窗。

## 由一层的磁化下尾界控制旋转

令 $M(\omega)$ 为一层的复自旋平均。对任意 $0<\delta\le1$，
$$
 \boxed{\quad
 \Phi_n(\alpha e_1)\le
 \Pr(|M|<\delta)+ C\exp[-c\beta n\delta^2\sin^2(\alpha/2)] .
 \quad}                                                       \tag{4}
$$
常数绝对。在两律中第一层的边缘相同，故 $|M(\omega)|<\delta$ 的部分用 Cauchy–Schwarz 即给第一项。在其余部分，下面两数至少有一个不小于 $\delta|\sin(\alpha/2)|$，
$$
 |M(\eta)-M(\omega)|,\qquad |M(\eta)-e^{i\alpha}M(\omega)|.
$$
第一数在原律、第二数在推前律按[零和测试的高斯支配](atom.md#层间振荡与任意一荷乘算子)均有 $C e^{-c\beta n r^2}$ 的上尾。这里可在 $n^2$ 根长为 $n/2$ 的链上各送 $n^{-2}$ 单位流，能量为 $1/(2n)$。在两事件分别用 Cauchy–Schwarz 并调整常数便得 (4)。

因此对任意 $\delta$，若一串尺度的 $\Pr(|M|<\delta)$ 很小，对应的实角配分比就有上界。反过来若临界热迹判据成立，对每个充分大的固定 $A$，取 $\delta=A/\sqrt n$，则二进环面上 $\Pr(|M|\le A/\sqrt n)$ 有一致正下界。

## 有序相的全部实相位

固定 $m(\beta)>0$。存在 $c_\beta>0$，使所有偶数 $n\ge4$ 及所有 $a\in[-\pi,\pi]^3$ 满足
$$
 \boxed{\qquad
 e^{-\beta n |a|^2/2}\le\Phi_n(a)\le e^{-c_\beta n |a|^2}.
 \qquad}                                                       \tag{5}
$$
下界把相位在每一方向均摊，用 Jensen 并利用无偏移律中的正弦均值为零。上界取 $\delta=m/4$，由[层磁化的指数下尾 (8)](atom.md#层磁化离零)及 (2)、(4) 得 $\Phi_n(a)\le C_\beta e^{-c'_\beta n |a|^2}$。这对 $n|a|^2$ 充分大时给出 (5)。

补足剩余范围只需一个方向。由[有序原子下界](atom.md#从矩阵元到原子)，对 $|q|\le b_\beta\sqrt n$ 有 $\Pr(W_1=q)\ge b'_\beta/\sqrt n$。在 $n\alpha^2\le A$ 内可先把 $b_\beta$ 调小到使 $|q\alpha|\le1$。于是
$$
 1-\Phi_n(\alpha e_1)
 \ge c\alpha^2\sum_{|q|\le b_\beta\sqrt n} q^2\Pr(W_1=q)
 \ge c_{\beta,A} n\alpha^2
$$
对充分大 $n$ 成立，再用 (2)。有限个小尺寸由每个整数绕数均有正概率和在原点的二阶展开吸收。

## 联合局部极限的约束

任取 $k\in\{1,2,3\}$ 个方向，记其联合质量为 $p_n(q)$，$q\in\mathbb Z^k$。定义
$$
 B_n(x)=\frac1{(2\pi)^k}
 \int_{[-\pi\sqrt n,\pi\sqrt n]^k}
 \Phi_n(t/\sqrt n)\, e^{-it\cdot x}\,d^k t
$$
（其余角置零）。则 $B_n(q/\sqrt n)=n^{k/2}p_n(q)$。由 (5)，这些整个函数在 $\mathbb C^k$ 的每个紧集上一致有界，实轴上每个固定阶导数全局一致有界，$B_n(0)$ 一致离开零。因此
$$
 \sup_q p_n(q)=p_n(0)\asymp_\beta n^{-k/2},\qquad
 p_n(q)\gtrsim_\beta n^{-k/2}\quad (|q|\le b''_\beta\sqrt n).
$$
最大值在零点由 Fourier 反演中的正性。任一 $\mathbf W/\sqrt n$ 的弱收敛子列都自动有同一列上的局部极限，且 $B_n$ 收敛到相应边缘密度的整函数延拓。确实特征函数逐点收敛，用 (5) 支配积分即可，实轴的所有固定阶导数也一致收敛。这里没有把 Fourier 高斯夹逼提升为极限分布的高斯性。

在零磁化区，二阶矩及[次线性方差](onset.md#有限体积后果)只给 $n^{k/2}p_n(0)\to\infty$。用三个方向时还有 $\Pr(\mathbf W=0)\ge\Pr(W_1=0)^3$。对 $\Phi_n$ 用[双角不等式](../ising-ii/winding.md#从一个原子到所有实角)，任意不交坐标支撑的 $u,v$ 因空间镜面对称有 $\Phi_n(u+v)=\Phi_n(u-v)$，故 $\Phi_n(u+v)\ge\Phi_n(u)\Phi_n(v)$。逐坐标应用后积分即得。

## 整层信息与相对角信息

用 $\omega,\eta$ 各自的一点角作基准，得到两层取模整体旋转后的记录 $X,Y$ 以及两个基准角 $\varphi,\psi$。记 $\theta=\psi-\varphi$，$r(\theta|X,Y)$ 为其在给定 $X,Y$ 后相对于概率 Haar 的条件密度。定义
$$
 I_{\rm rel}=\mathbb E_{X,Y}\int r\log r,\qquad
 I_{\rm all}=I(\omega;\eta).
$$
$I_{\rm rel}$ 也等于观察到两层后对一个独立均匀的额外转角所获得的互信息，实验中将这个额外角加到第二层上。两层共同的旋转对称给出 $\varphi$ 独立于 $(X,Y,\theta)$，故 $I_{\rm all}=I(X;Y)+I_{\rm rel}$。记 $H_B(t)=\log\operatorname{Tr}(K/\|K\|)^t$，本页 $B$ 是边长 $n$ 的周期方截面。则
$$
 \boxed{\quad
 -\log\Pr(W_1=0)\le I_{\rm rel}
 \le \min\{\mathcal H(W_1),I_{\rm all}\},\qquad
 I_{\rm all}\le 2H_B(n/2)-H_B(n).
 \quad}                                                        \tag{6}
$$
这里 $\mathcal H$ 为离散 Shannon 熵。因而临界曲率有界也等价于二进立方的一个经典信息量 $I_{\rm rel}$ 有界，或全部两层互信息 $I_{\rm all}$ 有界。由[热迹等价](../embedding/cover.md)可见全尺度上界保证 (6) 最右端有界，反向只用最左端。

更精确地，令 $c_q(X,Y)$ 是 $\sqrt{r(\cdot|X,Y)}$ 的第 $q$ 个 Fourier 系数。则
$$
 \Pr(W_1=q)=\mathbb E|c_q|^2,\qquad
 4\operatorname{Var}W_1=
   \mathbb E_{X,Y}\int\frac{(\partial_\theta r)^2}r .            \tag{7}
$$
这是将 (1) 在每个相对角纤维上写成自相关，再用 Parseval。平均后的 $q=0$ 系数为 $\mathbb E(\int\sqrt r)^2$。由 Jensen 对数凹性，
$\int r\log r\ge -2\log\int\sqrt r$，再平均即得 (6) 第一项。

对每个固定 $(X,Y)$，圆周 Fourier 变换从 $L^p$ 到 $\ell^{p/(p-1)}$ 在 $1\le p\le2$ 范数至多一，由 $p=1,2$ 端点插值即得。用于 $\sqrt r$ 后在 $p=2$ 取等号。对两边的对数范数于该点从左微分，得到
$$
 \int r\log r\le -\sum_q |c_q|^2\log|c_q|^2.
$$
固定有限图时密度严格正且光滑，导数和求和可交换。用熵的凹性及 (7) 得 $\mathcal H(W_1)$ 上界。

最后以 $\lambda_i,f_i$ 为 $K$ 的本征数据。半柱归一化核为
$$
 (\operatorname{Tr}K^n)^{-1/2} T(\omega,\eta)
 =\sum_i b_i f_i(\omega)\overline{f_i(\eta)},\qquad
 b_i=\lambda_i^{n/2}/\sqrt{\operatorname{Tr}K^n}.
$$
令 $\tau=\sum b_i$，它因 $n\ge4$ 而有限，$w=\tau^{-1}\sum b_i|f_i|^2$ 是概率密度。由 Cauchy–Schwarz，$\mu$ 的两层密度几乎处处不超过 $\tau^2 w(\omega) w(\eta)$。用相对熵的乘积参考态变分，$I_{\rm all}\le D(\mu\Vert w\otimes w)\le2\log\tau$，正是 (6)。

在 $m>0$ 时，(6) 与 (2) 的有序原子量级给
$$
 I_{\rm rel}=\tfrac12\log n+O_\beta(1).
$$
上界只需 $\mathcal H(W_1)\le\tfrac12\log(2\pi e(\operatorname{Var}W_1+1/12))$，即给 $W_1$ 加独立的单位区间均匀噪声，再与等方差的实高斯比较。在 $m=0$ 时 (6) 和 $\operatorname{Var}W_1=o(n)$ 给出 $I_{\rm rel}-\tfrac12\log n\to-\infty$。这些估计不把 $I_{\rm all}$ 中的形状信息 $I(X;Y)$ 视为零。
