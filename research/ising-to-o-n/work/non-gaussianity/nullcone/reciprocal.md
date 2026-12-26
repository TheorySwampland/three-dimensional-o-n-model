# 多次扣桥以后同一段主桥上的倒根变化

**研究推导，待复核。** [上冲时段内的响应比](../returnpath/interval.md)控制对数的变化，[逐条揭晓](../returnpath/density.md)控制倒数在读完各辅助桥时的条件均值。以下固定已扣的辅助桥，沿主桥的实际步列读倒数的平方根。上界用主桥自身的一份积分，常数不随辅助桥数增加。取极限时桥数仍先固定。

## 结论

取[实际时间下界](duration.md#结论)的三维零场最近邻单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的周期热力学极限，W 及 $3/2<\rho<2$ 的宽二荷纪录。先热力学极限，再送格距。非负非零光滑体窗 $w,f$ 用磁单位，$f$ 按初图单色方差一规范，单色取 $\sqrt2s^1$。按[共表试验](../returnpath/interval.md#设置与结论)取一条 $w\to f$ 主桥和 $k$ 条完备的 $f\to f$ 辅助桥，按主桥初图质量归一，总质量趋一。主桥的时间 $t$ 用原格实际时间。

用 $q_t^{(j)}$ 表扣掉主桥截至 $t$ 的时间及前 $j$ 条辅助桥全部时间的表。置
$$
 \begin{gathered}
   P_t^{(j)}=V_{q_t^{(j)}}(f,f),\quad
      a_t^{(j)}=(P_t^{(j)}-1)_+,\quad S_t^{(j)}=(a_t^{(j)})^{-1/2},\\
   q_t=q_t^{(0)},\quad a_t=a_t^{(0)},\quad
      h_t=V_{q_t}(I_t,f),\quad c_t=h_t/q_t(I_t).
 \end{gathered}
$$
给不预读终点和辅助桥的主桥停时 $u\le v$，只计成功且未读完的部分。要求自 $u$ 起到 $v$ 不晚于主桥 $a_t$ 要小于固定 $\delta>0$ 时，且 $\int_u^v c_t\,dt$ 在成功部分紧。置
$$
                          B(s,t)=\int_s^t c_l/a_l\,dl.
$$
则存在只依赖分量数和每点入边强度和上界的常数 $C$，对每个固定 $k$ 有
$$
 \boxed{\quad
   \max_{0\le j\le k}\ \sup_{u\le s\le t\le v}
        [\operatorname{Var}_{[s,t]} S^{(j)}-C B(s,t)]_+
                                    \xrightarrow{\Pr}0 .
       \quad}                                                        \tag{1}
$$
$\operatorname{Var}$ 表路径的总变差。某个 $a^{(j)}$ 在段内为零时左边置无穷。此例外质量也趋零。子段可以事后任取。与只在可见时刻比较不同，$S^{(j)}$ 在每个真实格步与停留内部都使用。上界的 $B$ 完全不看辅助桥。

## 磁亏损进入物理导数

在有限零场图，任给 $q_i\in(0,1]$，记 $P=V_q(f,f)$ 和未规范的
$d=P^2-\langle X_f^4\rangle_q/3$，其中 $X$ 是含实际半径的单色。固定点 $i$，$h=V_q(i,f), c=h/q_i$。有
$$
                 |\partial_{q_i}P|\lesssim c(c+d^{1/4}).           \tag{2}
$$
用[径向导数 (7)](../schur/gram.md#零场下的有号半径导数)取两窗同为 $f$，入射列 $l_j=J_{ij}/2$。与[一次响应导数](duration.md#只付一份归一化响应的导数)相同，$V(i,l)\lesssim q_i$，$V(l,f)+f_i\lesssim c$。这次在其前两份误差中保留[单弱腿的缺口](../spur/barrier.md#有限图的不等式)，
$$
        D_{fi}(f,f)\le h\sqrt d,\qquad
        D_{fl}(f,f)\le V(l,f)\sqrt d.
$$
第三份仍用 $D_{il}(f,f)\le h V(l,f)$。因此 $2q_i|\partial_{q_i}P|\lesssim hc+h d^{1/4}$，即 (2)。零响应情形直接按分量分解。

## 入步时钟与实际积分

以下先只按单独主桥律证明。把 $u$ 也当作一次入步，用 $e$ 表在 $[u,v)$ 上开始的各次停留，$h_e,c_e,a_e$ 取当次初值。按[全程响应上界 (2)](duration.md#结论)，$\max c_e\to0$ 依概率。先证
$$
 \sum_e h_e=O_{\Pr}(1),\qquad
 \sup_{u\le s\le t\le v}
    \left[\sum_{e\in[s,t)} h_e/a_e-C_1 B(s,t)\right]_+
                                 \xrightarrow{\Pr}0 .                \tag{3}
$$
在最后一枚停留也先把完整停留读出，记其上 $c_l$ 的积分为 $X_e$。按[停留内的比较](duration.md#连停留内部也计入)，
$$
     0\le X_e\le C_2 h_e,\qquad
              \mathbb E[X_e\mid\mathcal H_e]\ge c_2 h_e,
$$
$\mathcal H_e$ 是入步当时的资料。第二项因当次再停至少剩余预算的一半有固定概率。确实概率为
$H_N(q') V_{q'}(I_e,f)/(H_N(q)V_q(I_e,f))$，$q'$ 只把活动点预算减半，方向配分与活动响应比都有正底。给定 $u$ 以前的资料，从停留内重新开始也一样。

先以 $\sum h_e$ 要超过常数 $M$ 或 $c_e$ 超过 $\epsilon_R\downarrow0$ 为截止，后者取足够慢。在这之前 $X_e$ 与其入步条件均值的差作鞅和，终值二次矩至多 $C M\epsilon_R$，极大值趋零。若累计 $h_e$ 要超过 $M$，则 $\int_u^v c_l\,dl$ 至少为 $c_2M-o_{\Pr}(1)$，最后一枚截断或另加的一枚都只损失 $O(\epsilon_R)$。因此由紧性可放开 $M$。再按相同截断给各项乘入步时已知的 $1/a_e\le1/\delta$，同样得所有连续子段的误差趋零。按 (2) 或[单步变差](../returnpath/interval.md#全段变差与下界)，在 $P$ 有界时每次停留上 $|a_l-a_e|\lesssim h_e$，故可将 $X_e/a_e$ 换为段内的 $B$ 积分，误差至多 $C_\delta\sum h_e^2=o_{\Pr}(1)$。对未计全的两端各损失至多 $C_\delta\max h_e$，得到 (3)。其中 $C_1$ 可取 $2/c_2$。

这两项都只看主桥。由[多条完整桥的边缘](../returnpath/interval.md#多条辅助桥)仍可在共表试验中使用。若只在成功部分有时钟紧性，以上论证先在固定时钟门槛上停住，最后在成功事件中放开。

## 每份倒根用同一入步表

现在固定 $k$。写
$$
        h_e^{(j)}=V_{q_e^{(j)}}(I_e,f),\qquad
        c_e^{(j)}=h_e^{(j)}/q_e^{(j)}(I_e).
$$
按 (3) 截在固定的 $\sum h_e$ 以内。由[上冲段上扣桥的多次传递](../returnpath/interval.md#多条辅助桥)及该文的单桥结论，对每个 $j\le k$ 有
$$
 \begin{gathered}
    \inf_{[u,v]}a^{(j)}\ \text{依概率有正底},\quad
                 \sup_{[u,v]}P^{(j)}=O_{\Pr}(1),\\
    q_e^{(j)}(I_e)=q_e(I_e)\quad\text{对所有 }e
                                   \quad\text{以趋一概率成立},\\
    \sum_e\left|h_e^{(j)}/a_e^{(j)}-h_e/a_e\right|
                                     \xrightarrow{\Pr}0.             \tag{4}
 \end{gathered}
$$
最后一行将相邻两层的关系除以上冲量再相加，先截在各层上冲量有正底处。特别 $\sum_e h_e^{(j)}$ 紧，$\max_e h_e^{(j)}\to0$。虽未要求同时控制所有 $c_e^{(j)}$ 的相对误差，仍有
$$
                         \sum_e h_e^{(j)} c_e^{(j)}=o_{\Pr}(1).
                                                                    \tag{5}
$$
确实所有 $c_e^{(j)}$ 由 $\sqrt{P_e^{(j)}}+\|f\|_\infty$ 的常数倍上控。先把 $h_e^{(j)}$ 换成 $a_e^{(j)} h_e/a_e$，代价由 (4) 趋零。此后 $h_e c_e^{(j)}=c_e h_e^{(j)}$，用原始 $\max c_e\to0$ 即得。

令 $d^{(j)}$ 为相应图上 $f$ 的未规范亏损。由[两图的全程单根式](../largefield/ratio.md#两图都有单根公式)，
$$
              \sup_{[u,v]}\big|(d^{(j)})^{1/4}
                              -\sqrt{a^{(j)}}\big|\to0
                                  \quad\text{依概率}.
$$
给定先读完的 $j$ 条桥后，主桥在那张余表上仍是普通桥，初图方差趋一、亏损趋零，故该式也适用于各层。给出最后才读的其余桥只引入渐近为一的边缘权。

在各层正底及上界截断内，每次停留中的 $a^{(j)}$ 与初值的比一致趋一，因其变差至多为 $C h_e^{(j)}$。用 (2) 对 $(a^{(j)})^{-1/2}$ 求导，及停留内 $\int c_l^{(j)}dl\lesssim h_e^{(j)}$、$\sup c_l^{(j)}\lesssim c_e^{(j)}$，得到
$$
   \operatorname{Var}_e S^{(j)}
      \le C_3 h_e^{(j)}/a_e^{(j)}
        +C_{\rm 截断}\, h_e^{(j)}
                    \big(c_e^{(j)}+o_{\Pr}(1)\big).
$$
各次停留共用同一个小量。第一项的 $C_3$ 不依赖正底或 $k$。对任意子段相加，起始处若只取到半次停留，可以多计一枚，其费用一致趋零。由 (4)、(5) 及 (3) 得 (1)，再放开全部截断即可。

因此在先取格距极限的共同聚点中，取可数个固定编号时，所有 $S^{(j)}$ 的段内振幅有同一有限上界。例如若在一批编号上 $S_u^{(j)}\to\infty$，则这些编号上 $a_t^{(j)}/a_u^{(j)}$ 在整段一致趋一。这里没有证明这一批编号必然存在，更未控制 $a_t$ 自己从零上升所需的积分 $B$。
