# 正乘积支配给出的有效维数

**原格定理，研究推导待复核。** 三维最近邻自由 XY 的 $\beta_\chi$。记 $H$ 为真实整数层的原格能量。固定 $\Lambda<\infty$，下文的密度矩阵均可来自支在 $H\le\Lambda$ 的任意态，允许混合及任意参考。不要求周期压强余项有界。

## 方块上的分数幂

取 $n$ 格见方的 $Q$。有 $\eta>0$ 使
$$
          \boxed{\qquad
             \log\operatorname{Tr}\rho_Q^{3/4}
                             \le C_\Lambda n^{2-\eta} .\qquad}      \tag{1}
$$
由[逐边估计](area.md)已知一阶熵至多为 $C_\Lambda n$。需要在低于一的幂次另作估计，以使指数小的舍弃概率足够支付信息误差。

把参考一并纯化，记纯向量为 $\psi$，$Q$ 外连同全部参考记为 $B$。取[次幂窄隙](narrow.md)的 $\eta,\mu$，可减小 $\eta$ 至 $0<\eta<1/2$。从 $Q$ 四周各退 $\lceil n^{1-\eta}\rceil$，得内窗 $U$。被退去的外壳记为 $C$，其格点数 $m=O(n^{2-\eta})$。只须讨论 $n$ 充分大。按外壳的多重 Fourier 基展开
$$
        \psi=\sum_{p\in\mathbb Z^C}|p\rangle\otimes v_p,\qquad
        \sum_p |v_p\rangle\langle v_p|
                 =\rho_{UB}\le e^{C_\Lambda n^\mu}\,\omega\otimes\tau .
$$
其中 $\omega,\tau$ 是 $U,B$ 上的正规态。对每个 $p$，令 $s_j(p)$ 为 $v_p$ 关于 $U,B$ 的 Schmidt 系数，得到
$$
                      \sum_j s_j(p)\le e^{C_\Lambda n^\mu/2}.        \tag{2}
$$
事实上用前 $k$ 对相应 Schmidt 向量的张量积之和测试上述正算子不等式，左侧至少为前 $k$ 个系数之和的平方，右侧的乘积态在该向量上的值至多一。后一点可对两个纯态用 Cauchy，再作混合。

另一方面，[整数切口符号](../recurrent/erase.md#整数切口的有界符号)给出
$$
                       \|v_p\|^2\le e^{C_\Lambda m-2|p|},
                        \qquad |p|=\sum_{i\in C}|p_i|.              \tag{3}
$$
具体地，先在 $|p\rangle\langle p|$ 的两侧各留一步转移。给定外邻记录，两份向量的指数各是 $O(m)$ 条单点或双点角作用之和。每条指数前的三角多项式的指数加权 Fourier 一范数有统一界。故各向量在 $p$ 处的系数至多为 $e^{Cm-|p|}$，符号中的逆密度因子至多为 $e^{Cm}$。在能带撤去两端支付 $e^{2\Lambda}$。这也给出任意单点的角动量指数尾。

记 $\sigma_p=\operatorname{Tr}_U |v_p\rangle\langle v_p|$。由 (2)、(3) 得
$$
           \operatorname{Tr}\sigma_p^{3/4}
             =\sum_j s_j(p)^{3/2}
             \le \left(\sum_j s_j(p)\right)^{1/2}\|v_p\|
             \le e^{C_\Lambda(n^\mu+m)-|p|}.
$$
因 $0<a<1$ 时正算子的 $\operatorname{Tr} X^a$ 次可加，故对 $p$ 求和即证 (1)，这里 $\rho_B=\sum_p\sigma_p$ 与 $\rho_Q$ 有相同非零谱。次可加性可在有限维由
$\operatorname{Tr}(X+Y)(X+Y+\epsilon)^{a-1}$ 分成两项后分别用算子反单调性，令 $\epsilon\downarrow0$，再用有限维压缩和单调极限。对有界的小 $n$，直接用 (3) 取 $C=Q$，按该基对角化前的分数幂迹至多为对角概率的分数幂之和。

## 任意短边界

取 $R\ge2$。令 $F$ 为边长 $C_0R$ 的方块内任一点集，层内跨界边数 $b(F)\le C_0R$。包括固定的分片光滑形状的格点化，只要其边界可由 $O(R)$ 个单位格块覆盖。存在 $\kappa>0$，使 $\rho=\rho_F$ 的某个初段谱投影 $P$ 满足
$$
     \boxed{\qquad
       \log\operatorname{rank}P\le C R^{2-\kappa},\qquad
       \epsilon=\operatorname{Tr}[(1-P)\rho]\le C e^{-cR^{1/4}},
       \quad -\operatorname{Tr}[(1-P)\rho\log\rho]\le C e^{-c'R^{1/4}} .
             \qquad}                                                \tag{4}
$$
这里及以下各常数允许依赖 $C_0,\Lambda$。例如可取 $\kappa=\eta/4$。附加一个 $\log d\le R^{2-\kappa}$ 的有限维参考时，对 $F$ 与参考的联合约化也有同一结论。

取 $n=\lfloor R^{1/4}\rfloor$ 作坐标方格。每个完整落入 $F$ 的方块 $Q$ 只保留 $\rho_Q$ 的本征值至少为 $\exp(-K n^{2-\eta})$ 的谱空间。由 (1)，舍弃概率至多为 $\exp[-(K/4-C_\Lambda)n^{2-\eta}]$，固定 $K$ 充分大。非空而未完整落入的方块各含一条跨界边，合计至多 $C_0R n^2$ 个点。在这些点只保留各自角动量不超过 $R$ 的绝对值，单点舍弃概率由 (3) 至多为 $C e^{-cR}$。这些投影在互不相交的因子上。其积的维数对数至多为
$$
                  C(R/n)^2 n^{2-\eta}+C R n^2\log(2R)
                         \le C'R^{2-\eta/4}.
$$
舍弃概率至多为各项之和。以同一秩改取联合态的初段谱投影，只会增大保留的质量。参考如有则先保留其全部维数。

对任意 $0\le\sigma\le\rho$，若 $\operatorname{Tr}\sigma=u>0$，则
$$
           -\operatorname{Tr}\sigma\log\sigma
                \le C u(1+|F|)\log(e/u)+u\log d .                  \tag{5}
$$
确实单点角动量 $p$ 在 $\sigma/u$ 中的尾概率至多为 $\min(1,Ce^{-2l}/u)$，$l$ 为所截的绝对值。故 $E|p|\le C\log(e/u)$，对照归一的 $e^{-|p|}$ 得单点熵上界。由次可加性加上 $u\log(1/u)$ 即得 (5)。用 $\sigma=(1-P)\rho$ 得 (4) 最后一项。

## 补集

若整面向量纯，(4) 的谱结论对 $F$ 的完整补因子也成立。若有有限维参考，可将它放在任何一侧。对多个短边界集合的并，只须仍在大方块内并保持总边数 $O(R)$。要允许 $b(F)\le C R^{1+\gamma}$，$0<\gamma<1$，在上面的网格中改取 $n=\lfloor R^{(1-\gamma)/4}\rfloor$ 即可，此时 (4) 中的 $\kappa$ 可换为 $\eta(1-\gamma)/4$，指数 $1/4$ 换为 $(1-\gamma)/4$。

这里的投影可依赖输入态。结论并未把所有真能带同时嵌入同一个有限维空间。
