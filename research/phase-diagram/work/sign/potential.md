# 再次喷洒后的根簇容量递推和二点增益

**研究推导，待复核。** 沿用[原符号图](matching.md)的 $K,X_R,M_j,L_j$ 及二进方块容量 $c_D$。$N\ge2$ 固定，三维最近邻，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。用平移不变参考态抽表及实际原开闭。记 $C_x^a$ 为[时刻 $a$ 的点簇](stiffness.md)。对 $j\ge1$ 令 $D_j(x)=x+[-2^{j-1},2^{j-1})^3$，只取格点，$D_j=D_j(0)$。写
$$
           \psi_a(k)=\mathbb E\sqrt{c_{D_k}(C_0^a)},\qquad
           S_k=1+\sum_{j=1}^k L_j^{-1},\qquad
           T_k=\{ j\in[1,k]: X_{2^j}\ge(6/5)X_{2^{j-1}}\}.
$$

## 结论

所有固定有限 $N$ 都有
$$
                   \boxed{\quad \psi_0(k)\ge c S_k .\quad}          \tag{1}
$$
若 $N=2,3$，存在固定整数 $d>0$，使 $0\le a<a+s\le1$ 时
$$
 \boxed{\quad
   \begin{aligned}
       \psi_{a+s}(k)&\ge c s
          \sum_{j\in T_{k-1},\ j>d} L_j^{-3/4}\psi_a(j-d),\\
       \psi_s(k)&\ge c\exp\left(c\sqrt{s S_k}\right),\\
       \mathbb E|C_0^{a+s}\cap Q_{2^k}|&\ge
                          c s^2 X_{2^k}\,\psi_a(\lfloor k/8\rfloor)^2
                            \qquad (k\ge16).
   \end{aligned}\quad}                                             \tag{2}
$$
可在第二行把 $S_k$ 换成 $1+\sum_{j\in T_k} L_j^{-3/4}$。特别在 XY 的每个无磁化发散点，$S_k\ge c k$，包括 $\beta_\chi$ 本身。故对每个固定 $s>0$，喷洒图的盒内根簇体积均值与原二点和之比至少按 $c_s\exp(c_s\sqrt{k})$ 增长。给同一份记录取 $\beta+s$ 的自由冻结 FK 也有此下界，因它支配喷洒图。这里只数落在盒中的点，不限制开路留在盒中。根容量在各尺度的增长尚未给出无穷簇。

## 一个点簇在各个尺度上的容量

容量随点集不减。若同一份 $F$ 限制到 $D_k$ 中任意较小的边长 $2^j$ 方块 $U$，则
$$
               c_U(F)\le C\min(M_j,c_{D_k}(F)).
$$
确实小块本身至多 $M_j$。把最优质量作为大块中的质量，按[平移分块的比较](broad.md#合并同一容量的测度)，至多常数倍能量，该步不需该文的附加假设。由于 $M_j$ 增长满足[几何下界](growth.md#由方块人数求容量)，对每个 $j\le k$ 任取一个这样的小块 $U_j$，
$$
                \sum_{j\le k}\frac{c_{U_j}(F)}{\sqrt{M_j}}
                       \le C\sqrt{c_{D_k}(F)}.                     \tag{3}
$$
在 $M_j$ 与 $c_{D_k}(F)$ 相当处拆开两段几何和即可。例如可先把 $M_j$ 换成与它相当、相邻比在 $[2,8]$ 的 $H_j=\max_{i\le j} 2^{j-i}M_i$。

对边长 $2^j$ 的任一块 $U$，取 $f=\mathbf1_U/\sqrt{2^{3j}X_{2^j}}$。令 $B_F(f)$、$V_U$ 是[按簇的质量及能量](matching.md#同时限制穿越簇的容量)，$F$ 遍历原开簇。则
$$
         c\le \mathbb E\sum_F B_F(f)^2=K(f,f)\le C,
                     \qquad \mathbb E V_U\le C L_j/M_j .
$$
第一个下界只须对中间半块读 $X_{2^{j-2}}$，它与 $X_{2^j}$ 相比有统一正下界。由该文的剔除证明，贡献来自 $c_U(F)<b M_j/L_j$ 的平方和期望至多 $C b$。再由[总平方和尾 (4)](matching.md#按开簇读二次型)，可以在总平方和至多一个固定常数时仍保留至少 $c/2$ 的期望。此时每个 $B_F(f)$ 有常数上界，故高容量簇的 $B_F(f)$ 之和的期望至少为正的常数。因此
$$
      \frac1{|U|}\sum_{x\in U}\mathbb E c_U(C_x^0)
              \ge \frac{c M_j}{L_j}\,
                       \frac{\sqrt{2^{3j}X_{2^j}}}{2^{3j}}
                =c\sqrt{M_j}/L_j .
$$
用 $U\subset D_{j+2}(x)$ 及平移不变性，得到 $\mathbb E c_{D_{j+2}}(C_0^0)\ge c\sqrt{M_j}/L_j$。在 (3) 取同心块并用相邻层 $M$ 可比，最后两层及常数项用根本身补足，即得 (1)。

## 只按已达的一侧给定

以下 $N=2,3$。设给出 $A=C_0^a$，在 $A$ 的有限部分和另一有限目标集 $B$ 上分别取非负非零表 $f,g$。有
$$
          \Pr(C_0^{a+s}\cap B\ne\varnothing\mid A)
                       \ge c s\frac{K(f,g)}{\sqrt{K(f,f)K(g,g)}}.    \tag{4}
$$
若 $A$ 已碰 $B$ 则显然。否则在大偶周期上，于时刻 $t\in[a,a+s]$ 条件到 $C_0^t$，早期可达集的要求只限制已达到的一侧和它的割边。余图仍为[单次喷洒的揭示公式 (5)](../resample/spray.md#从外向内揭示)，现有割外点的振幅均值下界也仍成立，见[带早期可达集的单点下界](stiffness.md#两端现有的开图给出余域比较)。因此在 (4) 的给定下使用[磁窗微分式 (1)–(2)](../resample/spray.md#一个依赖实际记录律的微分界)，$g$ 放在目标侧，$f$ 放在现有已达侧，未达概率的负导数至少为未达概率乘这个商的固定倍数。商至多一，积分得到 (4)。全格及后选的有限支撑按[早期可达集的条件核](cascade.md#后选目标和条件核)传极限。

## 随机分支数的探针

在一个边长 $2^l$ 的目标块 $U$ 内递归取探针。与[固定分支数](cascade.md#用小容量集合不易击中的探针)不同，这里每个留下的第 $h$ 层块各自独立地按 $H_{h-1}/H_h$ 留下每个子块，八个子块的试验也独立。$H$ 取 (3) 后的表。记所得叶集为 $P$。对每个 $F\subset U$，
$$
           \boxed{\qquad
                 \Pr(P\cap F\ne\varnothing)\le C c_U(F)/M_l .
                  \qquad}                                         \tag{5}
$$
给出证明。取按树的深度优先次序排列的第一枚命中叶，在确有命中时记其分布为 $\nu$。设 $p=H_0/H_l$，$Z=\sum_{x\in F}\nu(x)\mathbf1_{x\in P}/p$，则 $\mathbb E Z=1$。若第一枚命中为 $x$，任一排序其后的 $y$ 从与 $x$ 的最小共同祖块往下的分支未被限制。故 $\mathbf1_{y\in P}/p$ 的条件均值为 $H_l/H_{h(x,y)}$，$h(x,y)$ 为该祖块的层号；对 $y=x$ 取零层仍成立。因此
$$
       1\ge \frac{\Pr(P\cap F\ne\varnothing)}2
                     \sum_{x,y}\nu(x)\nu(y)H_l/H_{h(x,y)} .
$$
每对点在二进能量中按 $h(x,y)$ 起的各层计入，代价和至多 $C/H_{h(x,y)}$，证明 (5)。

令 $\zeta=(2^{3l}p)^{-1}\mathbf1_P$，$Z_0=\sum\zeta$，$U_l'=\sum_{h=0}^l X_{2^h}/X_{2^l}$。有
$$
      \mathbb E Z_0=1,\quad
      \mathbb E Z_0^2\le C U_l',\quad
      \mathbb E\mathcal E_U(\zeta)\le C L_l/M_l .
$$
事实上 $x,y$ 同时留下的概率为 $p^2 H_l/H_{h(x,y)}$。对第 $u$ 层各块内质量平方求和，期望至多 $C\sum_{h\le u}2^{-3(l-h)}M_l/M_h$。取 $u=l$ 得第二式，乘 $M_u^{-1}$ 再对 $u$ 求和得第三式。由 Cauchy，$U_l'\le C\sqrt{L_l}$。在 $M_l\mathcal E_U(\zeta)>C_1 L_l U_l'$ 的事件上，$Z_0$ 的期望由 Cauchy 和 Markov 至多为 $1/2$，取 $C_1$ 充分大。因此将空探针的比值取零后，
$$
       \mathbb E\frac{Z_0}{\sqrt{M_l\mathcal E_U(\zeta)}}
                   \ge c/\sqrt{L_l U_l'}\ge c L_l^{-3/4}.           \tag{6}
$$

## 从一层累加至整张表

对 $j\in T_{k-1}$、$j>d$，取 $l=j-d$，$W_j=D_l(2^{j-1}e_1)$。$d$ 为固定大整数，使 $D_l,W_j$ 间核下界为 $c/M_j$，按[轴向小窗式 (3)](junction.md#同一尺度的使用)即可。取 $f$ 为 $D_l$ 上 $A$ 所占点集的最优概率质量，$g=\zeta$ 为 $W_j$ 上与全部物理图独立的探针。在 (4) 给定探针后使用，利用二进能量上界、(6)、$M_l\asymp M_j$ 及 $L_l\le C L_j$，得
$$
 \begin{aligned}
     C\frac{\mathbb E[c_{W_j}(C_0^{a+s})\mid A]}{M_l}
       &\ge \Pr(C_0^{a+s}\cap P\ne\varnothing\mid A)\\
       &\ge c s L_j^{-3/4}\sqrt{c_{D_l}(A)/M_l}.
 \end{aligned}
$$
第一行在固定后期图时用 (5)。现在求期望，对 $j$ 以 (3) 累加，即得 (2) 第一行。

令 $a_j=X_{2^j}^2/2^{3j}$，$H'_j=\sum_{i=0}^j a_i$。由定义 $1/L_j=a_j/H'_j$。相邻项 $a_j/a_{j-1}$ 有常数上界，故
$$
      S_k\asymp1+\log(H'_k/H'_0),\qquad
      S_k\le C\left(1+\sum_{j\in T_k} L_j^{-1}\right).
$$
最后一步是因为不可用层有 $a_j/a_{j-1}\le(6/5)^2/8$，其 $1/L_j$ 同样至少按这个比例衰减。在 XY 的 $\beta_\chi$，用[全半径超三半盒和](../../../ising-to-o-n/work/xy-cft/growth.md)，或对[严格三半逐点下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)求和，再由 Ginibre 增到所取 $\beta\ge\beta_\chi$。于是对某个 $\tau>0$，有 $X_R\ge c R^{3/2+\tau}$，故 $a_k\ge c2^{2\tau k}$，得到 $S_k\ge ck$。这里原自由点积与参考单轴核只差分量数因子，零磁化时用平移不变态的识别。这也使[标记所见大簇 (1)](growth.md#结论)的第二项在所有这些 XY 温度成立。该盒和下界没有提供[沿任意旧路的尺度比条件](broad.md#一个尺度比条件下每条旧长路的容量)。

按模 $d+1$ 在可用层中选一组使 $L_j^{-3/4}$ 的和 $W$ 最大，删去最小的 $d$ 层和最末一层。每项权均至多一。在 (2) 首式迭代 $n$ 次，每次花时长 $s/n$，只保留这些层中严格递减的 $n$ 个选择。用 $\psi_0\ge c$ 及每次取互异下标时剩余总权至少 $W-n$，得
$$
                \psi_s(k)\ge c(c s/n)^n (W/2)^n/n!
                              \qquad (1\le n\le W/2).
$$
取 $n$ 为小常数乘 $\sqrt{sW}$ 的整数部分，用 $n!\le n^n$ 即得 (2) 第二行，$sW$ 有界时直接用根。

## 两个点簇在同一张图上

给定 $A=C_0^a,E=C_y^a$。令 $l=\lfloor k/8\rfloor$，在 $A\cap D_l$、$E\cap D_l(y)$ 各取最优质量。由[两侧喷洒](stiffness.md#条件不相连概率)和[单对磁窗 (1)](junction.md#任意分组的界)，
$$
   \Pr(y\in C_0^{a+s}\mid A,E)
         \ge c s^2\sqrt{c_{D_l}(A)c_{D_l(y)}(E)}\,
                      \min_{u\in D_l,v\in D_l(y)}K(u,v).
$$
上式右边除去 $c s^2$ 后至多固定常数，因而可以把 $1-e^{-z}$ 在所需区间内用 $c'z$ 下估。两簇已相交时同样成立。求期望时两容量均为递增读数，按[半径格条件](../resample/spray.md#半径的最大外界和最小外界)、给定半径的 FK 正关联和独立喷洒，可把两者平方根的乘积均值下估为 $\psi_a(l)^2$。

最后对 $2^{2l}\le |y|_\infty\le 2^k$ 求和。$|y|_\infty\asymp b$ 的层上，$K$ 在两窗口内的变化至多 $C2^l X_b/b^4$，用[轴向单步论证](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)即可。在最大坐标方向以及和另两坐标的适当带号和方向上，法向投影都至少为 $c b$，三者仍成整基。故按二进层求和的总损失至多 $C2^{-l} X_{2^k}$。靠近原点未计入的部分至多 $X_{2^{2l}}\le C2^{4l}=o(X_{2^k})$。这就给出 (2) 最后一行。有限小尺度放大常数即可。
