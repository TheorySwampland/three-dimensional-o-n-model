# 每个立方块只取稀疏点集的有限程增键

研究推导，待复核。三维最近邻零场单位球面铁磁，任意固定有限 $N\ge2$。只增加各向同性内积，不用单点势。沿用[乘积核](../anisotropy/range.md)中原模型的齐次场增压 $H(b)$、磁化 $M(b)$ 及
$$
                 \Gamma(u)=\sup_{b\ge0}\{H(b)-b^2/(2u)\}.
$$
以下条件在原模型的每个 $\beta\in\mathcal D_N$ 均适用，包含 $\beta_*$，不假设发散区连通。新增作用严格有限程，允许把全部端点压到密度趋零的点集。作用一般只在一个子格下平移不变。

## 图和结论

以 $v\in\mathbb Z^3$ 标号边长 $R$ 的格块 $B_v=Rv+\{0,\ldots,R-1\}^3$。取非空 $A\subset B_0$，要求绕块中心沿三个坐标分别反射时不变。写 $n=|A|$、$\rho=n/R^3$、$A_v=Rv+A$ 及 $Y_v=n^{-1}\sum_{i\in A_v}s_i$。保留全部原键，在指数中另加
$$
             U_t=\frac{tn}{6}\sum_v\sum_{j=1}^3Y_v\cdot Y_{v+e_j},
                \qquad 0<t\le1,\qquad u=\rho t .
$$
每个活动点的新增行和为 $t$，其余点为零，每格点平均新增行和为 $u$。以下 $m_A$ 为新模型在块平移不变 Gibbs 态中 $\|\mathbb E Y_0\|$ 的最大值，$F(t)$ 是相对原模型的每格点零场增压。则
$$
 \boxed{\qquad
       \Gamma(u)\le F(t)\le \tfrac12 u\,m_A^2+C R^{-3}.
       \qquad}                                                     \tag{1}
$$
常数与 $A,R,t$ 无关。结合[原格弱场幂界](../disorder/average.md) $M(b)\ge c b^{5/11}$ 及其[变分推论 (5)](../anisotropy/range.md#原模型与变分值)，任取 $\beta\in\mathcal D_N$，
$$
 \boxed{\qquad
      u\ge C R^{-9/8}\quad\Longrightarrow\quad m_A\ge c u^{5/6}.
       \qquad}                                                     \tag{2}
$$
常数允许依赖于 $N$ 及逆温度所在的正紧区间。若 $R$ 为奇数，$A$ 可只取一张中心格面，$t=C R^{-1/8}$ 即可。同样也可在每个块的中心取边长约 $R^{2/3}$ 的小立方体，此时全部新增键的长度在 $R\pm O(R^{2/3})$ 之间。

另取奇数 $q\mid R$，将每个格块分成边长 $q$ 的小立方体，每个只留中心一点，即 $\rho=q^{-3}$。在 (2) 的条件下，存在一个块平移不变 Gibbs 态，且在同一态中
$$
 \boxed{\qquad
   \mathbb E Y_0=m_A e,\qquad
   \left\|R^{-3}\sum_{i\in B_0}\mathbb E s_i-m_A e\right\|
                                   \le C\sqrt t\,m_A
       \qquad}                                                     \tag{3}
$$
其中 $e$ 是任选的固定单位向量。特别，$R=q^3$、$t=C_0R^{-1/8}$、$C_0$ 足够大时，虽仅每 $R$ 点有一个活动点，全点平均磁化也有 $c R^{-15/16}$ 下界。只用各点同向均值非负会多损失 $R^{-1}$。

反之，若 $\beta\notin\mathcal D_N$，则有 $\epsilon>0$ 使任何 $R,A$ 及 $0<t<\epsilon$ 都有 $m_A=0$。事实上[逐行小扰动 (1)](../anisotropy/matrix.md#陈述)的有限图部分不要求平移不变，直接在偶周期块环面由协方差行和给出活动点齐次场 $h$ 的每点增压为 $O(h^2)$，再用场的右导数即可。

## 块频率控制

先令块格是边长偶数 $L\ge4$ 的周期立方体，原环面体积 $V=(RL)^3$，$R$ 固定，亦允许在每个活动点加相同场 $he$。块 Fourier 变换取等距归一，$k$ 在块格上取值，$\lambda(k)=2\sum_j(1-\cos k_j)$。有
$$
       \mathbb E|\widehat Y(k)|^2\le\frac{6N}{tn\lambda(k)}
                                 \qquad(k\ne0).                    \tag{4}
$$
与[沿线增键](../range/line.md#非零频率的代价)相同，这里把全部三个方向放到块格。将 $U_t$ 写成
$$
        \frac{tn}{2}\sum_v |Y_v|^2
          -\frac{tn}{12}\sum_{v,j}|Y_v-Y_{v+e_j}|^2 .
$$
只在末项把 $Y$ 改成 $Y-f$。沿两块中间的任一半环反射，跨界的原键仍是镜像点积的正指数核。由于 $A$ 的反射对称，跨界的新梯度项给出 $Y-f$ 的高斯正定核。Cauchy 不等式将配分界到分别复制两侧的几何平均。在 $f$ 的有限值域中取配分最大且异值邻块最少的一张表。若有异值邻块，沿分隔面反射，两份复制表也都最大，而异值邻块数平均严格下降，矛盾。所以最大值在常表取得。对 $f$ 在零处二次微分，逐个坐标取实、虚 Fourier 测试，得到 (4)。

记 $\bar Y=L^{-3}\sum_vY_v$。三维中去掉零点后 $L^{-3}\sum_{k\ne0}\lambda(k)^{-1}\le C$，所以
$$
     \frac{\mathbb E U_t}{V}
       \le\frac u2 \mathbb E|\bar Y|^2+C R^{-3}.                   \tag{5}
$$
这里用了 $U_t\le tn\sum_v |Y_v|^2/2$。固定 $R,t$，活动点场引起的每格点压强在 $h=0$ 的右导数是 $\rho m_A$。具体地，对任一块平移不变零场态在盒内条件化，先用 Jensen 下估场增压，跨边损失至多面积阶，给出右导数下界。对上界，在正场取周期极限，再送场到零，割线下估此时的活动点期望，任一聚点都是所需平移下的零场 Gibbs 态。内部旋转给出方向任意性。此处对改图单独使用压强方法。[Barez 定理 1–2](https://hexagonmath.org/pdf/2612.07648v1#page=1)中的有限指数子格分类与压强结论针对原最近邻模型，不将分类用于增键后的周期图。

零场下 $\limsup_{L\to\infty}\mathbb E|\bar Y|^2\le m_A^2$。事实上对任一 $\epsilon>0$，在每个固定方向用足够小的正场和压强增量对超过 $m_A+\epsilon$ 的事件作指数 Markov 估计，再取有限方向网。该界也成立于先送 $L\to\infty$、再送活动点场 $h\downarrow0$ 的上极限，因固定场差商的两个端点都连续。在 (5) 中先取零场，用 $t$ 的后向割线得 (1) 的上界。

## 从原格统一场下估

取原环面每点同一实场 $be$，其场增压和单点磁化为 $H_V(b),M_V(b)$。任意点对均有
$$
                   \langle s_i\cdot s_j\rangle_b\ge M_V(b)^2 .
$$
沿场方向的截断相关绝对值由一个横向坐标的二点控制，见 [D’Ambrosio v2，推论 1.5(b)](https://hexagonmath.org/pdf/2612.05780v2#page=3)，该处只须原有限图耦合非负且实场垂直于所选横轴。横向二点非负，故纵向可能的负值由 $N-1\ge1$ 个横向项支付。这一步允许相邻块间的点对具有任意横向偏移。

以此场下的原环面律作 Jensen 下界，有限体积增压至少为
$$
          H_V(b)-b M_V(b)+\tfrac12 u M_V(b)^2
                       \ \ge\ H_V(b)-b^2/(2u).
$$
先取体积极限再对 $b$ 取上确界，得 (1)。取 $\Gamma(u)\ge c u^{8/3}$，将 $C R^{-3}$ 吸收即得 (2)。

## 稀疏读数与全点读数

设 $A$ 是前述小立方体中心组成的集合。把 $h>0$ 的增键图环面律记为 $\nu_{t,h}$，原图零场环面律记为 $\mu$。取 $Z=\bar Y-V^{-1}\sum_i s_i$。在 $\mu$ 下有
$$
        \log \mathbb E_\mu e^{V a\cdot Z}
                        \le C_\beta V |a|^2/\rho
                            \qquad(a\in\mathbb R^N).                \tag{6}
$$
为此，在任一边长 $q$ 的小立方体 $D$ 取中心 $z$，对任意实表 $f$ 都有
$$
          |f(z)-\bar f_D|^2
            \le C\sum_{ij\subset D,\ i\sim j}|f(i)-f(j)|^2.
$$
可从单点开始取边长逐次倍增并最终到 $q$ 的套盒。在相邻两盒间用较大盒的离散 Poincaré 不等式，盒均值之差至多是全盒梯度二范数乘 $C l^{-1/2}$，$l$ 为较小边长。Poincaré 常数 $C l^2$ 由沿坐标线望远镜再按三个方向作方差分解即得。几何级数求和给上式。各小盒相加并用 Cauchy，得
$$
      \left|\sum_i(q^3\mathbf1_{i\ {\rm 活动}}-1)f(i)\right|^2
                         \le C q^3 V\sum_{i\sim j}|f(i)-f(j)|^2 .
$$
左侧权和为零。由[原周期图高斯支配](../anisotropy/noise.md#从高频的两份独立输入估计二阶矩)，其源的增压至多为上述逆 Laplace 二次型乘 $|a|^2/(2\beta)$，即 (6)。

由 (6) 的熵变分不等式，
$$
     \left\|\mathbb E_{\nu_{t,h}} Z\right\|^2
         \le \frac{C_\beta}{\rho V}\operatorname{Ent}(\nu_{t,h}\mid\mu).
$$
相对熵除以 $V$ 至多是 (5) 右侧再加 $\rho h$。事实上配分比对数非负，由原图零场 Jensen 及二点非负得到。先取周期极限再令 $h\downarrow0$，聚点可取 $\mathbb E Y_0=m_Ae$，而 $\mathbb E|\bar Y|^2$ 的上极限至多 $m_A^2$。所以左侧至多 $C(t m_A^2+1/n)$。在 (2) 条件下，$1/n=t/(uR^3)\le C t m_A^2$，证得 (3)。

## 待证步骤

取 $A=B_0$ 和 $t=C R^{-9/8}$ 已使所有点的新增行和乘作用范围趋零，仍未传回同样小的最近邻增键。沿最短路逐构型控制平方梯度需付 $R^2$ 而非 $R$，且该方法本身只比较未归一配分。稀疏选择进一步限制需要处理的端点数，但没有解决这两个问题。
