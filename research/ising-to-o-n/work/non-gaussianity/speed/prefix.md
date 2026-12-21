# 普通开链的每段前缀保留荷二三点

取三维最近邻零场铁磁 XY 的 $\beta_\chi$ 自由态。格点距离取最大范数。记
$$
 G_{uv}=\langle z_u\bar z_v\rangle,\quad H_{uv}(y)=\langle z_u z_v\bar z_y^2\rangle,
 \quad a_R=X_R/R^3,\quad X_R=\sum_{Q_R}G_{0x},\quad
 b_R=\langle z_0^2\bar z_{Re_1}^2\rangle^{1/2},\qquad m_R=R^3 b_R .
$$
取二进半径 $R\to\infty$，在所取尺度要求
$$
             b_r\le C_0(R/r)^{7/4}b_R\qquad(1\le r\le R).
                                                                    \tag{1}
$$
由[合格壳比较 (3)](../../embedding/association/residence-power.md)及[有限桥三点 (1)](../../embedding/association/harmonic-bridge.md)，在全部固定正倍率上 $G_{uv}\asymp a_R$，三点两两分离同阶时 $H_{uv}(y)\asymp a_R b_R$。这里 (1) 即取 $\lambda=1/4$ 的合格壳条件。若磁场极限均高斯且无纯接触协方差子列，由[荷比传递 (7)](../spectrum/transfer.md)可在每个 $X_r/X_R\le C(r/R)^{3/2}$ 的上纪录使用 (1)。下文只需单尺度条件。

## 为什么改用 $m_R$

取两端和探测盒各自的距离均与 $R$ 同阶。[单份普通访问](../../switch/visit/ordinary.md)的概率为 $H_{uv}(y)/G_{uv}$，故在边长固定比例于 $R$ 的探测盒中，一阶计数为 $m_R$ 量级。按[零融合系数 (1)](../../xy-threshold/zero.md)，$m_R=o(X_R)$。所以[快速穿越](../mirror/passage.md)在 $X_R$ 下的零附近正质量与通常的一阶估计相容。即使该文的层横向无限，也可先截到横向半径 $MR$，截断误差由[六面估计](../mirror/window.md)在总路径质量上至多 $C/M$。以下在更小的 $m_R$ 下处理未完成的桥。

## 有限盒和统一窗口

先固定尺度及几何，在有限自由盒计算。取 $Q=Q_{\lceil KR\rceil}$，$K\ge1$ 固定，令 $f=c\mathbf1_Q$，以 $\langle |z_f|^2\rangle=1$ 选 $c>0$，$z_f=\sum_x f_xz_x$。此处 $G,H$ 取有限盒值。记
$$
              d=1-\tfrac12\langle |z_f|^4\rangle,\qquad
              d_R=\lim_{\text{盒}}d .
$$
在所有磁场子列极限四点都满足 Wick 分解的反设 W 下有 $d_R\to0$。由光滑窗覆盖和[复 Wick 亏损](../../sector/matching.md)的逐项非负即可。充分大盒上 $c\asymp_K R^{-3}a_R^{-1/2}$，由[临界两尺度估计](../../infrared/scale.md)的求和比较得到。

取普通链测度 $\mu_{uv}$，只除真空配分，质量 $G_{uv}$，混合为概率 $\mu=\sum_{u,v} f_u f_v\mu_{uv}$。用[时间密度 (3)](../../os/vector/suffix.md)，沿链累计的真实时间记为 $T_x$，每过一个点即消耗该处一些份额，包含终点的最后一次。剩余半径为 $p_x=\sqrt{1-T_x}$，在任意前缀时刻也用相同记号表示当时的值。单次停留内可按已经用去的时间截断。按[普通配对与实际时间](../../xy-threshold/arm.md)及[首链份额 (4)](../../large-charge/rejoining.md)，这同时是单份有向流和球面配对的钟。给定前缀后定义
$$
      \widetilde G^p_{uv}=p_u p_v G^p_{uv},\qquad
      \widetilde H^p_{uv}(y)=p_u p_v p_y^2 H^p_{uv}(y),
$$
其中上标 $p$ 表示把普通边强改成 $\beta_\chi p_i p_j$。两项均非负，且沿每条时钟轨迹不增，由 Ginibre 可知。

## 同时覆盖全部前缀的损失

有如下定量界，
$$
 \boxed{\begin{aligned}
 \mathbb E_\mu\sup_p
       \frac{\sum_{u,v\in Q}(G_{uv}-\widetilde G^p_{uv})}{R^6 a_R}
                      &\le C_K d ,\\
 \mathbb E_\mu\sup_p
       \frac{\sum_{u,v,y\in Q}(H_{uv}(y)-\widetilde H^p_{uv}(y))}
                    {R^9 a_R b_R}
                      &\le C_K d^{3/4} .
 \end{aligned}}                                                      \tag{2}
$$
上确界沿同一条路径的全部前缀取，包括完成时。充分大盒的起始尺寸允许依赖 $R$。尤其可把 $\mu$ 换成任意受 $C\mu$ 支配的路径概率。可同时选取受 $Q$ 限制的随机窗口，先以未归一计数放大到整个 $Q$ 即可。

给出证明。先有
$$
             \mathbb E_\mu \left(\sum_{Q}T_x\right)^4
                            \le C_K m_R^4 .                          \tag{3}
$$
时间至多为访问次数。对[有限桥 (3)](../../large-charge/finitebridge.md)取 $p=4,E=Q$。该文平滑的 $b(\lceil|E|^{1/3}\rceil)$ 至多为 $C_K b_R$，这是 (1) 的指数 $7/4$ 与向外单调性。余下的 $g(\lfloor |u-v|/C\rfloor)$ 项按 $f_u f_v$ 求和至多为常数。具体地，按最大范数分壳，并用 $G(0,x)\ge g(|x|_1)$ 缩小各壳固定倍数，行和至多 $C_K X_R$，再用 $c$ 的上界。

现只须在整条链完成后证明 (2)。记
$$
       V(p)=\sum_{u,v} f_u f_v\widetilde G^p_{uv},\qquad
       A(p)=\tfrac12\sum_{u,v} f_u f_v\sum_{y\in Q}\widetilde H^p_{uv}(y).
$$
在[同图两链实验](../../large-charge/rejoining.md#在一个副本里分配访问份额)取 $\Pi_2$，每条链的正负端都取同一 $f$，保持指定配对，所有接合分配单纯形份额。总质量 $1-d$。只读第一条链及其份额，其边缘相对 $\mu$ 的密度就是 $V(p)$。把第二条链在 $Q$ 中的时间也积分，得到相对 $\mu$ 的带权密度 $A(p)$。后一式来自给定第一链后的余图单标记切口。余图第二链的两端各乘一个剩余半径，标记时间须由余图的相对份额换算为原图的绝对份额，因此另乘 $p_y^2$。各处的因子来自同一个单纯形分配，允许重访。

两条链在 $\Pi_2$ 下可交换，故有精确式
$$
 \begin{aligned}
       \mathbb E_\mu(1-V(p))&=d,\\
       \mathbb E_\mu[A(\mathbf1)-A(p)]
           &=\mathbb E_\mu\left[\left(\sum_Q T_y\right)(1-V(p))\right].
 \end{aligned}                                                       \tag{4}
$$
这里用 $A(\mathbf1)=\mathbb E_\mu\sum_Q T_y$。因 $0\le V(p)\le1$，(3) 和 Hölder 将第二行控制在 $C_K m_R d^{3/4}$。代入 $c$ 的量级即得 (2)。该论证保留实际的 $b_R$，不需要比较 $d_R$ 与 $b_R/a_R$ 的速度。

## 应用范围

(2) 中的三个求和标签均是外加探针。若拿已走前缀的活动点充当其中一个标签，不能消去一个 $R^3$ 后直接引用该式。下面的[停止后驻留](residence.md)只在外加探针上用 (2)，再从活动点作一次带任意端点的窗口比较。
