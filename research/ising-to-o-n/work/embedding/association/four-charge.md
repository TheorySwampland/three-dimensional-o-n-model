# 二荷的再次融合在平方泡图尺度上消失

设三维最近邻铁磁 XY 满足[二荷极限](rank-two.md)的条件
$$
           \kappa>0,\quad k_\alpha=0,\quad k_\delta=1.
$$
沿用其中的 $b_P$，令 $B_R=\sum_{x\in Q_R}G(x)^2$，
$Y_R=\sum_{x\in Q_R}K(x)$，$K(x)=c(2x-2\delta_0)$。有
$$
 \boxed{\qquad
                \sum_{x\in Q_R} b_{4x-2\delta_0}
                       =o(B_R)=o(Y_R).
 \qquad}                                                             \tag{1}
$$
这里 $Y_R\asymp B_R$ 是[正融合下的平方泡图](../../xy-threshold/fusion.md#全尺度的平方泡图)。也得到
$$
                  \liminf_{|x|\to\infty}\frac{c(4x-4\delta_0)}
                                                   {K(x)^2}=0 .
                                                                         \tag{2}
$$
下面将证明更强的加权平均形式。尚未证明这个比值在所有远点同时趋零。

## 二荷加真空的两套射线

取一份 $\mathcal Q^{(2)}_0$ 和一份独立真空流。和、差方向各在原点配两枚正外腿，逐点独立抽取均匀配对。由[无根图的同时切开](line-symmetry.md#切开两个方向)，每套配对各有两条射线，其余轨道全是有限圈。对 $s=\alpha,\delta$，记 $J_x^s$ 为该方向两条射线都访问 $x$ 的指示。则
$$
              \mathbb E J_x^s=K(x),\qquad
              \mathbb E[J_x^\alpha J_x^\delta]=b_{4x-2\delta_0}.       \tag{3}
$$
确实在有限图取两份散度 $2\delta_0-u-v,\varnothing$ 的归一流，$u,v$ 远离固定点 $x$。对一层作[两枚腿同时反向](joint-arm.md#两枚正腿同时反向)，将该层两条射线从原点至首达 $x$ 的两段反转，得到两份散度 $2x-u-v,\pm(2x-2\delta_0)$。两层同时反向则得到 $4x-2\delta_0-u-v,\varnothing$。两次操作在各方向的编号副本上分别施行，允许路径共用底边副本。在 $x$ 不配对，权比只由两份新散度决定。除以原质量，依次送远 $v,u$，得 (3)。因为两层中都没有无穷入向尾，实际访问可由有限步数逼近，见[双臂首达传递](joint-arm.md#迟到尾和有限换源)。$x=0$ 时直接成立。

## 有限图的两次条件化

以下先在有限图上计算。用 $\mathbb P$ 表示两份有向流归一化、散度分别为 $\delta_0-u,\delta_0-v$ 的实验，用 $\mathbb P_2$ 表示上节中二荷加真空的实验。给定全部合计无向重数 $n$，和、差两方向的定向各自独立均匀，因为每枚编号副本的两种方向恰好决定它的物理箭头和所属的副本。对应的散度分别为
$$
  \begin{array}{c|cc}
      &\alpha&\delta\\ \hline
   \mathbb P&2\delta_0-u-v&v-u\\
   \mathbb P_2&2\delta_0-u-v&2\delta_0-u-v .
  \end{array}
$$
在两种实验下，给定合计重数时的和方向条件律**相同**。$\mathbb P_2$ 在 $n$ 上相对于 $\mathbb P$ 的密度至多为
$$
                       \frac{G(u)G(v)}{H(u,v)} .                    \tag{4}
$$
事实上在 $\mathbb P$ 的差方向上将 $v$ 至原点的首达段反向，访问原点的未归一权给出 $\mathbb P_2$ 的未归一权，且逐个 $n$ 成立。

将每套和方向两条从原点出发的开迹都略去前 $m$ 步，只计第 $m$ 步及以后的顶点。在指定点 $x$ 同时出现的指示记为 $J_x(m)$，令
$$
      p_x(m,n)=\mathbb P(J_x(m)=1\mid n),\qquad
                  W_R(n)=\sum_{x\in Q_R}p_x(0,n).
$$
对一个固定的有限盒 $Q_R$，用[给定合计重数的单点交换](conditional-hit.md#逐底图反向)和条件 Jensen，
$$
                    \mathbb E_{\mathbb P} W_R^2
                             \le\mathbb E_{\rm phys} I_R^2,           \tag{5}
$$
其中 $I_R$ 计两条分别作物理配对的普通臂在 $Q_R$ 中共同访问的点数。该文的等式在两个远端 $u,v$ 不同时也逐底图成立，因为分别反转两份物理流的首段后，散度仍恰为 $2x-\delta_0-u,2x-\delta_0-v$。先穷竭再依次送远 $v,u$，(5) 的右侧趋于独立普通臂的二阶矩，至多 $CB_R^2$。

## 末端共访的最大条件概率

在同一有限图上，令 $\mathcal E_m$ 表示和方向两臂的后段中，第一条消圈之后仍触及另一条。用 $\mathcal E_m(L)$ 表示交点可取在 $Q_L$ 内。沿用[指定共同点的未来交换](loop-erasure.md#在一个指定共同点交换两个未来)，若两条臂在第 $m$ 到第 $L$ 步的区间内都经过 $x$，那么交换这两处首达的未来前后至少一个样本有 $\mathcal E_m(L)$，因为所用的消圈前缀只访问 $Q_L$ 内的点。因此
$$
  \max_{x\in Q_R}p_x(m,n)
      \le 2\mathbb P(\mathcal E_m(L)\mid n)
                  +\mathbb P(\text{和方向第 }L\text{ 步后仍访问 }Q_R\mid n).
                                                                         \tag{6}
$$
在 $\mathbb P$ 中，局部极限是 $\mathbb P_0$ 的两份同点单源实验。因为 $k_\alpha=0$，固定盒中最后一次访问的步数在穷竭再送远的极限中紧。对固定 $L$，$\mathcal E_m(L)$ 能由有限步数一致逼近。先取足够大的 $T$，使两条臂在 $T$ 步后再过 $Q_L$ 的概率小。然后取 $S>T$，使在 $S$ 步后再过 $Q_T$ 的概率也小。好事件上，候选交点在两臂的出现都不晚于 $T$；若要在第一条臂上擦去这样的点，必须回到它以前出现过的位置，这些位置都在 $Q_T$。因此只需读到 $S$ 就能检验。相同的截断在局部极限本身也适用。
综上，固定 $R,m$，先穷竭并送远端，再令 $L\to\infty$，得到
$$
              \limsup_{\rm lim}
                 \mathbb E_{\mathbb P}\max_{x\in Q_R}p_x(m,n)
                            \le 2\Pr_0(\mathcal E_m).                 \tag{7}
$$
这里 $\limsup_{\rm lim}$ 表示上述依次取的上极限。特别地，(7) 没有假设两套方向的条件独立性可以对整份无限重数直接传递。

## 两层同时标记

在有限图的 $\mathbb P_2$ 下，两方向对给定 $n$ 独立，后段共同访问同一点的联合条件概率恰为 $p_x(m,n)^2$。每层删前 $m$ 步对计数至多损失 $2m$。由 (4) 及 Cauchy，
$$
 \begin{aligned}
  \mathbb E_{\mathbb P_2}\sum_{x\in Q_R}J_x^\alpha J_x^\delta
   &\le 4m+\frac{G(u)G(v)}{H(u,v)}
        \mathbb E_{\mathbb P}\sum_{x\in Q_R}p_x(m,n)^2\\
   &\le 4m+\frac{G(u)G(v)}{H(u,v)}
          \sqrt{\mathbb E_{\mathbb P} W_R^2}\,
          \sqrt{\mathbb E_{\mathbb P}\max_{x\in Q_R}p_x(m,n)} .
 \end{aligned}
$$
用 (3)、(5)、(7) 传递迭代极限，得到
$$
             \sum_{x\in Q_R}b_{4x-2\delta_0}
                    \le4m+C_\kappa B_R\sqrt{\Pr_0(\mathcal E_m)} .
$$
先令 $R\to\infty$，再令 $m\to\infty$，由[消圈限制 (1)](loop-erasure.md#结论)得 (1)。

## 四荷二点的加权平均

置 $K_4(x)=c(4x-4\delta_0)$。有
$$
                 \boxed{\qquad
                  \sum_{x\in Q_R}\sqrt{K_4(x)}=o(B_R).
                 \qquad}                                              \tag{8}
$$
先看 $\limsup_{|y|\to\infty}\sqrt{K_4(y)}/G(y)^2=0$ 的情形，直接分开一个固定小盒并用 $B_R\to\infty$ 即得。否则取趋远的 $y$ 使 $\sqrt{K_4(y)}\ge c_*G(y)^2$。由[同汇点次乘性](../../switch/visit/bridge.md#软二矩)，$\sqrt{K_4(y)}\le K(y)\le G(y)^2$。

固定 $x$，同一汇点的整数荷对数凹性给出
$$
                c(4x-2\delta_0-2y)
                           \ \ge\ \sqrt{K_4(x)K_4(y-x)} .
$$
可直接在背景 $P=4x-2\delta_0-2y$ 上用[往返乘积上界](../../switch/background.md#定理)及相邻两次比值单调性，沿 $\delta_0-y$ 方向的对数凹性跨两步使用。为免要求 $K_4$ 有固定平移比，改令 $y=x+z$，$z$ 取前一列。用[二荷局部秩一 (2)](rank-two.md#结论)，
$$
       b_{4x-2\delta_0}\,G(x+z)^2+o_x(G(x+z)^2)
           \ \ge\ c(4x-2\delta_0-2(x+z))
           \ \ge\ c_*\,\sqrt{K_4(x)}\,G(z)^2 .
$$
由 $G(x+z)/G(z)\to1$ 得 $c_*\sqrt{K_4(x)}\le b_{4x-2\delta_0}$，常数与 $x$ 无关。对 $x$ 求和并用 (1)，得到 (8)。因为 $Y_R\asymp B_R$，(8) 立即给出 (2)。

这项结论允许在稀疏距离上四荷二点与二荷二点的平方可比。它没有把平均小量替换成所有距离的一致小量。
