# 用穿层的簇连接消去奇偶权比

沿用[两轴奇偶截面](parity.md)。在同一连续切口将 $T$ 的奇偶标签和两侧 $T$ 符号的 Edwards–Sokal 开边联合起来。这里的开边取在左、右半图上，包含各自到切口的最后一段热核。在这个扩大的正概率上，真实标签是一个二分多重图的均匀偶子图。相邻奇偶的权比再大，均可用该图上的一次翻转代替。所得判据只涉及真实的预测耗散和两个无导数的取值差。

## 一　同时读划分和奇偶

设 $0<s<1$，$t=k+s$。切口的实坐标 $z=(r,v,y,\ldots)$ 与奇偶标签 $d=(d^T,d^U)$ 见[奇偶截面第一节](parity.md#一正的奇偶截面)。仍记只翻转 $i$ 处 $T$ 标签为 $d^i$。保留 $U$ 的奇偶展开，对 $T$ 使用另一种计算。令 $o$ 为接左端场的固定正号点。给定 $T$ 振幅，左图每条符号边用
$$
      e^{a\sigma_i\sigma_j}=e^{-a}
                   +2\sinh(a)\mathbf1_{\{\sigma_i=\sigma_j\}},
           \qquad a\ge0 .
$$
第二项称开边。切口 $i$ 到左邻点用 $a=\beta r_i |T_{k,i}|/s$，到右邻点用 $a=\beta r_i |T_{k+1,i}|/(1-s)$。$o$ 只在左侧。记左右开边集为 $\ell,r'$，相应划分为 $\pi_\ell,\pi_{r'}$，前者是切口点与 $o$ 的划分，后者是切口点的划分。$o$ 可以单独成块。

对 $T$ 标签 $D\subset I$，记 $D\sim\ell$ 表示每个不含 $o$ 的块都有偶数个标号，$D\sim r'$ 表示右侧每块都有偶数个标号。则存在非负函数 $a_\ell(z,d^U),c_{r'}(z,d^U)$ 使
$$
       p_d=\sum_{\ell:\ d^T\sim\ell} a_\ell,\qquad
       q_d=\sum_{r':\ d^T\sim r'} c_{r'} .                            \tag{1}
$$
这也适用于奇数个 $T$ 标号。事实上，半图中把符号在每个自由块上平均，标号总数奇数时该块贡献为零，偶数时等于未插标号的因子。含 $o$ 块的符号为正，不限制奇偶。切口以外的自由块也一并平均，其常数权已吸入 $a_\ell,c_{r'}$。其它方向继续使用先前的非负展开。

将实际概率 $p_dq_d$ 依 (1) 展开，便得到 $z,d,\ell,r'$ 上的联合律，以下用 $\mathbf E$ 记期望。取二分多重图 $G$，左顶点为 $\pi_\ell$ 各块，右顶点为 $\pi_{r'}$ 各块，每个切口点 $i$ 给一条从左块 $l_i$ 到右块 $r_i'$ 的边，编号 $i$。写 $g$ 为含 $o$ 的左块。于是

* 给定 $z,d^U,\ell,r'$ 后，$d^T$ 为 $G$ 上的均匀偶子图。确实右侧条件先迫使总数为偶，故 $g$ 上也是偶数。所有允许的标签具有完全相同的权 $a_\ell c_{r'}$。
* 设 $H_i$ 为 $l_i$ 与 $g$ 在 $G$ 中连通的事件。则
  $$
               \mathbf E[r_i\mathbf1_{H_i}]
                     =(1-s)m_{k,i}+s m_{k+1,i}.                     \tag{2}
  $$
  这就是把两侧簇在切口接好后，$i$ 与鬼点连通的带振幅读数。下面也从奇偶翻转直接给出等式。

## 二　翻转

给每一份 $\ell,r'$ 和每个 $H_i$ 成立的 $i$，选一条从 $l_i$ 到 $g$ 的简单路，边集记为 $E_i$。$l_i=g$ 时选空路。它有偶数条边。可以按固定的编号次序选取，不依赖 $z$ 或 $d$。定义
$$
             d[i]=(d^T\mathbin{\triangle}E_i,d^U),\qquad
                       h[i]=d[i]^i .
$$
$\triangle$ 为对称差。$d[i]$ 有偶数个 $T$ 标号，$h[i]$ 有奇数个。

在 $p_{d^i}q_d$ 按 (1) 展开时允许的 $d^T$ 恰是满足右边所有块为偶、左边奇度集为 $\{l_i\}\mathbin{\triangle}\{g\}$ 的边集。这类边集存在当且仅当 $H_i$ 成立，且与真实的偶子图由翻转 $E_i$ 一一对应。因此对任意非负读数 $B$ 有
$$
  \sum_{d\in\mathcal E}\int
       \sum_{\substack{\ell:\ (d^i)^T\sim\ell\\ r':\ d^T\sim r'}}
         a_\ell c_{r'} B(z,d,\ell,r')
       =\mathbf E[\mathbf1_{H_i} B(z,d[i],\ell,r')] .                 \tag{3}
$$
取 $B=r_i$ 即由[奇偶截面 (4) 的证明](parity.md#二旋转与标签变化)得 (2)。

在任一 $h\in\mathcal O$ 且 $h^T\sim\ell$ 时，$g$ 中有奇数个 $h$ 标号。选择其中一个，记 $j(h,\ell)$，例如取最小编号。特别地，这一选择只依赖 $h,\ell$，不用右图。$h^{j(h,\ell)}$ 是合法的全局偶标签，且在左图中每块均偶。定义
$$
                d\langle i\rangle
                      =h[i]^{\,j(h[i],\ell)} .
$$
这里 $d[i]$ 可能不兼容所抽的左图，$d\langle i\rangle$ 可能不兼容所抽的右图，但它们都在 $\mathcal E$，在连通的两半柱中原始预测 $A_{d[i]},A_{d\langle i\rangle}$ 均有定义。给定 $d[i]$ 后，第二个标签只是再翻转 $i,j(h[i],\ell)$。

## 三　仅含取值差的判据

下文 $1/4\le s\le3/4$。记
$$
 \begin{aligned}
      w_i^*&=1+r_i^2+y_i^2+|y_i|/r_i,\\
   \mathcal T(t)&=
      \mathbf E\sum_{i\in I}\mathbf1_{H_i} w_i^*
        \left[(A_{d[i]}-A_d)^2+
                     (A_{d\langle i\rangle}-A_d)^2\right].
 \end{aligned}
$$
各预测均在**同一实坐标** $z$ 上取值。$H_i$ 不成立的项取零。$x(t)$ 及 $S_k$ 用[奇偶截面](parity.md)的定义。则
$$
             \boxed{\qquad
       b^2 x(t)^2\le C_\beta S_k[-\beta x'(t)+\mathcal T(t)] .
             \qquad}                                                  \tag{4}
$$
此处没有切口处 $p_{d^i}/p_d$ 的一致性前提，也不需对翻转后的预测求导。

先说明正权控制。以 $D_i=r_i\partial_{y_i}-y_i\partial_{r_i}$ 记转动，在正权处有
$$
     |D_i\log a_\ell|+|D_i\log c_{r'}|\le C_\beta w_i^*,
      \qquad
   \mathbf E\sum_i \mathbf1_{H_i} w_i^*\le C_\beta S_k .             \tag{5}
$$
第一式只须看相应热核末段和始段。与 $r_i$ 有关的符号因子为 $e^{-a r_i}$ 或 $2\sinh(a r_i)$，$0\le a\le4\beta$。高斯径向项被 $D_i$ 消掉，$\partial_{r_i}$ 作用在开边因子上至多多出 $1/r_i$。在 $H_i$ 上，$i$ 的两条热核边至少有一条打开，否则该边连接两个单点块而不通 $g$。固定两真实层振幅及开闭状态后，$r_i$ 的权为高斯乘两份上述符号因子。每个 $\sinh(a r_i)$ 可先除以 $a$，所得函数在零点至少线性消失。故 $1,r_i^2,1/r_i$ 的积分都至多是 $r_i$ 积分的固定倍数，$y_i$ 另用独立高斯的矩。对 (2) 求和即给 (5)。这里固定的只是展开中的积分变量，开边集和标签相容性均不由连续变量的值改变。

以 $\mathbb E$ 形式写[旋转式 (2)](parity.md#二旋转与标签变化)的第一式，直接用 (1)、(3) 得
$$
              b x(t)=-\mathbf E\sum_i
                   \mathbf1_{H_i}(D_i\log a_\ell) A_{d[i]} .        \tag{6}
$$
第二式对每个 $h,\ell$ 先乘 $a_\ell A_{h^{j(h,\ell)}}$，只在 $h^T\sim\ell$ 的项上求和，再用 (1)、(3) 得
$$
           0=\mathbf E\sum_i
                   \mathbf1_{H_i}(D_i\log c_{r'}) A_{d\langle i\rangle}.
                                                                         \tag{7}
$$
第二步之所以成立，正因为 $j(h,\ell)$ 在求 $D_i q_{h^i}$ 的和时不依赖 $i$ 与右图。

从 (6) 减去 (7)，两项分别以 $A_d$ 替换其预测。替换误差由 (5) 和 Cauchy 至多为 $C_\beta\sqrt{S_k\mathcal T(t)}$。余下的是
$$
  -\mathbf E\sum_i\mathbf1_{H_i}
                    [D_i\log(a_\ell c_{r'})] A_d
       =\mathbf E\sum_i\mathbf1_{H_i}D_i A_d .
$$
分部积分时 $\mathbf1_{H_i}$ 只读两份开边，$r_i=0$ 处在 $H_i$ 上必有一条开边因子消失，故无边界项。此式绝对值再由 (5)、$|D_i A_d|\le\sqrt{w_i^*}|\nabla_{r_i,y_i}A_d|$ 和[真实耗散 (1)](parity.md#一正的奇偶截面)控制为 $C_\beta\sqrt{-S_k\beta x'(t)}$。合并得 (4)。

(7) 还允许把 $A_{h^{j(h,\ell)}}$ 换成任意有界的 $B(z,h,\ell)$。例如可以在 $h$ 位于 $g$ 的全部标号上平均，或在该组取值中选一个依赖左图的中位数。选取时仍不能用右图或正在求和的 $i$。

## 四　必要条件

按[奇偶截面末节](parity.md#三无需选择奇标签延拓的界)，若 $N\ge5$、$m_*=0$ 下固定中心平移失败，则在显著样本中至少有一侧和一族总长度与 $n$ 同阶的中间半步 $J$，使
$$
              \int_J\frac{\mathcal T(t)}{x(t)^2}\,dt
                                   \ge c\, b_n/\gamma .
$$
选择到右侧时交换端点和 $T,U$。每个截面可以预先任选上述简单路规则和 $j$ 规则。因而若有一种规则使这两类翻转的加权平方变化之和积分至多为 $O(1/\gamma)$，就可排除异常。步骤 (6)–(7) 也可保留有符号误差。尚未从真实的布朗桥耗散证明此类翻转的控制。
