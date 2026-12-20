# 单个格点的线性预测能捕获多少条件均值

设 $N\ge2$，任意有限零场铁磁 $O(N)$ 图，单位球面均匀先验。取一点 $i$，定义
$$
         V=\frac1N\sum_{j\ne i}J_{ij}s_j,\qquad
         m=\mathbb E[s_i\mid (s_j)_{j\ne i}],\qquad
         r=\mathbb E|m|^2 .
$$
写
$$
     d_N=\begin{cases}
          (N+8)/(9N),&N=2,3,\\
          2/(N+2),&N\ge4 ,
         \end{cases}
       \qquad
     q_N=\frac{1-\sqrt{1-d_N}}2.
$$
以下为研究推导，待独立复核。对图、各点度数和所有边强度一致，有
$$
   \boxed{\qquad
       \min_{\lambda\in\mathbb R}\mathbb E|m-\lambda V|^2
            \le r\,\frac{d_N r(1-r)}{1-d_N r^2}
            \le q_N r .
   \qquad}                                                            \tag{1}
$$
例如 $q_2=1/6$。这个界只用邻居的固定线性组合。

## 合场的二阶矩

记 $\nu=N/2$，$\mathbb E_0$ 为完全删除 $i$ 后的自由期望，$M_k=\mathbb E_0 |V|^{2k}$。有
$$
           \left(M_k/(\nu)_k\right)_{k\ge0}\ \text{对数凹}.            \tag{2}
$$
确实由共同旋转，
$$
   \mathbb E_0 e^{h e_1\cdot V}
        =\sum_{k\ge0}\frac{M_k}{k!(\nu)_k}
                                  \left(\frac{h^2}4\right)^k.
$$
由[球面 Lee–Yang 多项式逼近](../../continuity/cone-source.md)，右边可在复紧集上一致地用 $h$ 的偶多项式逼近，它们作为 $h^2$ 的多项式只有负实根。具体地，单点偶多项式的乘积只施行偶总阶的微分，专取 $V$ 的一个方向后仍为偶式。各点的系数 $J_{ij}/N\ge0$，为零时可用正系数逼近，常数项对充分大的逼近阶数为正。对 $h^2$ 应用 Newton 不等式并传到极限，得 (2)。

令 $X=|V|^2$，
$$
       A(X)=\int_{S^{N-1}}e^{N\sqrt X\,s^1}\,d\sigma(s)
            =\sum_{k\ge0}\frac{\nu^{2k}X^k}{k!(\nu)_k},
       \qquad t=\mathbb E(m\cdot V).
$$
全图在 $i$ 以外的边缘是自由律乘 $A(X)$ 后归一化的结果。若 $V$ 恒零，(1) 直接成立。否则 $M_k>0$。给非负整数 $K$ 赋概率
$$
             p_k=\frac{\nu^{2k}M_k}{k!(\nu)_k\,\mathbb E_0 A(X)} .
$$
由 (2)，$(k+1)p_{k+1}/p_k$ 不增，与 $k$ 的协方差非正，故
$\mathbb E[K(K-1)]\le(\mathbb E K)^2$。一方面 $XA'(X)/A(X)=\nu m\cdot V$，另一方面幂级数移指标给
$$
  \mathbb E K=\nu t,\qquad
  \nu^2\mathbb E X=\mathbb E[K(K+\nu-1)]\le \nu^2(t+t^2).
$$
因此最佳线性预测捕获的平方均值至少为
$$
                     \frac{t^2}{\mathbb E X}\ge\frac{t}{1+t}.        \tag{3}
$$

## 反解单点磁化

记 $R(u)=\partial_u\log\int e^{u s^1}\,d\sigma(s)$，则
$$
       R'=1-R^2-\frac{N-1}{u}R,\qquad
       R(0)=0,\qquad R'(0)=1/N .
$$
由球面矩级数即可核对微分式。$R'$ 是严格正的方差，且 $R(u)\to1$ 于 $u\to+\infty$。对 $u\ge0$ 有
$$
       u\ \ge\ N R(u)\,\frac{1-d_N R(u)^2}{1-R(u)^2}.
                                                                         \tag{4}
$$
以下用 $v$ 表示磁化值，$d=d_N$，
$\psi(v)=N v(1-dv^2)/(1-v^2)$。
因 $0<d\le5/9$，$\psi$ 严格递增。令 $b=v^2$。直接计算
$$
 \psi'(v)\left(1-v^2-\frac{N-1}{\psi(v)}v\right)-1
   =\frac{b[\,2-(N+2)d+Nd(3d-1)b-Nd^2 b^2\,]}{(1-b)(1-db)}
     \le0 .
$$
当 $N\ge4$ 时方括号内常数项为零，一次系数非正。$N=2,3$ 时方括号的最大值为
$2-(N+2)d+N(3d-1)^2/4=0$。所以 $\psi^{-1}(u)$ 是上述方程的上解。对 $u>0$，方程右边随非负解的取值递减，$R-\psi^{-1}$ 在任何为正的区间都递减。因两者在零处连续且同为零，得 $R(u)\le\psi^{-1}(u)$，即 (4)。

条件均值沿 $V$，模长为 $R(N|V|)$。故
$$
     t\ge \mathbb E\left[ |m|^2
                        \frac{1-d|m|^2}{1-|m|^2}\right]
       \ge r\frac{1-dr}{1-r}.
$$
第二步用了 $x(1-dx)/(1-x)=dx+(1-d)x/(1-x)$ 的凸性。代入 (3)，捕获的平方均值至少为 $r(1-dr)/(1-dr^2)$。用 $r$ 减去此下界即得 (1)，第二个不等号只需对 $0\le r\le1$ 求最大值。

## 无边保留集与任意多个出口

现在 $D$ 为保留集，$S$ 为删除集。若 $D$ 内无边，对每个 $i\in D$ 以上述方式定义 $m_i,V_i,r_i,t_i$，令
$$
             b_i=\frac{d_N r_i(1-r_i)}{1-d_N r_i^2}.
$$
给定 $S$ 后，$s_i$ 对 $i\in D$ 条件独立，且条件均值和前文的 $m_i$ 相同。若
$\sum_{i\in D}b_i\le1$，则任意实源 $w$ 均有
$$
 \boxed{\qquad
   \min_{h\in\mathbb R^S}
      \mathbb E\left|\sum_{i\in D}w_i s_i-\sum_{a\in S}h_a s_a\right|^2
              \le \sum_{i\in D}w_i^2
              =\mathbb E_D\left|\sum_{i\in D}w_i s_i\right|^2 .
 \qquad}                                                              \tag{5}
$$
事实上各取 (1) 的最佳系数 $\lambda_i$，则由三角不等式和 Cauchy–Schwarz，
$$
  \mathbb E\left|\sum_{i\in D}w_i(m_i-\lambda_i V_i)\right|^2
      \le\left(\sum_i |w_i|\sqrt{b_i r_i}\right)^2
      \le\sum_i w_i^2 r_i .
$$
条件方差之和正好为 $\sum_i w_i^2(1-r_i)$，证明 (5)。因此在此情形 Schur 补的比较对矩阵半正定序成立。

特别只要 $|D|\le 2N+2$ 就够。$N=2,3$ 直接代入 $q_N$，而 $N\ge4$ 时
$1/q_N=N+2+\sqrt{N(N+2)}>2N+2$。在 XY 中，(5) 允许每个点接入任意多的出口，并允许 $S$ 内的任意图，因而与[共用出口估计](port-star.md)的限制不同。对更大的无边 $D$，此处没有排除各个局部非线性残差相加的影响。
