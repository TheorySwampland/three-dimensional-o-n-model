# 格距次幂精度下的整壳磁屏蔽

**条件推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$ 及 [W](../normalization.md)、[H](../../os/vector/twist.md)。取 $q=2\Delta$，$\tau=3-D_2$，$d>D_2$ 满足[逐档稀释 (1)](thin.md#尺度选择)。令 $P,Q$ 为 $Q_R$ 内及 $Q_{4R}$ 外的全部真角。记 $a_R^2$ 为全格普通复二点轴值，$\chi_R=\sum_{x\in Q_R}G(0,x)\asymp R^3a_R^2$。本页都读实际报告，精度随格距缓慢增长。

## 结论

给定任意固定 $\delta>0$，存在常数 $A,c,\nu>0$。取整数 $r\ge1$，$N=R/r$，要求
$$
                   \log N\ge A\sqrt{\log(2+R)} .
$$
有一份**确定计划**，在 $Q_{7R/2}\setminus Q_{3R/2}$ 取至多 $C N^d$ 座边长在 $[r N^c,R N^{-c}]$ 的格盒。各用其均匀概率窗 $f_i$ 和系数 $\lambda_i>0$ 读[两位线性磁报告](buffer.md#条件与结论)。其全表 $\mathcal L$ 满足
$$
 \boxed{\qquad
      a_R^2\sum_i\lambda_i^2\le C N^{d-q+\delta},
        \qquad I(P:Q\mid\mathcal L)\le C N^{-\nu}.
       \qquad}                                                     \tag{1}
$$
另可取某个确定的 $\frac52R\le b_R^*\le3R$，在 $Q_{b_R^*}\setminus Q_{2R}$ 的**每一点**读等精度磁报告
$$
  \mathcal G_i=\sqrt u\,s_i+\xi_i,\qquad
  u=N^{3-q+\delta}/\chi_R,
$$
其中 $\xi_i$ 为独立标准二维高斯，则
$$
                 \boxed{\quad I(P:Q\mid\mathcal G)\le C N^{-\nu}.\quad}      \tag{2}
$$
两种计划可分别选取。譬如取 $r=\lfloor R\exp(-2A\sqrt{\log R})\rfloor$，(2) 的磁化率单位精度至多 $\exp(C\sqrt{\log R})$，屏蔽误差至多 $\exp(-c'\sqrt{\log R})$。尚非先取格距极限再增加固定精度的结论。

## 适用于整盒中心的禁区

沿用[从格盒开始的稀释 (7)](block.md#从格盒开始的稀释)中的 $a=1-d/3,x_j,h_j,\sigma,\epsilon$，预先将 $\epsilon$ 取得充分小以便最后使用 (1)。每个第 $j\ge1$ 档的真壁在两侧各禁止 $3rN^{x_j-\sigma}$ 的邻域，合并后与 $Q_{3R}\setminus Q_{2R}$ 相交，得到禁区 $E$。按各档的宽度和间隔，
$$
                               |E|\le C R^3 N^{-\sigma}.
$$
因 $x_1>\sigma$，每个允许点周围半径 $r$ 内的中心满足所需壁距。下文有
$$
                 \Gamma_s=s^3 b_s,\qquad
                b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle .
$$
固定足够小的 $\lambda>0$ 和更小的 $\eta>0$，特别要求
$$
     \lambda D_2<\sigma/4,\qquad
       4\eta<\min(\sigma/2,\lambda\tau,d-D_2).
$$
两尺度间用[正规变化](../pole/harmonic.md)估计，即 $\Gamma_t/\Gamma_s=(t/s)^{\tau+o(1)}$ 当 $t/s\to\infty$，下列 $N$ 的幂不引入单独的 $R^{o(1)}$。

## 每道带内的三个时间事件

取 $\beta>0$ 足够小，$L=\lfloor R N^{-\beta}\rfloor$，要求 $\beta<\min(\eta/64,\lambda/4,1-x_f)$。将 $Q_{3R}\setminus Q_{2R}$ 依次分成 $m\asymp N^\beta$ 道相邻的壳，每道宽 $12L$ 到 $13L$，余下的格点层可均分。每道内取中间宽 $4L$ 的壳 $A$。对这道壳的内外两张分隔表的任一对邻点，用 $\mu$ 表未归一普通桥。由内外表到中段均有 $\gtrsim L$ 的间隔。除去未归一质量至多 $C\exp(-c\log^2 N)$ 的部分，有
$$
    T_A\ge\Gamma_R N^{-\eta},\qquad
    T_E\le\Gamma_R N^{-2\eta},\qquad
    \max_{v\in Q_{4R}}T_{v+Q_{2r}}\le N^\eta\Gamma_r .               \tag{3}
$$
这里 $T$ 均指实际时间。取 $A$ 作壳时，下限中常数 $A$ 改记为 $A_0$。

第一项照[一次穿越 (2)](mesh.md#一次穿越)，令 $n=\lceil N^{\eta/4}\rceil$，$s=\lfloor R/n\rfloor$，以 $O(n^3)$ 座半径 $s$ 的盒覆盖中段的中三分之一带。任一路命中至少 $c n N^{-\beta}$ 盒。保护区仍在 $A$ 内，故该式右边只多 $C N^\beta$ 因子。增大 $A_0$ 使 $C N^\beta\mathscr L(s)\le n^{1/8}$。取 $k=\lceil\log N\rceil$，同样在 $t_*=n^{-1/2}/\Gamma_s$ 以下迭代 $c'\log n$ 次，给
$$
                    \int e^{-t_*T_A}d\mu\le C e^{-c\log^2 N}.
$$
因 $t_*\Gamma_R\le C n^{5/2}\le N^\eta$，有第一项。第三项用[随阶数的上占据 (3)](../amplitude/relative.md#随阶数的费用)，取 $k=\lceil\log N\rceil$，每个位置的例外质量不超过 $(C k)^{Ck}N^{-\eta k}$。$O(R^3)$ 个位置由增大 $A_0$ 支付。

第二项用[禁区的分离步骤计算](band.md#禁止靠近格网壁)，把那里的分离长度取为 $s_0=\lfloor R N^{-\lambda}\rfloor$，$k=\lceil\log N\rceil$。若某座半径 $2s_0$ 的盒有至少 $\Gamma_R N^{-2\eta}/(100k^2)$ 步，由 $\Gamma_{s_0}/\Gamma_R=N^{-\lambda\tau+o(1)}$ 和变阶矩也只付 $C e^{-c\log^2 N}$。其余过多禁区时间的事件上能标出至少 $(\Gamma_R N^{-2\eta}/C)^k/k!$ 组互离起步。每组质量至多 $(C k)^{Ck} b_{s_0}^k$，正是[变阶证明](../amplitude/relative.md#随阶数的费用)割开后用最近距离的估计，所有标记至两端、彼此之间、两端之间距离均至少 $s_0$。故其总质量至多
$$
 (Ck)^{Ck}\left[\frac{|E| b_{s_0}N^{2\eta}}{\Gamma_R}\right]^k
                  \le(Ck)^{Ck}N^{(-\sigma+\lambda D_2+2\eta+o(1))k}.
$$
因 $R\ge N$ 且所选指数有严格余量，步数与时间间的一步取整无影响。这就证明 (3)。

## 选真盒后替换

由 (3)，余路的 $A\setminus E$ 访问点至少占据 $N^{\tau-3\eta}$ 座边长 $r$ 的半开网格小格。确实每个小格至多给 $N^\eta\Gamma_r$ 时间，$\Gamma_R/\Gamma_r=N^{\tau+o(1)}$。每 $g^3$ 格组成一块，$g=\lceil N^a\rceil$，各块独立选一枚均匀小格的中心，取整到格点。若两中心距离小于 $rg/10$，删去它们；再只保留半径 $r$ 盒碰 $A\setminus E$ 且中心壁距满足要求的那些中心。由预留的三倍禁区，一枚曾在 $A\setminus E$ 被路访问的小格的中心总满足后者要求。所有初始中心和所用最大档盒都在本带的两张分隔表之间，且距本带两沿至少 $2L$。

如[禁区取点](band.md#在每条带选定一批真角)，按大块坐标模三选保留最多已访小格的一组。每块以至少 $c$ 乘已访小格所占比例的概率选中且未被冲突规则删去，这些试验独立，故漏掉所有的概率至多
$$
                       \exp(-cN^{d-D_2-3\eta}) .
$$
所选半径 $r$ 的真盒只要含一枚路上点，真实避开指标即为零。两张表总计 $O(R^4)$ 对格点，按[实际避开到分隔表](screen.md#真角高斯与混合表)及 (3)，增大 $A_0$ 后可固定一份真盒表 $\mathcal A_j$ 使
$$
                I(P_j:Q_j\mid\mathcal A_j)\le N^{-10}
$$
于第 $j$ 道带，$P_j,Q_j$ 是本带两沿向内、向外各自的全部自旋。所有带共选至多 $C N^d$ 座初始盒，依原大块边长或间距即可。

每带用[真盒稀释 (7)](block.md#从格盒开始的稀释)得磁报告 $\mathcal B_j$。任意前面各带内的私有报告 $V$ 均可作为历史。因此
$$
 \begin{aligned}
     I(P:Q\mid V)
        &\le I(P:\mathcal A_j\mid V)+N^{-10}\\
        &\le I(P:\mathcal B_j\mid V)+C N^{-\zeta}+N^{-10}.
 \end{aligned}                                                      \tag{4}
$$
第一步应先将 $V$ 加在 $P_j$ 一侧再用链式法则；这里没有让这些报告跨过第 $j$ 道带。以 $V=\mathcal B_{<j}$ 代入，对 $j$ 在最后三分之一道带中均匀平均，首项的平均至多 $C/m$，由 $I(P:U)\le C$。因此给出到相应位置以前的磁报告就有 (1) 的互信息界，先按计划平均。

对第 $k$ 档的窗，$\lambda_i^2 a_R^2\le N^{-q+q x_k+O(\epsilon)+o(1)}$，每个初始中心进入该档的概率至多 $N^{-\kappa x_k}$。由 $\kappa>q$ 及 $\epsilon$ 充分小，系数平方和的期望满足 (1)。同时对两项用 Markov，即得确定计划。放小 $c$ 时各档窗宽也如所述。

## 从同一张逐点高斯表私有生成

在第 $j$ 道带内给出 (2) 的逐点高斯表 $\mathcal G_j$。下文把 (4) 右端的 $\mathcal B_j$ 换为 $\mathcal G_j$，统一于前面任意历史 $V$。独立抽一份与 $\mathcal B_j$ 相同分布的计划。若该计划没有通过[局部计数及间距](thin.md#计划中的局部计数)检验，对原磁表的信息直接付 $I(P:U)\le C$，乘计划的负幂小概率即可。其余计划在同一档的各窗支撑两两不交。确实每个成功进入第 $k$ 档的中心距同档其它中心至少 $r N^{x_k+\gamma}$，其中第零档按原间距，且 $\epsilon h_k<\gamma$ 可事先保证。

把各点的高斯报告拆成 $J$ 份各有 $u/J$ 精度的独立报告，$J$ 是档数。可另加 $J-1$ 份纯噪声后作将首列转为均匀单位列的正交变换。对每枚 $k$ 档窗用相应的一份，取线性平均并乘回系数，得到条件独立的
$$
        \widetilde U_i=U_i+\xi_i',\qquad
         U_i=\lambda_i\sum_z f_i(z)s_z,\qquad
       \operatorname{Var}((\xi_i')^1)
          = J\lambda_i^2\sum_z f_i(z)^2/u
          \le C J\frac{\lambda_i^2}{u l_k^3}.
$$
两坐标同方差且独立。由 $l_k\asymp rN^{x_k+\epsilon h_k}$，
$$
    \frac{\lambda_i^2}{u l_k^3}
      \le N^{-(3-q)x_k-(3-q/2)\epsilon h_k-\delta+o(1)}
      \le N^{-\delta/2}.
$$
这一步只用两尺度的普通单位。现在以 $1+y_i\cdot[\widetilde U_i]$ 私有抽两枚位。若 $|U_i|\le1/8$，对高斯噪声积分后的密度与目标相差至多 $C\exp(-cN^{\delta/2})$，因为截断以内是仿射函数。$|U_i|>1/8$ 的原场概率也为伸缩指数小量，由[逐腿有界矩](buffer.md#真壁下的逐腿估计)及 $\omega_k=N^{-\Delta\epsilon h_k/2}$。故对计划给定的整个输出，其与任意外历史、终端的联合律均与目标的联合律相差至多 $C\exp(-cN^\theta)$ 的变差，某个 $\theta>0$。这里只需按原真场耦合后对至多 $C N^d$ 份读数取并。

条件互信息的误差也小于任意负幂。确实在共同的 $(P,V)$ 及共同计划上作上述耦合，两份离散表的条件熵差至多为耦合失败概率的二元熵加该概率乘 $C N^d$，对只给 $V$ 时同理。用数据处理及坏计划的原信息上界，于是 (4) 的右端可换为
$$
                      I(P:\mathcal G_j\mid V)+C N^{-\nu'}
$$
对某个 $\nu'>0$。取 $V=\mathcal G_{<j}$。由同一前缀平均，最后三分之一的某道带以前的整张逐点高斯表满足 (2)，必要时减小 $\nu$。划分各带时将共用的整层格点分给一侧，形成相邻的半开立方壳。所有用于私有生成的窗都离带沿至少 $L$，前面的报告支撑只到本带内沿为止，故外径可确定取成这里的 $b_R^*$。

关键是先在各带替换对终端的信息，再选前缀。把一份已知能屏蔽的线性磁窗表直接加密，未必保留原来的条件互信息上界。
