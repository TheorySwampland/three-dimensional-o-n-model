# 实际场密度比的梯度和单点约束

研究推导，待复核。有限球面铁磁图，$N\ge3$，边强 $J_{ij}$，场沿 $X$，$h_i\ge0$。令 $u_i=X_i^2$，给定此表，$X_i=\sqrt{u_i}\sigma_i$。记
$$
 Z_h(u)=\mathbb E_{\rm sign}\exp\left[
     \sum_{\{i,j\}}J_{ij}X_iX_j+\sum_i h_iX_i\right],
 \qquad f(u)=Z_h(u)/Z_0(u).
$$
这里先验的符号独立公平。场改变整张表的真实密度比为 $f/\mu f$，$\mu$ 是原无场的 $u$ 律。以下给出比单调性更强的约束。参见[对全部递减测试的障碍](drift.md)。

## 全表的系数

对每个 $i$，
$$
   W_i(u):=Z_0(u)^2\partial_{u_i}f(u)
         =\sum_{m\ge0}a_{i,m}u^m,\qquad a_{i,m}\ge0                  \tag{1}
$$
是对所有 $u_j$ 联合的非负幂级数，$m$ 为多重指标。对该点一个变量的系数还有
$$
   \boxed{\quad
        W_i(0,u_{\ne i})\ \preceq\ W_i(u)\
       \preceq W_i(0,u_{\ne i})
          \cosh\left(\left[h_i+2\sum_j J_{ij}\right]\sqrt{u_i}\right) .
        \quad}                                                       \tag{2}
$$
$\preceq$ 指在固定其余位置后，关于 $u_i$ 逐系数比较。右端的常数不依赖其它场强和图的大小。

证明 (1) 时取两个独立副本，分别有场和无场，令 $X_j^\pm=X_j^{(1)}\pm X_j^{(2)}$。对 $Z_0\partial_i Z_h-Z_h\partial_i Z_0$，共同指数为
$$
      \tfrac12\sum_{\{j,k\}} J_{jk}(X_j^+X_k^++X_j^-X_k^-)
           +\tfrac12\sum_j h_j(X_j^++X_j^-),
$$
插入为
$$
    \frac1{4u_i}
       \left[\sum_j J_{ij}(X_i^+X_j^-+X_i^-X_j^+)
                                      +h_i(X_i^++X_i^-)\right].
$$
在每点，两个和差变量之一为零，另一个是带公平号的 $2\sqrt{u_j}$。展开后每个保留项在该点都是一类变量的偶次幂，在 $i$ 处至少二次，恰够消去分母。所有系数非负，级数在任意有限闭方盒上一致收敛。

## 删去一处

删去 $i$，记相应的两份配分为 $Z_h^*,Z_0^*$，期望 $\mathbb E$ 取删点后的有场及无场独立副本。置
$$
       A=h_i+\sum_j J_{ij}X_j^{(1)},\qquad
       B=\sum_j J_{ij}X_j^{(2)},\qquad
       L=h_i+2\sum_j J_{ij},\qquad s=\sqrt{u_i}.
$$
直接把 $i$ 的符号积掉，得
$$
     \frac{2W_i}{Z_h^* Z_0^*}
      =\frac1{2s}\mathbb E\left[
         (A-B)\sinh(s(A+B))+(A+B)\sinh(s(A-B))\right] .
$$
在零处右端为 $\mathbb E[A^2-B^2]$。删点后的两个副本转到和差变量，再给定全部和差变量的绝对值，则正负两类符号是两个独立的非负场铁磁 Ising。故 $A+B,A-B$ 在该条件下独立，各自是常数 $h_i$ 加上符号的非负线性组合，系数和含常数不超过 $L$。

对任一这样的线性组合 $H$ 及奇数 $l\ge1$，有
$$
                     0\le\mathbb E H^l\le l L^{l-1}\mathbb E H .
$$
将常数视为全正场点的权。对奇数枚指定标签，给定符号 FK 的连通分区，乘积条件均值为零或一。取一时至少一枚标签须接到场点，否则各自由簇上的偶数性不可能成立。用并界再按线性权求和即得。分别用于两个双曲正弦级数，得到 (2)。删点后的其余位置也可直接用任意对称紧支撑标量先验，只需把 $L$ 中的权乘相应支撑上端。事实上在和差变量的绝对值给定时，先验对两个符号各自翻号不变。

## 按梯度取样

令
$$
         d\rho_i=\frac{\partial_i f}{\mu(\partial_i f)}\,d\mu
$$
并只取分母非零的点。设最大度、各边强和 $h_i$ 都有上界，常数可依赖这些界及 $N$。以 $d\pi$ 表示 $\mathrm{Beta}(1/2,(N-1)/2)$ 先验。给定其余任意记录，
$$
   \boxed{\quad
    c\,d\pi(u_i)\ \le\ d\rho_i(u_i\mid u_{\ne i})
                           \ \le\ C\,d\pi(u_i).
     \quad}                                                         \tag{3}
$$
此外对于任意指定的点集 $A$ 和 $0<a<1$，
$$
               \rho_i\{u_j\le a,\ j\in A\}
                          \le (C\sqrt a)^{|A|}.                     \tag{4}
$$
这些条件比较均按几乎处处理解。

事实上 $\rho_i$ 相对于先验乘积的密度正比于
$$
               W_i(u)\,\frac{Z_\perp(1-u)}{Z_0(u)} ,
$$
其中 $Z_\perp$ 为其余 $N-1$ 轴的方向配分，使用对应的平方半径表。单独改变任一点的平方半径，后两个配分各只改变有界总强度的边。于是 (2) 直接给 (3)。在其它点，只用 (1) 中 $W_i$ 不减，给条件下尾至多 $C\pi[0,a]$。逐点取条件期望得 (4)。该证明对垂直块不使用相关不等式。

## 对补偿后温度导数的用法

三维最近邻齐次周期，沿用[实场校准](balance.md#在真实正场下抵消取向差的标量响应)的 $Q_X,\lambda,P,M,V$。定义 $J(u)=\mathbb E_0[Q_X\mid u]$。若可积的向量场 $b_i(u)$ 实现
$$
       \operatorname{Cov}_\mu(J,F)
                          =\mu\sum_i b_i\partial_i F
$$
对全部光滑 $F$ 成立，则
$$
       \boxed{\quad
        \frac{\beta}{N}\partial_\beta P+\frac12 hM
          =\frac1{V\mu f}\sum_i\mu(\partial_i f)
                                    \rho_i[u_i+b_i] .
               \quad}                                                \tag{5}
$$
确实 $\sum_i u_i\partial_i\log f$ 是两份符号图的 $\beta U_X$ 均值之差再加有场图的 $\tfrac12 h\sum X_i$ 均值。加入记录差的 $\operatorname{Cov}_\mu(J,f)$，用[取向差的消去 (1)](balance.md#在真实正场下抵消取向差的标量响应)即得。

所以在 (5) 中既可直接估计 (3)、(4) 限制下的实际梯度平均，也可按 (1) 只验证
$$
                 \int(u_i+b_i)\frac{u^m}{Z_0(u)^2}\,d\mu\ \ge0
$$
对各点各多重指标成立。这是充分条件，不要求对所有非负测试成立。例如若逐点只在某个确定集合中的坐标同时很小时出现负值，(4) 使该处平均代价在负值有界时按集合大小指数减小。这里未构造满足这些矩条件的向量场。
