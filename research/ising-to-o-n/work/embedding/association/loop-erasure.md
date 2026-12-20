# 和方向无穷双臂的消圈限制

在[无根双线](line-symmetry.md)的假设下取两份独立 $\mathcal Q_i$，沿用 $\mathbb P_i$。和方向的两条向外射线记为 $A,B$，起点是第零步，给定两套箭头后配对在各点独立均匀。取正整数 $m$，记
$$
     \mathcal E_m
        =\{\operatorname{LE}(A_{[m,\infty)})\cap B_{[m,\infty)}
                                    \ne\varnothing\}.
$$
$\operatorname{LE}$ 指顺序消圈。无限路径只在每点有限访问，所以可从起点起，每次取该点的最后一次离开，再移到下一点。这里交集按格点计。

## 结论

有
$$
                           \Pr_i(\mathcal E_m)\longrightarrow0 .
                                                                         \tag{1}
$$
令 $J_x(m)$ 为 $x$ 同时在两条未消圈的 $m$ 步后段上出现的指示，$\mathcal H_m$ 记录全部有向重数、编号、差方向配对及两条和方向射线的前 $m$ 步，不预先披露第 $m$ 步到达后所用的配对。有
$$
    \boxed{\quad
       \Pr_i(\mathcal E_m,\ J_x(m)=1\mid\mathcal H_m)
                     \ge \tfrac12\Pr_i(J_x(m)=1\mid\mathcal H_m) .
    \quad}                                                            \tag{2}
$$
因此
$$
      \mathbb E_i\sup_x \Pr_i(J_x(m)=1\mid\mathcal H_m)
                                    \longrightarrow0 .                \tag{3}
$$
这些结论对同一套合并配对成立。两臂没有预设的独立性。

## 切出一个含根的大有限圈

工作在平衡图测度 $\mathscr U$ 上，使用[两方向交换](line-symmetry.md#结论)。固定 $i$ 的一枚具体配对标记 $p$，要求其在和方向的无穷轨道 $L$ 上，并先要求差方向的无穷线经过另一个固定点 $j$。将 $p$ 处的配对切开，沿 $L$ 正方向和反方向各走 $m$ 步，保留这 $2m$ 步形成的中段。在平衡图的原有向箭头下，中段由 $d$ 至 $a$，前后端点分别是 $B_m,A_m$，令 $A$ 为正向那个臂。此前的无穷段 $V$ 从无穷远走到 $d$，此后的无穷段 $U$ 从 $a$ 走到无穷远。为明确端点处的通过位置，把中段的最后一枚箭头给 $U$ 提供入口，第一枚箭头给 $V$ 提供出口。两段与中段不重复使用箭头。

当 $\operatorname{LE}(U)$ 与 $V$ 相交，用 [Fomin 的换尾](https://arxiv.org/abs/math/0004083)。沿 $\operatorname{LE}(U)$ 取第一个交点 $x$，在 $U$ 上取 $x$ 的最后一次出现，在 $V$ 上也取最后一次出现，即最靠近 $d$ 的那次。交换这两处配对的后继，得到有限段 $U'$ 从 $a$ 至 $d$，以及双向无穷段 $V'$。若 $a=d=x$，允许 $U'$ 为零步。接上原中段后，$p$ 现在处于长度至少 $2m$ 的有限圈上。

这是单射。给定结果，先由 $p$ 沿两边各走 $m$ 步取回中段，于是 $U'$ 为这个有限圈的余段，$V'$ 为唯一的和方向无穷线。在 $U'$ 上顺序消圈到 $x$ 的前部与原来相同，因为 $V$ 在 $x$ 后的部分没有再过 $x$ 或此消圈前部的更早点。$V'$ 也不经过这些更早点，因为原 $V$ 没有经过，而 $U$ 在所选 $x$ 以后的部分不会再到达消圈前部。故在 $\operatorname{LE}(U')$ 上第一个触 $V'$ 的点仍为 $x$，两段上最后一次使用 $x$ 的切口也相同。再换回后继即复原。此论证允许两路径在 $x$ 多次通过。

该操作只在固定的编号位置做一次和方向配对置换。按位置分成可数项，每项保权，逆像唯一，差方向不动。因此在根 $i$ 的全部具体配对 $p$ 上求和，利用[无根化 (3)](line-symmetry.md#从一条线建立测度)，
$$
 \begin{aligned}
    &\mathbb E_i[(1+m_i)\mathbf1_{\{j\in D\}}\mathbf1_{\mathcal E_m}]\\
    &\qquad\le
       \mathscr U\!\left[
         \mathbf1_{\{j\in D\}}
          \#\{i\text{ 处属于长度至少 }2m
                              \text{ 的有限和方向圈的配对}\}\right] .
 \end{aligned}                                                        \tag{4}
$$
右侧被 $\mathscr U[\ell_j^\delta m_i]=\mathbb E_j[(1+m_j)m_i]<\infty$ 支配，且在每份图中计数最终为零。于是对每个 $j$，左端趋零。$D$ 几乎必非空，故在概率 $\mathbb P_i$ 下，先对固定有限多个 $j$ 用 (4)，再扩大所选的有限集即可证明 (1)。

## 在一个指定共同点交换两个未来

这一部分的选择沿用 [Lyons、Peres 与 Schramm 的消圈交点论证，第 4 节](https://arxiv.org/abs/math/0107055)。这里仅使用共同点的未来可交换，需从配对本身验证。

在 $J_x(m)=1$ 上，取两个后段分别首达 $x$ 的时刻，允许一段恰从 $x$ 开始。将这两处的出发配对对换。各段在首达时刻及以前的所有箭头保持，故所选位置在对换后可识别。两条射线的未来互换，所有其它轨道不变。这次在 $\mathbb P_i$ 的两臂都朝外时操作，入口来自各自的前一枚箭头。给定两套箭头及差方向配对后，和方向的逐点配对均匀，故是保测对合，而且保持 $\mathcal H_m$。

把第一条后段首达 $x$ 为止的消圈前缀写为 $w_0,\ldots,w_k=x$。对两个从相应切口继续的未来，各自把起点 $x$ 计入未来，记其所碰到的最小下标为 $a,b$。第一条完整后段的消圈必保留 $w_a$。因为按当前前缀继续消圈，后续不会擦到 $a$ 以前，且碰到 $w_a$ 时它留在路径中，即使反复碰到仍然如此。当 $b\le a$ 时，第一条消圈保留 $w_0,\ldots,w_a$，包含第二条未来经过的 $w_b$，故原样本满足 $\mathcal E_m$。当 $a\le b$ 时，对换两条未来后的样本满足 $\mathcal E_m$。这就证明了 (2)。

## 归一共访量的必要发散

在全部 $x$ 上同时取 (2) 的条件版本，便有
$$
             \sup_x\Pr_i(J_x(m)=1\mid\mathcal H_m)
                         \le 2\Pr_i(\mathcal E_m\mid\mathcal H_m),
$$
给出 (3)。更一般地，对任意 $\mathcal H_m$ 可测的非负权 $w_x$，令 $N_m=\sum_x w_x J_x(m)$，则
$$
                  \mathbb E_i[N_m\mathbf1_{\mathcal E_m}]
                                       \ge\tfrac12\mathbb E_iN_m .
$$
若 $0<\mathbb E_i N_m<\infty$，由 (1) 得
$$
           \frac{\mathbb E_i N_m^2}{(\mathbb E_iN_m)^2}
                       \ \ge\ \frac1{4\Pr_i(\mathcal E_m)}
                       \ \longrightarrow\ \infty .                   \tag{5}
$$
权重和位置均可随 $m$ 改变。

例如再设 $B_R=o(R)$，可用[共同首达 (1)](joint-arm.md)。对固定 $m$，取 $N_m$ 为 $i+Q_R$ 上的共访点数，忽略两臂的前 $m$ 步至多损失 $2m$ 个点，故
$$
            \mathbb E_iN_m\sim\kappa^2 B_R\qquad (R\to\infty).
$$
在 $m$ 随后增大时，(5) 迫使整个 $i+Q_R$ 上从起点即开始计数的共访点数 $N(Q_R)$ 满足
$$
         \boxed{\qquad
          \lim_{R\to\infty}\frac{\mathbb E_i N(Q_R)^2}{B_R^2}
                                               =\infty .
         \qquad}                                                     \tag{6}
$$
确实对每个固定 $m$，先用 $N(Q_R)\ge N_m$ 给出下极限，再放开 $m$。这与[两条独立普通单臂](difference-line.md#普通两条独立臂)的共访二阶矩上界形成区别。迄今未得到同一套合并配对的相反上界。
