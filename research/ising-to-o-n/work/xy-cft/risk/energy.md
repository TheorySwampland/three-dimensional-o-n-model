# 一套二值先验的非负能量尾

采用[独立保留交错符号](mask.md)的三维临界自由 XY 及非零全格距磁极限假设。只在每个偶点保留第一坐标号、每个奇点保留第二坐标号。这套固定二值律记为 $R$。不另读取隐藏振幅、强度不同的新字母或任何连续角。以下为研究推导，待复核。

## 只给内盒与外壳的二值律

固定 $0<s<u<v$，$a=1/L$，$c_a=b(a)^2L^3$。取
$$
     X=R|_{Q_s},\qquad V=R|_{Q_v\setminus\overline Q_u}.
$$
令 $M_p$ 在 $V$ 的点集 $I$ 上以概率 $p$ 逐点独立保留，$V_{M_p}$ 表含位置的所留位表。在 $X,V$ 的真实边缘乘积下，设
$$
    K(x,z)=\frac{\Pr(X=x,V=z)}{\Pr(X=x)\Pr(V=z)},\quad
    F(z)=\sqrt{K(\cdot,z)}\in L^2(\mu_X),\quad
    E_a(p)=\mathbb E\|F(V)-\mathbb E[F(V)\mid V_{M_p}]\|^2 .
$$
每个 $z$ 都有 $\|F(z)\|=1$。取 $p_t=1-e^{-\pi^2t/(8c_a)}$。则[有号屏蔽 (S)](../pressure/kernel.md)等价于对所有上述半径组
$$
              \boxed{\quad
                 \lim_{t\to\infty}\limsup_{a\downarrow0}E_a(p_t)=0 .
                    \quad}                                         \tag{1}
$$

**证明。** 写 $d(X,V\mid U)$ 为平均条件总变差。取 $U=V_{M_{p_t}}$。由[单端平方根风险](poisson.md#在临界-xy-中的一侧预测)，
$$
       E_a(p_t)\le2d(X,V\mid U)\le 2\sqrt{E_a(p_t)}+E_a(p_t).
$$
因为 $U$ 是 $V$ 的局部报告，此处 $d$ 恰是给 $V$ 和只给 $U$ 时预测 $X$ 的总变差均值。若有 (S)，按[高斯单端等价](../pressure/sparse.md)及[同剂量转移 (3)](mask.md#结论)，把 $X,V$ 扩大到相应区域的全部真自旋所得的 $d$ 趋零，故得 (1)。

反之，给定原屏蔽所需的 $0<r<u<v<R_0$，选 $r<s<u$。记 $A$ 为 $Q_r$ 内部、$B$ 为 $Q_{R_0}$ 外部真自旋。用[符号带交比 (4)](binary.md#符号带)，在 $r,s$ 之间和 $u,v$ 之间各放一条正宽符号带。第一条的报告包含于 $X$，第二条的报告包含于 $V$。给定 $X$ 后再增加 $U$，第一带以外的一切已读数分别只在相应一侧。故可将 $A$ 按给定 $X,U$ 的核重抽，代价 $O(L^2 e^{-cL})$。同理给定 $V$ 后可将 $B$ 按给定 $V,U$ 的核重抽。于是
$$
       d(A,B\mid U)\le d(X,V\mid U)+C L^2 e^{-cL}.
$$
再积分并用[后验双抽样 (2)](mask.md#结论)推到高斯，得 (S)。

## 观测量的精确导数

令 $M_p^{(i)}$ 在 $I\setminus\{i\}$ 上独立保留，$\mathcal F_{i,p}$ 表其位置和取值。置
$$
     m_{i,p}=\mathbb E[R_i\mid\mathcal F_{i,p}],\qquad
     b_{i,p}=\operatorname{Cov}(F(V),R_i\mid\mathcal F_{i,p})
                         \in L^2(\mu_X).
$$
每点的条件边缘均在 $[c,1-c]$ 内，因为再固定其余全部角，局部场长至多 $6\beta_\chi$。有
$$
       -E'_a(p)=\sum_{i\in I}\mathbb E
                  \frac{\|b_{i,p}\|^2}{1-m_{i,p}^2},\qquad
       \int_0^1\sum_i\mathbb E
                  \frac{\|b_{i,p}\|^2}{1-m_{i,p}^2}\,dp\le1 .         \tag{2}
$$
事实上 $E_a$ 是掩膜概率的多项式，先将各点概率作独立变量，对第 $i$ 个求导就是强制给出与不给出该点的风险差。二值回归中条件预测增量为 $b_{i,p}(R_i-m_{i,p})/(1-m_{i,p}^2)$。平方积分后求和即得。第二式用 $E_a(1)=0$ 及 $E_a(0)\le1$。

因此 (1) 只要求 (2) 的单位质量在 $c_a p\to\infty$ 处无尾，即
$$
         \lim_{t\to\infty}\limsup_{a\downarrow0}
               \int_{t/c_a}^1\sum_i\mathbb E\|b_{i,p}\|^2\,dp=0.     \tag{3}
$$
分母的一致界及 $p_t\sim\pi^2 t/(8 c_a)$ 允许在 (3) 省掉固定常数。这种积分不取最大响应，不涉及任意指定的外部符号，也无需对二值律假定任一格条件。被积量中的 $F$ 来自完整内盒符号的平方根条件密度，尚未控制其在中间保留率的尾部。

## 仅用真实条件磁化差

另取一次 $X,V,M_{p_t}$ 的真实抽样。将未读的 $V$ 按任意顺序逐个揭露，记 $i_j$ 为当前点，$\mathcal G_j$ 含 $V_{M_{p_t}}$、已读的前段、当前点，顺序不使用 $X$ 或未读位。则 (1) 也等价于
$$
  \lim_{t\to\infty}\limsup_{a\downarrow0}\mathbb E\left[
    1\wedge\sum_j
    |\mathbb E[R_{i_j}\mid X,\mathcal G_j]
             -\mathbb E[R_{i_j}\mid\mathcal G_j]|^2\right]=0 .       \tag{4}
$$
对真实实验与先给稀疏表再独立重抽 $X$ 的实验，似然比增量在一个紧正区间，每步相对熵与显示的差平方等价，故用[两次停时](letter.md#跳跃的截断)即可。只求充分性时可只在 $V$ 的一条宽 $C\log L$ 格步的内部符号带上揭露，由第一次证明中的交比隔断替换 $V$ 即可。必要性由缩小额外揭露表后平均总变差不增给出。
