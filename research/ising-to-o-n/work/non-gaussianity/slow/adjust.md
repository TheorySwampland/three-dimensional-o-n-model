# 给分母补一份按当前图确定的窗

**有限图推导，待复核。** 沿用[嵌套角图](nested.md)的记号 $q\le p$，普通弱端 $w$ 和参考窗 $F$ 非负。以下给出一个可取消归一化误差的选择。一次更新不需要[行上界 (4)](nested.md#按高度递推)，多次更新需计算新增参考窗在以后各次损失多少响应。

## 一次更新

记
$$
       W_p(F)=G_p(w,F),\qquad P_i^p(F)=G_p(i,F),
       \qquad M_D(p,F)=\sum_{i\in D} m_i\frac{G_p(w,i)}{P_i^p(F)} .
$$
$m_i\ge0$ 固定，零项不计。设 $P_i^p(F)>0$ 且 $G_q(i,i)>0$ 于 $i\in D,\ m_i>0$。对每个 $\lambda>0$，存在唯一的 $H\ge0$，支在 $D\cap\{m_i>0\}$，使
$$
            H_i P_i^q(F+H)=\lambda^2 m_i
                      \qquad(i\in D).
                                                                    \tag{1}
$$
此 $H$ 不依赖 $w$。则
$$
 \boxed{\begin{aligned}
        M_D(q,F+H)
             &\le M_D(p,F)+\frac{W_p(F)-W_q(F)}{2\lambda^2},\\
        W_q(H)&=\lambda^2 M_D(q,F+H).
 \end{aligned}}                                                     \tag{2}
$$
若第一式中出现过大的 $W_p(F)$，还有
$$
       \lambda^2 M_D(q,F+H)^2\le 2 W_p(F) M_D(p,F).                 \tag{3}
$$

先在 $i\in D,\ m_i>0$ 的正象限上极小化
$$
          \tfrac12 G_q(H,H)+G_q(F,H)
                     -\lambda^2\sum_i m_i\log H_i .
$$
二次型半正定且各项非负，所用对角严格正；目标严格凸，在边界以及趋向无穷远时趋于正无穷。故有唯一内点极小者，其方程就是 (1)。归一化各格点的 (1) 可见任意 $t>0$ 及 $S=\{i\in D:H_i>t\}$ 均有
$$
                  G_q(H\mathbf1_S,H\mathbf1_S)
                             \le\lambda^2\sum_{i\in S}m_i .
$$
同式对任一子集成立。

令 $P_i=P_i^p(F),\ Q_i=P_i^q(F+H)$，在[行列式的上界 (2)](nested.md#一项带着二点差的行列式估计)中取
$$
       h_i=\frac{m_i}{P_i Q_i}\mathbf1_D(i).
$$
置
$$
           A=\sum_{i,j\in D}
               \frac{m_iG_p(w,i)}{P_i Q_i}\,G_q(i,j)\frac{m_j}{Q_j},
           \qquad \Delta=W_p(F)-W_q(F).
$$
则
$$
       M_D(q,F+H)-M_D(p,F)\le\sqrt{2\Delta A}-\lambda^2 A .
$$
正项直接用行列式，负项就是把 $P_i^q(F)$ 换到 $Q_i$ 的代价，恰好含有同一份 $A$，这是 (1) 的用途。对 $\sqrt A$ 完全平方即得 (2) 首行，次行也由 (1)。最后在[异图比较 (1)](domination.md#异图不等式)中取 $x=w,\ y=F,\ h_i=H_i/P_i$，得
$$
          W_q(H)^2
             \le 2 W_p(F)\sum_{i\in D}
                 \frac{H_iG_p(w,i)}{P_i}G_q(i,H)
             \le 2\lambda^2 W_p(F)M_D(p,F),
$$
代入 (2) 次行即得 (3)。

## 在一棵树上继续使用

取[按高度递推](nested.md#按高度递推)的层、段、时刻 $t_D$ 和共同逐点下降的图 $q_t$。第零层图为 $a$、参考窗为 $F$，每一层更新区间 $(t_E,t_D]$ 的重数至多 $K$，$E$ 为 $D$ 的父段。令 $F_E$ 为到达 $E$ 时已用的参考窗。在第 $j$ 层若 $t_D>t_E$，按 (1) 用 $p=q_{t_E}, q=q_{t_D}, F_E,\lambda_j$ 取 $H_D$，置 $F_D=F_E+H_D$。若 $t_D=t_E$ 则 $H_D=0,\ F_D=F_E$。下文称前者为更新段。要求各次满足 (1) 的正性条件，初层所有分母为正。

记
$$
      M_j=\sum_{D\text{ 在第 }j\text{ 层}} M_D(q_{t_D},F_D),
                 \qquad W_0=W_a(F).
$$
为单记旧窗在子段的费用，对任一第 $l$ 层更新段 $A$，$l<j$，置
$$
  c_{Aj}=
     \frac{1}{W_{q_{t_A}}(H_A)}
         \sum_{\substack{D\subseteq A\text{ 为第 }j\text{ 层更新段}\\E\text{ 为其父段}}}
           \left[W_{q_{t_E}}(H_A)-W_{q_{t_D}}(H_A)\right].
$$
零分母时置零。沿链的单调性及时间区间重数上界给 $0\le c_{Aj}\le K$。记第 $l$ 层这些数的上确界为 $c_{lj}$，空集取零。则
$$
 \boxed{\quad
     M_j\le M_{j-1}+\frac{K W_0}{2\lambda_j^2}
               +\frac12\sum_{1\le l<j}
                       c_{lj}\frac{\lambda_l^2}{\lambda_j^2}M_l .
        \quad}                                                      \tag{4}
$$
事实上在 (2) 首行的下降量中按 $F_E=F+\sum_{A\supseteq E} H_A$ 逐项求和。初窗下降总和至多 $K W_0$，新增窗的各下降量由 $c_{Aj}$ 的定义及 (2) 次行给出。只有更新段会有新的费用。这里也可以将上确界 $c_{lj}$ 换成按 $M_A(q_{t_A},F_A)$ 加权、分母为 $M_l$ 的平均值。

例如固定 $\tau>0$，取 $\lambda_j^2=2^{\tau j}$。只要
$$
       \sup_j\sum_{1\le l<j}2^{-\tau(j-l)} c_{lj}
                                                 \le 2(2^\tau-1),
$$
就有
$$
       M_k\le C_{\tau,K}\,2^{\tau k}(M_0+W_0).
$$
可对 $M_j$ 用所有此前 $M_l$ 的最大值在 (4) 中递推。充分条件只需对 $j-l$ 在一段固定长度内的 $c_{lj}$ 有充分小的上界，因为远项可直接用 $K$。

## 还要观察什么

取非负终窗 $f$，$r_i=P_i^a(F)$，$m_i=f_i r_i$。此时 $M_0=G_a(w,f)$。若有 $\rho>0$ 使第 $k$ 层的每个端点 $i\in D$ 都满足
$$
                P_i^{q_{t_D}}(F_D)\le \rho r_i ,
$$
则
$$
              \sum_{D\text{ 在第 }k\text{ 层}}
                   G_{q_{t_D}}(w,f\mathbf1_D)\le \rho M_k .
$$
因此 (4) 中的近期下降量及末层普通响应上界可一起用作[保留率比较](nested.md#平方根尺度)的另一组充分条件。末层针对的是沿路**所有**已加窗之和。一个方便之处是任一新增窗 $H_A$ 在产生时已有 (1) 后的确定性能量上界，以后只能下降。尚未在真实筛选的角图上证明所需的末层上界及 (4) 的近期小量。只用 $c_{lj}\le K$ 代入 (4)，一般仍会留下指数费用。
