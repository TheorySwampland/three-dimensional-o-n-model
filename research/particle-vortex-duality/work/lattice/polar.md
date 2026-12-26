# 有限支撑极向量的低频上界

**研究推导，待复核。** 这里只用平移不变的正概率、旋转对称性与法向反射的一个符号。后文用于[去掉补偿源的相邻两层](undress.md)。与[近似反射正的标量估计](rigidity.md)不同，极向量的法向分量在镜面上有负号，这将给出三次幂。

## 结论

在 $\mathbb R^3$ 上取平稳实向量 $A(x)$，均方连续。设 $\mathbb E |A(x)|^2\le M$，普通二点在 $SO(3)$ 下按向量协变，记其矩阵 Fourier 测度 $\mu$，约定
$$
       \mathbb E\,A_i(0)A_j(x)=\int e^{ip\cdot x}\,d\mu_{ij}(p),
         \qquad \nu=\operatorname{tr}\mu .
$$
写 $x=(u,y)$，$u$ 法向，$y\in\mathbb R^2$ 切向。假设对于某个 $a>0$，所有 $u\ge a$ 及所有实光滑紧支 $g$，
$$
         \mathbb E\iint g(y)g(z)\,
                    A_0(0,y) A_0(u,z)\,dy\,dz \le0 .                \tag{1}
$$
例如 $A_0$ 用半径小于 $a/2$ 的一族局部词生成，它们按反射正性配对，且取反线性反射的法向奇分量，就有 (1)。则
$$
           \boxed{\quad \nu(B(0,1/R))\le C M(a/R)^3
                                           \quad(R>0).\quad}         \tag{2}
$$
因此对任意紧支光滑向量 $f$ 及 $f_R(x)=R^{-3}f(x/R)$，
$$
                \|A(f_R)\|_2\le C_f\sqrt M (a/R)^{3/2}.
                                                                    \tag{3}
$$


## 证明

选积分一、支撑在原点小邻域的非负实 $\xi\in C_c^\infty(\mathbb R)$ 和 $g\in C_c^\infty(\mathbb R^2)$，使两个 Fourier 变换在单位球都模至少 $1/2$。以 $\xi_R,g_R$ 表各自的积分一伸缩。在给定 $\xi_R g_R$ 上读法向分量，其方差至少为 $\nu(B(0,1/R))/48$，因为球内三个对角分量的总质量相同。在实空间中按两次时间差写成积分。由 (1)，时间差绝对值不小于 $a$ 的部分非正。其余以同时刻方差上盖，时间自相关至多 $C/R$，故
$$
       \nu(B(0,1/R))\le
             C \frac aR\int|\widehat g(Rp_\parallel)|^2d\nu(p)
        \le C' \frac aR
             \int\min(1,(R|p|)^{-2})\,d\nu(p).
                                                                    \tag{4}
$$
末式因 $\nu$ 完全旋转不变，在每个频率球面上平均。具体地，两个极帽 $\sin\theta\le (R|p|)^{-1}$ 的面积比例至多 $C(R|p|)^{-2}$，其余按切向频率的二进倍数用 Fourier 快降。原点直接取上界一。

令 $b_j=M^{-1}\nu(B(0,2^{-j}/a))$，可设 $M>0$，$j\ge0$。由 (4) 有
$$
               b_j\le C2^{-j}
                    \left(2^{-2j}+\sum_{k=0}^j
                                         2^{-2(j-k)} b_k\right).
$$

从 $b_k\le1$ 起连续使用四次，依次得到
$$
           C2^{-j},\qquad C2^{-2j},\qquad
                          C(j+1)2^{-3j},\qquad C2^{-3j}.
$$
例如最后一次用 $\sum_{k\ge0}(k+1)2^{-k}<\infty$。这就给 (2)，也排除了零频原子。对 $|\widehat f(Rp)|^2$ 分球及二进环带得 (3)。没有假定反射作用在有限支撑以内的符号，也不需要协方差有 Lebesgue 密度。
