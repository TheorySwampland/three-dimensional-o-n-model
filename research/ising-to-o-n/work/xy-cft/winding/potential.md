# 变分后的逐点势、二荷核与路径标记

**有限图定理，研究推导待复核。** 零场铁磁 XY，非负实表 $g,h,r$，给每点一个初始平方半径 $q^0_i\le1$。沿用[根闭迹](partition.md)的 $F^q,U_i^q,K^q$，其中 $K^q$ 不含端点半径。给定 $t>0$。在 $0\le q\le q^0$ 上先最大化
$$
        \Psi(q)=F^q(g,g)-t F^q(g,h)-\sum_i r_i q_i ,
$$
再在最大点中使 $\sum_i q_i$ 最小。两步均由紧性和连续性实现。只削弱半径，不动外腿表和底图边强。下文 $q$ 表该最优解，$m_i=F^q(i,g)$，$n_i=F^q(i,h)$。

## 结论

有
$$
 \boxed{\quad
   0\le F^{q^0}(g,g)-F^q(g,g)
            \le t F^{q^0}(g,h)+\sum_i r_i q^0_i,\qquad
              n_i\le 2m_i/t\quad(\forall i).
       \quad}                                                      \tag{1}
$$
当 $q_i>0$ 时 $m_i>0$，逐点势不等式严格，且
$$
 \boxed{\quad
  U_i^q(g,g)> t U_i^q(g,h)+q_i\sum_j K^q_{ij}q_j r_j,\qquad
  1-\frac{t n_i}{2m_i}>
                    \frac{q_i \sum_j K^q_{ij} q_j r_j}{U_i^q(g,g)} .
 \quad}                                                            \tag{2}
$$
特别在任意活动点有
$$
                         m_i> t q_i h_i,\qquad m_i>q_i\sqrt{r_i}.
                                                                    \tag{3}
$$
这可与[有号分区](../kelvin/bond.md)分开使用。这里没有 $F(h,h)$，允许 $g,h$ 的支撑重叠，也无需分区或对调两侧。

## 取一根闭迹

(1) 第一项按两次极值中的第一步及 Ginibre 单调性。若 $q_i>0$，按[实际时间普通桥](../../non-gaussianity/interior/damping.md)取 $i\to i$ 的根闭迹，未归一测度 $\Pi^q_{ii}$ 的总质量是 $q_i$。删去该桥的全部时间表 $T$ 后，$\Psi(q-T)<\Psi(q)$，因为至少有一处时间严格为正。对相同的 $T$，由[共同时间密度 (2)](../../non-gaussianity/interior/damping.md#生成元)
$$
 \begin{aligned}
   \int (F^q(f,k)-F^{q-T}(f,k))\,d\Pi^q_{ii}
                            &=\tfrac12 U_i^q(f,k),\\
   \int T_j\,d\Pi^q_{ii}&=\tfrac12 q_i q_j K^q_{ij}.
 \end{aligned}
$$
第二行也是第一行取 $f=k=\delta_j$。相减即得 (2) 第一式。

用[四标签定向配对](../../switch/identity.md#四个外腿)于 $2i-u-v$ 及 $i-z$，差向为 $i+z-u-v$。从 $z$ 沿开迹反向到 $u$ 或 $v$，保留全部端点因子后对 $u,v$ 加权 $g$，对 $z$ 加权 $h$，得到
$$
     U_i^q(g,g) n_i\le 2 U_i^q(g,h) m_i.
$$
两张表的任意同点标签也可保留。又有
$$
           U_i^q(g,g)\le m_i^2
$$
由[同汇点次乘性](../../switch/visit/bridge.md#软二矩)。故 $m_i>0$，结合解得 (2) 第二式以及 (1)。只取 $h_i$ 所在的标签，给 $U_i^q(g,h)\ge q_i h_i m_i$，在 $K$ 项只留 $i=j$，分别得到 (3)。

## 任意杀死与一个可选标记

定义两份非负路径测度
$$
             \mu=\Pi^q_{gg},\qquad
             \nu=t\Pi^q_{gh}+\sum_i r_i\Pi^q_{ii}.
$$
对任意非负速率 $V$、任意点集 $S$，有
$$
 \boxed{\begin{aligned}
  \int(1-e^{-V\cdot T})\,d\nu&\le\int(1-e^{-V\cdot T})\,d\mu,\\
   \nu\{M\cap S\ne\varnothing\}&\le\mu\{M\cap S\ne\varnothing\}.
 \end{aligned}}                                                     \tag{4}
$$
$M$ 表路径的访问集，由速率 $V$ 从 $q$ 运行根闭迹删除至时间一。每份结果都是 $\Psi$ 的允许状态，取均值及[时间衰减恒等式 (1)](../../non-gaussianity/interior/damping.md#任意非负时间衰减是随机削弱图的平均)即得第一式。在 $S$ 上用趋于无穷的常速率即得第二式。特别，换成任何 $0\le \theta\le1$ 的点表，有
$$
       \int \max_{v\in M} \theta_v\,d\nu
                \le \int \max_{v\in M} \theta_v\,d\mu .
$$

在每条 $\nu$ 路径上任选一枚被访点，允许用步列、时间及额外随机数选择。其未归一位置律记作 $b$。则可在 $\mu$ 的一份子测度上也选一枚被访点，使其律正好为 $b$。事实上，按访问集把 $\mu$ 分成有限表。从各集合 $M$ 以容量 $\mu(M)$ 向其可选的各点供给质量。对于任何需求点集 $S$，有 $b(S)\le\nu\{M\cap S\ne\varnothing\}$，故 (4) 给出流网络的全部割条件。由最大流最小割得所需分配。特别可取
$$
                         b_i=t h_i m_i + r_i q_i ,
$$
即总是选择终点。这个标记结论不需要指定实际穿过一个点的次数，也没有声称两份路径可逐步套合。
