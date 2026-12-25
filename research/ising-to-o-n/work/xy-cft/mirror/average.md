# 可积密度的对数矩与偶磁词的外预测

**研究推导，待复核。** 本文不预设环带 Markov 性或接缝紧性。取三维最近邻自由 XY 在 $\beta_\chi$ 的标度协变极限 $\Phi$，分量二点为 $|x-y|^{-q}$，$1<q=2\Delta\le3/2$，无接触。$X$ 记 $Q_1$ 内整个真磁场，$Y$ 为 $Q_b$ 外整个真磁场，$b>1$，$Q_a$ 为开立方体。设它们对边缘乘积 $d\mu(X)d\nu(Y)$ 有密度 $k$。绝对连续性可来自[有号屏蔽](../pressure/kernel.md)；下文另需一项对数矩。

设 $F$ 是至多 $d$ 枚有界紧支实分量磁窗的多项式，支撑在 $Q_1$，$d\ge2$ 为偶数，$F$ 在整体自旋反号下为偶。记
$$
 F_{s,x}=F\big(s^\Delta\Phi(x+s\,\cdot)\big)-\mathbb E F(\Phi),
 \quad m_s(x,Y)=\mathbb E[F_{s,x}\mid Y],\qquad 0<s<1/4.
$$
取 $2\le p<\infty$，置
$$
       D_p(s)=
       \begin{cases}
          s^q,&pq<3,\\
          s^q(1+|\log s|)^{1/p},&pq=3,\\
          s^{3/p},&pq>3.
       \end{cases}
$$
若 $h\ge1$ 且
$$
        M_h=\int k(1+\log_+ k)^{dh/2}\,d\mu d\nu<\infty,
$$
则有混合范数界
$$
 \boxed{\quad
   \left\|\ \|m_s(\cdot,Y)\|_{L^p(Q_{1/2})}\right\|_{L^h(\nu)}
       \le C_{F,p,h}\, M_h^{1/h} D_p(s).\quad}                       \tag{1}
$$
因而对 $Q_R$ 外全部真场的预测 $P_R$，$R\ge 8(b+1)$，
$$
       \|P_R F_{1,0}\|_p \le C_{F,b,p}\, M_p^{1/p} D_p(1/R).         \tag{2}
$$
例如只需 $\int k(1+\log_+ k)^d<\infty$，便有二阶范数幂 $q$，在 $q=3/2$ 时另付一个根号对数。密度的任意 $1+\epsilon$ 阶矩使这些条件对所有有限阶磁词和 $p,h$ 成立，不要求 $\epsilon\ge1$。这些结论还没有把固定磁词改为任意局部函数。

## 加权平移和

对 $g\in L^{p'}(Q_{1/2})$，$p'=p/(p-1)$，$\|g\|_{p'}\le1$，有
$$
 \left\|\int g(x) F_{s,x}\,dx\right\|_{L^n(\mu)}
          \le C_{F,p} n^{d/2} D_p(s) \qquad(n\ge2).                 \tag{3}
$$
由[双副本消去](../concentration/parity.md#以二点矩阵控制中心化和)，任意两腿的配对费用可取 $C_F L_s(x-y)$，其中 $L_s(w)=\min(1,(s/|w|)^q)$。对有限测度 $d\lambda=|g(x)|dx$，沿用箭头图的叶与环积分即可取代价
$$
 \max\left\{\sup_x\int L_s(x-y)|g(y)|\,dy,\,
      \left(\iint L_s(x-y)^2 |g(x)||g(y)|\,dxdy\right)^{1/2}\right\}.    \tag{4}
$$
无需总质量一，因为两项对 $|g|$ 一阶齐次。第一项由 Hölder 至多为 $\|L_s\|_{L^p(Q_2)}$，第二项平方由 Young 卷积不等式至多为 $\|L_s^2\|_{L^{p/2}(Q_2)}$。在 $pq=3$ 时第一项最多付对数的 $1/p$ 次幂，故 (4) 一律至多 $C_p D_p(s)$。用原箭头图积分就得到 (3)。连续权可用归一化的 $|g|$ 直接作每次积分的抽样律，或先有限求和再逼近。

## 在固定外记录上取对偶

设 $T_g=\int g(x)F_{s,x}\,dx$，由 (3) 的全矩估计和指数展开，存在只依赖 $F,p$ 的 $C$ 使
$$
        \int\exp\!\left[(|T_g|/(C D_p(s)))^{2/d}\right]d\mu\le2 .
$$
故对 $\nu$ 几乎每个 $y$ 有
$$
  \left|\int k(X,y) T_g(X)\,d\mu(X)\right|
     \le C' D_p(s)\int k(X,y)(1+\log_+ k(X,y))^{d/2} d\mu(X).       \tag{5}
$$
具体地，置 $z=(|T_g|/(CD_p(s)))^{2/d}$，在 $z\le 2(1+\log_+ k)$ 处直接上盖；其余有 $kz^{d/2}\le C_d e^z$，常数项可由 $\int k(X,y)d\mu=1$ 吸收。对可数稠密的简单测试 $g$ 同时使用 (5)，再取上确界，得左侧最优值为 $\|m_s(\cdot,y)\|_p$。用条件 Jensen 对右侧取 $h$ 次幂并积分即得 (1)。

取 $h=p$。对每个 $|x|_\infty<1/2$，以 $x$ 为中心、半径 $b+1$ 的外域包含的信息不超过 $Y$，所以
$$
       \|m_s(x,Y)\|_p\ge\|P_{(b+1)/s} F_{1,0}\|_p .
$$
这是条件 Jensen 和标度平移律。积分并取 $s=(b+1)/R$ 即得 (2)。注意 (1) 的任意大 $h$ 放在空间积分**之后**，并不允许把 (2) 在任意 $p$ 的指数都取成 $q$。
