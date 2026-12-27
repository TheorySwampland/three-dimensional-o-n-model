# 用两条通场腿的跃迁率读取直达路的局部变温

研究推导，待复核。沿用[重接的两种拓扑](contact.md)。下面先给任意有限图正场的恒等式，再取三维有序分支上的极限。局部变温的右端只须对**同号通场腿**求所选位置的导数。直达路一侧只用未求导的核及由它生成的一条普通桥。若把这种同号场腿的相对响应沿桥平均，退序问题就只剩一项有符号的积分。

## 有限半径表

有限无自环铁磁图，$N\ge3$，$s_i$ 的长度为 $\sqrt{2q_i}$，各 $q_i>0$，作用
$$
          \sum_{ik} J_{ik}s_i\cdot s_k+\sum_i h_i T_i .
$$
第一项每无向边一次，$h_i>0$，$T_i,Y_i,Z_i$ 为自旋在三根正交轴的分量。各点先验为该半径的均匀概率测度，$\langle\cdot\rangle_q$ 是 Gibbs 均值。令
$$
      H(q)=\text{配分}(q)\prod_i q_i^{N/2-1},\qquad
      \zeta_i=T_i+\mathrm iY_i,\qquad
      M_i=\langle T_i\rangle_q,\quad K_{ij}=\langle Z_iZ_j\rangle_q,
      \quad B_{ij}=\langle\zeta_i\zeta_j\rangle_q.
$$
$M_i,B_{ij}$ 的每枚标签均须通到场腿，$K$ 的两腿互接。取定互不相同的 $x,y,v$，直达路为 $x$ 至 $y$，只在 $v$ 求 $\partial_v=\partial_{q_v}$，保持 $h,J$ 不变。固定右端 $y$，简记
$$
        b_i=B_{iy},\quad m=M_y,\quad u_i=K_{iy}/b_i,
        \qquad f_i=\partial_v\log b_i,\quad f_* =\partial_v\log m .
$$
此处 $m$ 随半径表变动。所有比值在正半径上有定义。置
$$
        r_{ik}=J_{ik}\frac{b_k}{b_i},\qquad
        r_{i*}=h_i\frac{m}{b_i}.
$$

## 一条桥的公式

取[绝对时间桥](../contraction/partition.md#连续降边和整条桥的跳跃)的一条实色规范，半径平方用 $2q$，每次访问扣去的时间也取该文的一半。具体地从 $x$ 至 $i$ 对全部步列求和，允许零步。步数记为 $|\gamma|$，每个位置包括最后一个位置都有正时间 $t_j$，逐次取 Lebesgue 测度。以 $T(\gamma)$ 表示按点合计的耗时，$Q=q-T(\gamma)$。未归一的路径测度为
$$
       d\Pi_{xi}^q(\gamma)=\mathbf1_{Q>0}\,
                \frac{H(Q)}{H(q)}\prod_{e\text{ 按步}}J_e\,\prod_{j=0}^{|\gamma|}dt_j.
$$
这里 $H$ 是带场的，$\Pi_{xi}^q$ 总质量为 $K_{xi}$，也可见下文的反演。

定义当前表上的量
$$
 \begin{aligned}
       W_i={}&\sum_k J_{ik} b_k(f_k-f_i)(u_k-u_i)
                      + h_i m(f_i-f_*)u_i-\mathbf1_{i=y} f_i .
 \end{aligned}
$$
则有
$$
   \boxed{\qquad
       \partial_v\log\frac{K_{xy}}{B_{xy}}
              =\frac1{K_{xy}(q)}\sum_i
                       \int W_i\big(q-T(\gamma)\big)\,d\Pi_{xi}^q(\gamma).
             \qquad}                                               \tag{1}
$$
只在 $x,y$ 可达时用对数。第一项用两个差的积，包括全部近邻，无需选用确定路径。$f$ 在所选点 $v$ 包含 $1/q_v$ 的显式部分。下文给出将可能的极点合并掉的版本。各 $W_i$ 作为整体有界，常数允许依赖正场、有限图和初始半径上界。

## 从端点的热方程得到反演

按[逐点径向分部](../thermal/radial.md#逐点恒等式)，因这里 $q_i$ 是半径平方的一半，任意 $i$ 有
$$
 \begin{aligned}
      \partial_i(H K_{iy})&=\sum_k J_{ik}H K_{ky}+\mathbf1_{i=y}H,\\
      \partial_i(H b_i)&=\sum_k J_{ik}H b_k+h_i Hm .
 \end{aligned}
$$
第二式即使 $i=y$ 也没有接触项，因为同号两腿的双线性收缩是零。相除相减得
$$
            \partial_i u_i=\sum_k r_{ik}(u_k-u_i)
                         -r_{i*}u_i+\mathbf1_{i=y}/b_i .             \tag{2}
$$
这只改当前端点的半径。向 $v$ 再微分后，用 $H b_i$ 作乘子，令 $D_i=H b_i\partial_v u_i$，得到
$$
             \partial_i D_i-\sum_k J_{ik}D_k=H W_i .
$$
等价的无对数写法为
$$
         W_i=\sum_k J_{ik}(\partial_v b_k)(u_k-u_i)
                  -h_i(\partial_v m)u_i-(\partial_v b_i)\partial_i u_i .
                                                                    \tag{3}
$$
最后一个 $\partial_i u_i$ 直接代入 (2)，并不需要求直达核对任意内点的响应。

核对边界。$M_i/q_i$ 与 $B_{iy}/(q_i q_y)$ 在闭半径盒上光滑且严格正。事实上按单点球面矩展开，通场外腿须在本点配到足够多的其它半边，故可除去上述幂，余级数在有界盒绝对收敛并可逐阶微分。两条同点通场腿也各须一条其它半边。保留仅用本点场腿的项给正下界。相同理由给 $K_{iy}/(q_i q_y)$ 在 $i\ne y$ 时光滑，$K_{yy}/q_y$ 也光滑。因此 $u_i$ 在 $i\ne y$ 时光滑，$q_y u_y$ 光滑。因 $v\ne y$，有 $\partial_v m=O(q_y)$、$\partial_v b_i=O(q_y)$，且 $\partial_v b_y=O(q_y^2)$。由 (3) 各项有界。所有 $D_i$ 在闭盒有界并且在 $q_i=0$ 处为零。

将微分方程沿当前 $i$ 的半径从零积分到 $q_i$，再沿右端各邻居递归。步数至少 $n$ 的余项至多为常数乘
$$
        \left(\max_i\sum_k J_{ik}\right)^n
                        (\textstyle\sum_i q_i)^n/n!
$$
因为所有已用时间总和不超过 $\sum_i q_i$。余项趋于零。这同样适用于 $H K_{iy}$ 的方程，证明桥的总质量。用于 $D_x$ 并除以 $H K_{xy}$ 就是 (1)。

## 经过减时的两种概率解释

从 $x$ 出发，在当前位置 $i$ 以单位速度扣 $q_i$，按 (2) 的当前率 $r_{ik}$ 跳到 $k$，按 $r_{i*}$ 结束。以 $X_s,Q_s$ 记当前位置和剩余表，以 $\tau$ 表示结束时间。此过程给出两条通场腿中先沿 $x$ 腿跑的律，另一枚 $y$ 腿留在余图中。精确地，
$$
   \mathbb E_x\int_0^\tau F(X_s,Q_s)\,ds
      = \frac1{B_{xy}(q)}\sum_i\int b_i(Q)F(i,Q)\,d\Pi_{xi}^q .
                                                                    \tag{4}
$$
确实保持在 $i$ 直至时间 $s$ 的概率是 $H b_i(q-s e_i)/[H b_i(q)]$，用上面第二个微分方程。逐次乘入跳率，配分及 $b$ 全部望远相消，即得 (4)。不发生用尽预算后还需跳步的情形，因为 $H b_i$ 在该面为零。对结束率积分后总质量一也可由 $H b_i$ 的同一反演证明，故无爆炸遗失。取 $F=\mathbf1_{i=y}/b_y$ 得 $u_x$，取 $F=W_i/b_i$ 得 $\partial_v u_x$。后一积分的绝对可积性由 (3) 保证。

再另放一枚通场腿，从 $i$ 开始。令
$$
       A_i=\langle\zeta_i Z_x Z_y\rangle_q,
        \qquad C_i=\langle\zeta_i\zeta_x\zeta_y\rangle_q .
$$
若把当前率换成 $J_{ik}C_k/C_i,h_i B_{xy}/C_i$，则
$$
                \boxed{\quad
                      A_i/C_i=\mathbb E_i u_x(Q_\tau).
                             \quad}                                 \tag{5}
$$
这是[原点多放一腿](tag.md)在整条减时路径上的形式。确实 $\zeta\cdot Z=\zeta\cdot\zeta=0$，故两个分子的径向方程均无额外接触，结束项分别为 $h_i H K_{xy}$ 和 $h_i H B_{xy}$。两式用同样的时间反演相除即得。此处 $i=x,y$ 也允许，$u_x$ 仍用原来固定的 $x,y$。

## 真模型的单侧问题

三维偶周期立方体取 $J=1,q_i=\beta/2,h_i=h/\sqrt\beta$，先体极限，再撤场。取 $v=0,x=-y=R\mathbf e_1$，以 $D_R(\beta)$ 表示 (1) 右端按此次序的极限。则有序紧区间上
$$
             \boxed{\quad
                \pi R^3 D_R(\beta)=
                       \partial_\beta\log\rho+O(R^{-\sigma}).
                            \quad}                                  \tag{6}
$$
确实求 $\partial_v$ 时不变动 $J,h_i$，在齐次点它给普通副本半度差的 $2/\beta$ 倍，另有插入 $h T_0$ 的项除以 $\beta$，其中 $T_0$ 用单位半径读。先按固定 $R$ 撤场后该项为零。代入[直达路的原点占用 (1)](contact.md#两份带标签的概率)即得。

因而退序迫使在分支内固定 $u$、有限右端 $b$ 下
$$
      \lim_{z\uparrow b}\lim_{R\to\infty}
                    \int_u^z \pi R^3 (D_R(\beta))_-\,d\beta=+\infty .
$$
这里只对**整个**桥积分求体极限，未将 $q_i$ 的负次幂、止步率或任何单项单独传入撤场。值得尝试利用同号腿的结构控制 (1) 里的 $f_k-f_i$，把末点和止步的两项一起处理。(5) 在初始点求导给出[带新腿的已知正差](tag.md#结论)，但该步的分子分母同时受减时影响，尚无将其传回未减时 (6) 的下界。
