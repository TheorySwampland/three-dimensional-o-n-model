# 报告结束后挑出的稀疏候选也不能解释开关能量

**研究推导，待复核。** 取[开关实验](switch.md)的模型、几何和时钟，幂取八，包括 $N=3,4$ 的偶周期磁化率端点，也可取 XY 的自由磁化率阈值。以下把切向邻域换成任意稀疏的预定候选。可以在全部报告结束后，为每个目标分开选择候选。证明利用连续时间中指数权重的导数，不把事后选择直接当成可预测系数。

## 结论

固定 $0<\delta<1,\ A<\infty$。给每个目标 $j$ 及法向档 $v$ 一组非空有限候选 $\mathcal D(j,v)$。每个候选是格点集合 $D$，其中 $k$ 均在 $j$ 后方的 $v$ 档，即所在面的活跃时段属于[时段 $D(j,v)$](switch.md#一份时钟)。只要求
$$
        |D|\le C n v^{1+\delta},\qquad
                    |\mathcal D(j,v)|\le C v^{-A}.
                                                                    \tag{1}
$$
给定任意固定 $0<\beta<1$，在 $v\le R^{-\beta}$ 上还可将第二个限制放宽成
$$
                    \log(2|\mathcal D(j,v)|)\le C v^{-\delta/16}.
                                                                    \tag{2}
$$
允许随格距任意更换候选表，但表要在报告前确定。两枚开关为 $P,Q$。记
$$
   B_j(D)=\int\sum_{k\in J_s}\mathbf1_{\{k\in D\}}\lambda_k
                \sum_{T=P,Q}|K_{Tq_jk}|^2\,ds .
$$
若二荷纪录指数 $1+\eta$ 充分接近一，则有 $c>0$ 使
$$
   \boxed{\quad
        \frac1n\sum_j
            \mathbb E_\nu\min\left(1,\frac1{b^2}
                        \max_{D\in\mathcal D(j,v)} B_j(D)\right)
                                \lesssim v^c .
            \quad}                                                   \tag{3}
$$
此式不要求 W。对 $D_{\rm mag}/\tau,\tau\to0$ 的列，由此可在[几乎每个目标的开关检验 (3)](switch.md#一份时钟)中，逐档逐目标再删去事后任取的一个候选，仍保留该页的结论。确实至多 $v_0$ 的档中，删去的累计量超过固定正倍 $b^2$ 的目标期望比例是 $O(v_0^c)$。先取 $v_0$ 任意小。高于 $v_0$ 的有限多个档整档能量在除以 $Y$ 后趋零，见[固定档估计](switch.md#每个目标的恢复费用)。这里 $D_{\rm mag}$ 记磁四阶亏损，避免与集合混淆。

例如每个目标可在测量后选择切向平面中的任一直线，删去距该线不超过 $R v^\delta$ 的点。平移和方向均可自由选择，只须以间隔 $v^\delta$ 在有界参数区取网格，并将宽度放大常数倍，(1) 由两维格点计数满足。还可再允许固定条数的直线之并。

## 连续时间的选择权

固定 $j,v$，记 $m_j=|\mathcal D(j,v)|$，$B_D(s)$ 为到 $s$ 的累计量，$b_D(s)$ 为其非负可预测的密度。置
$$
 \begin{aligned}
      \alpha_j &=b^{-2} v^{-\delta/16}\log(2m_j),\\
      p_D(s)&=\frac{\exp(\alpha_j B_D(s))}
                         {\sum_E\exp(\alpha_j B_E(s))},\qquad
      G_j(s)=\int_0^s\sum_D p_D(y)b_D(y)\,dy .
 \end{aligned}
$$
对分母取对数求导，
$$
    G_j(s)=\frac1{\alpha_j}\log\left[
                    \frac1{m_j}\sum_D e^{\alpha_j B_D(s)}\right]
             \ge\max_D B_D(s)-b^2 v^{\delta/16}.                    \tag{4}
$$
在 $G_j$ 首达 $b^2$ 的时刻 $h_j$ 停止，未达到则取总终时。用
$$
           x_{jk}(s)=\mathbf1_{\{s\le h_j\}}
                              \sum_D p_D(s)\mathbf1_{\{k\in D\}} .
$$
则 $0\le x_{jk}\le1$，以此为系数累计测量能量恰好得到 $G_j(h_j)$。而且
$$
   \sum_D\sup_{s\le h_j} p_D(s)
      \le 1+\int_0^{h_j}\sum_D (p_D'(s))_+\,ds
      \le 1+\alpha_j G_j(h_j)
      \lesssim v^{-\delta/16}\log(2m_j).
                                                                    \tag{5}
$$
最后一步只用 $p_D'\le\alpha_j p_D b_D$。所有权重都只需到当前时刻的记录。

## 预定稀疏集合上的高矩

记 $M=n b v^{1-\eta}$，$H_D=\sum_{k\in D}q_k$。对任意固定 $p\ge2$，由[预定方向的费用 (8)](../discovery/slab.md#预定方向的费用)，
$$
                \|H_D\|_p\lesssim_p M v^{\delta/2}.
$$
这是用 $|D|^{1/2}$ 乘薄层算子的尺度。改到开关先验 $\nu$ 只要在原图多用一倍矩阶，因为密度二阶有界。对于 (1)，取 $p'$ 充分大后以 $m_j^{1/p'}$ 支付最大值，故
$$
           \|\max_D |H_D|\|_p\lesssim_p M v^{\delta/2-\delta/16}.
                                                                    \tag{6}
$$
在 (2) 的范围，改用[无迹二次场指数矩 (1)](../../large-charge/tensorpressure.md)。按与薄层行和相同的求和，由[普通轴值增长 (4)](../discovery/tilt/leg.md#普通点的高阶预测和差分)，该指数矩中的 $\sqrt{B(\mathbf1_D)}$ 至多
$$
                   C (g_R/b) M v^{\delta/2}.
$$
因此 $\|\max_D|H_D|\|_p\lesssim_p \log(2m_j)(g_R/b)M v^{\delta/2}$，由指数尾积分或取 $p'=p+\log(2m_j)$。$g_R/b\lesssim R^\eta\le v^{-\eta/\beta}$，取 $\eta<\beta\delta/16$ 即得
$$
                  \|\max_D|H_D|\|_p\lesssim_p M v^{3\delta/8}.
                                                                    \tag{7}
$$

对固定目标对 $j,l$，在任一确定子段 $B$ 上累加
$$
      W_B=\int_B\sum_k a_k q_k\,ds,\qquad
      a_k=\omega_k^{7/8} x_{jk}x_{lk}
                                  \operatorname{sgn}T(P,q_k;A_j,A_l).
$$
用[四阶量](sparse.md#两种限制)的记号，$P$ 可换为任一开关。段末给定报告后，$W_B$ 每点累计系数的绝对值至多
$\sum_D p_D^*\mathbf1_{\{k\in D\}}$，其中只用目标 $j$ 的表，$p_D^*$ 取 (5) 的上确界再限于 $B$ 末以前。因每点只活跃一个时段，这个上界也适用于逐时将系数取绝对值的累加。

由[两个递增读数的凸比较](../discovery/table.md#可在另一块乘任意磁词)，将实际系数拆成两种符号，分别以此上界控制后验中心化范数。条件 Jensen 和三角不等式给
$$
            \|W_B^\circ\|_p
                 \lesssim v^{-\delta/16}\log(2m_j)
                                  \|\max_D |H_D|\|_p
                 \lesssim_p M v^{\delta/4}.
                                                                    \tag{8}
$$
末步在 (1) 中吸收对数，在 (2) 中用 (7)。这里中心化发生在 $B$ 末，未要求 $x_{jk}$ 由一个固定候选产生。

## 四阶交换

沿[把幂增益带回四阶量](count.md#代回四阶量)的证明，取 $\xi=\delta/4$，$\eta$ 再小于 $\xi/1000$。那里的稀疏矩假设现在由 (8) 和绝对系数版本给出。整个论证允许将零一权 $L_{jk}$ 换成 $x_{jk}$。具体地，[交换后的 Cauchy (4)](exchange.md#交换量)中使 $\epsilon_j$ 再乘 $x_{jk}$，右端的绝对值和遂带 $x_{jk}x_{lk}$，正是 (8) 所用的系数。与各层时间长度插值到 $r^{2/3}$ 以后，漂移和末端截断同原证明，得到
$$
       \frac1Y\sum_j\mathbb E_\nu G_j(h_j)
                           \lesssim_\eta \tau v^{\delta/64-30\eta}.
$$
最后 (4) 与停止条件说明 (3) 的左侧至多为左边这一项加 $v^{\delta/16}$，证明 (3)。
