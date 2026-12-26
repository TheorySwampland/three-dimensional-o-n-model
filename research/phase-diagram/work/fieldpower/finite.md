# 局部场腿桥的紧性与四次亏损上界

研究推导，待复核。三维最近邻铁磁单位球面，固定有限 $N\ge3$，$\beta>0$，$m_*(\beta)=0$。取[零场周期极限](../../input/README.md#哪些温度必须分清) $\pi$。令 $b$ 为任意有限支撑非负表，$X,Y,Z$ 是正交轴，$X_b=\sum_i b_i X_i$，$\pi X_b^2=1$。按[有限磁窗](local.md)的记号，在 $\pi$ 上加实场 $t b_i X_i$，置
$$
   T_0(i,j)=\pi(Y_iY_j),\qquad a_i=T_0(i,b),\qquad
                      d_b=1-\pi(X_b^4)/3 .
$$
有
$$
       \boxed{\qquad d_b\le C\sum_i a_i^{16/5} .\qquad}             \tag{1}
$$
固定 $b$ 后先送体积到无穷。仅逐点收敛的核不能直接从全周期求和中取出右边。

## 有界窗中构造桥

先在大偶周期图上用同一 $b$，可按对应的零场方差微调公因子使方差为一，$b_i\le\sqrt N$。以下未标 $t$ 的有场量取 $t=1$。令
$$
     P(t)=\log\langle \exp(t X_b)\rangle_0,\qquad
     \mathcal B=P'(1)=\sum_i b_i M_i,\quad M_i=\langle X_i\rangle_1 .
$$
[正交场的两侧界及其证明](local.md)给 $\mathcal B\asymp1,\ M_i\le a_i$。此处右边 $a_i$ 也先用周期图。以[场腿桥 (1)](bridge.md#路径和长度)为基础，首尾的 $h^2$ 换成 $b_{x_0}b_{x_n}$，分母 $VhM$ 换成 $\mathcal B$，作用取实际场。归一化由整体转动
$\sum_{i,j} b_i b_j\langle Y_iY_j\rangle_1=\mathcal B$ 给出。桥律仍有反向不变性。给定额外长度后沿用活动平面的 $m_i,A_i,Q_i$ 及角配分，$\kappa_k$ 改为作用按 $t b$ 时的负对数配分比导数，在一处取值。写 $H_+=\sum_k\kappa_k$。则
$$
 \begin{aligned}
      \mathcal B-P''(1)&\le\mathcal B\mathbb E_\sigma H_+,\qquad
              \mathbb E_\sigma H_+^2\le C,\\
   \mathcal B\mathbb E_\sigma\sum_{k:x_k=i}
            Q_i(a^{[k,n]}) &\le C M_i^{16/5},\\
   \mathcal B\mathbb E_\sigma\sum_{k:x_k=i}
            Q_i(a^{[k,n]})^2 &\le C M_i^4 .                         \tag{2}
 \end{aligned}
$$
这里 $a^{[k,n]}$ 沿用桥文表示活动平面平方半径表，与零场行和 $a_i$ 区分。确实[桥上访问式 (2)–(4)](bridge.md#两个方向上的总量)只须在条件转移的终止项用 $b_i$，起点以 $b_i m_i$ 选取，取场导数用 $t\partial_t$。条件导数及 $0\le\kappa_k\le C Q_i(a^{[k,n]})$ 已在[非齐次场微分](../disorder/average.md#有限图的微分式)证明。在前缀 $P_i^\circ$ 中把出发权 $h$ 换成 $b_{x_0}$，正交补末端用 $w_j=\sum_l b_l K_{jl}$。配回每条前缀只把出发位置当成一条场腿，因此
$$
  P_i^\circ(C_l^{\rm unit})\le C_l M_i^{l+1}\quad(l=2,3)
$$
仍由[接回前缀](prefix.md#前缀测度)、单位角矩的 Beta 积分以及[同号荷矩上界](coefficient.md)证明。此处最后的同号腿均须通到场，使用该页 $d=0$。局部放大只改有界星，方向源强为零的点不必补出场腿。用
$m_i Q_i\le Q_i^{4/5}(C_3^{\rm unit})^{1/5}$ 与 $m_i Q_i^2\le C_3^{\rm unit}$ 即得 (2)。

## 路径不会逃到周期远端

固定 $b$，有
$$
    \lim_{l\to\infty}\limsup_{\rm vol}
                        \Pr_\sigma(\sigma\not\subset Q_l)=0.         \tag{3}
$$
用两枚 $Y$ 腿的实配对展开。将每条边先按各根轴染色，再在每处为同色半边均匀配对，额外的两枚 $Y$ 腿按同样规则接入。球面矩中每多一对使分母多一个 $N+2v$ 的因子。沿指定路拿走所有使用的副本、在各点给余项增加两维一访，恰是桥文 (1)。因而只须控制此染色图中两枚 $Y$ 腿所走的连通分量。

只保留 $Y$ 色的次数表，其它颜色的展开可以求和。给定 $Y$ 轴外全部坐标，记 $r_i=|Y_i|$。对固定端点 $u,v$，此时所留图是一张 Ising 整数流，耦合 $J_e=\beta r_i r_j$，源为 $u,v$，同点时无源。分子另乘 $b_u b_v r_u r_v$。把每条有副本的边都打开，其余边独立以 $1-e^{-J_e}$ 打开，则开边的未归一律是原条件符号 FK 律乘 $\mathbf1_{\{u\leftrightarrow v\}}$。为见此，闭边给 $e^{-J_e}$，开边无论次数取奇还是偶，求和后均给 $\sinh J_e$。满足奇偶约束的开边子集数，在 $u,v$ 连通时等于无源数，否则为零。无源开边律就是条件符号 FK 律。这就把指定路留在端点所在的开簇中，无需声称原配对路等于符号图的一条指定路。

在 $\pi$ 中给定 $Y$ 轴外坐标后，[符号唯一](../../../ising-to-o-n/work/continuity/resample.md#每根横轴的符号唯一)成立。实际符号 FK 簇没有无穷簇，因为任一固定点的接线长臂由同环境的全正边界磁化给出，此量随盒长趋零。有限窗的 $e^{X_b}$ 改权不影响零概率事件。固定 $l$ 的长臂是有限窗事件，有限周期带场的联合律在该窗收敛到上述改权律。桥概率上界只多乘 $\mathcal B^{-1}\sum_{u,v}b_u b_v$，它在固定 $b$ 时有界。由此得 (3)。

## 取极限

在 (2) 的第一行把 $\mathbb E_\sigma H_+$ 限到路径不出 $Q_l$，误差由二阶矩及 (3) 控制。在限定部分用 $\kappa_k\le C Q_{x_k}$，再去掉路径限制，按 (2) 只须对 $i\in Q_l$ 求和。先取周期极限再取 $l$ 趋于无穷，结合[四次亏损式 (2)](local.md#方差归一时的四次亏损)即得 (1)。

对方差归一的立方窗，取 $b=\mathbf1_{Q_R}/\sqrt{\pi X_{Q_R}^2}$，$X_{Q_R}$ 指第一轴的总和。令 $X_R=\sum_{i\in Q_R}T_0(0,i)$，$m_R^2=X_R/R^3$。则
$$
       a_i\le C m_R (1+|i|_\infty/R)^{-1},\qquad
       \boxed{\qquad d_b\le C R^3 m_R^{16/5}
                     =C(X_R/R^{9/8})^{8/5}.\qquad}                 \tag{4}
$$
确实方差与 $R^3 X_R$ 可比。近处由固定倍盒和比较。对 $l\ge R$，[块最大相关的求和](../response/ratio.md)给 $X_l\le C(l/R)^2 X_R$，再用[轴值和盒平均](../../../ising-to-o-n/work/large-charge/tensorhardy.md)即有 $T_0(0,i)\le C m_R^2 R/l$ 于 $|i|_\infty\asymp l$。最后按 $16/5>3$ 对远壳求和。
