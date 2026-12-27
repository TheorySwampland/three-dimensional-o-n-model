# 每个穿带簇的局部体积下尾

**原格推导，待复核。** 三维最近邻自由 XY，逆温 $\beta_\chi$。先在有限原格自由图中计算，带内完整，带外只许删弱。沿预定一轴写 $Y_i=r_i\tau_i$，$r_i\ge0$，$\tau_i=\pm1$，另一坐标为 $X_i$。给出角后，各同号边独立以 $1-e^{-2J_{ij}r_ir_j}$ 开放。置
$$
       a_s^2=E_\infty[s_0\cdot s_{se_1}],\qquad v_s=s^3a_s,
       \qquad V(C)=\sum_{i\in C}r_i .
$$
这里 $s_i$ 为原自旋，$s$ 单独使用时是正整数。用[全部尺度单位](../operator/field.md#全尺度单位)和[全尺度柱曲率](history.md)的上游推导，不假设磁场全列收敛。

## 结论

$Q_R$ 是半径 $R$ 的最大范数格盒，$D=Q_{2R}\setminus Q_{R-1}$。$\mathcal C_D$ 是只看 $D$ 内边的开簇中同时碰到内外两沿者。在 $D$ 外可给全部振幅及两端都在外部的两色开闭，但不给号，记为 $\mathcal E_D$。有固定 $c,C>0$，一致于 $1\le s\le R$，
$$
  \boxed{\qquad
  \Pr\left(\exists A\in\mathcal C_D:\,
                    V(A)<c\,\frac R s\, v_s
              \,\middle|\,\mathcal E_D\right)
              \le C e^{-c R/s} .
         \qquad}                                                   \tag{1}
$$
例如设 $s$ 为 $R/n$ 下取整，$1\le n\le R$。有 $a_s/a_R\gtrsim n^\alpha$，$\alpha>1/2$，故每个团都至少有 $c n^{-2+\alpha}v_R$ 的质量，例外 $C e^{-cn}$。此处不要求 $n$ 超过格距的任何对数幂。

## 一次接收的费用

先说明[局部体积下尾](../erasure/thin.md)中可以把 $L(t)$ 取一。具体所需的是在 $Q_{bt}(z)$ 外读全部振幅及外外两色开闭后，对于外点 $x$ 所在的**全图** $Y$ 簇 $C_x$，
$$
       \Pr\{C_x\cap Q_t(z)\ne\varnothing\}
                       \le C E M,\qquad E M^2\le C,\qquad
       M=\frac{V(C_x\cap Q_{10t}(z))}{v_t}.                       \tag{2}
$$
常数 $b$ 充分大且固定。可以再给外部 $X$ 全部真值，已读的 $X$ 开闭不再影响内部。按[有偏取样下的保护](../erasure/contact.md#有偏取样下的保护)和[接收团高矩](../erasure/mass.md#接收团的磁化)，只需检验强轴余图的换端与硬壁下的磁矩。后者由[任意角的报告矩](../entropy/taper.md)中通场标签的证明，硬壁一臂 $\lesssim a_t$、零场二点单行和 $\lesssim t^3a_t^2$ 即可。

对普通删弱原格，$Q_{4t}$ 内完整，$x\notin Q_{3t}$。有
$$
          m_{Q_t}(x)\lesssim v_t^{-1}\sum_{i\in Q_{3t}}G(x,i).
$$
确实，在 $\partial Q_{2t}$ 上取有限个半径 $l=\lfloor t/100\rfloor$ 的盒覆盖，给 $Q_t$ 施有限非负场。各小盒三倍上磁化皆 $\lesssim a_t$，由[硬端与内软场 (6)](projection.md#用有限场改善单臂)取 $n=j\asymp t$，用 [Ap19 的推论](../aperture/drift.md)所得有界柱曲率及 $M(1/v_j)\lesssim a_j$，把局部壁钉到正轴即可。每条实际接场路都穿过某小盒，按[全尺度单根 (1)](../twoleg/complete.md#结论)用 $L_0=10$，再用 $X_l/l^3\asymp a_t^2$ 和固定倍率比较。求和后把场送到硬端。小 $t$ 时硬钉后外邻点只得有界正场，逐路撤场再补回原图即够。

故可在[强轴外图换端](../erasure/entrance.md)中直接用上式替换其 (2)，将其证明后半的 $\Lambda$ 全换为一。该证明的稀疏性只用[强轴路访问](../report/orthant.md)及小接线幂 $\gamma>1/2$。有孔壳取原来的 (2) 及坏中心串联，两步都不使用正规变化。好窗由上述普通图换端付费，使用 $v_r/v_l\lesssim(r/l)^3$ 得该文 (4)。迭代和吸收仅余同一体积比。这样取得该文 (1) 的常数版，完成 (2) 的说明。

## 在已有活跃团中选根

先证明对每个 $\varepsilon>0$，存在 $z_\varepsilon>0$ 和 $R_\varepsilon$，使
$$
   \Pr\left(\exists A\in\mathcal C_D:\ V(A)\le z_\varepsilon v_R
                     \,\middle|\,\mathcal E_D\right)
                   \le\varepsilon\qquad(R\ge R_\varepsilon).
                                                                    \tag{3}
$$
按[截断穿越 (1)](../risk/truncated.md#只给带外振幅与开边)，先读至半径 $\lfloor5R/4\rfloor$ 的内侧小带的振幅与内部开闭。在其中从内沿到本次外沿的分量数条件期望至多常数。确实可先给小带外的无号记录，在该小带内用固定比例的柱曲率界，再遗忘多给的记录。每分量选内沿的首点 $x$。每个 $A\in\mathcal C_D$ 至少包含一枚这样的根，选择时不必看后续。

给一枚选好的根，取 $n$ 为大固定整数，$R$ 随后充分大。置
$$
      t=\lfloor R/n\rfloor,\qquad d=\lceil n^{1/3}\rceil,
                          \qquad h=\log(2+n).
$$
重复[局部体积下尾的一次试验](../erasure/thin.md#一次试验)，以同心径向代替以根为心的半径。给出 $D$ 在 $\lfloor5R/4\rfloor\le u\le3R/2$ 这一半径以内的振幅与内部开闭，读至 $w=u+10dt$，$A'=D\cap Q_w$，以 $K$ 表只用 $A'$ 内边时的根簇。记
$$
 P=\Pr\{K\cap\partial Q_w\ne\varnothing\},\qquad
 Q=\Pr\{V(K)\ge n^{-1}v_t\}
$$
为给定已读历史及 $\mathcal E_D$ 的概率。则
$$
              P\le C h^2\left(n^{-1}+\sqrt{Q+d^{-\gamma}}\right),
                              \qquad\gamma>1/2.                    \tag{4}
$$

说明选根和截断的影响。取上述一次试验中的格网 $z\in t\mathbb Z^3$ 和 $O(h)$ 层中心，层宽固定大倍数的 $t$，全部位于 $u+3dt$ 至 $w-3dt$ 之间。用 $J_z=Q_t(z)$，$U_z=Q_{bt}(z)$。在 $A'\setminus U_z$ 内检验根簇是否触及 $U_z$ 外邻，以 $P_z$ 表此事件。记该删去缓冲后的根簇在本层及相邻两层所遇目标数为 $H^{-z}$，
$$
                       W_z=\frac{\mathbf1_{P_z}}{1+H^{-z}}.
$$
由于根在各层内侧，穿到 $\partial Q_w$ 必经过各层，每层至多 $C n^2$ 个目标。于是原计数仍给
$$
   \mathbf1_{\{K\cap\partial Q_w\ne\varnothing\}}
       \le 6\sum_z W_z\mathbf1_{\{K\cap J_z\ne\varnothing\}},
             \qquad \sum_z W_z\le C h^2 .
$$
具体说，第一式选命中数至少为相邻两层之和四分之一的中间层，否则逐次走向至少大一倍的邻层会超过该层容量。第二式在每层按根簇连通探索的首次遇到 $U_z$ 外邻顺序计数，之前的已扫部分仍在删 $U_z$ 后的根簇中，故第 $j$ 项至多 $C/j$。

每个 $W_z$ 只用 $U_z$ 外记录。已读的历史、首点选择和 $\mathcal E_D$ 也只用这些外记录，故可乘 $W_z$ 用 (2)，得到
$$
      P\le C E\sum_z W_z M_z,\qquad
            E\sum_z W_z M_z^2\le C h^2 .
$$
这里 $M_z$ 使用全图根簇。若 $M_z>n^{-1}$ 而 $V(K)<n^{-1}v_t$，必有一条从 $Q_{10t}(z)$ 到 $\partial Q_{dt}(z)$ 避开 $K$ 的开路。确实从 $C_x\setminus K$ 在该窗的一点循全图路径往根走，在离开 $A'$ 前不能接上 $K$。给出 $K$ 的全部顶点、振幅及内部开闭，$W_z$ 已定。
按[消去已揭簇后的 (2)](../risk/truncated.md#只给带外振幅与开边)和[两色外表](../risk/bands.md#对新增资料平均)，再给 $Q_{dt}(z)$ 外的无号记录，所求避开路的概率至多 $C d^{-\gamma}$。因在该盒中，$K$ 与余点之间的 $Y$ 边只要求闭合，$X$ 号未指定，余下记录只要求外端合并。于是
$$
       E\sum_z W_z\mathbf1_{\{M_z>n^{-1}\}}
                           \le C h^2(Q+d^{-\gamma}).
$$
小项直接求和，大项用 Cauchy 给 (4)。

在 $u$ 的所给范围内至少可顺次作 $c n^{2/3}$ 次试验。若 $P\ge1/2$，(4) 给 $Q\ge c h^{-4}$。故每步穿到新沿而未达体积的条件概率至多 $1-c h^{-4}$。在最后的 $D$ 中，若选中根所属的穿带簇体积低于 $n^{-1}v_t$，每次都必须穿到新沿而未达体积。用 $v_t\gtrsim n^{-3}v_R$，再对首段所选根的条件期望计数，得
$$
 \Pr\left(\exists A\in\mathcal C_D:\ V(A)\le c n^{-4}v_R
                     \,\middle|\,\mathcal E_D\right)
                    \le C\exp(-c n^{2/3} h^{-4}).
$$
先定大 $n$，再对足够大 $R$ 用此式即得 (3)。这里没有在未判别的内沿对全部格点取并。

## 沿粗格路径累计

先取 $s\ge R_\varepsilon$，$N=R/s$ 大于固定常数。按边长 $s$ 的半开格胞铺格，中心代表为 $z\in s\mathbb Z^3$ 使每座胞含于 $Q_s(z)$。若
$$
                 D_z=Q_{2s}(z)\setminus Q_{s-1}(z)
$$
完整在 $D$ 内，称 $z$ 坏，当且仅当 $D_z$ 内有穿带团的本带体积至多 $z_\varepsilon v_s$。任意 $k$ 个两两距离大于 $4s$ 的此类位置同时坏的条件概率至多 $\varepsilon^k$。逐个用 (3) 给出其带外的无号记录，既涵盖其它事件也涵盖最初的 $\mathcal E_D$。

将任一穿带开路在 $4R/3$ 至 $5R/3$ 间取一段横过这段的路，端点取整。按所经格胞逐步记中心，删掉回圈得不重复的相邻格胞路径，长 $m\ge cN$。每个保留的中心 $z$ 都在原路旁，原路所属的 $D$ 内簇包含一枚 $D_z$ 内穿越，因原路须从 $Q_s(z)$ 内走到 $Q_{2s}(z)$ 外。对任一确定的此类格胞路径，若至少半数中心坏，必可选 $c_0m$ 个坏中心两两距离大于 $4s$，$c_0>0$ 绝对。这一步可直接按各坐标模五分色。

路径总数对每个 $m$ 至多 $C N^3 C_0^m$。对路径和坏中心子集取并，先定 $\varepsilon$ 使 $2 C_0\varepsilon^{c_0}<1/2$，有例外至多 $C e^{-cN}$。其余样本的每条路径都可在好中心中选至少 $c_0m$ 个，沿这些互不交的小带累计体积就得 (1)。对 $N$ 有界用常数。若 $s<R_\varepsilon$，取 $s'=R_\varepsilon$，调常数用 $s'$ 的结论，$R<R_\varepsilon$ 直接用常数。极限自由态版本可先乘任意有界带外无号柱测试再送自由穷竭。

特别，[真实小盒的预测 (1)](../erasure/actual.md#结论)和[双端协方差 (1)](../kelvin/paired-end.md#原格试验)中对活跃团的那一步可以用 $c n^{-2+\alpha}v_R$ 及例外 $Ce^{-cn}$。活跃团跨过从 $R$ 至 $4R$ 的一段，取其内的二倍带即可。于是原误差中的体积换算因子由每端 $n^4$ 改为 $n^{2-\alpha}$，适用 $1\le n\le R$，另一端可以独立选择。其余偶记录的条件平均不在此更动。上面的条件版没有给任意混号外角。
