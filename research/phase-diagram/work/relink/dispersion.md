# 时钟的线性空间差在全部格频率上严格为正

研究推导，待复核。沿用[平面反射与比热](plane.md)的 $N\ge3$ 三维模型及 $A,A_n,\widehat A$。这里仍取任意给定正紧逆温区间中的有序点，所有下界常数都允许靠近有序集边界。写 $S=\widehat A(0)$，$B(k)=S-\widehat A(k)$。

## 一致下界

有 $c>0$ 使
$$
        \boxed{\qquad
            B(k)\ge c\sum_{j=1}^3(1-\cos k_j)
                       \qquad(k\in[-\pi,\pi]^3).
              \qquad}                                              \tag{1}
$$
这比 $\mathcal B_\beta\ge c$ 多控制了中高频率。对任意有限支撑实表 $u$，
$$
    \sum_v u_v\,\mathcal A_v(u)
       =\frac q2\sum_{v,j} A(j-v)(u_v-u_j)^2
           \ge c' q\sum_{v}\sum_{l=1}^3
                                   (u_{v+\mathbf e_l}-u_v)^2,
                                                                    \tag{2}
$$
其中 $\mathcal A_v$ 是[相对耗时的一阶响应](linear.md#只计算相对扣量的一阶项)。求和容许 $A(z)$ 有负项。这个正性作用在同一个测试表的二次型上，未直接给出非线性余图下的温度单调性。

## 坐标转移

固定任意横动量 $p$，由过键面反射，矩阵 $(A_{m+n+1}(p))_{m,n\ge0}$ 半正定。过点面反射又给 $(A_{m+n+2}(p))_{m,n\ge0}$ 半正定。两者在[半边高斯读数](linear.md#真实的半径-hessian)上成立，包括 $m=n=0$。用[右移收缩的证明](plane.md#从面斜向反射读出第一层的一个上界)，右移还因第二个条件而非负，故
$$
                     A_n(p)=\int_{[0,1]}a^{n-1}d\mu_p(a)
                         \qquad(n\ge1)
$$
有正测度表示。于是
$$
  \widehat A(0,p)-\widehat A(t,p)
       =2(1-\cos t)\int_{[0,1]}
                    \frac{1+a}{(1-a)(1-2a\cos t+a^2)}\,d\mu_p(a).
                                                                    \tag{3}
$$
由逐温可和性可直接对几何和积分。左侧对 $1-\cos t$ 不减，除以这个量后不增。特别对任一坐标方向 $j$，
$$
                B(k)\ge B(k_j\mathbf e_j)
                         \ge \tfrac12(1-\cos k_j)B(\pi\mathbf e_j).
                                                                    \tag{4}
$$

## 斜向转移给出的割线

对 $u\in[-\pi,\pi]$，写
$$
           F_u(t)=\widehat A(u+t,u-t,0)
                   =g_{u,0}+2\sum_{n\ge1}g_{u,n}\cos(nt).
$$
系数按 $z_1-z_2=n$ 在该层取切向相位 $e^{\mathrm i u(z_1+z_2)}$ 求和得到，由对称性实且偶。仍用过点的面对角反射，这次固定 $z_1=z_2$。反射保持所取相位的线性坐标，故 $(g_{u,m+n+2})_{m,n\ge0}$ 半正定，沿用[斜向反射](plane.md#从面斜向反射读出第一层的一个上界)得 $g_{u,n+2}=\int a^n d\xi_u(a)$，测度非负，支在 $[-1,1]$。不保证奇数层的单项符号。

$F_u$ 是 $\cos t$ 的凸函数。事实上对 $|a|<1$，
$$
   \sum_{n\ge2}a^{n-2}\cos(nt)
                    =\frac{2x^2-1-a x}{1-2ax+a^2},\qquad x=\cos t ,
$$
对 $x$ 的二阶导数是 $4(1-a^2)/(1-2ax+a^2)^3\ge0$。先用 $r a$ 积分，再按逐温级数的绝对收敛令 $r\uparrow1$。常数项与一次项不影响凸性。

取 $t=u$，用两端 $t=0,\pi$ 的割线，并换成 $B$，得到
$$
    B(2u,0,0)
       \ge \frac{1+\cos u}{2} B(u,u,0)
           +\frac{1-\cos u}{2} B(\pi-u,\pi-u,0).
$$
两项均非负。由[第一层的符号](linear.md#真实的半径-hessian)，$B(u,u,0)\ge 2(1-\cos u)A_1(u,0)$。故
$$
       B(\pi,0,0)\ge B(2u,0,0)
                       \ge \sin^2u\,A_1(u,0).
                                                                    \tag{5}
$$

## 两条平行格线

积分 (5) 的最后一项，恰为
$$
        \frac12\sum_{\ell\in\mathbb Z}
               \big[A(1,0,\ell)-A(1,2,\ell)\big].
$$
其严格下界只需把[一条线的过键试验](plane.md#只在一条线上试验过键观测)复制到相隔两个格步的平行线，再作差。为明确常数，把原有 $L_{i_j}$ 和 $W_j$ 都减去各自在 $i_j+2\mathbf e_2$ 的平移，记为 $D_j,H_j$。$\sum_{j=1}^n D_j$ 与 $\sum_{j=1}^n H_j$ 的协方差有 $2n$ 个同边项，各至少 $c b-C$。每份 $W$ 与异边 $L$ 的绝对交矩沿这两条线之和一致有界，因一律先积 $L$ 上的高斯，远处再平滑 $W$ 的两个原点，使用该文 (7) 的 $|\ell|^{-11/10}$。取足够大的固定 $b$，协方差至少为 $c' n$。仍有 $\operatorname{Var}\sum H_j\lesssim_b n\log(2n)$。由过键面对 $\sum D_j$ 和镜像使用 $H$ 作反射 Cauchy，
$$
   2\sum_{|\ell|<n}(1-|\ell|/n)
        \big[A(1,0,\ell)-A(1,2,\ell)\big]
                      \ge c_b/\log(2n).
$$
由能量 $6/5$ 次幂，去掉截断及三角权的误差至多 $C n^{-1/5}$。取一个足够大的固定 $n$ 即证 $B(\pi,0,0)\ge c_0>0$。立方对称及 (4) 给 (1)，格 Fourier 反演得 (2)。
