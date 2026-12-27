# 抽取整根自旋的熵和最大相关可到三次根

**研究推导，待复核。** 依赖[稀疏点表的平方密度界](sparseharmonic.md#结论)、[联合密度的小额外矩](fractional.md#结论)和三维的[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)。沿用[多批互斥](batch.md#多批互斥的相对熵估计)，这次对于每份输入改权直接给出乘性估计。

## 结论

$\mu$ 为任意有限铁磁零场 $O(N)$ 单位球面图，$N\ge2$，度数和入射边总强度有固定上界。以 $G_{ij}=\mu(s_i\cdot s_j)$ 记二点。给定 $u_i\in[0,1]$，独立于自旋在各处以 $u_i$ 独立抽得 $A$，报告 $A$ 和该处完整自旋。置
$$
        \theta=\max_i u_i+\left(\sum_{i\ne j}u_i u_j G_{ij}^2\right)^{1/2}.
$$
对任意改权 $\nu$，
$$
 \boxed{\qquad
         E_A D(\nu_A\Vert\mu_A)\le C\theta D(\nu\Vert\mu).
        \qquad}                                                     \tag{1}
$$
标签互信息及最大相关的平方也有同一收缩因子，后者令输入密度为 $1+t f$ 在零展开，再以有界中心化函数逼近即可。任何基于报告的后处理都可以。常数只读 $N$ 和局部上界。

三维最近邻 $m_*(\beta)=0$，在平移不变参考态或充分大的偶周期上任取 $n$ 个点，以 $U/n$ 等概率抽取。按点值红外界，$G_{ij}^2$ 对每行的和至多 $C n^{1/3}$，故
$$
                         C\theta\le C' U n^{-1/3}.                  \tag{2}
$$
特别是 $U\le n^{1/3-\epsilon}$ 有幂次收缩。若按[薄化](successive.md#三维原表)均匀不放回抽取固定 $k$ 个点，$U$ 也可换成 $k$。这一结论对球面全表和只读某平面长度的原表都成立，后者沿原表密度延拓。定温局部极限的传递可先对给定报告集的有限维联合密度操作。

## 先撤掉一点独立噪声

对任意不同位置表 $S$，写 $a_S^2=\sum_{i,j\in S,\ i\ne j}G_{ij}^2$，$f_S=d\mu_S/d\sigma^S$，$\sigma$ 是单点球面均匀概率。先证存在 $\eta>0$ 满足
$$
                   \int f_S^{-\eta}\,d\sigma^S\le e^{C a_S^2}
                      \qquad (a_S\le c).                            \tag{3}
$$
令 $P_i$ 为单点对 $\sigma$ 的平均，$T_i=p I+(1-p)P_i$。可取只读局部上界的 $0<p<1$，使
$$
                 \widetilde f_S=\prod_{i\in S}T_i^{-1} f_S\ge0 .
$$
为此先在全图的未归一 Gibbs 密度 $W$ 上操作，置 $q=1-p$，
$W_D=\prod_{i\in D}(I-qP_i)W$。对 $v\notin D$ 归纳证明
$$
                      W_D/2\le W_{D\cup\{v\}}\le W_D .
$$
设度数至多 $\Delta$，单点入射总强度至多 $J_*$。在 $D$ 去掉 $v$ 的邻点得 $D'$。按归纳假设，$2^{-\Delta}W_{D'}\le W_D\le W_{D'}$。$W_{D'}$ 随 $s_v$ 改变仍只有原先的 $v$ 入射权在变，因为 $D'$ 不触及这些边。故 $P_v W_D\le e^{2J_*}2^\Delta W_D$。取 $q\le 2^{-\Delta-1}e^{-2J_*}$ 即得归纳。由 $T_i^{-1}=p^{-1}(I-qP_i)$，再积去 $S$ 以外各点，便得所需非负性。$\widetilde f_S$ 的积分仍为一。

每个非零球谐项只在其支集 $E$ 上乘 $p^{-|E|}$，故按[平方密度估计的末段](sparseharmonic.md#把半阶数作为位置重数)，缩小 $c$ 便有
$$
                     \int \widetilde f_S^2\,d\sigma^S\le e^{Ca_S^2}.
                                                                    \tag{4}
$$

## 正阶到负阶

对以上固定 $p$，存在任意充分小的 $\eta>0$，使所有非负单点函数 $g$ 满足
$$
             \left(\int (Tg)^{-\eta}\,d\sigma\right)^{-1/\eta}
                 \ge \left(\int g^\eta\,d\sigma\right)^{1/\eta}.
                                                                    \tag{5}
$$
只需在 $\int g=1$ 时比较 $(px+q)^{-\eta}$ 与 $x^\eta$。对 $x>0$ 有
$$
       (1+\eta)p^2(px+q)^{-2-\eta}\le (1-\eta)x^{-2+\eta} .
$$
确实两边之比在 $x=q(2-\eta)/(2\eta p)$ 取最大，对数为 $2\eta\log\eta+O_p(\eta)$。故 $(px+q)^{-\eta}+x^\eta$ 凹，积分至多为二，两个正积分之积即至多为一，得 (5)。

(5) 可逐点张量化。需要交换不同变量的内外幂均值时，先取 $\eta$ 次方，所得方向为在取另一变量算术平均后再取调和平均不会变小。这由调和平均对正函数的凹性即得，例如
$(\int h^{-1})^{-1}=\inf_{\int v=1}\int v^2 h$。从正函数到非负函数以加小常数处理。因此用于 $\widetilde f_S$，
$$
        \int f_S^{-\eta}\le\left(\int \widetilde f_S^\eta\right)^{-1}
                        \le\left(\int \widetilde f_S^2\right)^{1-\eta}.
$$
后式用一次矩为一和 Hölder，结合 (4) 得 (3)。

## 任意分批的熵

将固定表 $S$ 任意分为互斥各批 $A_1,\ldots,A_L$，允许空批。若 $a_S\le c$，则
$$
             \sum_{j=1}^L D(\nu_{A_j}\Vert\mu_{A_j})
                                    \le C D(\nu_S\Vert\mu_S).       \tag{6}
$$
取 $P=\mu_S$，$Q=\bigotimes_j\mu_{A_j}$。写 $\epsilon=\eta/(2+\eta)$，由 Hölder、
[平方密度界](sparseharmonic.md#结论)及 (3)，
$$
 \begin{aligned}
      \int (dP/dQ)^{1+\epsilon}\,dQ
       &=\int f_S^{1+\epsilon}\prod_j f_{A_j}^{-\epsilon}\,d\sigma^S\\
       &\le\left(\int f_S^2\right)^{(1+\epsilon)/2}
          \prod_j\left(\int f_{A_j}^{-\eta}\right)^{(1-\epsilon)/2}
         \le e^{Ca_S^2}.
 \end{aligned}
$$
末步用 $\sum a_{A_j}^2\le a_S^2$。于是[小额外矩引理](fractional.md#结论)直接给出 (6)，常数与 $L$ 无关。

## 给定第一批后判断能否合并

只须处理 $\theta>0$ 充分小，取 $L=\lfloor c_0/\theta\rfloor$，$c_0$ 为充分小常数。各点独立选一个批号，对每个 $j=1,\ldots,L$ 取到它的概率均为 $u_i$，余量不选。由 $L\max u_i\le c_0$ 这给出互斥各批，每一批独立采点，边缘均为目标设计。

置 $S=\bigcup_j A_j$，$\gamma=c^2$。定义第一批异常为
$$
       a_{A_1}^2>\gamma/4
                \quad\text{或}\quad
       \sum_{i\in A_1,\ k\ne i} u_k G_{ik}^2>\gamma/(32L).
$$
两项的期望都至多为 $\theta^2$，故异常概率至多 $C\theta$。给定未异常的第一批，其它各点独立加入 $S$ 的概率为 $(L-1)u_i/(1-u_i)\le2Lu_i$。所以
$$
             E[a_S^2\mid A_1]\le \gamma/4+\gamma/8+4L^2\theta^2
                                                          \le\gamma/2 .
$$
于是 $a_S^2\le\gamma$ 至少有一半条件概率。记 $D_j=D(\nu_{A_j}\Vert\mu_{A_j})$，$D_0=D(\nu\Vert\mu)$。因 $D_1$ 只读第一批的位置，用交换性及 (6) 即得
$$
        E D_1 \le C\theta D_0 +2 E[\mathbf1_{a_S^2\le\gamma}D_1]
             = C\theta D_0+\frac2L E\left[\mathbf1_{a_S^2\le\gamma}
                                                      \sum_j D_j\right]
             \le C'\theta D_0 .
$$
这证明 (1)。只按合并失败的无条件概率付费会丢掉 $\theta$ 的幂，此处用的是给定第一批后仍有正概率合并。
