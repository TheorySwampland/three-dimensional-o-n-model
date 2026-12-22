# 同时用两行磁范数的对角测试

**研究推导，待复核。** 这是[紧支撑对角测试](../../phase-diagram/diagonal.md)在全格的一种热核形式。半径 $A$ 的测试改为同时加热两个指标到时间 $A^2$。用[全格 Gram 涨落](radial.md)的三维格林核 $K$、正 Laplace 算子 $L=b_0\mathcal L$ 和磁范数 $\sigma$。$\sigma$ 对测试先逐项取绝对值，再按核 $(1+|x|)^{-1}$ 计算；以下只需它与 $K$ 的对应量等价，故三角不等式可用后者。

设无限实对称矩阵 $U$ 的对角为零，满足
$$
    L_i U_{ij}=-a_i K_{ij}+E_{ij},\qquad
       |U(v,w)|\le B\sigma(v)\sigma(w),\qquad
       |E(i,w)|\le e\sigma(w)+h\|w\|_1 .                            \tag{1}
$$
第一变量作用 $L$，其余符号按双线性延拓。$B,e,h$ 为非负常数。只要求测试有有限支撑。对复矩阵可分开实虚部。有
$$
 \boxed{\begin{aligned}
    \|a\|_\infty &\lesssim B/A^2+e\sqrt A+h A &&(A\ge1),\\
    |U_{ij}|&\lesssim B d^2/T+
         d\|a\|_\infty+e\,d^{3/2}+h d^2\log(2T)
                               &&(d=|i-j|\ge1,\ T\ge1).
 \end{aligned}}                                                     \tag{2}
$$
第二行即[两个端点同时放热](radial.md#同时放热两个端点)取一般终时 $T$。下文证明第一行。

## 有限时间的逆卷积

记 $p_t$ 为 $e^{-tL}$ 的平移核，定义
$$
   W_A(x)=2\int_0^{A^2}p_t(x)(p_t*K)(x)\,dt
                 =K(x)^2-(p_{A^2}*K)(x)^2 .
$$
令 $\ell=b_0\lambda$ 是 $L$ 的符号，$P_A$ 由下式的 Fourier 系数给出，
$$
    \widehat P_A(k)=\frac1{\widehat W_A(k)},\qquad
    \widehat W_A(k)=2\int
       \frac{1-e^{-A^2(\ell(q)+\ell(k-q))}}
               {\ell(q)(\ell(q)+\ell(k-q))}\,\frac{dq}{(2\pi)^3}.
$$
这里 $W_A$ 在格点上绝对可和，上式先用热核的卷积得到。$P_A$ 偶对称且满足
$$
    \sum_x P_A(x)\lesssim A^{-1},\qquad
                 |P_A(x)|\lesssim(1+|x|)^{-4}.                       \tag{3}
$$
确实置 $r=|k|+A^{-1}$，频率用到环面原点的距离。则 $\widehat W_A(k)\asymp r^{-1}$，导数到任意固定阶 $m$ 为 $O_m(r^{-1-m})$。分式中除 $\ell(q)^{-1}$ 外的部分，微分 $k$ 后上界为 $C_m(r+|q|)^{-2-m}$。这是由 $\int_0^{A^2} e^{-t(\ell(q)+\ell(k-q))}dt$ 微分并用高斯界得到。零阶下界在 $|q|\le c r$ 上取 $c$ 充分小即可。取倒数得 $O_m(r^{1-m})$，将环面按 $|k|\asymp l$ 分二进壳，到 $l\asymp A^{-1}$ 时合并内球。每一片 Fourier 系数由分部积分至多 $C_m l^4(1+l|x|)^{-m}$。求和及读零频即得 (3)。

由 (3)，若 $1\le l\le2 A$，有界函数 $H$ 满足
$\|H\|_\infty\le C_0,\ \|\nabla^2 H\|_\infty\le C_0/l^2$，则
$$
                  \|P_A*H\|_\infty\lesssim C_0/l .                 \tag{4}
$$
这里二阶差分包括所有坐标的混合方向。先用零频乘 $H$，再用中心二阶差分，在 $|x|\le l$ 取 $C C_0 |x|^2/l^2$ 的界，以外用 $4C_0$ 即得。

## 代入两行磁范数

令 $p_t^z(i)=p_t(i-z)$，
$$
          Z_t(z)=U(p_t^z,p_t^z),\qquad
          J_t(z)=\sum_i p_t^z(i) E(i,p_t^z).
$$
由 $Z_0=0$ 及对称性，在定义式微分后积分得到
$$
         W_A*a=Z_{A^2}+2\int_0^{A^2} J_t\,dt .
$$
这里 $a$ 有界由 (1) 在 $i=j$ 成立即知，矩阵元同样有界。故可直接卷积 $P_A$，左边成为 $a$。

写 $l=(1+t)^{1/2}$。由[热核及差分界](radial.md#同时放热两个端点)，$m\le2$ 时
$$
       \|\nabla_z^m p_t^z\|_1\lesssim l^{-m},\qquad
         \sigma(\nabla_z^m p_t^z)\lesssim l^{-m-1/2}.
$$
因此按离散乘法公式，
$$
   \|\nabla^m Z_t\|_\infty\lesssim B l^{-m-1},\qquad
   \|\nabla^m J_t\|_\infty\lesssim l^{-m}(e/\sqrt l+h).
$$
对前项的两根热核均用了磁范数，这是与只用一行时的差异。按 (4)，终值项花费 $O(B/A^2)$，积分项花费
$O(\int_0^{A^2}(e l^{-3/2}+h/l)dt)$，即 (2) 首行。
