# 第一字内远离其余四字的部分

**R53，固定共形聚点上的推导，待复核。** 接[最后读的一格 R52](last.md)及[相邻两道守护带 I54](../interior/tooth.md)。五个字里有一字含远离其余四字的读数。将这批读数忘掉再按实际条件律补回，原质量与补回结果的差可以分别在小块中心化。该差对另四字的整字边缘误差仍由径向分隔给出。补回结果本身仍需处理。

## 设定

读同一真场的五个字 $A,C_1,\ldots,C_4$，总重数有固定上界，另记 $C=(C_1,\ldots,C_4)$。用[角向报告 I53](../interior/guard.md#量词)及其可同时投到固定表的版本，给定场后私有数独立。首字写成 $A=(D,U)$，$U$ 是需要先消去的区域，$D$ 保留。取
$$
 \begin{gathered}
    M\asymp N^\delta,\quad w=N/M,\quad 0<\delta<1/4,\qquad
    a\asymp N/(\log N)^b,\quad b\ge0,\\
    s_0\gtrsim w,\qquad
    L=\min\{w,a/(s_0\log N)\},\qquad \log N=o(L).
 \end{gathered}
$$
常数 $b$ 固定。取 $D$ 包含 I54 的完整守护带，最内空段及相邻带间的径向间隙至多 $s_0$，带宽可比 $w$，从原点至至少 $20N$。$U$ 在 $B_{10N}$ 中。这些位置指单位格胞中心。另要求 $U$ 和所有 $C$ 的支撑都能以 $D$ 中完整的径向带分开。具体地，将 $U$ 依径向分段，每段与其两侧的 $C$ 之间各有这样一带，靠原点或最外部时可只需一带。分段及带数至多多项式。$D$ 也可以在 $C$ 的位置上有一份独立报告。

例如每 $N/K$ 的一段内在不同的半径处布置四字的牙，$w=o(N/K)$ 且 $K/(\log N)^{b+2}\to\infty$。可在每牙两侧另取与牙相隔 $cN/K$ 的两道带作为 $D$，只在远离该牙的另一侧读 $U$。牙与带之间可以从一开始就不读。这样 $D$ 与 $C$ 有实际空环，可另检验[多道空环的比较](../modulus/harmonic.md#多道空环及已有叶)。也可将与牙相交及其两侧宽 $w$ 的全部位置放入 $D$，使首字一开始就读遍该段。后一取法没有 $D$ 和牙的径向空隙。

以 $q$ 记联合律。$\pi_V$ 仅忘掉 $V$ 的值，$\|\cdot\|_p$ 始终指有号质量对相应真边缘的密度范数。取五字质量 $\theta$，满足对五个字逐个有 $\pi_v\theta=0$。令
$$
       \theta_D=\pi_U\theta,\qquad
       \widehat\theta_D=\theta_D\,q(dU\mid D,C).
$$
例如五个异域整字仍可用[五字公式 (1)](../weakform/six.md#五份资料上的交错密度)，明确地取
$$
       J_z\!\left(p_{C_4}\,
          (dp_A\wedge dp_{C_1}\wedge dp_{C_2}
                         \wedge dp_{C_3})(\xi_z)\right)
$$
并要求所有窗与固定极点代表有正隙。前四字零边缘由单字概率求和，末字由外微分消去。其 $\theta_D$ 正是将首字改成 $D$ 后的同一式。若整表配置配合无穷远读数，也可用 $J,\xi$。以下不要求这种表达式或五字同域。

## 分解和误差

任给 $1<p<t<\infty$，有至多 $C(1+N/a)^C$ 个有号质量 $F_i$ 及 $U$ 内相应的位置组 $S_i$，$\operatorname{diam} S_i\le a$，满足
$$
   \boxed{\begin{aligned}
      \theta &= \widehat\theta_D+\sum_i F_i+R,\qquad
                                    \pi_{S_i} F_i=0,\\
      \sum_i\|F_i\|_t&\le C(1+N/a)^C\|\theta\|_t,\\
      \|R\|_p&\le C N^C e^{-c L}\|\theta\|_t,\\
      \sum_{j=1}^4
        \left(\|\pi_{C_j}\widehat\theta_D\|_p+
                      \sum_i\|\pi_{C_j}F_i\|_p\right)
                          &\le C N^C e^{-c w}\|\theta\|_t.
     \end{aligned}}                                                \tag{1}
$$
每个 $S_i$ 可以是一只定边方盒与 $U$ 的交，也可用该方盒内预定的长方体与 $U$ 的交。前一取法只须把最后的长方体扩到同一直径的方盒，忘更多位置仍为零。$\widehat\theta_D$ 忘掉整个 $A$ 也严格为零。$a=c_0N$ 时，$c_0>0$ 任意固定，位置组数有固定上界。

### 给了首字的一部分后去掉其它四字

以 $d(P:Q\mid W)$ 表实际平均条件总变差。首先
$$
              d(U:C\mid D)\le C N^C e^{-cw}.                       \tag{2}
$$
对 $U$ 分段增读，每段先用两侧完整带的[逐树分隔](../interior/tooth.md#移动一枚格胞)，径向带可用[球壳上的同一估计](../operator/ring.md#每侧只看紧邻一壳)。端部的所有实读记录可作为同侧增读。若其它 $U$ 分段也在本段同侧，可先一起留在内端，再只将已增读的部分移进条件。对各段按条件核的乘积望远镜即可。这也给任意 $W\subset U$ 的
$$
           d(U\setminus W:C\mid D,W)\le C N^C e^{-cw}.
$$
事实上先把给 $D$ 的联合律改为条件积，再把 $W$ 保留在条件中，最后改回，所付至多固定倍。

给有号质量 $\lambda$，定义
$$
         E_W\lambda=(\pi_{U\setminus W}\lambda)\,
                            q(d(U\setminus W)\mid D,W,C).
$$
它在每阶范数中收缩。任一 $1<p<t$ 及 $j$ 均有
$$
       \|\pi_{C_j}E_W\lambda\|_p
              \le \|\pi_{C_j}\lambda\|_p
                              + C N^C e^{-cw}\|\lambda\|_t .        \tag{3}
$$
将第一项的投影和条件补回交换次序，所比较的另一核是只给 $D,W,C_{\ne j}$ 后的真实条件核。两核平均总变差由 (2) 和同侧增读控制。与 $\pi_{U\setminus W}\lambda$ 的密度作 Hölder，差的一阶范数指数小。交换次序前后两种质量在各自真实 $t$ 阶都至多 $\|\lambda\|_t$，插值即得。此处从未对在 $C_j$ 还保留时使用删条件的核给出高矩比较。取 $W$ 为空集、$\lambda=\theta$ 给出 (1) 中 $\widehat\theta_D$ 的估计。

### 把整段的零边缘分成小块

从 $\lambda=\theta-\widehat\theta_D$ 开始，此时 $\pi_U\lambda=0$。沿用[重叠二分 I52](../interior/split.md#先在零次分解)，一份当前质量记为 $\lambda$，在 $T\subset U$ 上 $\pi_T\lambda=0$。$T$ 是当前盒与 $U$ 的交，当前盒直径大于 $a$ 时沿最长边各分三等份 $P,W_0,Q$，同时用这三个符号记与 $T$ 的交。空集允许。令 $G=U\setminus T$，置
$$
               h=E_{G\cup Q}\lambda,\qquad
               g=E_{G\cup P}h .
$$
将 $\lambda-h$ 放到 $P\cup W_0$ 上，$h-g$ 放到 $W_0\cup Q$ 上，$g$ 单独作余项。两份新质量分别忘掉所标位置组均为零，$t$ 阶各至多为 $2\|\lambda\|_t$。

另一方面，在 $D,C,G$ 都给定后，$P,Q$ 有距离至少 $c a$。由[I54 (2)](../interior/tooth.md#移动一枚格胞)有
$$
                  d(P:Q\mid D,C,G)\le C N^C e^{-cL}.
$$
此处给了全部守护带，$G$ 为预定子表。给相同的条件后，$h$ 的密度只读 $Q$ 且均值为零。用任意模至多一的 $P$ 测试并改成条件积律，差由 Hölder 给一阶指数小量，再和 $t$ 阶收缩插值有 $\|g\|_p\le C N^C e^{-c L}\|\lambda\|_t$。

最后在每个节点用 (3) 两次，新质量忘掉任一 $C_j$ 的 $p$ 阶至多按旧上盖付两倍，另加 $C N^C e^{-cw}\|\lambda\|_t$。最长边递归深度为 $O(1+\log(N/a))$。总节点数、范数增长和 (3) 的误差累乘都至多为 $C(1+N/a)^C$，于是得 (1)。

## 先在一批内改次序

将 $A$ 按单位格展开，其余四字仍各作一个位置。用 $\mathcal L_o$ 表示[R52 的读入映射](last.md#按最后一格展开一条边)，$o$ 是 $A$ 内的格序，$\sigma$ 是五活动链的一项。可在所有上面各自固定的其它字 $C_j$ 之间保留同一个 $A$ 前缀。以下公式也可直接用于 (1) 的 $F_i$，将 $S_i$ 作为末段。

对两个次序 $o,o'$，若有公共前缀 $P$，将剩余顺序用相邻两格互换变到目标。每次将两格的两条路径之差填为一个有向方形，前面全部固定，后面全部未读。在母边上把这些方形有向相加，在母顶点上置零，在其余各字上与恒等取链的张量积，得到
$$
       \partial T_{o',o}+T_{o',o}\partial
                           =\mathcal L_{o'}-\mathcal L_o .
$$
$T$ 的每个非零项保留全部 $P$，费用至多为 $A$ 的格数的平方。它保留输入中的其它固定字。以上按完全相同的整字输入计算，方形底上只有本次读入的两枚格位，故质量每项只需取实际边缘。

设 $\sigma=\sum_g\sigma_g$，$\sigma_g=\sum_{i\in g}\sigma_i$。给每批指定前缀 $P_g$，以及属于该批的次序 $o_i,o_g$，它们都以同样的 $P_g$ 开始。不同批间可不相同。设 $\sigma_i$ 在 $A$ 的一组位置 $S_i$ 上中心化，且 $S_i$ 都在 $P_g$ 之外，在 $o_i$ 中最后读。固定所有批之外的共同次序 $o$。以 $\partial=U_+-D_-$ 记上面、下面，避免与位置组 $U$ 混同。则
$$
     B=\sum_g\left\{\sum_{i\in g}
        \left(\mathcal L_{o_i}\sigma_i-T_{o_i,o_g}U_+\sigma_i\right)
                                  -T_{o_g,o}U_+\sigma_g\right\}
$$
满足
$$
 \boxed{\quad
    \partial B-\mathcal L_o\partial\sigma
          =-\partial\sum_g
                \left\{\sum_{i\in g}T_{o_i,o_g}D_-\sigma_i
                                   +T_{o_g,o}D_-\sigma_g\right\}.
    \quad}                                                         \tag{4}
$$
由同伦式逐项得到。$\mathcal L_{o_i}\sigma_i$ 的活动格只在 $S_i$ 内，因而该项和批内的改序项都保留 $P_g$。批间的改序项可能只保留 $C_j$ 中的一个完整字，却仅用 $\sigma_g$ 的总和。若 $\|\sigma_g\|_t$ 为多项式，而各项 $\|\sigma_i\|_t$ 高得多，则两类项可分别用相应的守护带宽。

例如在 (1) 中只用一批，取 $P_g=D$。如在 $o$ 中也先读 $D$，最后一项可以省去。右边误差由各自下面的 $p$ 阶直接求和，$\sigma_i$ 取 $F_i$ 时为多项式乘 $e^{-cw}$。若需将 $R$ 的误差一并处理，直接保留 $R$ 的原始公共次序展开的边界即可，按 (1) 付 $N^C e^{-cL}$。

(4) 单独不能把 $\widehat\theta_D$ 变成这些项。若所有批同有前缀 $D$ 而最后的 $S_i$ 均与它不交，则该部分忘掉 $U$ 后应为零，恰与非零的 $\theta_D$ 冲突。选不同前缀时，还须控制批间切换所用的总质量或给出另一条分隔。
