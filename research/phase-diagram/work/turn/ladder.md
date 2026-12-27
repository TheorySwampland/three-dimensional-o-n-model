# 将四分量整星的相对比较归到圆周图一束场的偶矩

研究推导，待复核。这里给出一个只在零场圆周上检验的充分条件。无需平移不变或局部极限。

## 一束场

令 $\pi$ 为任意有限铁磁圆周图的零场律，$T=\cos(\theta_x-\theta_y)$，$x\ne y$，不要求这条边已有正强度。取非负表 $p$，$\sum p_j\le B$，设
$$
       S=\sum p_j \cos\theta_j,\qquad
       H_n=\operatorname{Cov}_\pi(T,S^{2n})\ge0 .
$$
考虑条件
$$
 \boxed{\qquad
         \sum_{n\ge1}\frac{n H_n}{(2n)!}\ \le\ C_B H_1 .
       \qquad}                                                       \tag{A}
$$
比如对 $\sum p_j\le1$ 有 $H_n\le C^n((2n)!)^{1-\epsilon} H_1$ 就足够。按旋转，$H_n$ 也就是 $4^{-n}\binom{2n}n$ 乘 $|\sum p_j e^{\mathrm i\theta_j}|^{2n}$ 对试加 $T$ 键的一阶响应。这里的 $x,y$ 可以远离 $p$ 的支集。

令 $Z(a)=\pi\exp(\sqrt a S)$，$P(a)=\pi(T\exp(\sqrt a S))/Z(a)$。由[单角平方 (2)](sine.md#双角的单项比较)，$Z(a)^2P'(a)$ 有非负幂级数。事实上用场方向 $p$ 除以 $2\sqrt a$，场边总次数只有奇数有贡献，在单角中把所有点同时转过 $\pi$ 即知。另有
$$
              Z(a)(P(a)-P(0))=\sum_{n\ge1}\frac{H_n a^n}{(2n)!}.
$$
因此 (A) 等价于
$$
       \sup_{a\in[0,1]} P'(a)\le C_B P'(0),\qquad
       \inf_{a\in[0,1]} P'(a)\ge c_B P'(0),                         \tag{1}
$$
其中下界无条件成立，系数仅变常数。确实 $1\le Z\le e^B$，$Z'$ 非负有界，$P'(0)=H_1/2$。把左边乘积求导即可往返。实际使用中即便把上界改成 $P'(a)\le C_B(P(a)-P(1/4))$ 于 $a\ge1/2$，也足够作下面的高端估计。

## 对端点星

取带实际半径的零场圆周图，平方长度 $q_j\in[0,1]$，指数 $\sum J_{ij}\sqrt{q_iq_j}\cos(\theta_i-\theta_j)$。记 $I$ 为对数配分，$K_{xy}=\partial_{J_{xy}} I$，允许试加边。若 (A) 成立，则在 $\sum_j J_{ij}\le B$ 时，
$$
  \begin{aligned}
    0\le\partial_i K_{xy}\big|_{q_i=s}
                      &\le C_B \partial_i K_{xy}\big|_{q_i=t},\\
    0\le\partial_i\partial_j I\big|_{q_i=s}
                      &\le C_B \partial_i\partial_j I\big|_{q_i=t}
                   \qquad (j\ne i,\ 0\le s,t\le1),
  \end{aligned}                                                       \tag{2}
$$
$\partial_i=\partial_{q_i}$。把 $\theta_i$ 钉成零角，其余图正好带 $p_j=J_{ij}\sqrt{q_j}$。当 $i\notin\{x,y\}$，第一行来自 (1)。若 $i=x$，置 $u=\sqrt{q_i}$，$m(u)=E_{up}\cos\theta_y$，则
$$
       \partial_i K_{iy}=\frac{\sqrt{q_y}}2(m(u)/u+m'(u)).
$$
其中 $m'(u)\ge0$，$m(u)\ge e^{-B}u\pi(x_y S)$，这里 $x_y=\cos\theta_y$。还有 $m'(u),m(u)/u\le C_B\pi(x_y S)$。为看上界，对 $\pi(x_y S^{2n+1})$ 将 $y$ 标签沿实配对跟到一枚场腿，至多 $2n+1$ 种选择。去掉该路后剩余图为各点半径削弱的真实图，未归一角矩按剩下的 $2n$ 枚腿支付至多 $B^{2n}$ 倍剩余配分。即得
$$
             \pi(x_y S^{2n+1})\le(2n+1) B^{2n}\pi(x_y S).
$$
用到的削弱也可直接看单点矩，删去 $b$ 对以后待接的 $d$ 对其权比是 $(1)_d/(1+b)_d$，恰为 $\operatorname{Beta}(1,b)$ 的 $d$ 阶矩，$b=0$ 取一。展开分子和一次导数得到上下界。最后用
$2q_j\partial_j I=\sum_l J_{jl} K_{jl}$
即得 (2) 第二行，在 $q_j=0$ 用连续性。

## 回到实际模型

给[按所测轴分块](mono.md)的图取三或四分量。以含场的两轴为第一块，其余一或两轴为第二块。用 $T$ 依次指整块，$a$ 是这一块的平方比例，含场块取 $F=X_f$，另一块取 $F=-X_f$。第一块给定表后加一个长度为一的自由场点，条件磁化恰是读到该点的圆周点积。故对第一块将 (2) 代入[实轴费用 (2)](mono.md#只付一根实轴)，对第二块用 (2) 或[符号版](../dilation/star.md)，余下的条件密度比证明完全相同。$a$ 边缘改为与 $\operatorname{Beta}(\dim T/2,(N-\dim T)/2)$ 一致可比，阈值核与 $a^{\dim T/2}(1-a)^{(N-\dim T)/2}$ 可比。两种选法的 $q_i\operatorname{Cov}(F,a)$ 都是 $(N-2)D_i(f)/N$。还原纵横轴如[整星 (1)](pin.md#恢复边缘)，于是 (A) 蕴含
$$
         q_i|\partial_{q_i}m_f|+h_i|\partial_{h_i}m_f|
           +\sum_j J_{ij}\sum_d|\partial_{J_{ij}^d}m_f|
                              \le C_B D_i(f)/q_i                     \tag{3}
$$
也在四分量成立。这里只需试验 $p$ 支在被删点邻点及场点的情形。三分量已无条件得到 (3)。

(A) 仍待证。即使 (1) 所用图没有另加的实场点，(A) 的试加键也只改变原来的圆周图，不能把[同向场下的合并](sine.md)中一根场腿直接改成该试加键。
