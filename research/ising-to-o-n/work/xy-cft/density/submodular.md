# 固定方向接线的次模代价

**有限图推导及条件原格应用，待复核。** 在[同一方向的接线](direction.md)中可把交比因子全部去掉，允许小盒互相交叠。关键是铁磁 Ising 在逐点绝对值受限的实场中，两点协方差在场全取正上限时最小。最后给出两种颜色共用的一份非负代价表。

## 绝对值受限的实场

在任意有限铁磁 Ising 图中写 $J_{ij}\ge0$，自旋 $\sigma_i=\pm1$，外场 $h$ 为实数向量。对 $|h_i|\le H_i$ 有
$$
    \boxed{\quad
       \operatorname{Cov}_{h}(\sigma_i,\sigma_j)
          \ge \operatorname{Cov}_{H}(\sigma_i,\sigma_j) .
              \quad}                                               \tag{1}
$$
这与用零场给协方差上界的方向相反。

先说明用到的未中心化比较。任意符号词 $\sigma_A$ 满足
$|E_h\sigma_A|\le E_H\sigma_A$。可以先对绝对值相同的场 $h,|h|$ 比较，再用 Griffiths 把非负场升高。第一步取独立两图 $\sigma,\tau$，分别给 $|h|,h$，写 $s_i=(\sigma_i+\tau_i)/2$、$t_i=(\sigma_i-\tau_i)/2$。双图作用为
$$
       2\sum_{ij}J_{ij}(s_is_j+t_it_j)+
           \sum_i\big((|h_i|+h_i)s_i+(|h_i|-h_i)t_i\big).
$$
$\sigma_A\pm\tau_A$ 及作用的指数均有非负系数展开，独立公平先验下 $s_i,t_i$ 的任意混合单项式积分非负。因此 $E_{|h|}\sigma_A\pm E_h\tau_A\ge0$。

证明 (1)。现在用两份同场 $h$ 的独立自旋，令 $S$ 为它们不同号的点集。以 $Z_B(2J,2h)$ 表诱导图 $B$ 的配分，先验归一。双份作用在跨界边上抵消，给定 $S$ 后第一份在 $S$ 内是零场 $2J$，在 $S^c$ 是场 $2h$ 的 $2J$ 图，两者独立。因此
$$
 \begin{aligned}
   \Pr_h(S)&\ \propto\ Z_S(2J,0) Z_{S^c}(2J,2h),\\
   \operatorname{Cov}_h(\sigma_i,\sigma_j)
      &=2 E_h\left[\mathbf1_{\{i,j\in S\}}
                     \langle\sigma_i\sigma_j\rangle_{S,2J,0}\right].
 \end{aligned}
$$
中括号随 $S$ 增大而不减。场 $H$ 时 $S$ 的律满足 FKG 格条件。事实上把未选点看成孤立点，对诱导子图的非负边和非负场，配分的对数随各参数递增且不同参数的混合二阶导数非负。两份诱导图的点集先取交得到恰好公共的边和场，先取并还可多一些边，于是有格条件。取补和两权相乘均保留它。

从 $H$ 到 $h$ 的改权正比于
$Z_{S^c}(2J,2h)/Z_{S^c}(2J,2H)$，此比随 $S$ 增大而不减。确实在 $S^c$ 加一个点时，先付 $\cosh(2h_i)/\cosh(2H_i)\le1$，再逐条加接出边，按前面的未中心化比较，该比的对数导数非正。故 (1) 由 FKG 得证。对 $i=j$ 同样成立。

## 一组点全取正

固定 $h,H$ 如上。取 $U$ 上的符号全部为正，记
$$
         K(U)=\frac{\Pr_h(+_U)}{\Pr_H(+_U)},
             \qquad c(U)=-\log K(U).
$$
则 $c(\varnothing)=0$，$c$ 非负、递增且次模。等价地，
$$
      \boxed{\quad
          K(U\cup V)K(U\cap V)\ge K(U)K(V),\qquad
          K(U\cup V)\ge K(U)K(V).
                      \quad}                                       \tag{2}
$$
对 $w\ge0$ 置
$$
   f(w)=\log E_h e^{w\cdot\sigma}
                    -\log E_H e^{w\cdot\sigma}.
$$
各一阶导数非正，由 $h+w\le H+w$ 和 Ising 场的单调性。所有混合二阶导数非负，由 $|h+w|\le H+w$ 及 (1)。故 $U\mapsto f(t\mathbf1_U)$ 递减且超模，只须对两个非公共部分各自的正方向积分混合导数。送 $t\to\infty$，两图的 $t|U|$ 抵消，得到 $\log K(U)$。这还允许对相加的非负软场取代价，各次追加的代价随已有软场递减。

回到自由零场 XY，固定 $d=X^2$ 和实际远端真角 $F$。给任一色 $Z$ 和一个方向 $a_Z\in\{+,-\}$，令
$$
         K_Z(U)=
         \frac{P_d^Z(\sigma_U^Z\equiv a_Z\mid\sigma_F^Z)}
              {P_d^Z(\sigma_U^Z\equiv a_Z\mid\sigma_F^Z\equiv a_Z)} .
$$
若方向为负，先翻转本色全部号。删掉已给的 $F$，余图的场即满足 $|h|\le H$，所以 (2) 可逐份振幅使用。还可在 $F$ 和 $U$ 以外先作任意本色同号合并。按[不指定方向的实际号](ratio.md#给定-d-的实际号)，
$$
                M_Z(U,F)\ge K_Z(U)/2 .
$$
因为 $F$ 号与要求方向相同时相反公号的概率不大于指定公号的概率。

不能将 (2) 换成两批各自同号、却不选方向的版本。取三对互不相连的强边 $f_+u_1,f_-v_1,u_2v_2$，边强均为 $J$，远端为 $f_+,f_-$，实际号相反。令 $U=\{u_1,u_2\}$、$V=\{v_1,v_2\}$。分开计算时 $M(U,F)=M(V,F)=1$，因为 $u_2,v_2$ 各自公平。两批同时要求各自同号时，实际号下的概率随 $J\to\infty$ 趋于零，远端同号时趋于 $1/2$。两批合成一根亦如此。这个例子是任意有限 Ising 耦合的反例。

## 两种颜色一起选

固定一组不碰 $F$ 的点集 $U_i$，指标集 $I$ 有限。对 $B\subset I$ 写
$$
      U_B=\bigcup_{i\in B} U_i,\qquad c_Z(B)=-\log K_Z(U_B).
$$
$c_Z$ 在指标集上仍递增、次模。这里 $U_{B\cap B'}\subset U_B\cap U_{B'}$，故即使 $U_i$ 交叠也成立。记
$$
 \begin{aligned}
       L&=\min_{B\subset I}\{c_X(B)+c_Y(I\setminus B)\},\\
       \mathcal P_Z&=\{\lambda\in[0,\infty)^I:
                  \textstyle\sum_{i\in B}\lambda_i\le c_Z(B)
                                   \text{ 对全部 } B\subset I\}.
 \end{aligned}
$$
有
$$
     \boxed{\qquad
       L=\max_{\lambda\in\mathcal P_X\cap\mathcal P_Y}
                                 \sum_i\lambda_i .
                \qquad}                                          \tag{3}
$$
给出有限维证明。右边的线性规划对偶是用非负系数 $u_B,v_B$ 最小化
$\sum_B(u_B c_X(B)+v_B c_Y(B))$，要求 $s_i+t_i\ge1$，其中
$s_i=\sum_{B\ni i}u_B$、$t_i=\sum_{B\ni i}v_B$。对 $s$ 不增排序，令 $B_j$ 为前 $j$ 项，将第 $j$ 个位置的权定为
$c_X(B_j)-c_X(B_{j-1})$。所得 $w$ 非负且在 $\mathcal P_X$ 中，因为对任意子集按同序累加时，已有前缀更小只会增大边际代价。于是
$$
        \sum_B u_B c_X(B)
           \ge w\cdot s
           = \int_0^\infty c_X(\{i:s_i>t\})\,dt .
$$
对 $v$ 同理。只取两边积分在 $[0,1]$ 内的部分，第二个积分变量换成 $1-t$。除有限个阈值外，此时两组指标覆盖 $I$，所以每一份和都至少为 $L$。反向用任一分割的两组各取系数一即可。有限线性规划对偶给出 (3)。

## 对真角外表的代价

三维临界原格上使用[全尺度曲率](../cofinal/bound.md)。取 $m$ 个格盒 $U_i=Q_{256s_i}(x_i)$ 均不碰 $F$，所有待变键各自包含在某一 $Q_{s_i}(x_i)$ 内。两张图 $Q,Q'$ 只在这些键上有差别。取 $0\le g\le1$ 只读 $F$ 及私有通道，$L$ 在 $Q$ 上算。则
$$
       \boxed{\qquad
         E_Q[g e^{-L}]\le e^{C m} Q'(g) .
               \qquad}                                             \tag{4}
$$
确实 $e^{-L}$ 是全部分割的 $K_X(U_B)K_Y(U_{I\setminus B})$ 的最大值。对每份分割改用两枚 $M$ 后按[两种颜色的覆盖 (4)](extend.md#一张贴有两种颜色的覆盖)恢复全部键，分割数至多 $2^m$，即得 (4)。允许事后任选两个方向，只多四种。由 (2)，(4) 左侧的权还逐份上盖
$\prod_i \max(K_X(U_i),K_Y(U_i))$。相比[互离盒的比较 (3)](direction.md#同时改图)，此处无需交比的矩，不损失事件幂，也不要求盒互离。

例如在 $\log(dQ_F/dQ'_F)\ge n$ 时，除去 $Q$ 质量至多 $4e^{Cm-n/2}$ 的部分，每对方向均有一份 (3) 的 $\lambda$，总和至少 $n/2$。若 $B$ 中全部盒在某点集 $W$ 内，$W$ 与 $F$ 不交，则
$$
                 \sum_{i\in B}\lambda_i\le
                    \min_Z[-\log K_Z(W)] .
$$
这同时约束了各位置和各个较大尺度。该约束仍只用一枚确定方向。允许各子盒独立选择相反方向时，(2) 的同场正向增量不再适用，尚未控制 (3) 的大值概率。
