# 自由内盒对全部真实外部的平方核

三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿用[同一切口](floor.md)的 $X,Y,\rho=r/R,d=1/2+\epsilon<1$，取 $R\ge 64r$，$X$ 是 $Q_r$ 内所有真角，$Y$ 是 $Q_R$ 外所有真角。令 $\mu,\pi$ 为真实边缘，$q$ 为半径 $8r$ 的同心**自由盒**在 $X$ 上的边缘。记
$$
             K=\frac{dP_{X,Y}}{dq\otimes d\pi},
                    \qquad l=\frac{d\mu}{dq}.
$$
此处 $l\le C$，由固定比例删边得到。成立
$$
  \boxed{\quad
            \iint |K(x,y)-l(x)|^2\,dq(x)\,d\pi(y)
                                     \le C\rho^{2d} .
        \quad}                                                        \tag{1}
$$
故 $\|E[F(X)\mid Y]-EF(X)\|_2\le C\rho^d\|F\|_{L^2(q)}$。更强的是对 $L^2(q)$ 中任意正交规范系，所有这些预测方差之和至多 $C\rho^{2d}$。两端可作任意独立通道，只须对 $\mu,q$ 用同一内端通道。这次外部**同时包围**内端。对整半空间，[镜像平方估计](../locality/collision.md)可将自由内盒放大到半径 $R/4$ 且以一为中心，此处的 (1) 尚未得此放大，也未用实际 $\mu$ 取代 $q$。

## 同时截断全部密度行

以 $t=32r$ 作[逐层分解 (2)–(3)](floor.md#沿完整层传递一份删边权)，$t_j=2^jt$，$m$ 为满足 $t_m\le R/8$ 的最大整数，先设 $R\ge512r$。由[双切口比较 (5)](floor.md#内盒角型按尺度分组)，$X,Z_0$ 对 $q\otimes p_0$ 的联合密度 $f_x(z)$ 满足 $0\le f_x(z)\le C v_0(z)$，常数与内盒角型无关。逐个 $x$ 用该分解，得到
$$
        K(x,Y)=G(x,Y)+H(x,Y),\qquad
           G(x,Y)=\sum_{j=0}^m E[g_{j,x}(Z_j)\mid Y],
$$
其中 $0\le g_{j,x}\le C 2^{-2dj}$，且
$$
        0\le H(x,Y)\le C(E[v_m\mid Y]-1+\alpha_m)=:W(Y),
               \qquad EW\le C\rho^{2d}.                              \tag{2}
$$
这里 $g_{j,x}$ 是传播至第 $j$ 表后保留的截断部分。每层的所有行用同一截断上限，(2) 中的余量上界亦是同一随机变量。可在有限张格表的条件密度上作联合可测选择。

对任意固定 $1\le p<\infty$ 有
$$
        \big\|\|G-E_\pi G\|_{L^\infty(q)}\big\|_{L^p(\pi)}
                                \le C_p\rho^d.                       \tag{3}
$$
确实对各 $j$，同时控制所有 $x$ 所需的只是给定外部后 $Z_j$ 整份真角的总变差乘 $C 2^{-2dj}$。用[整份后验的固定阶矩 (1)](tower.md)后，按 $2^{-2dj}(t_j/R)^d$ 求和即可。特别有 $\|\|K-l\|_{L^\infty(q)}\|_{L^1(\pi)}\le C\rho^d$。

最后 $K$ 对 $q$ 的逐列积分为一，故
$$
   \iint H^2dq\,d\pi
       \le \int W(y)\left(\int H(x,y)dq(x)\right)d\pi(y)
       \le EW\le C\rho^{2d}.
$$
这一步只用 $W$ 的一阶矩。再用 (3) 的二阶界并分别减去 $\pi$ 均值即得 (1)。当 $64r\le R<512r$ 时直接取 $Z_0$ 半径 $32r$，有 $K\le C E[v_0\mid Y]$，同一逐列积分给有界平方矩，增大常数即可。对私有通道，$K-l$ 的新版本正是在独立参考 $q\otimes\pi$ 上作条件期望。

## 改变内端范数

若 $2\le p<\infty$，则
$$
    \|E[F(X)\mid Y]-EF(X)\|_{L^p(\pi)}
       \le C_p\big(\rho^d\|F\|_{L^1(q)}
                         +\rho^{2d/p}\|F\|_{L^p(q)}\big).             \tag{4}
$$
对保留部分用 (3)，余量先按 $H(x,y)dq(x)$ 的总质量至多一用 Jensen，再由 (2) 积分。若 $|F|\le1$，直接用[整份后验估计](tower.md)已给 $C_p\rho^d$，(4) 另允许 $F$ 依格距无界。当 $p=2$，(1) 还保留所有输入的平方求和。
