# 角势差额在任意三次秩上只用一组第一色磁压强检验

**研究推导，待复核。** 沿[除可和长度以外的时间窗](window.md)，临界自由 XY 的完整物理三次层和非磁正底均可有任意重数。取任意 $\delta>0$，使用该文的 $\mathcal A$、$q_k,\lambda_k,\varepsilon_k,T_k$。固定[有限次消矩](../equator/mean.md#结论)允许的充分小的任一正数 $\beta$。下文的 $\beta$ 是曲率指数。设 $j$ 为任一固定非负光滑概率窗，支在 $(-1,1)$，$j_L(u)=L^{-1}j(u/L)$。

## 只有一个有号标量

对每个 $t\in\mathcal A$ 按 $q_k\le B(t)\le2q_k$ 选择 $k$。置
$$
       s_i=2^i\varepsilon_k^\beta,\qquad
       L=\varepsilon_k^{-1/3},\qquad
       \sum_{i=0}^{N+1} c_i X^i
                 =\prod_{l=0}^{N}
                        \frac{X-2^{l-3/2}}{1-2^{l-3/2}} ,
$$
$N$ 为足够大的固定数。实际磁压强 $W_*(v,s)$ 采用[相位平均及逐点真实二点单位](../equator/mean.md#结论)，不冻结磁单位。对任一 $Q\in K$，$W^\circ_Q(s)$ 采用[第一色球源](../equator/section.md)的单位。$v\mapsto Q_v\in K$ 可任意可测，尤其可取一份固定不动场。

则对所有 $|t_*-t|\le T_k/2$ 同时有
$$
 \boxed{\begin{aligned}
      \mathcal P(t_*,k)
        &=\sum_{i=0}^{N+1} c_i
                  \int j_L(v-t_*)\big(W_*(v,s_i)-W^\circ_{Q_v}(s_i)\big)\,dv\\
        &=m_\infty-G_t+o(q_k)
                          \asymp q_k
                          \asymp\frac{\varepsilon_k}
                                         {\log^{1+\delta}(e/\varepsilon_k)} .
 \end{aligned}}                                                     \tag{1}
$$
特别 $\mathcal P$ 严格为正。小量可以改成 $O(\varepsilon_k^{1+\alpha})$，某个 $\alpha>0$ 只要充分小。

事实上 $L+C\log(1/\varepsilon_k)=o(T_k)$，每个平均窗及其对数余量上有 $H_\nu\le C_\nu\varepsilon_k$，$t_*\ge T_k$。可直接用[真实换极的量词](../equator/latitude.md)及[实际磁压强和 (3)](../equator/mean.md#结论)，得第一份积分之和为 $-G_{t_*}+O(\varepsilon_k^{1+\alpha})$。按[同一消矩 (1) 的固定端](../equator/section.md#有号的下界)，不动场部分为 $-m_\infty+O(\varepsilon_k^2)$，因为[整圈](../equator/loop.md)在每份不动场成立且所有聚点同势。此处只用其固定端展开，全部项数预定，强源中央点余项在聚点间共同。用[窗内角势 (2)–(3)](window.md#删去三个集合)即得 (1)。未用秩一的峰宽，也没有要求实际轨道沿解析弧走动。

## 回到全列

若 W 失败，对于每个 $P\in K$ 的每个充分小实邻域 $U$，有
$$
                  \int_{\{t\in\mathcal A:Y_t^{\rm mag}\in U\}}
                                  R(t)\,dt=\infty .                  \tag{2}
$$
任意固定等比轴的和亦如此。确实可从趋近 $P$ 的时刻选取无穷多段互离的首出。用紧性再选末端趋于 $Q\ne P$，某份固定互离磁矩相异。每段上[真实速度积分](../copy/speed.md#实际磁坐标)以 $\int R$ 加可和时间尾上盖这一差，故各段 $\int R$ 有统一正下界。等比时刻的和用固定时间内可比性，必要时把出球半径缩小。删去 $\mathcal A$ 外的所有部分只损失有限总量，这给 (2)。

所以找到一个候选 $P$，使在其某邻域中，满足 (2) 的整批窗上不可能始终有 (1) 的下界，就足以证明 W。端点只需从任意晚期首出中找出一只 $\mathcal A$ 窗，使 $\mathcal P$ 在某一所列中心的正部为 $o(q_k)$。也可以先排除一批总长可和的窗。这里没有主张在单点或所有固定倍率已有收敛就给出这种相对误差。

另外在[没有非磁三次正底的片](dissipation.md)内，先给 $M$ 和 $\omega$ 再缩片，(1) 中的中心 $t$ 还可只取 $\mathcal B_M$。在任一两端柱极限不同的晚期访问列上，$\mathcal B_M\cap\mathcal A$ 仍占渐近全部 $w$ 长度，因为 $w\le C R+s$。这是两路费用在同一批时刻的交集。
