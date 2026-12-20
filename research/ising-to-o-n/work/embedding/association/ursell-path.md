# 四点 Ursell 单调性的路径余量

本页讨论有限图上的零场铁磁 Ising，边强 $J_e\ge0$。写
$$
 G_{ij}=\langle\sigma_i\sigma_j\rangle,\qquad
 U(a,b,c,d)=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
              -G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc}.
$$
标号可以重合。固定边 $e=uv$，撇号均表示对 $J_e$ 的偏导。以下加强 [Camia、Jiang 与 Newman 论文勘误定理 1](https://arxiv.org/abs/2611.09151) 中四个标号的情形。用到该勘误引理 1 和式 (15) 的分量分解，在这里重推需要的系数并保留一个连通事件。

对任意两点 $r,s$，置
$$
      h(r,s)=\max_{\gamma:r\to s}
                  \prod_{f\in\gamma}\tanh^2 J_f ,
$$
其中取图中所有简单路径。不连通时取零，$h(r,r)=1$。

## 结果

令 $A=G_{ac}G_{bd}+G_{ad}G_{bc}$，
$D=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)=A+U(a,b,c,d)$。
则
$$
 \boxed{\quad
    -U'(a,b,c,d)\ \ge\
              \tfrac12\max\{h(a,b),h(c,d)\}\,A',
     \qquad
     D'\le\left(1-\tfrac12\max\{h(a,b),h(c,d)\}\right)A'.
     \quad}                                                         \tag{1}
$$
特别地，若 $c,d$ 是给定正强度的一条边，两不等式有不依赖图大小的严格因子。$D'$ 可以为负，这里只给上界。

## 删去一个分量

两份 Ising 电流都用边因子 $J_f^{n_f}/n_f!$，奇点表取模二。单份真空总重写为 $Z$。取两份独立电流，一份有源 $x,r$、另一份真空，不归一，除以 $Z^2$。写 $w_S^{xr}$ 为并图中 $x$ 的分量恰好是 $S$ 的质量。若 $x=r$，则两份都是真空，$S$ 仍是 $x$ 的分量。$\sum_S w_S^{xr}=G_{xr}$。用上标 $\bar S$ 表示只在补集诱导图中计算。只要任何一个标号被删，对应的符号矩或截断矩在带上标的表达式中均取零。特别地 $G_{xx}^{\bar S}=\mathbf1_{\{x\notin S\}}$。

引进零附近的实变量 $z$ 和
$$
              F(z)=-\log\langle e^{\mathrm i z\cdot\sigma}\rangle .
$$
由勘误引理 1 的双流公式，
$$
   \partial_{z_x}\partial_{z_r}F
          =\sum_S w_S^{xr}\exp\{2(F-F^{\bar S})\}.
$$
确实分子是两份独立自旋在 $x,r$ 处的半差的相关乘二。半差所在颜色的 $x$ 分量包含 $r$，且不带同向外场。将此分量按 Taylor 重数固定后，补集留下两份带场配分。在无场时所给的权也可由无场双流在 $S$ 内固定连通总重数后分配两份颜色得到。

将 $F$ 对边强微分，再对 $z_r$ 微分得
$$
 \partial_{z_r}\partial_{J_e}F
   =\sum_{(x,y)=(u,v),(v,u)}
       \sum_S w_S^{xr}
           (\partial_{z_y} F^{\bar S})\exp\{2(F-F^{\bar S})\}.
                                                                    \tag{2}
$$
为核对系数，$\partial_{J_e}F=G_{uv}-\partial_{z_u}\partial_{z_v}F+
(\partial_{z_u}F)(\partial_{z_v}F)$。将三阶导数的一半由 $(u,r)$ 的双流公式计算，另一半用 $(v,r)$，正好抵消乘积求导中相应的两项。这就是勘误式 (15) 在端点交换后相加的形式。

固定锚点 $r$，其余三标号记为 $s,p,q$。在 (2) 上对 $z_s$ 求导并在零处取值得
$$
               G'_{rs}=\sum_{(x,y),S} w_S^{xr}G^{\bar S}_{ys}.        \tag{3}
$$
改为对 $z_s,z_p,z_q$ 各求一次导数，写
$\Delta_S G_{pq}=G_{pq}-G_{pq}^{\bar S}$，则
$$
 \begin{aligned}
 -U'(r,s,p,q)=\sum_{(x,y),S}w_S^{xr}\big[
    &-U^{\bar S}(y,s,p,q)+2G^{\bar S}_{ys}\Delta_S G_{pq}\\
    &+2G^{\bar S}_{yp}\Delta_S G_{sq}
                     +2G^{\bar S}_{yq}\Delta_S G_{sp}\big].
 \end{aligned}                                                       \tag{4}
$$
三项差由 Griffiths 非负，补集的 $-U^{\bar S}$ 也非负，可用双流公式再微分两次得到。若标号相同，仍按编号分别求导。

## 两个带标号的分量

对 (3) 每个取向 $(x,y)$，抽第一份奇点为 $x,r$ 的电流与第二份奇点为 $y,s$ 的电流，权仍除以 $Z^2$。只保留两份并集中 $r$ 与 $s$ 不连通的情形。两取向相加，记此有限测度为 $\lambda_{rs}$，记带 $r,s$ 的分量为 $C_r,C_s$。则
$$
                 \lambda_{rs}(1)=G'_{rs}.
$$
实际上第一份电流迫 $x,r$ 连通，第二份迫 $y,s$ 连通。在不连通事件中，$C_r=S$ 内只有第一份带 $x,r$ 的源，第二份在这里无源。补集内两份的总权正是相应真空权平方乘 $G^{\bar S}_{ys}$。这就是 (3)。两标号互换后，交换取向和两份电流，故 $\lambda_{rs}$ 上的分量事件不依赖哪个点先作锚点。若 $r=s$，这个测度为零。

对每个锚点 $r$ 使用 (4)，保留其中 $G^{\bar S}_{ys}\Delta_S G_{pq}$ 这一项时，只要 $C_r$ 含 $p$ 或 $q$，差就恰等于 $G_{pq}$。把四个锚点的式子相加再除以四，得到
$$
 -U'(a,b,c,d)\ge
 \frac12\sum_{\{r,s\}} G_{pq}\,
   \lambda_{rs}\big(\mathbf1_{\{C_r\cap\{p,q\}\ne\varnothing\}}
           +\mathbf1_{\{C_s\cap\{p,q\}\ne\varnothing\}}\big).
                                                                    \tag{5}
$$
和遍历四个编号中的六对，$p,q$ 为补对。括号里只需保留
$\mathbf1_{\{(C_r\cup C_s)\cap\{p,q\}\ne\varnothing\}}$。

## 一条固定路径的代价

令 $V_*=C_r\cup C_s$。给定一个固定点集 $B$ 和相邻两点 $l,h$ 满足 $l\in B$。在 $\lambda_{rs}$ 中有
$$
             \lambda_{rs}(B\cup\{h\}\subseteq V_*)
                  \ge \tanh^2 J_{lh}\,\lambda_{rs}(B\subseteq V_*).
                                                                    \tag{6}
$$
在右侧事件内，若 $h\notin V_*$，该边在两份中都必为零。给该边在各份中分别加任意非负偶数枚副本，且不同时为零。奇点不变，新接进来的原分量与两个带标号的分量都不相交，所以 $r,s$ 仍不连通，$V_*$ 只会扩大。固定这条边，所有增加后的输出都能通过删去该边的全部副本恢复原输入。增加权比之和为 $\cosh^2 J_{lh}-1$。故左侧事件的质量至少为未含 $h$ 部分质量的这个倍数，即得 (6)。

从 $r$ 或 $s$ 沿一条固定路径出发，将已走过的点依次放入 $B$，由 (6) 得
$$
       \lambda_{rs}(V_*\cap\{p,q\}\ne\varnothing)
                \ge G'_{rs}
                       \max_{l\in\{r,s\},\,z\in\{p,q\}} h(l,z).
$$
在 (5) 中只保留 $ac,ad,bc,bd$ 四对，每一对都可用 $h(a,b)$ 和 $h(c,d)$ 中较大者。这就证明 (1)。

本估计按固定路径计费。若只知道 $G_{ab}$ 不小，连接两点的每一条固定路径权仍可能很小。这里未把路径权无条件换成普通两点函数的平方。
