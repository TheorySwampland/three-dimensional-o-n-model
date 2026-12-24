# 大批前方探针的真实触面与不接报告的质量

**研究推导，待复核。** 三维最近邻球面模型、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 和 W。用[同一余图的磁窗](sample.md)的几何。对与路径已读部位分居两侧的磁窗，还能在几乎全部所选尺度上，排除新磁桥有固定正比例的质量真正走到镜面。对三、四分量的[泊松报告](report.md)给出相应的无标记路径结论。

## 整面预测本身的联合尾

取 $R=2^n$，$k\le n+1$ 枚非负磁窗 $f_j$，支在同一坐标镜面 $\mathcal S$ 的开侧，按初始方差归一。令 $Y_j=\sqrt2s^1(f_j)$，取含对侧的真半空间 $\mathcal H$，记
$$
                      U_j=\mathbb E[Y_j\mid\mathcal H] .
$$
它只用真镜面 $\xi$。在有限大偶周期图用两张镜面；$\mathcal H$ 含两面及对侧。设原窗及其镜像合成的表满足[复多盘 (1)](sample.md#小相关与小亏损的联合使用)的输入。对任意 $a,\theta,m>0$，只须将该处的 $\epsilon$ 取充分小，就有
$$
     \boxed{\qquad
        \Pr\big\{\#\{j: |U_j|>a\}\ge\theta n\big\}\le C R^{-m}.
           \qquad}                                                  \tag{1}
$$
这里要的是联合尾。逐窗二阶上界即使很小，单独相加也不足以给 (1)。

若结论失败，则可取固定子表 $I$、符号 $\sigma_j$ 和镜面事件 $\mathcal E$，使 $|I|\ge\theta n$，在该事件上 $\sigma_j U_j>a$ 于全部 $j\in I$，且 $\Pr(\mathcal E)\ge e^{-C_0n}$。$C_0$ 可按 $m$ 选取，已经支付至多 $3^{n+1}$ 个子表及符号选择。于是
$$
       \mathbb E[\sigma_jY_j\mid\mathcal E]\ge a,\qquad
             \sum_{j\in I}\mathbb E[Y_j^2\mid\mathcal E]\le C n .
$$
第二式用[平方指数 (3)–(4)](energy.md#多窗的有限图估计)及 Jensen，Gram 行和有界。保留至少一半子表使每个二次矩有固定上界。用 $|\sin x-x|\le C x^2$ 取小固定 $t>0$，得到 $\mathbb E[\sigma_j\sin(tY_j)\mid\mathcal E]\ge ta/2$。这些正弦的任意子表乘积在原图给定镜面后的条件均值，二阶范数至多 $\eta^{|J|}$，理由同[中心特征函数的乘积 (3)](sample.md#中心化特征函数的乘积)，正弦本身已中心化。这里 $\eta$ 可以任意小，只影响 $\epsilon$ 的选择。用[低于下界时的乘积论证](report.md#低于下界)或直接在 $\mathcal E$ 上用 Jensen 下估
$$
           \mathbb E\left[\prod_j(1+t'\sigma_j\sin(tY_j))
                                                    \mid\mathcal E\right]
$$
为 $e^{c n}$，$t'>0$ 充分小。展开后 $|J|\le\gamma n$ 的项模和至多 $\exp(C\gamma\log(1/\gamma)n)$，其余由反射及 Cauchy 至多 $2^{n+1} e^{C_0 n/2}\eta^{\gamma n}$。先取 $\gamma$ 小，再取 $\eta$ 小，得到矛盾。

## 同一留侧余图

考虑[前方磁窗 (6)](sample.md#在远半空间的实际几何)的选择，$\mathcal H$ 含全部已读路径，磁窗在未动一侧。取同一张余图 $q$，新磁桥 $\mu^q_{f_j f_j}$ 使用[实际时间规范](../traceaxis/active.md#普通链的绝对时间)。令 $C_j(q)$ 为这条新桥真正走到镜面的未归一质量。对任意 $\tau,\theta,m>0$，在该页允许的稀薄筛选及看完再选的条件下，只须前方固定距离倍率充分大、再取尺度下界充分大，就有
$$
       \boxed{\qquad
            \#\{j:C_j(q)>\tau\}<\theta n
             \quad\text{除概率 }O(R^{-m})\text{ 以外}.
             \qquad}                                                \tag{2}
$$

确实每个这样的 $q$ 都满足
$$
         0\le C_j(q)\le\langle U_j^2\rangle_q .                    \tag{3}
$$
给定镜面，未动侧的条件律仍为原图的条件律。由[任意实边界场的路径上界 (1)](../../continuity/real-wick.md#被标记的一条路)，$Y_j$ 的条件方差至多是这一侧不接外场的指定桥质量。因各窗非负，该页的逐点上界可以直接求和。余图上取平均后，得到全部桥质量减去 $\langle U_j^2\rangle_q$ 不超过未触面质量，正是 (3)。

若 $\langle U_j^2\rangle_q>\tau$ 且 $\langle Y_j^4\rangle_q\le4$，条件 Jensen 给 $\langle U_j^4\rangle_q\le4$，故余图中 $|U_j|>\sqrt{\tau/2}$ 至少有概率 $c_\tau>0$。由[同一余图磁矩 (6)](sample.md#在远半空间的实际几何)，第四矩超过四的指标可限在 $\theta n/2$ 以下。因此若 (2) 的计数失败，余图镜面有固定正概率使 (1) 中的计数达到 $c'_\tau\theta n$。对此镜面事件用[留侧密度的反射平方界](half.md#改动一侧的完整路径)，余图平均的未归一质量至多是原概率平方根的常数倍。按 (1) 预留任意多的负幂，仍可覆盖筛选分母和多项式个切口、停步、探针选择，证明 (2)。

## 一份终端振幅报告

现在 $N=3,4$。取[报告的结论](report.md#结论)的一份确定终端报告 $K$，$A,B$ 分块，$Y$ 在未报告的 $B$ 块。仍设报告位置都在 $\mathcal H$ 内。给定报告时，$Y$ 的两端 $f_j,f_j$ 只能互连。记 $\mu^{Y,K}_{jj}$ 为这条普通桥的质量测度，实色含 $\sqrt2$，用 $\langle\cdot\rangle_K$ 表当前物理平均。设
$$
       B_j=\langle Y_j^2\rangle_K,\qquad
       S_j(u)=\int e^{-T(u)}d\mu^{Y,K}_{jj},
$$
其中 $u\ge0$ 支在 $\mathcal H$ 侧，允许无穷。若 $u$ 正是累计报告剂量，则 $S_j(u)$ 就是[第一块指定桥完全不接报告的质量](../twoplane/poisson.md#两个磁窗和同一份保留量)，按本页的两倍实色规范。

在同一份报告下，对所有这些 $u$ 有
$$
              0\le B_j-S_j(u)\le \mathbb E[U_j^2\mid K].            \tag{4}
$$
证明同 (3)，因为给定真镜面后，未动侧不见报告。$Y$ 桥若未触面则没有任何显式衰减。由[终端报告的第四矩控制](report.md#结论)及完全相同的条件 Jensen 和正概率论证，
$$
      \boxed{\qquad
          \#\{j:\ \sup_u|S_j(u)-1|>\tau\}<\theta n
                         \quad\text{除概率 }O(R^{-m})\text{ 以外}.
            \qquad}                                                 \tag{5}
$$
这里对真镜面事件只须回到报告前的原概率取均值。允许按总质量至少 $R^{-C}$ 的不接报告权再作倾斜。也可对多项式个预定时刻分别求 (5)。这不允许每个 $j$ 各自选一份不同的终端后验再合并计数；同一报告下可变的是指定路径上的显式势。
