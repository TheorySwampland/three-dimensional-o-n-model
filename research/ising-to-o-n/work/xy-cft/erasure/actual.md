# 未钉小盒的真实预测与接收体积

**条件推导，待复核。** 对[同振幅符号图](common.md)有另一种命中估计。小盒不再钉正负两组常号，读出的是该盒的实际号表。远端可同时读许多位置，只要求目标函数在远端各号上递增。加性误差现在用[全振幅下的偶记录总变差](../kelvin/unwire.md#结论)，空间指数严格超过一。中间引入的盒内 FK 开闭不必作为最终资料保留。

## 结论

取三维最近邻 $\beta_\chi$ 零场自由 XY，假设 W 和 H。在有限自由原格图中取 $J=Q_t$，$P=Q_{4t}$，外区 $B=Q_{bt}^c$，$b\ge64$。要求 $Q_{bt}$ 完整。仍写 $Y_i=r_i\sigma_i$。先给出全部振幅 $\mathcal D$。在 $B$ 上可以任取同色逐点私有报告 $H_0$，包括保留部分真号。报告的核给定振幅后只读相应号及独立随机数，允许依先前报告选择下一点和通道。记 $\mathcal H=(\mathcal D,H_0)$。

取 $|S|\le1$，在给定 $\mathcal H$ 后是 $B$ 中号表的任意递增函数。特例如一枚远根号，或任一非负线性组合的递增截断。记 $Y_P=\sum_{i\in P}Y_i$，$v_t=t^3 a_t$，$a_t$ 为全格零场单分量二点轴值的平方根。则有常数 $A,C,c>0,\ \delta>1$，对充分大的 $t$ 及 $(\log(2+t))^A\le n\le t^{1/2}/C$，

$$
 \boxed{\quad
 E\big|E[S\mid\mathcal H,\sigma_J]-E[S\mid\mathcal H]\big|
   \le C n^4
       \left(\frac{E\operatorname{Cov}(S,Y_P\mid\mathcal H)}{v_t}
                     +b^{-\delta}\right)+C e^{-c\sqrt n}.
       \quad}                                                       \tag{1}
$$

左侧还可同时给出 $P$ 内第一色的全部 FK 开闭。对号表上任意模至多一的 $F$，该左侧上盖 $E|\operatorname{Cov}(S,F\mid\mathcal H)|$，允许 $F$ 依赖已读资料。若 $S=\sigma_x$ 且根号尚未给出，可用[分歧恒等式 (2)](common.md#试验与结论)把右侧写成给定同一振幅和报告后的双后验分歧团体积。此处保留的是实际根号的协方差，不除以根号概率。

## 后加的内开闭

令 $p$ 表 $P$ 内的全部第一色 FK 开闭。以 $m=E[S\mid\mathcal H]$，$m_p=E[S\mid\mathcal H,p]$ 记两份预测。由[偶记录总变差 (1)](../kelvin/unwire.md#结论)，有某个 $\gamma>1/2$ 使

$$
                    E|m_p-m|\le C b^{-2\gamma}.
      \tag{2}
$$

事实上先给振幅，真实 $p$ 与 $\sigma_B$ 边缘积中的 $\sigma_B$ 仍可生成相同的报告。对联合律与边缘积都使用同一报告核，差的总变差不增。在边缘积中，对 $H_0,p$ 的预测就是 $m$。按两种律分别积分 $\operatorname{sgn}(m_p-m)(S-m)$，第二个积分为零，即得 (2)。这一论证允许看完报告再选 $S$，也不要求它递增。

由真实自由态的 Wick 界，任意固定 $q\ge1$ 有 $\|Y_P\|_q\le C_q v_t$。取 $q$ 充分大使 $\delta=2\gamma(1-1/q)>1$。因 $|m_p-m|\le2$，由 (2) 和 Hölder，

$$
 \begin{aligned}
       E\operatorname{Cov}(S,Y_P\mid\mathcal H,p)
          &=E\operatorname{Cov}(S,Y_P\mid\mathcal H)
                  -E[(m_p-m)Y_P]\\
          &\le E\operatorname{Cov}(S,Y_P\mid\mathcal H)
                  + C v_t b^{-\delta}.
 \end{aligned}                                                       \tag{3}
$$

这里的高矩仅在真实律中取，没有声称给定全振幅后仍服从同一 Wick 上盖。

## 只保留活跃号

给定 $\mathcal H,p$，$P$ 各开分量收为一枚号，内部原键删除，剩下的符号图仍是铁磁 Ising 加实场。记 $\mathcal C$ 为既碰 $J$ 又碰 $P$ 内沿的分量，$\eta_C$ 为相应号。其它碰 $J$ 的分量没有外接，各号独立公平。故

$$
 \begin{aligned}
 E\left[\left|E[S\mid\mathcal H,p,\sigma_J]-m_p\right|
                                      \,\middle|\,\mathcal H,p\right]
       &\le \sum_{C\in\mathcal C}
                \operatorname{Cov}(S,\eta_C\mid\mathcal H,p).
 \end{aligned}                                                       \tag{4}
$$

为核实 (4)，按给定原号表时均值 $S$ 取一枚辅助号。它的正负概率记为 $\pi_\pm$。两概率均正时，给定它正或负，原号表律由 $1\pm S$ 重权。因铁磁格条件与 $S$ 递增，前一律从上随机支配后一律，可作逐号有序耦合。左侧恰为两套活跃号律的总变差距离乘 $4\pi_+\pi_-$，距离取事件差上确界。有序耦合中对各号不等作并界，单号不等率乘 $4\pi_+\pi_-$ 就是右侧对应的协方差。若有一种号概率为零，两侧都为零。

在原始自由态中，以 $C e^{-c\sqrt n}$ 为例外，每个 $C\in\mathcal C$ 都有

$$
                              \sum_{i\in C} r_i\ge c n^{-4}v_t .     \tag{5}
$$

确实，从 $C\cap J$ 的任一点 $y$ 看去，在 $Q_t(y)\subset P$ 内已须伸到其外沿。对所有这些 $y$ 用[局部体积下尾 (1)](thin.md#未标记横簇的局部体积下尾)，并界中的 $C t^3$ 由提高 $A$ 后吸收。报告和给振幅都没有改动该表的真实边缘。

(5) 成立时，(4) 的右侧至多为

$$
            \frac{C n^4}{v_t}\operatorname{Cov}(S,Y_P\mid\mathcal H,p),
$$

因为每一项非负，且每个活跃号在右侧的系数至少达到 (5)。在例外上只用 (4) 的左侧至多为二。对 (4) 取平均，用 (3) 及 (2) 撤回 $p$，得 (1)。

这一步依赖真实振幅和同色真实报告。若只在外部施加任选实场再按不同于真实观测的律积分，(2) 和 (5) 的转移还需要检验。本页也没有把 $J$ 的未钉真实读数换成任意指定的全正端点。
