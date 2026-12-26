# 任意秩投影在有限图上的逐点指数代价

研究推导，待复核。取最大度及边强有界的任意有限简单铁磁图，允许**任意方向**的一致有界外场。将 $N$ 分量单位自旋分为 $(X_i,Y_i)$，两块维数 $k,d\ge1$，$k+d=N$。记真实律为 $\pi$，$q_i=|X_i|^2$，$\ell_i=|Y_i|^2$，给定全部长度后的条件期望为 $K$。对一张确定实表 $a$ 定义
$$
 U_i=X_i\cdot\left(H_i^X+\sum_j J_{ij} X_j\right),\qquad
                              T=\sum_i a_i U_i .
$$
下文 $d$ 是留下的正交补维数。设
$$
 R(u)=2+\frac{\log_+(1/u)}{\log(2+\log_+(1/u))},\qquad
 L_d(u)=\begin{cases}
 R(u)^{4-d}&d<4,\\
 \log R(u)&d=4,\\
 1&d>4 .
 \end{cases}
$$
则
$$
       \boxed{\quad
            \log\pi e^{T-KT}\le C\sum_{i:a_i\ne0} a_i^2 L_d(|a_i|).
                  \quad}                                           \tag{1}
$$
常数只读 $k,d$ 与上述参数范围。也可给定整个 $Y$，因为活动块方向律只读长度。若 $d\ge5$ 即得全部阶高斯界。$d\le4$ 时损失只依各项系数，不随支撑大小增长。相同费用也控制两向条件熵的指数矩，用[冻结改温的凸性式](../doubling/tilt.md#三种允许的扰动)即可。

本页处理一般有场图。活动块维数一或二且场在各块内同向时，另有[符号](noise.md)及[圆周](exponential.md)的无损逐边结论。三维零场无磁化时，[单轴估计](../doubling/screen.md)在任意秩星形上也没有损失。下面改进[普通半度数的方向估计](../fieldpower/direction.md)中端点修正的二次矩。

## 端点修正的平方代价

写 $x=\ell$，$\rho(x)=x^\alpha(1-x)^\gamma$，$\alpha=d/2-1,\ \gamma=k/2-1$。令 $P_n$ 是在零处归一为一的 $n$ 次 Jacobi 多项式，即
$$
  P_n(x)=
     \frac{1}{(\alpha+1)_n\rho(x)}
        \frac{d^n}{dx^n}\big[x^{n+\alpha}(1-x)^{n+\gamma}\big],
     \qquad w_n=\frac{1-P_n}{x},
$$
括号下标为上升阶乘。对 $n\ge2$，
$$
 \int_0^1 \rho\big(P_n^2+w_n^2+x^2(1-x)^2(w_n')^2\big)\,dx
       \le C\begin{cases}
            n^{4-d}&d<4,\\
            \log n&d=4,\\
            1&d>4.
           \end{cases}                                               \tag{2}
$$
为说明常数，写 $P_m^{a,b}$ 为按同一公式将两参数改为 $a,b$ 的多项式。由分部与最高阶系数，
$$
    \int \rho P_n^2
       =\frac{n!(n+\alpha+\gamma+1)_n}{(\alpha+1)_n^2}
                           \mathrm B(n+\alpha+1,n+\gamma+1)
       \le C n^{-2\alpha-1}.
$$
当 $a>0$ 时，
$$
   \int x^{a-1}(1-x)^b (P_m^{a,b})^2\,dx
       =\frac{m!}{(a+1)_m}\,\mathrm B(a,m+b+1)
       \le C(m+1)^{-2a}.
$$
第一步用 $(P_m^{a,b}-1)/x$ 的次数低于 $m$ 去掉一份 $P_m^{a,b}$，再对 $1/x$ 分部。由导数公式
$P_n'=-n(n+\alpha+\gamma+1)P_{n-1}^{\alpha+1,\gamma+1}/(\alpha+1)$，
有 $\int\rho(1-x)^2(P_n')^2\le C n^{2-2\alpha}$。因 $xw_n'=-P_n'-w_n$，只余 $w_n$。

在 $x\ge1/2$ 直接用 $P_n$ 的平方矩。若 $\alpha<1$，在 $[0,1/2]$ 对 $x^{\alpha-2}(P_n-1)^2$ 分部，丢去非正上端项及用 Cauchy，积分至多为 $4(1-\alpha)^{-2}\int_0^{1/2}x^\alpha(P_n')^2 dx$。若 $\alpha\ge1$，在 $x\ge n^{-2}$ 对 $P_n^2/x^2$ 用上面的 $1/x$ 比较再乘 $n^2$，对 $1/x^2$ 直接积分。最后 $x\le n^{-2}$ 时 $|w_n|\le C n^2$，由
$$
    P_n=\sum_{j=0}^n
       \frac{(-n)_j(n+\alpha+\gamma+1)_j}{j!(\alpha+1)_j}x^j
$$
对非常数项取绝对值即得。这证明 (2)。此外 $P_n,w_n,x w_n'$ 的一致范数均至多是 $C n^{C_{d,k}}$。确实多项式 Markov 界使得最大值一半在长度至少 $c n^{-2}$ 的区间上保持，用 $\int\rho P_n^2\le C$ 得最大值的多项式界，再对导数用 Markov 即可。

## 先给定点外，再只读活动块

取 $V_i=(\ell_i X_i,-q_i Y_i)$，令
$$
 D_i=\operatorname{div}_i(w_n(\ell_i)V_i)
                +w_n(\ell_i)V_i\cdot\Big(H_i+\sum_j J_{ij}s_j\Big),
           \qquad E_i=P_n(\ell_i) U_i .
$$
给定点外自旋时，$D_i$ 由球面分部均值为零，$D_i,E_i$ 的条件二阶矩均受 (2) 右侧控制。这里用
$\operatorname{div}V_i=k-Nq_i$ 及 $V_i\cdot\nabla_i\ell_i=-2\ell_i q_i$。另有
$$
       |\pi(E_i\mid s_{\ne i})|
                    \le C\exp(-c n\log(n+1)).                       \tag{3}
$$
确实条件积分的分子先将局部指数展开。乘上 $U_i$，在给定 $x$ 后按独立均匀方向作单球平均，低于 $2n-1$ 次的指数项只留下关于 $x$ 的次数低于 $n$ 的多项式。它与 $P_n$ 正交。余下部分按有界局部作用的 Taylor 尾和 $\int\rho P_n^2\le C$ 估计。这里不需要外场同向。

对 $0<|a_i|\le1$，单点分别取 $n_i=\lceil C_0 R(|a_i|)\rceil$。取固定 $C_0$ 足够大，(3) 右侧至多 $C|a_i|$。同时 $|a_i| n_i^{C_{d,k}}$ 一致有界，故 $a_i(D_i+E_i)$ 有统一绝对界。由有界区间上的指数二次上界，给定点外后该项的任一固定倍数的对数指数矩至多 $C a_i^2 L_d(|a_i|)$。有界度着色，同色给定其余自旋后独立，再由 Hölder 求和。记
$A=\sum_{0<|a_i|\le1}a_i(D_i+E_i)$，所得为
$$
            \log\pi e^{\pm 2A}\le C\sum_{0<|a_i|\le1}a_i^2 L_d(|a_i|).
$$
给定长度，两块方向独立。$D_i+E_i$ 的活动项恰为 $U_i$，因为 $\ell_i w_n+P_n=1$。因此
$$
           \pi(A\mid X)-K A
                 =\sum_{0<|a_i|\le1} a_i(U_i-KU_i) .
$$
两次条件 Jensen 和 Cauchy 即给 (1) 在这些项上的结论。对 $|a_i|>1$ 直接用 $|a_i U_i|\le C a_i^2$，完成证明。

## 普通次数

若活动块场同向非负，在该块配分的普通边及场展开上令 $m_i$ 为点 $i$ 的半度数，场腿也计入。即使另有未读出的自环，此处 $m_i$ 只读原作用。给定长度，指数中另加 $\sum a_i m_i$ 等于将该块在各点的长度乘 $e^{a_i/2}$。因此 $K m_i=K U_i/2$，当 $\|a\|_\infty\le1$ 时，
$$
    \log\mathbb E\exp\left(\sum_i a_i(m_i-Km_i)\right)
                    \le C\sum_{i:a_i\ne0} a_i^2 L_d(|a_i|).          \tag{4}
$$
确实固定方向后，作用差与 $\sum a_i U_i/2$ 的差至多 $C\sum a_i^2$，再用 (1)。若 $(k,d)=(1,2),(2,2)$，按[两种无损逐边界](exponential.md)对齐向场使用时可把 $L_d$ 换成一。对任意 $k$，在[自环的次数时间式](../fieldpower/clock.md)中以被动块为这里的活动块，留下的原平面有 $d=2$，所以 (4) 的逐项损失只需 $R(|a_i|)^2$，没有支撑大小。这一式的表仍是确定的，不能直接套于给定总次数后选择的整张方向表。
