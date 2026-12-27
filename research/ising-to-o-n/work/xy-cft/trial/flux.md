# 把零梯度部分写成三个有层尾的平移差

**研究推导，待复核。** 取一段两头充分长的[实际割线](../equator/secant.md)以及[同一个不动律的代表列](orbit.md)。实际侧采用[真实相邻步](../analytic/commute.md)，全段用相同通道、相同群平均的约定。令 $d\downarrow0$，$\mathscr L=\log(e/d)$。各个所用的固定倍 $\mathscr L$ 步内，$d_j\le C d$。$1<\rho<2$。用任意固定 $1<\gamma<\rho$，各矩和段长均预先留严格余量。

## 势的分解

在第 $j$ 层令
$$
     V_j=F_{p_j}^{\sharp}-F^*_j ,
$$
$\sharp$ 用[各有限盒上的概率比截断 (4)](../equator/overlap.md#将一份实际变量读在另一份律上)，按各自的条件投影增量分层。假设第零层上 $J_3 V_0=O(d^\gamma)$。例如用[整盒配对 (1)](../equator/reverse.md#结论)中单射的一批固定柱作配准即可。则在 $k=O(\mathscr L)$、$p=p_{-k}$ 时有某个 $s>1$ 使
$$
 \boxed{\begin{aligned}
       V_{-k}&=c_*+\sum_{\alpha=1}^3
                      (\tau_{e_\alpha}-1)Z_\alpha+W,\\
       \|W\|_{s,q}&\le C d^{\gamma_0},\qquad 1<\gamma_0<\gamma,\\
       \|(1-\Pi_n^q)W\|_{s,q}
          +\sum_\alpha\|(1-\Pi_n^q)Z_\alpha\|_{s,q}
                             &\le C d^{-C}e^{-cn}\qquad(n\ge1).
 \end{aligned}}                                                       \tag{1}
$$
这里所有等式都只在 $q$ 上取。下节才给出逐表可用的版本。

在[相对熵势 (2)](../equator/balance.md#结论)中对两端使用[有原函数的一步式](orbit.md#在全体整数步同时取极限)，对实际一侧先用[同盒换律 (5)](../equator/overlap.md#将一份实际变量读在另一份律上)拆开一步及三个平移差，固定平移的改写误差并入小势。于是[中心递推 (3)](../equator/secant.md#先传低带)逐字成立，而且
$$
 \begin{aligned}
       V_{i+1}&=\mathcal P_q V_i+N_i+E_i,\\
       N_i&=\text{常数}+\sum_{\alpha=1}^3
                                (\tau_{e_\alpha}-1)B_{i,\alpha},\\
       \|E_i\|_{s_1,M;q}&\le C_M d^{\gamma_1},
              \qquad s_1>s,\quad \gamma_0<\gamma_1<\gamma .
 \end{aligned}                                                       \tag{2}
$$
$M$ 取[未微分谱估计 (3)](../equator/reverse.md#势在取梯度以前的估计)所需的充分大固定数。两处新添的原函数有共同指数尾，实际侧的 $\sharp$ 同样有此性质。原有的[各次补读项 (6)](../equator/balance.md#把第一项移到它自己的位置)按坐标路径拆成单位步，每个平移长至多 $C\mathscr L$，总数至多 $C(1+\mathscr L)^4$。由[补读范围](../equator/reveal.md#每次补读的范围)及[对数步的尾估计](../rarity/lift.md#至多对数步的空间尾)，各项在半径 $n>C'\mathscr L$ 有共同指数逼近，较小半径把代价并入 $d^{-C}$。故三个 $B_{i,\alpha}$ 在某一 $s_2>s$ 有范数 $O(d^{-C})$ 及同常数的指数层尾。

$F^*_i$ 随 $i$ 选取不影响[超一次配对](../equator/reverse.md#只保留中性方向)。该证明中只用到同一预测算子、共同层尾、每步的零梯度及小势，反向概率恒等式每次只在一层用到本层的两份代表。这些条件都由 (2) 和[实际代表列](orbit.md)保持。因此用一批柱配准时也确实能控制所需的 $J_3 V_0$。

取 $n_0=\lceil C_2\mathscr L\rceil$。由[固定参照下的低带反推和高带求和](../rarity/lift.md#保留零梯度本身)，将 $\sum_{j=0}^{n_0-1}\mathcal P_q^j N_{-k-1-j}$ 和常数从 $V_{-k}$ 中扣去后，即得到 (1) 的 $W$ 和它的范数界。具体地，低于三的各层从未来反推到 $-k$，三次从零传回只付 $O(\mathscr L d^{\gamma_1})$，高层从 $-k-n_0$ 处的初值付 $O(e^{-c n_0})$，每个 $E_i$ 的高层余项按几何级数求和。$N_i$ 对非真空至三的投影全为零。

对 $B=B_{i,\alpha}$，记 $\mathcal R_q^{(j)}$ 为在第 $j$ 层给足全部字母时对初始层的条件平均。按整块重排有
$$
     \mathcal P_q^j(\tau_{e_\alpha}-1)B
        =(\tau_{e_\alpha}-1)
          \sum_{\substack{v\in J_{b^j}\\v_\alpha=-(b^j-1)/2}}
                     \mathcal R_q^{(j)}\tau_v B .
$$
这是细位置的一次望远镜，输出步长为 $b^j$。每份预测都可用[终端环 (5)](../relative/reverse.md#固定输入的空间层尾)在 $s$ 阶得到 $C d^{-C}e^{-cn}$ 的空间尾。先截输入到 $n/8$、高度 $d^{-C}e^{c'n}$，$c'$ 充分小，去尾用 $s_2>s$。平移 $v$ 在一个末级胞内，不改变终端环的余量。至多 $C n_0 b^{2n_0}$ 份可并入 $d^{-C}$。这给出 (1) 中的 $Z_\alpha$，再由首行和 $V_{-k}$ 的指数尾得 $W$ 的尾。

## 在有限表上准确消去平移差

沿用[外圈试验](color.md)的 $R,L,I,J_i$，$L$ 可取不小于 $\mathscr L^2$ 的最小奇数。写 $F=F_p,\ F^*=F^*_{-k}$，$F_n=\Pi_n^p F$，$F_n^*=\Pi_n^q F^*$。在 $i+B_{3L}$ 上检查
$$
        \tfrac12\le p_{i+B_l}/q_{i+B_l}\le2
                          \qquad(0\le l\le3L).                     \tag{3}
$$
有一个只读 $B_{3L}$ 的例外集 $E$，$q(E)\le C d^{-C}e^{-cL}$，使任何通过 (3) 且不在平移例外集内的局部记录满足
$$
 \begin{aligned}
       \tau_i(F_{3L}-F_{3L}^*)
          =c_*+\tau_i\Pi_L^q W
              +\sum_\alpha\tau_i(\tau_{e_\alpha}-1)\Pi_L^q Z_\alpha
                      +O(e^{-cL}).
 \end{aligned}                                                       \tag{4}
$$
确实左端先用 $\sharp$ 的前三倍半宽各层及 $F_{3L}^*$ 作差。这样所得局部函数在 $q$ 上与 (1) 左端只差指数尾。右边各项截到 $L$，误差用 (1)。两份截断函数之差在 $q$ 一阶至多 $C d^{-C}e^{-c'L}$，故以 $e^{-c'L/2}$ 划出 $E$ 即行。通过 (3) 时 $\sharp$ 各个指示为一。$E$ 只由两份截断函数确定。

两表在 $\Lambda\setminus C$ 相同且逐个 $i\in I$ 均通过这些地方检验时，
$$
       \sum_{i\in I}\delta\big(\tau_i (F_{3L}-F_{3L}^*)\big)
          =\sum_{i\in I}\delta\big(\tau_i\Pi_L^q W\big)
                                     +O(R^3 e^{-cL}).               \tag{5}
$$
三份平移差只在 $I$ 面上及其相邻一层留下支撑半宽 $L$ 的项，两份记录在那里相同。这里不必把在 $q$ 上得到的整盒恒等式拿到 $p$ 的样本上使用，只在 (4) 对每个局部表核实一次。
