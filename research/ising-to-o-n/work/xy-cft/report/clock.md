# 读数顺序可依赖前史的真角互信息

**原格推导，待复核。** 采用[不同前缀的同一试验](history.md)及其 $p_i,d_i,\mathcal E,T,B$，只在逐格独立保留真角的实验中工作。初始资料包括 $B$、完整掩膜 $M$ 及独立随机数。可以先读掩膜中的任意部分，然后逐次选一个仍未读的位置，选择只依赖目前资料。允许随时停止。

## 当前点的平方损失

令 $\mathscr F_l$ 表读第 $l$ 个角之前的全部资料，已包含选中的 $i_l$，$\mathscr G_l=(\mathscr F_l,T)$。写
$$
     \delta_l= E[s_{i_l}\mid\mathscr G_l]-E[s_{i_l}\mid\mathscr F_l],
   \qquad
     K_l=D\big(\mathcal L(s_{i_l}\mid\mathscr G_l)
                           \Vert\mathcal L(s_{i_l}\mid\mathscr F_l)\big).
$$
停止后各项补零。则
$$
 \boxed{\quad
           E\sum_l\left|K_l-|\delta_l|^2\right|\le C\mathcal E .
       \quad}                                                       \tag{1}
$$
因此可在完整或任取前缀的熵链中使用第一谐波，误差绝对求和。还可只取按 $\mathscr G_l$ 选择的部分项。与[邻点短游走](../risk/walk.md)相比，(1) 只在平方剂量小的表上有小量，使用当前点，不再随机多走一步。

写 $A_l(x)$、$B_l(x)$ 为两种预测对归一 Haar 的密度，$x\in S^1$。对本次揭开的实际自旋，定义对数似然增量 $Z_l=\log(A_l(s_{i_l})/B_l(s_{i_l}))$，有
$$
 \begin{aligned}
     E\sum_l\left|E[(Z_l-K_l)^2\mid\mathscr G_l]
                       -2|\delta_l|^2\right| &\le C\mathcal E,\\
                         E\sum_l |Z_l|^4 &\le C\mathcal E .
 \end{aligned}                                                       \tag{2}
$$
对每个位置 $i$，预先给 $T$ 或不给时，令 $f_i$ 表读 $M\setminus\{i\}$ 中一切角之后该点的预测密度。令
$$
       \epsilon(f)=|m_f|^4+\|h_f\|_2^2,\qquad
                    f(x)=1+2m_f\cdot x+h_f(x).
$$
有 $E\sum_l(\epsilon(A_l)+\epsilon(B_l))\le C\mathcal E$。确实固定掩膜，分别在两组资料下作条件投影。在 $i$ 恰被选中时，已有报告只读 $M\setminus\{i\}$ 内的值，且此处的选择事件本身也只读这些值。由凸性，该项的期望至多为 $\epsilon(f_i)$ 的期望。对各位置求和，积分掉掩膜。$i$ 在掩膜内的事件独立于其它位置和自旋，故本点恰付 $p_i$。应用[未读点估计 (2)](../fractal/reveal.md#任意位置表)即得。若不先给出全部掩膜，须保证选点规则本身不使用未公开的自旋。这里允许先看到全部位置后再决定揭开次序。

对任意这样的 $A,B$，有统一正上下界。将 $A\log(A/B)$ 和 $A\log^2(A/B)$ 在 $(1,1)$ 处取到三阶。一次项积分为零，二次项为 $\frac12(A-B)^2$ 和 $(A-B)^2$，积分后主项分别为 $|m_A-m_B|^2$ 及其两倍。高次谐波二次项、三次项及四次余项的积分至多为 $C(\epsilon(A)+\epsilon(B))$，见[奇次抵消](history.md#真角的第四阶余项只付样本数的四次方)。$K_l^2$ 及条件四次矩由同一右侧上盖，得 (1)、(2)。

## 整段对数似然中的随机项

记 $m_l^+=E[s_{i_l}\mid\mathscr G_l]$。则
$$
  Z_l=|\delta_l|^2+2\delta_l\cdot(s_{i_l}-m_l^+)+R_l,\qquad
  E\max_m\left|\sum_{l\le m}R_l\right|
                                  \le C(\sqrt{\mathcal E}+\mathcal E).
                                                                    \tag{3}
$$
确实条件漂移由 (1) 控制。对单步中心部分，将 $\log A-\log B$ 展到一次，扣掉 $2(m_A-m_B)\cdot x$ 后未中心化的二阶矩至多为 $C(\epsilon(A)+\epsilon(B))$。这是因为 $\log f-(f-1)=O((f-1)^2)$，而高次谐波部分直接用二阶界。中心化后误差平方和期望至多 $C\mathcal E$。Doob 二阶最大不等式给出 (3)，也允许在求和时乘任意 $\mathscr G_l$ 可测、模至多一的权。

例如在两端远离、体积抽点数 $O(R^\nu)$、逐点 $p_i\lesssim R^{\nu-3}$ 时，$\nu<3/2$ 已使 (1) 至 (3) 的余项均为严格负幂。但右侧所剩的一次谐波平方和仍可能为常数，不能仅凭单点均值趋零把它删掉。
