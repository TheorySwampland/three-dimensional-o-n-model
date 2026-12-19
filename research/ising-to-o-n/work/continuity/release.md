# 由逐点力矩上界同时放开增强平面

本页与[单方向增边](../walsh/finite/bond.md)使用相同的平板和增强方式。改进来自两点。其一是[按端点加权的角代价](torque.md)，其二是可以一次限制一整组余弦符号为正，代价只付各点负号概率的和，并保留相同的单点二阶矩上界。

## 有限图上的同时释放

在任意有限铁磁 XY 图上取不交端点 $A,B$，允许 $A$ 内已有很强的边或已将每片内的点收缩成一个点。$B$ 有全固定为零与逐点自由两种状态 $P,F$。初时 $A$ 全部固定为零，最后只保留 $D\subset A$ 为固定点，其余角全部积分。记 $Z_{S,j}$ 为固定 $S\subset A$ 至角零、$B$ 处于 $j$ 时的配分函数。对 $i\in A\setminus D$，记
$$
 m_i=\mathbb E_{D,F}\cos\theta_i,\qquad
 S_i=-\partial_\varphi^2 \log Z_{D\cup\{i\},F}
        (\theta_i=\varphi)\big|_{\varphi=0}.
$$
写 $t_i$ 为 $A$ **全部固定**、$B$ 固定时 $i$ 至 $B$ 的角曲率份额，如[力矩式 (1)](torque.md#结论)，$T=\sum_{i\in A}t_i$。则
$$
 \boxed{\quad
 0\le\log\frac{Z_{A,P} Z_{D,F}}{Z_{A,F} Z_{D,P}}
 \le C\sum_{i\in A\setminus D}t_i(1-m_i)
       + C\sum_{i\in A\setminus D} e^{-c S_i} .
 \quad}                                                        \tag{1}
$$
所以当各 $m_i$ 接近一时，主要损失只是 $T$ 乘最大单点退相干 $1-m_i$。不需要对释放顺序抽样。

**余弦符号。** 令 $E$ 表示所有待释放点的余弦非负。在 $D,F$ 模型中给定全部 $a_x=|\cos\theta_x|$，余弦符号 $\sigma_x$ 是有非负场的铁磁 Ising，正弦符号为另一独立的零场 Ising。幅度律满足 FKG 格条件，且条件下任何一组给定点余弦符号全正的概率随幅度各坐标递增。前者见[端角比较](../embedding/cone.md#两个实分量的比较)，后者将指标写成 $\prod_{i}(1+\sigma_i)/2$，由 GKS 对耦合和场的单调性即可。先在条件 Ising 中用 FKG，再在幅度律中用 FKG，得
$$
 \Pr(E)\ge\prod_{i\in A\setminus D}\Pr(\sigma_i=1),\qquad
 \mathbb E[a_i\mid E]\ge\mathbb E a_i\ge m_i .
$$
各 $\Pr(\sigma_i=1)\ge1/2$。在 $E$ 上取 $|\theta_i|\le\pi/2$ 的代表，有 $\theta_i^2\le C(1-a_i)$。从而
$$
 -\log\Pr(E)\le2\sum_i\Pr(\cos\theta_i<0),\qquad
 \mathbb E[\theta_i^2\mid E]\le C(1-m_i).
$$

**单点尾。** 在 $D,F$ 模型中只留下 $\theta_i$ 未积分。将 $D$ 合成一个角零标签，由[弦长下界](../embedding/phase.md)及[实角二次上界](../walsh/finite/opposite.md)，未归一密度除以在零处的值介于
$$
 e^{-S_i\varphi^2/2}
   \quad\text{与}\quad
 e^{-S_i(1-\cos\varphi)}
$$
之间。前者的圆周平均至少为 $c(1+S_i)^{-1/2}$，故 $\Pr(\cos\theta_i<0)\le C e^{-S_i/2}$。$D$ 为空时也成立。以 $A\setminus D$ 的独立 Haar 角作先验，由 $Z_F$ 重加权后的律恰是 $D,F$ 的角边缘。将上述两组估计代入[力矩式 (3)](torque.md#小角加权平均)，得 (1)。此外由[两标签比较](../lee/phase/angle.md#反向控制与等价判据)，$S_i\ge m_i/[2(1-m_i)]$。

若将 $D$ 也全部放开，右边只须再加
$$
 C|D|\,[1+\log(1+T/|D|)]                                      \tag{2}
$$
（空集取零）。事实上此步仅对 $D$ 用[多端行列式比较](../walsh/finite/block.md#两组端点)，其余 $A$ 点已成为内点。剩余曲率不超过 $T$，由把这些点再固定到同一端的相位 Rayleigh 单调性保证。

## 平板的三种增强

取三维最近邻 XY，固定 $\beta>0$。在相隔 $l\ge2$ 的两个完整平面作相同类型的面内增强 $W$。记 $d_l^{W}$ 为增强的混合对数配分除以面积的极限，$d_l,s_l$ 为全固定时的剩余压强和角曲率密度。定义如下强度参数 $J$。

* 两面各自按边长 $b$ 的正方片接线，片内共角，片间保留原边，取 $J=\beta b$。假设 $b\le n$。
* 各面选一个轴，按沿该轴长度 $b$ 的不交线段接线，取 $J=\beta\sqrt b$。假设 $b\le n$。
* 在面内两种方向分别加非负耦合 $\lambda_1,\lambda_2$，取 $J=\sqrt{(\beta+\lambda_1)(\beta+\lambda_2)}$。允许只增强一个方向。

不同面可以交换两个轴。对 $n\ge32$ 及 $J\ge C_0\log^2(2n)$ 有
$$
 \boxed{\quad
 0\le d_l-d_l^W
 \le C\frac{\log(2n)}{J}\,s_l+
 \frac C{n^2}\,[1+\log(1+n^2s_l)] .
 \quad}                                                       \tag{3}
$$
$C_0$ 取充分大的固定常数。可以先在横向周期图上作估计，只对 $b,\lambda_1,\lambda_2$ 固定时取横向极限，再取两侧自由延伸长度的极限。所述极限次序下的结论对相应上、下极限也有效。

**证明。** 由[增强后释放的比较](../walsh/finite/bond.md#增边后的释放)，只须分别对一面，比较对面全钉和完全自由时释放该面的成本，两面相加即可。增强在待释放面，保持对面是原始点。全钉住时面内增强不改变原来的总曲率。取横向周期为各所用整数的充分大公倍数，原面积记为 $M$。在待释放面的有效网格上，两个方向的格步长度记为 $b_1,b_2$，方片时均为 $b$，线段时为 $b,1$，有限增边时均为一。分别每隔 $\lceil n/b_i\rceil$ 个格步预留一个坐标，在交点取 $D$，故 $|D|\asymp M/n^2$。

删除面外所有边，除一个最近预留点外释放其余预留点，只会减小 $m_i$。剩余为两个有效方向边强 $J_1,J_2$ 的二维环面，几何平均即为 $J$。对于线段情形，端到端的连接为 $\beta$，侧边是 $b$ 条平行边。由[粗面上的反射正性估计](../walsh/finite/anchor.md#粗面上的固定点)及其[各向异性积分](../walsh/finite/bond.md#增边后的释放)，当横向周期充分大时，
$$
 1-m_i\le C\log(2n)/J .
$$
具体地，所有有效坐标差不超过 $2n$。反射红外界的和在横向极限中成为积分，用极坐标后分子估成 $C\min(1,n^2r^2)$，分母用 $cr^2(J_1\cos^2\alpha+J_2\sin^2\alpha)$，角积分是常数除以 $J$。内图的齐向均值与固定一个预留点时的点积相同。故 (1) 的尾项至多 $CM\exp[-cJ/\log(2n)]$。给定 $J$ 的下界且 $C_0$ 充分大，这不超过 $CM/n^2$。代入 (1)、(2)，除以 $M$ 后取极限，即证 (3)。

## 大纪录的用法

用[严格纪录](../large-charge/record.md)的 $x_n=n^2s_n$ 和 $\rho=0$。若只需得到该文 (2) 的误差量级，可取
$$
 J\asymp \log^2(2n)\,(\log\log(16n))^{3+\epsilon}.
$$
此时 $\log(2n)/J$ 与 $1/[\log(2n)(\log\log(16n))^{3+\epsilon}]$ 同阶。由于在纪录上 $s_{n/16}\le256s_n$、$x_n\le C n$，将 (3) 分别用于 $l=n/16,n$，即把压强差改为增强平面的压强差，误差满足纪录判据。因而仍须估计同一强度的 $n^2(d_{n/16}^W-d_n^W)$。这是一个中性响应问题，尚未由 (3) 得到无条件的临界上界。
