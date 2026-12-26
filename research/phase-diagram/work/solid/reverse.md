# 同一参数的时间密度下尾与反向相对熵

研究推导，待复核。三维最近邻零场 XY。假设 $\beta_\chi<\beta_c$，取开温带内几乎每个 $\beta$。记 $P$ 为真空角时间律，$Q_x,Q_{xy}$ 为[单臂及点对](arm.md#结论)的时间律，分别有相对于 $P$ 的密度
$$
                   L_x,\qquad K_{xy}=G_u(x,y)/G_\beta(x-y).
$$
[原来的两端分解](../xy/factor.md#结论)给出正矩。这里将[跨温度的负矩](bubble.md#结论)推到这些同一参数的密度本身。

## 结论

可以给 $P$ 耦合任意高保留率的独立删键子图 $H$，记 $I$ 为其唯一无穷分支。存在 $\eta>0$ 使
$$
 \boxed{\qquad
      \sup_x\mathbb E[\mathbf1_{\{x\in I\}}L_x^{-\eta}]
           +\sup_{x,y}\mathbb E[\mathbf1_{\{x,y\in I\}}K_{xy}^{-\eta}]
                                                    <\infty .
         \qquad}                                                    \tag{1}
$$
不要求端点属于 $I$ 时，对于 $Z=L_x$ 或 $K_{xy}$，有
$$
       \boxed{\qquad P\{-\log Z>z\}\le C_\beta(1+z)^{-3},
                 \qquad z\ge0 .\qquad}                             \tag{2}
$$
对于单臂和每对固定不同点，三次幂都最优。因此没有不带指标的负矩。单臂及点对的**完整半径表**和真空之间，双向相对熵都有限且关于端点一致。另有
$$
    \lim_{|x-y|\to\infty}
          \|\log K_{xy}-\log L_x-\log L_y\|_{L^q(P)}=0
                                                   \qquad (1\le q<3).
                                                                    \tag{3}
$$
特别地，
$$
 \begin{aligned}
       D(P\Vert Q_{xy})&\longrightarrow 2D(P\Vert Q_0),\\
       D(Q_{xy}\Vert P)&\longrightarrow 2D(Q_0\Vert P),
 \end{aligned}                                                      \tag{4}
$$
其中 $Q_0$ 表根在原点的单臂律。

## 在大盒中寻找单臂密度有下界的点

[旧稿的单臂结论](../xy/equivalent.md#结论)给 $L_i>0$、$\mathbb E L_i=1$ 及
$$
                              G_u(i,j)L_j\le L_i                   \tag{5}
$$
几乎必然同时对所有点对成立。令 $U_i=\min(1,L_i)$，$a=\mathbb E_P U_i>0$。$U_i$ 及 $L_i-U_i$ 都逐坐标不减，可通过有限窗密度逼近。因此由时间表正关联和[单臂间的协方差 (2)](../xy/factor.md#结论)，
$$
         0\le\operatorname{Cov}_P(U_i,U_j)
                   \le \operatorname{Cov}_P(L_i,L_j)
                   \le C_\beta (1+|i-j|_\infty)^{-1}.
$$
故在 $V=x+Q_R$ 上，除去概率至多 $C_\beta/R$ 的事件，$U$ 的空间均值至少为 $a/2$。

取 $r\in(\beta_\chi,\beta)$，用[跨温度负矩 (1)](bubble.md#结论)的耦合，以 $t=\beta$，选删率充分小。它可取得任意小，负阶 $m>0$ 随之选取。还可要求
$$
             \Pr\{|V\setminus I|>a|V|/8\}\le C_\beta/R.             \tag{6}
$$
说明定量界。用[坏键簇的填满区域](island.md#无穷分支和壳和)，未在任何填满区域中的点属于 $I$。可使单点在这些区域中的概率小于 $a/16$。先只统计被大小至多 $C_0\log R$ 的簇包住的点，指标只读距离 $O(\log R)$ 内的独立删键，故经验均值的方差至多 $C (\log R)^3/R^3$。更大的簇用大小指数尾对 $V$ 中各位置取并，选 $C_0$ 足够大即可。

因此除去概率至多 $C_\beta/R$ 的事件，
$$
               |\{y\in V:y\in I,\ L_y\ge a/4\}|
                                         \ge a|V|/8 .              \tag{7}
$$
这一步只用两种边缘估计，不要求两个随机场独立。

## 先界单端，再拼两端

在 (7) 取 $R=\lfloor e^{z/4}\rfloor$，$z$ 足够大。若 $x\in I$ 且 $L_x<e^{-z}$，则每个 (7) 所计的 $y$ 都有 $G_u(x,y)\le (4/a)e^{-z}$，由 (5) 即得。又 $G_r(x-y)\ge c R^{-3/2}$。故 $\log(G_r/G_u)>z/2$。对每个确定的 $y$，由[跨温度负矩](bubble.md#结论)，该事件与 $\{x,y\in I\}$ 的交概率至多 $C e^{-mz/2}$。对 $y\in V$ 平均再用 (7)，得到
$$
             \Pr\{x\in I,\ L_x<e^{-z}\}
                          \le C e^{-mz/2}+C R^{-1}.
                                                                    \tag{8}
$$
若不保留 $x\in I$，用[跨温度对数尾 (2)](bubble.md#结论)替代负矩，得到 (2) 的单端情形。此处按点计数的平均避免了付整个盒的体积。

令 $D=2+|x-y|_\infty$。由[两端分解 (1)](../xy/factor.md#结论)，可取固定 $0<c<1$ 使
$$
               \mathbb E_P|K_{xy}-L_xL_y|\le C_\beta D^{-c}.
$$
若 $z\ge 4\log D$ 且 $z$ 足够大，则 $K_{xy}<e^{-z}$ 蕴含 $G_u(x,y)/G_r(x-y)<e^{-z/2}$，这里仅用 $G_\beta\le1$ 及 $G_r\ge c_r D^{-3/2}$。用跨温度两种尾界即可。

若 $z<4\log D$，令 $w=\min(z,(c/2)\log D)$，有 $w\ge c z/8$。事件 $K_{xy}<e^{-z}$ 蕴含
$$
        L_x<\sqrt2 e^{-w/2},\quad\text{或}\quad L_y<\sqrt2 e^{-w/2},
           \quad\text{或}\quad |K_{xy}-L_xL_y|\ge e^{-w}.
$$
最后事件概率至多 $C D^{-c/2}\le C e^{-cz/8}$。前两项单独用 (8) 或不带指标的单端界。合并就得到 (2) 和带指标的指数尾，积分给出 (1)。

## 尾幂及对数分解

点对情形的三次幂下界与[固定点对的端点代价](bubble.md#六个彼此分开的起步)相同。对单端，在 $x$ 全部六条邻边时间至少为 $v$ 时，
$$
                       L_x\le C\sum_{i\sim x}e^{-v/2}L_i .          \tag{9}
$$
事实上给定包含这六条边的有限时间窗，对 $x$ 用割边式再送点对另一端到无穷，最后扩大时间窗即可。在时间至少为 $v\ge1$ 的边上，[热核割边式 (5)](../xy/envelope.md#热核的单边和割边)证明中的系数 $n u^{2n-1}$，$n\ge1$，至多 $C e^{-v/2}$。最后一步用[单端密度的有限窗极限](../xy/equivalent.md#有穷窗密度)。该时间事件概率至少为 $c_\beta v^{-3}$，同时要求六个 $L_i\le e^{v/8}$ 至多损失 $6e^{-v/8}$。取 $v=4z$ 即得单端下界。

由 (2) 及全部一致正矩，$\log K_{xy}$ 与 $\log L_x$ 的绝对值有一致的每个小于三的正阶矩。且 $K_{xy}-L_xL_y$ 在概率中趋零，$L_xL_y$ 的小值概率一致趋零。故对数之差也在概率中趋零，一致可积性给出 (3)。取均值得 (4) 第一式。第二式用 $K_{xy}$ 的分布趋于两份独立 $L_0$ 之积和正高矩的一致可积性，独立乘积 $\mathbb E[Z_1Z_2\log(Z_1Z_2)]=2\mathbb E[Z_1\log Z_1]$ 当两份同律且均值一。完整半径路径使用给定时间后的共同条件核即可。
