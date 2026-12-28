# 真实非中性图至活动近二次的整化

**原格研究推导，待复核。** C181 用 [C176](mask.md#同一个细层的参数) 的低速窗口及 [C175](norm.md#结论) 的带权表。记
$$
                Z=Z_t^0,\qquad Z_\parallel=\Pi Z,\qquad
                e=e_i,\quad |e|=a=d^{\gamma+o(1)}.
$$
对低速长弧内的任一时刻可用本时刻的 $a$，与弧中心的幅度只差固定倍。$\mathcal U$ 是[同一个全纯插入](../extended/insertion.md#结论)，使用指定的有限能带。$e$ 保留全部三次非磁坐标，含三次激发，不必先找其归一极限。

## 结论

对每个预定的有限复杂度 $L_*$、任意 $\varepsilon>0$，有
$$
 \boxed{\quad
   \sup_{L(\mathcal D)\le L_*}
     \left\|(1-\Pi)Z(\mathcal D)
             -(\mathcal U(Z_\parallel)e)(\mathcal D)\right\|
                          \le C_{\varepsilon,L_*}d^{2\gamma-\varepsilon}.
       \quad}                                                       \tag{1}
$$
可在右边的插入中把 $Z_\parallel$ 换为 $Z$，也可用[折回的插入](../extended/flow.md#不改原表的另一种时间读法) $\mathcal V$ 代替 $\mathcal U$。固定有界偏移处同样成立。与 [C171](ordinary.md#结论) 相比，(1) 在真实的中性表处取值，允许它与基点的距离比活动大很多。此页只对有界复杂度声明近二次精度。

## 多种标号半径同时取样

先作无标记图 $G_s$，每腿用原标号 $r_j$，位置 $z_j$，单腿时间 $s_j=s+\log r_j$，输入均有纯荷，总荷非零。取 $L_*$ 固定时的几何紧集，所需的定标词也一并列入。按 [C178 (1)](assemble.md#结论) 的证明，此时体积权用
$$
                  \psi(z)=\Lambda(z)-
                                 \tfrac13\sum_j L_{c r_j}(z-z_j).
$$
内端用 $\overline C_{q_j,s_j}$，其所在的坐标系内各局部截断仍用 $c$。所有局部小壳和外截断间留固定余量。C178 的证明逐项仍成立，真正用的是同一个原格位置的 $H_v$，局部读数改变其无量纲位置而已。

在 C178 (1) 两侧作用 [C180](frequency.md#结论) 的同一 $p(E)$，$\sum_n p_n=1$。左侧等于 $P G_t+O_\diamond$，因为由[实际表一次变化](../extended/identity.md#大图与各片的求和)及 $w=o(a^2)$，每个固定步的位移均为 $O_\diamond$。右侧在体积项中把三次输入改为 [C179 (1)](particular.md#一份可向两端延长的三次输入) 的 $u(s)$。其它带按 C180 末行消失。减去 C179 两个特解后的余项按 C180 前两行只给同层矩阵 $D_{q_j}(t+\log r_j)$。从而
$$
 \begin{aligned}
   P G_t={}&P[G_t\,\mathcal J_t(\psi;u(t))]
                 +A_t^u(G_t)+\sum_j P G_t[C^u_{q_j,t+\log r_j}]_j\\
          &+\sum_j P G_t[W_{q_j}(t+\log r_j)
                             D_{q_j}(t+\log r_j)]_j+O_\diamond .
 \end{aligned}                                                       \tag{2}
$$
第一行在固定取样步间只变 $O_\diamond$，理由如下。

## 第一行恰给一次插入中未定标的部分

把 [完整插入](../extended/insertion.md#先处理一张没有标记的图) 的各项保留在各自真实时刻，暂不解 $A_q^0$ 的有限方程，各处新源用 $u$。内端用[局部源](../extended/green.md#一步恒等式)及两向公式，符号为 $-R_q$，正是 C179 的 $C^u$。体积项中每次把新点的半径由 $e^t$ 改为 $\rho e^t$，依靠
$$
            \rho^{-3}W_3(t+\log\rho)u(t+\log\rho)=W_3(t)u(t)
$$
完全相同。外端第 $m$ 段用坐标 $B^{-m}z$，体积元的 $B^{3m}$ 正被同一公式消掉。因此 $A_t^u$ 把 $\Lambda$ 补成整空间积分，保留远端的真空扣除，正是[远端零链](../extended/insertion.md#远端)的实际读法。严格地说，两种截断先都取到足够大的固定倍 $\mathscr L$，余下的一整段由固定隙衰减，费用小于任意指定幂。在两截断都保留的区域，真空扣除的差不超过外腿均值乘支撑体积，按[正能量均值 (5)](../extended/insertion.md#体积项)为指数尾。故无须将两种无穷截断在有限原格先作绝对收敛解释。

在全部保留项，先把 $u$ 换为 $e$，再将实际图的取值时间冻结到 $t$。第一个改动只付 C179 (1) 的 $O_\diamond$ 乘插入行的绝对和上盖。第二个按[接触冻结 (6)–(7)](../extended/green.md#直接成为图表的全纯系数)及[全部插入的冻结](../extended/insertion.md#误差与解析性)的同一估计，至多付
$$
      C a\sum_{m\ge0}
              (1+m)^k B^{-\delta m}
                  e^{\eta' m}\sup_{|v|\le C(1+m)} w(t+v)
$$
加指数尾。这里求和只需取保留的长度，$\eta'>0$ 可任取充分小。低速窗口上为 $O_\diamond$。具体要把接触的全部高带链在每个时间作为一张图估计，不能将每一枚切口各自展开。固定 $L_*$ 时外点计数和近端开口的其它费用一致。换后的全纯行对表局部 Lipschitz，源为 $e$，又表在固定取样步的变化至多 $O(a^2)$，故取样不改第一行至所问精度。此证明也适用于各个单独的定标测试。

## 实际归一确定余下矩阵

记 $D_q^u(Z,e)$ 为完整插入在本层选定的 $A_q^0$ 矩阵，大小 $O(a)$。用它替换 (2) 末行中的 $D_q(s_j)$，所得即 $\mathcal U(Z)e$ 的本图读数加 $O_\diamond$。在某个固定偏移 $s_j$ 的定标试验上，先将该试验自身用 $s_j$ 作为单位，所有腿半径为一，对两端用 C180 中**同一**多项式，得到同一个 $D_q(s_j)$。对中心试验与这份试验，来源 $u$ 一直是 [C179 (1)](particular.md#一份可向两端延长的三次输入) 的同一份延长，故冻结后可用同一个 $D_q^u(Z,e)$。允许偏移取有界紧集，因为把 C180 的有限矩阵冻结到中心的误差在这些偏移下一致。

按 [实际定标 (4)](../extended/moving.md#每个时刻的同一组归一)，真实检验的逐荷补块施左逆为零。全纯插入在上述试验上的值施同一左逆也为零，由[定标修正](../extended/insertion.md#接触与定标修正)的定义。将各自的逐荷补块相减。设 $J_q=D_q(s_j)-D_q^u(Z,e)$。它与原格群对易，且 $|J_q|\le C a d^{-\varepsilon/20}$。各个 $J_q$ 的同荷部分代回实际非中性词时，另乘一个 $O(a)$，由 [C168 (3)](normal.md#结论)，故只付 $O_\diamond$。首磁层没有异荷块。对其余各层，设 $H_p$ 为实际的定标检验，$H_{p,\parallel}$ 为其逐荷对角部分，便有
$$
     \Pi_q\big(( (J_q^\perp)^{\mathsf T} H_{p,\parallel}
                              +H_{p,\parallel}J_q^\perp )_p\big)
                                                     =O_\diamond.
$$
因为 $H_{p,\parallel}$ 趋于基点的两端检验，该映射在原格对称等变的补块上一致可逆。于是 $J_q^\perp=O_\diamond$。将所有 $D_q$ 换成 $D_q^u$ 对 (2) 的非中性输出只付 $O_\diamond$。这一论证没有把 $H_{p,\parallel}$ 的收敛速度当成活动的幂。

## 对称投影及代数切分

对固定带权间距，[C175 (1)](norm.md#结论) 给 $Z-Z_\parallel=O(a)$，故
$$
        \mathcal U(Z)e=\mathcal U(Z_\parallel)e+O(a^2).
$$
后一项的输出全为非中性，已证 (1) 的无标记版本。每次有限代数切分按 [C171](ordinary.md#标号半径与标记) 同法，保留真实**中性**片及其逆，不换基点。含两处非中性片的贡献为 $O(a^2)$，其余各项只在一处放上述插入。展开切分中各片改到自己的标准位置后时间偏移有界，仍用同一份估计。对独立的图表，$\mathcal U(Z_\parallel)$ 的切分与乘积求导可在此取实际中性片读取，说明如下。先在未冻结的实际读数上用[原标记的代数微分](../extended/insertion.md#不展开原链的读法)，有限切分与分组完全相同，所有项用真实源 $u$。再按上面的统一估计冻结时间、换成 $e$，最后把系数中的 $Z$ 换成 $Z_\parallel$，两种读法的差只付 $O_\diamond$。因而不依赖独立表是否虚设代数关系。复杂度有界时切分数亦有共同上盖。

最后由 C179 (1)，$\mathfrak B_3(Z)e=O(a^2)$，且换成 $Z_\parallel$ 后同阶。对任意小固定 $\kappa>0$，有
$$
   \big\|(e^{-\sigma\mathfrak B_3(Z_\parallel)}-1)e\big\|
                          \le C a^2 |\sigma| e^{\kappa|\sigma|}.
$$
按[插入的指数时间权 (2)](../extended/insertion.md#结论) 也可改为 $\mathcal V$。以上证明允许固定有界的时间偏移，所用 $e$ 可保持中心值。
