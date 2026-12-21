# 停止以后仍有普通桥的自然驻留尺度

用[前缀损失 (1)](prefix.md)的三维临界 XY 自由态及半径，假定归一磁场在这些半径上满足四点 Wick 极限，即覆盖下文全部位置的等权窗满足 $d_R\to0$。这里 $(a_R,b_R,m_R)=(X_R/R^3,\sqrt{K(Re_1)},R^3 b_R)$，$K$ 为荷二二点。普通链保留原配对。

## 结论

取固定有界长方体按 $R$ 放大的格点集 $A,B,D$，三个集合两两相距至少 $cR$，均有正体积。取概率权 $\alpha,f$ 分别支在 $A,B$，且 $\|\alpha\|_\infty+\|f\|_\infty\le C/R^3$。在有限自由盒上取概率
$$
             \mathbb P=\frac{\sum_{a,b}\alpha_a f_b\mu_{ab}}
                                   {\sum_{a,b}\alpha_a f_b G_{ab}} ,
$$
$\mu_{ab}$ 为质量 $G_{ab}$ 的普通桥测度。按[绝对时间](prefix.md)从 $A$ 向 $B$ 走。只看起点及已走的步和时间，**不先给出终点** $b$。每次到达下一点先不读该点的新时间和是否终止。在此过滤下取任意停止步 $\tau$，允许未停。下文的事件 $E$ 只在已停、链还活着时发生，且在当时可判定，$T_D^{>\tau}$ 计从当次到达起在 $D$ 中的未来时间，包含每次重访。

对任意充分小而固定的 $\delta>0$，有
$$
 \boxed{\qquad
     \frac{\mathbb E[\mathbf1_E T_D^{>\tau}]}{m_R}
          \ \ge\ c_1\,\mathbb P\{E,\ \operatorname{dist}(b,\gamma_{\le\tau})
                                      \ge\delta R\}^{\,2}-o_\delta(1) .
       \qquad}                                                       \tag{1}
$$
$\gamma_{\le\tau}$ 计至当次到达的整条步列。$c_1$ 只依赖固定几何和权界，与 $\delta,\tau,E$ 无关。$o_\delta(1)$ 表示先取有限盒穷竭的上极限，再让半径趋于无穷，对全部上述规则一致。右侧可用终点 $b$ 判别距离，左侧的 $E$ 仍须不读终点。

更强地，有依前缀的集合 $\mathcal B_\tau\subset B$，使
$$
 \begin{aligned}
 \mathbb E[|\mathcal B_\tau|/R^3]&\le C d,\\
 \frac{\mathbb E[\mathbf1_E T_D^{>\tau}]}{m_R}
       &\ge c_2\,\mathbb E\big[\mathbf1_E
                   \Pr(b\notin\mathcal B_\tau\mid\mathcal F_\tau)^2\big]
                     -C d^{3/4}.
 \end{aligned}                                                       \tag{2}
$$
$d$ 是[前缀损失](prefix.md)中足够大固定倍数盒的有限体积亏损。第一式的集合甚至可以同时按全部停止步取并。对固定 $\delta$，除去概率 $o_\delta(1)$，$\mathcal B_\tau$ 内各点到已走部分的距离都小于 $\delta R$，对全部停止步同时成立。

特别地，若在 $\tau$ 之前离整个 $B$ 始终至少有 $\delta R$ 的距离，则 (2) 的主项可取 $c_2\mathbb P(E)$。例如走到[快速穿越](../mirror/passage.md)中层带的出口，令 $D$ 为该层带内的任一固定有正体积的长方体，$E$ 可要求首次穿越用去的不同点数很少。只要这种事件的概率不趋零，仍有一致正质量会在离开后返回层内并取得 $m_R$ 量级的不同点数。下面给出同时适用于其它停止规则的版本。

## 确定半径的比较

前缀后当前位置为 $u$，剩余参数 $p$。沿用前文的 $\widetilde G,\widetilde H$，省略 $p$。置
$$
   L=\sum_b f_b\widetilde G_{ub},\qquad
   \pi(b)= f_b\widetilde G_{ub}/L .
$$
由[桥的时间密度 (3)](../../os/vector/suffix.md#时间密度)，$\pi$ 恰为真实终点的条件律。后续路径在削弱图上按此终点混合，每个标记时间按所在点的 $p_y^2$ 换回原来份额。故由[一访时间公式 (2)](../../embedding/association/harmonic-bridge.md#保留两根普通腿)，
$$
      \mathbb E[T_D^{>\tau}\mid\mathcal F_\tau]
                   =\frac1{2L}\sum_{y\in D,b} f_b\widetilde H_{ub}(y).
                                                                    \tag{3}
$$
从时间密度核对时，把后段每个停留时间除以该点当前剩余的 $p_x^2$。Jacobian 付每次到达的 $p_x^2$，后段每条边吸收两端各一个 $p$，剩下 $p_u p_b$，正是 $\widetilde G$ 的两端因子。即使 $b$ 已经过或恰好等于 $u$ 也适用。

对每个 $y\in D$，有
$$
 \begin{aligned}
     2\sum_b f_b\widetilde H_{ub}(y)\sum_{b'} f_{b'}\widetilde G_{b'y}
        &\ge \widetilde G_{uy}\sum_{b,b'}f_b f_{b'}\widetilde H_{bb'}(y),\\
     \frac{\widetilde G_{uy}}{L}
        &\ge c_3\left(\frac{\sum_b\pi(b)\widetilde G_{by}}{a_R}\right)^2 .
 \end{aligned}                                                       \tag{4}
$$
第一式对两枚终点标签在[同号三角式 (3)](../../large-charge/collisionlimit.md)中插入 $u$，再按 $f$ 平均。第二式在[窗口二访 (3)](../../switch/window.md)取零背景，窗口在 $B$，权 $f_b p_b^2$。有
$$
       \left(\sum_b f_b\widetilde G_{ub}\widetilde G_{by}\right)^2
          \le 4\widetilde G_{uy}
           \sum_{b,b'} f_b f_{b'}\widetilde G_{ub}
                                \widetilde G_{bb'}\widetilde G_{b'y}.
$$
右侧求和至多 $C L a_R^2$，因为 $B,D$ 分离，$\sup_b\sum_{b'}f_{b'}G_{bb'}\lesssim a_R$。这里没有对活动点 $u$ 与任何标签的距离作假设。

## 从独立探针到后验终点

对 $y\in D$，未削弱时 $\sum_{b,b'} f_b f_{b'} H_{bb'}(y)\ge c_4 a_R b_R$。由权上界，取两独立点落在相距至少小正倍数 $R$ 的概率至少一半，再用[有限桥三点](../../embedding/association/harmonic-bridge.md)。令 $\mathcal D(p)$ 为削弱后这个平均小于 $c_4 a_R b_R/2$ 的 $y$ 集。按[前缀损失 (2)](prefix.md)有
$$
              \mathbb E\sup_p |\mathcal D(p)|/|D|\le C d^{3/4}.
$$
确实 (1) 的尺度下 $\sum\alpha_a f_b G_{ab}\asymp a_R$，故本页概率受前文等权概率的固定倍数支配。下文也使用这个比较。

令 $s(b)=|D|^{-1}\sum_{y\in D}\widetilde G_{by}/a_R$，定义 $\mathcal B(p)=\{b\in B:s(b)<\epsilon\}$。$\epsilon>0$ 取为足够小的固定数，具体选择见下节。未削弱时各 $s(b)\ge2\epsilon$，故同一损失估计的第一式给 $\mathbb E\sup_p |\mathcal B(p)|/R^3\le C d$。两个坏集沿前缀都只增大。令 $\mathcal B_\tau=\mathcal B(p)$，未停时取空集。

对 $y\notin\mathcal D(p)$，把 (4) 代入 (3)，得
$$
 \begin{aligned}
 \frac{\mathbb E[T_D^{>\tau}\mid\mathcal F_\tau]}{m_R}
      &\ge \frac{c_5}{|D|}\sum_{y\notin\mathcal D(p),\ y\in D}
                    \left(\frac{\sum_b\pi(b)\widetilde G_{by}}{a_R}\right)^2\\
      &\ge c_5\left(\sum_b\pi(b)s(b)\right)^2-C|\mathcal D(p)|/|D|.
 \end{aligned}                                                       \tag{5}
$$
每个被减去的项都有固定上界。再用 $s(b)\ge\epsilon$ 于 $\mathcal B(p)$ 外，即得 (2)。这里先以原来的 $f$ 保住两根探针的三点，经过 (4) 才引入可能极度不均匀的终点后验 $\pi$。

## 未走到的终点小盒

若 $\operatorname{dist}(b,\gamma_{\le\tau})\ge\delta R$，令 $l=\lfloor\delta R/3\rfloor$，则 $b+Q_l$ 未受削弱。取 $r=\lfloor c_6 l\rfloor$，$c_6$ 是固定小正数。写 $V=b+Q_r$，有
$$
                          \sum_{z\in V}\widetilde G_{bz}\gtrsim X_r .
                                                                    \tag{6}
$$
事实上可先下界为内盒 $b+Q_l$ 的自由二点。由[普通迹的披露公式 (4)](../../embedding/association/probe-mirror.md#披露后的精确读数)，内盒自由二点至少为原二点减普通链出盒的质量。这个结论对整盒也成立，披露碰到内盒外部的全部闭迹，内部余图的边只会削弱。出盒质量在自由极限不超过六个面的单面触及上界之和，至多 $C a_l$。为避免要求同一有限盒对六个面同时反射，可对每个面用[同号预测 (1)](../../continuity/predict-ward.md)及[有限面扩为整面](../mirror/window.md#穿过窗口与绕开窗口)，再用 Cauchy–Schwarz。于是总损失至多 $C r^3 a_l\le C(r/l)X_r$，末步用[滑动红外](../../infrared/scale.md)。选小 $c_6$ 即证 (6)，常数独立于 $\delta$。

在 $V$ 上用同一窗口二访，得
$$
 \left(\sum_{z\in V}\widetilde G_{bz}\widetilde G_{zy}\right)^2
       \le 4\widetilde G_{by}\sum_{z,w\in V}
                   \widetilde G_{bz}\widetilde G_{zw}\widetilde G_{wy}
       \le C\widetilde G_{by} X_r^2 a_R .                             \tag{7}
$$
$\delta$ 充分小使各 $z,w$ 与 $D$ 仍分离。下面证明除去概率 $o_\delta(1)$，对**每个**未受削弱的此类小盒和每段前缀，至少一半的 $y\in D$ 有
$$
                      \sum_{z\in V}\widetilde G_{bz}\widetilde G_{zy}
                                        \gtrsim X_r a_R .            \tag{8}
$$
取 $\xi>0$ 充分小（可依赖 $\delta$），使 $X_{\lceil \xi R\rceil}$ 小于 (6) 右端常数的四分之一乘 $X_r$。这可由[合格尺度下增长](../../embedding/association/residence-power.md#结论)的 $X_t/X_R\lesssim (t/R)^{5/4}$，以及 $X_r/X_R\gtrsim (r/R)^2$ 得到。只保留 $|z-b|\ge \xi R$，其 $\widetilde G_{bz}\le C_\xi a_R$。将 $\widetilde G_{zy}$ 换成 $G_{zy}$ 后，(6) 与 $G_{zy}\ge c a_R$ 给出所需下界。对全部 $y$ 求和的换回误差至多
$$
             C_\xi a_R\sup_p\sum_{z,y\in Q}(G_{zy}-\widetilde G_{zy}).
$$
取前文总盒 $Q$ 预先覆盖这些位置。由 (2) 所用的二点损失，这个误差以概率趋一为 $o_\delta(|D|X_r a_R)$，上界与 $b,p$ 无关。这给出 (8)。

(7)–(8) 使 $s(b)\ge c_7>0$，其中 $c_7$ 与 $\delta$ 无关。取 $\epsilon<c_7$ 并满足上节选择，得 (2) 后的几何结论。在 (2) 的条件概率平方上用 Cauchy–Schwarz 即给 (1)。

## 快速分支的必要条件

由[前缀估计 (3)](prefix.md)，对任何如 (1) 的事件及任意 $t>0$，
$$
 \mathbb P\{E,\ T_D^{>\tau}>t m_R\}
    \ge c_8\left(\mathbb E[\mathbf1_E\pi(B\setminus\mathcal B_\tau)^2]
                 -C_8t\mathbb P(E)-C_8d^{3/4}\right)_+^{4/3}.        \tag{9}
$$
这是把超过门槛的贡献用四阶矩作 Hölder。每个点的总时间至多一，故同一概率下界也适用于停止以后访问的不同点数。

特别地，若某一列有 $\mathbb P(E)\ge c_9>0$，在 $E$ 上全程于 $D$ 的不同点数不超过 $o(m_R)$ 的条件概率趋于一，则 (9) 强迫
$$
             \mathbb E[\pi(B\setminus\mathcal B_\tau)^2\mid E]\to0 .
$$
即绝大部分条件终点质量已落在一个点数为 $o(R^3)$ 的集合，且该集合逼近已走路径。仅从穿过一个远离终点的薄层之前的前缀，不能以这种精度筛出全程快速的样本。目前还没有排除在终点已经高度集中的最后阶段才可辨识的快速分支。
