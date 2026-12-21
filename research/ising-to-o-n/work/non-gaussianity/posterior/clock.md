# 对典型稀疏点列迫使方差比的积分变大

在[随机钉扎](reveal.md#更高揭示密度下的必要条件)的全部前提下，取同一过去薄盒 $D$、正时间窗 $U$ 及增长上界 $X=X_R\le R^{q+o(1)}$，$q<2$。这里改用逐步揭示，每次只读离此前点集有一段距离的点。这样能控制**每一步**的相对方差损失。以下的概率先对点列再对真角度给出。

## 结论

令 $l=\lceil\log R\rceil$，$b=l^{-4}$。有确定区域 $D_0\subset D$ 和充分慢的 $T_R\to\infty$，$T_R\le\log R$，令 $a=T_R/X$。在 $D_0$ 各点放独立速率一的指数时钟。按响铃顺序，若该点到此前已读点集的最大范数距离大于 $l$，就读出真角度。否则永久略过。全部时钟独立于原格点态。记
$$
 \begin{aligned}
     S_t&=\text{时刻 }t\text{ 已读的点集},\\
     A_t&=\{i\in D_0:\operatorname{dist}_\infty(i,S_t)>l\}.
 \end{aligned}
$$
令 $\mathfrak R_t$ 为[单点函数方差比](reveal.md)在给定 $s_{S_t}$ 后的值，分子分母都只对 $A_t$ 求和。可用全部未读点的方差比作上界。则对任意固定 $0<\gamma<2$，
$$
 \boxed{\quad
   \Pr_{\rm clock}\!\left\{
       \Pr_{\rm spin}\!\left[
          \int_a^b \mathfrak R_t\,dt\ge(\gamma-o(1))\log R
                             \ \bigg|\ \text{全部时钟}\right]
                                     \ge c R^{-\gamma}\right\}
        \longrightarrow1 .
      \quad}                                                         \tag{1}
$$
因此在典型时钟下，真角度有至少 $cR^{-\gamma}$ 的概率使某个时刻 $t\in[a,b]$ 满足
$$
                       t\,\mathfrak R_t\ge\gamma/q-o(1).             \tag{2}
$$
因为 $\log(b/a)\le(q+o(1))\log R$。可取 $\gamma>q$。特别地，$q=3/2$ 时对每个固定 $1<\kappa<4/3$，出现 $t\,\mathfrak R_t\ge\kappa$ 的条件概率下界可取 $R^{-3\kappa/2-o(1)}$，对 $\gamma>3\kappa/2$ 作缓慢对角抽取即可。时刻允许依赖实际角度。(1) 不保证此事在典型角度下发生。

## 选取时钟区域

用[厚壳构造](shell.md)逼近 $PU$，固定充分小的误差 $\eta$，壳厚取
$$
       h=\lceil K l^3\log R/b\rceil,\qquad
          n=\lfloor L/h\rfloor=R^{1-o(1)} .
$$
$L$ 是该构造的总厚度，为 $R$ 的固定正常数倍，$K$ 充分大。每个壳的层号为 $1,\ldots,h$，只取其中 $l+1,\ldots,h-l$ 层的点，$D_0$ 为这些区域的并。不同壳的时钟决策彼此独立。

截至 $b$ 时，从壳一侧通至另一侧的任一路径，避开已读点的概率至多
$$
                      \exp(-c b h/l^3).
$$
确实，路径在可读区域内有至少 $h-2l$ 个不同点。贪心抽出至少 $c h/l^3$ 个两两距离超过 $2l$ 的点。对每个抽出点，要求其时钟在 $b$ 前响且周围 $l$ 内的其它时钟在 $b$ 前均不响。这些事件独立，各自概率至少 $c b$，且发生时必读该点。故[真自旋厚壳 (5)](reveal.md#真自旋的厚壳)的路径平均仍成立，只把 $(1-b)^h$ 换成这里的指数上界。选择 $K$ 足够大，按该文相同的望远镜求和与独立平均，得到只依赖真自旋的函数 $V$，使
$$
 \begin{aligned}
    |V|&\le B,\qquad \|V-PU\|_2\le\eta,\qquad
    \mathbb E_{\rm clock}\mathbb E_{\rm spin}
                 \operatorname{Var}(V\mid s_{S_b})\le C n^{-2},\\
    \sup_x\operatorname{osc}_{Q_l(x)} V&\le C/n .                     \tag{3}
 \end{aligned}
$$
这里每个固定集合上的条件方差都是在原自旋律中计算。最后一行指保持盒外不变而任意改变盒内自旋。因为 $V$ 是 $n$ 个有界壳函数的平均，而 $Q_l(x)$ 至多碰到两个壳。

记 $v_t=\operatorname{Var}(V\mid s_{S_t})$，复方差按实虚两项求和。对低端有
$$
       F_a=\mathbb E_{\rm spin}v_a\ge c_0
           \qquad\text{以趋一的时钟概率}.                            \tag{4}
$$
说明为何能先固定时钟。$S_a$ 是所有 $a$ 前响铃的点集 $S^*$ 的子集，后者为独立概率 $1-e^{-a}$ 的点集。对固定 $S^*$，$\mathbb E[U\mid s_{S^*}]$ 比用 $S^*$ 线性预测所得的平方增益非负。其时钟平均由[真实钉扎 (2)](pin.md)为 $o(1)$，先取 $T_R$ 固定再对角增大即可。这里允许按实际集合优化线性系数，只会进一步缩小增益。固定集合的线性预测范数至多为 $\|LU\|_2$。由 $\mathbb E[PU\mid s_{S^*}]=\mathbb E[U\mid s_{S^*}]$ 及 $\|(P-L)U\|_2$ 的正下界，先取 $\eta$ 小，再用 (3) 和投影压缩即得 (4)。选择 $D$ 的横向倍数时也先按该 $\eta$ 选定。

## 每一步能取走的比例

在时间 $t$ 的历史下，对 $i\in A_t$ 写
$$
    \lambda_i=
    \frac{\operatorname{Var}(\mathbb E[V\mid s_{S_t},s_i]
                                                \mid s_{S_t})}{v_t}.
$$
以下在 $v_t>u=n^{-2}\log^2 R$ 时使用。由[求和映射的伴随 (6)](reveal.md#逐点揭示的导数)有 $\sum_{i\in A_t}\lambda_i\le\mathfrak R_t$。另有逐报告的一致界
$$
                  \max_{i\in A_t}\lambda_i\le\epsilon_R=o(1).        \tag{5}
$$

事实上 $Q_l(i)$ 内没有此前读数。给定该盒外所有自旋，$s_i$ 相对于 Haar 的密度一致为 $1+o(1)$。由[任意外角比较 (2)](../../continuity/order.md#正边界的极端性与四单位电荷)及[二端绕数比 (1)](../../os/terminal.md)，第 $k\ne0$ 个 Fourier 系数的模至多为 $(m_l^+)^{|k|}$，正边界用单一外顶点表示。临界正边界磁化 $m_l^+\to0$，例如由[两种二点相等](../../continuity/order.md)及临界自由态盒平均的平方范数趋零，正边界极限中单点均值的模受该平均范数控制。几何级数即给所述一致密度界。这里只要求一个点的边缘，不用任意边界下多点联合律的唯一性。

故给定 $s_{S_t}$，任意中心化、条件方差一的单点函数 $f_i$ 在进一步给定 $Q_l(i)$ 外时的条件均值一致为 $o(1)$，由密度差和 Haar 二范数界即可。把 $V$ 在 $Q_l(i)$ 内的变量设成固定值，得到盒外函数，与 $V$ 相差至多 $C/n$。于是
$$
       |\operatorname{Cov}(V,f_i\mid s_{S_t})|
             \le o(1)(\sqrt{v_t}+C/n)+C/n .
$$
对实、虚分别取上确界，结合 $v_t>u$ 即得 (5)。

## 按剩余方差改变角度的抽样律

先将时钟限制在 (4) 的好事件，该条件只用截至 $a$ 的时钟。保持时钟的边缘律。初始已读角度换成密度比 $v_a/F_a$ 的律。以后每当新读一点 $i$，记读前、读后的方差为 $v_-,v_+$。把原来给定历史的角度核乘
$$
                          \frac{v_+}{v_-(1-\lambda_i)} .
$$
全方差公式给这确为概率核。累计量
$$
                    H=\sum_{\text{新读点 }i}-\log(1-\lambda_i)
$$
从零开始，使用每步之前的 $\lambda_i$。首次 $v_t\le u$、$H\ge\gamma\log R$ 或到达 $b$ 时停止，记为 $\tau$。初始即满足条件时无须再读。之后继续使用原角度核。由 (5) 改变核时分母为正，且 $H_\tau\le\gamma\log R+o(1)$。固定全部时钟后，新律相对旧律的密度是
$$
                   \frac{v_\tau}{F_a}\exp(H_\tau)
                        \le C R^\gamma .                             \tag{6}
$$
该式由相乘消去中间方差得到。新角度核只用当前及过去，未读的合格时钟在新律下仍各有速率一。

按 (6)，新律下 $\tau$ 时 $v_\tau\le u$ 的概率至多 $C R^\gamma u=o(1)$。若到 $b$ 时未达累计阈值且方差仍高，则由 (3)、(4)、(6)，其新律概率至多 $C R^\gamma n^{-2}=o(1)$。故
$$
                  H_\tau\ge\gamma\log R
                        \qquad\text{以趋一的新律概率}.                \tag{7}
$$

## 从实际增益到时间积分

由于在合格点响铃时一定读取，且资格只会丧失，$H$ 到停止为止的补偿过程为
$$
        J_\tau=\int_a^\tau\sum_{i\in A_t}-\log(1-\lambda_i)\,dt
              \le(1+o(1))\int_a^b\mathfrak R_t\,dt .
$$
在跳时刻取左极限。具体地，在每个新读点前，给定已有记录，合格时钟的剩余时间仍是独立速率一的指数变量。故 $H-J$ 是鞅，其停止二阶矩为同一积分中将各对数项平方后的期望。用 (5) 得
$$
           \widetilde{\mathbb E}(H_\tau-J_\tau)^2
              \le o(1)\widetilde{\mathbb E} J_\tau
              =o(1)\widetilde{\mathbb E} H_\tau=o(\log R),
$$
波浪号表示新律。这里有限点集、有限时段且停止前跳幅有界，补偿和二阶矩等式可直接对指数等待时间积分。由 (7) 得到 (1) 中的积分事件在新律下概率趋一，$o(1)$ 可选确定数列。时钟边缘未变，所以在概率趋一的时钟集合上，该事件对新角度律的条件概率至少一半。再用 (6) 收回原角度律，并去掉 (4) 的限制，证明 (1)。
