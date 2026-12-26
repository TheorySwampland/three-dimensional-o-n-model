# 在随机路径之外选完整小窗控制任意弱端

**原格条件推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)及[标准柱曲率一致界 H](../../os/vector/twist.md)。写 $a_r^2=G_\infty(0,r e_1)$ 为零场点积轴值，$a_r$ 的正规变化指数为 $-\Delta$，取[小接线](../smoothing/pin.md)的 $1/2<\gamma\le\Delta$。使用任意固定 $\delta>0$ 的
$$
                       L(h)=(\log(2+h))^{2+\delta}.
$$
本页保留该对数损失，只把所需完整空间从整座厚壳减小到其中远离孔的体窗。孔可为[实际贯穿路径](terminal.md#实际贯穿同时到过的各小盒)的支撑。

## 一道壳

以原点为心，$Q_r$ 为最大范数格盒。允许任意有限外图，只经 $\partial Q_r$ 与内侧相接。给定集合 $S$，在 $Q_r$ 内仅于 $S$ 上允许振幅削弱 $p_i\in[0,1]$，也可削弱有端点属于 $S$ 的边，使边强仍在 $[0,\beta_\chi]$。其它内部边和振幅完整。取普通根 $x\in Q_{\lfloor r/16\rfloor}$。亦可将 $Q_{\lfloor r/16\rfloor}$ 内图换为任意有限铁磁图，以 $x$ 表这部分任一点，外接只经此盒的边界。记 $G$ 为当前图撤场的点积核，$M_a(x)$ 为只在 $\partial Q_a$ 硬钉正时 $x$ 的磁化，均计入根的读数振幅。

取任意固定 $b\ge32$。给定 $N\ge N_0(b)$，$1\le h=\lfloor r/N\rfloor$，在 $h\mathbb Z^3$ 格网上取中心 $z$，限于 $r/4\le |z|_\infty\le 3r/4$。记
$$
 \begin{aligned}
   B_z&=z+Q_h,\qquad D_z=z+Q_{10h},\\
   \mathcal B&=\{z:(z+Q_{bh})\cap S\ne\varnothing\},\\
   E&=\bigcup_{z\notin\mathcal B}D_z,\qquad
   A_r(x;E)=\frac1{r^3a_r}\sum_{i\in E}G(x,i).
 \end{aligned}
$$
$\mathcal B$ 和 $E$ 只用该环带内的候选中心。$E$ 中每个点周围半径 $(b-11)h$ 的盒及其邻边都完整。则对任意固定 $\epsilon>0$ 有
$$
 \boxed{\quad
       M_r(x)\le C_\epsilon N^{2-\gamma-\Delta+\epsilon}L(h)
                          A_r(x;E)
             + C\,|\mathcal B|\,N^{-1-2\gamma} M_{\lfloor r/8\rfloor}(x).
 \quad}                                                            \tag{1}
$$
所有常数与外图及弱端大小无关，允许依赖 $b,\delta$。若有正场固定剂量，可取 $L=1$。也可在首项以
$$
                 \max_{z\notin\mathcal B}
                       \frac{G(x,\mathbf1_{D_z})}{|D_z| a_r}
$$
代 $A_r$，空集取零。

## 从根到硬外沿的真实路径

令 $H$ 为只在 $\partial Q_r$ 上的有限正场。在从根到全部 $H$ 的[实色路径](gate.md#保留一枚真标记的估计)上，每一步至多跨一个格层，故从 $Q_{r/4}$ 外沿至 $Q_{3r/4}$ 内沿至少访问 $cN$ 个不同的 $B_z$。精确地，只计 $r/3$ 至 $2r/3$ 的层，在每层选中第一枚到达的点。每点靠近某枚候选中心，每一盒只含 $2h+1$ 层。根区和外部允许有非格边，不跳过所计环带。由此
$$
 cN\,m_H(x)
        \le \sum_z\mu_{xH,H}(\text{访问 }B_z)
        \le C N^{-\gamma}\sum_z m_{B_z}(x) .                       \tag{2}
$$
第二步在[一枚活动腿 (1)](gate.md#保留一枚真标记的估计)中先用 $A\le m_{B_z}(x)$。各盒到 $H$ 的曲率由补边、小接线、半径 $r/16$ 处的分隔至多 $C N^{-\gamma}$。这里 $m_{B_z}$ 是只钉 $B_z$ 的磁化，原来的外沿没有接线。若只取一条外接线的普通桥，第二步以后恢复外沿的代价会多出一份未控制的根响应。

## 只在完整小窗换端

对坏中心 $z\in\mathcal B$，在 $\partial Q_{\lfloor r/8\rfloor}$ 串联一次。该面接线后到 $B_z$ 的响应不超过 $C N^{-\gamma}$，同样用 $B_z$ 周围厚壳的小接线；内图响应正是 $M_{\lfloor r/8\rfloor}(x)$。于是
$$
                   m_{B_z}(x)\le C N^{-\gamma}
                                  M_{\lfloor r/8\rfloor}(x) .
$$
对好中心由[小盒换端 (1)](../smoothing/exchange.md#小盒替换)取一腿，代入[二次对数剂量 (2)](../arm/nearly.md#正场换端剂量的二次对数上界)，得
$$
                m_{B_z}(x)\le \frac{C L(h)}{h^3a_h}
                                       \sum_{i\in D_z}G(x,i).
$$
两式均在未接外沿的原图上用。$D_z$ 有有界重叠，$a_r/a_h\le C_\epsilon N^{-\Delta+\epsilon}$。放入 (2)，再送 $H$ 至硬端即得 (1)。

尤其若 $|\mathcal B|\le C_0 N^d$，$d<1+2\gamma$，则对每个固定 $\eta>0$，取 $N$ 充分大，得到
$$
          M_r(x)\le C_\eta L(r) A_r(x;E)
                                  +\eta\, M_{\lfloor r/8\rfloor}(x).
                                                                      \tag{3}
$$
若 $M_r(x)\ge 2\eta M_{\lfloor r/8\rfloor}(x)$，吸收末项即可。一般情形也可迭代。例如 $r_j=\lfloor 8^{-j} r\rfloor$，$0\le j<n$ 的各次条件均满足，对应的好窗并记作 $E_j$，则
$$
          M_r(x)\le C_\eta \sum_{j<n}\eta^j L(r_j) A_{r_j}(x;E_j)
                                  +\eta^n M_{r_n}(x).                \tag{4}
$$
这里 $x$ 可一直为自身随孔任意弱的普通点。若预先改变内图，须保证这部分在所有使用的内盒中。

## 贯穿路作孔

取[两场间实路](terminal.md#实际贯穿同时到过的各小盒)及其强度测度 $\mu$，假设 $T_0\le C$。令 $S$ 为该路经过的格点之集。考察预定位置的格盒 $Q_r$，所有候选中心有 $cs$ 邻域仅含格边，且该邻域不含两端场，$r\le s$。中间场任意非负。则
$$
  \int |\mathcal B|^m\,d\mu
       \le C_m (r/s)^{2\gamma} N^{m(3-2\gamma)}
                      \qquad (m\in\mathbb N,\ m\ge1).                 \tag{5}
$$
确实，展开 $m$ 次方，加入各点位置的全部标号树，利用[多次访问 (4)](terminal.md#实际贯穿同时到过的各小盒)。首点给 $C N^3(h/s)^{2\gamma}$，从每个父点到下一点依距离壳求和至多 $C N^{3-2\gamma}$。重合中心可直接用距离下截为 $h$ 的相同估计。相同推导对预定的任意 $O(r)$ 盒中全部中心成立，只需各中心具备所述邻域。

因此可取
$$
                        3-2\gamma<d<2<1+2\gamma .
$$
给定任意 $P$，除去 $\mu$ 质量至多 $C_P(r/s)^{2\gamma}N^{-P}$，有 $|\mathcal B|\le N^d$，进而得到 (3)。这是**先抽路再选削弱**的结论，不必事先指定振幅。若要把盒心也选在路上，可先在半径 $O(r)$ 的全体候选范围计数；选择以后平移网格、允许中心在半径 $O(r)$ 内游动，只须把最初的 $b$ 加大常数并变更计数常数。若在更大固定窗口中选择，这里可先对 $O((s/r)^3)$ 座预定盒取并。
