# 稀疏偶极的共同背景只收逐点常数

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的全格自由态，假定有[非零全格距磁场弱极限](../normalization.md)。本页用[二荷指数](../pole/exponent.md#一个固定倍率序列决定真二荷指数)的单位，记
$$
  C(P)=E[z^P],\quad z_x=e^{i\theta_x},\quad
  G(x-y)=C(x-y),\quad g(j)=G(je_3),\qquad
  a_R=R^{-3}\sum_{Q_R}G,\quad b_R=\sqrt{C(2R e_3-2\cdot0)},\quad
  d_R=b_R/a_R .
$$
$a_R$ 是**二点**单位，与[磁壳线估计](line.md)的单腿单位相差平方及常数因子。$x$ 表示荷表中位于 $x$ 的一枚正标签。距离用最大范数。

## 目的和规模

以第三坐标为时间，整数 $L$ 大，取任意多个块，编号为整数的有限子集。不同块任意所用位置的距离都在 $[c|i-j|L,C_*|i-j|L]$，$c,C_*$ 固定。令
$$
              a=g(L),\qquad h_{ij}=g(|i-j|L)\quad(i\ne j).
$$
可在任一块 $i$ 置一枚定向偶极 $p_i-m_i$，两个点的距离为 $r\le c_0 L$，方向任意，每块至多一枚。$r\ge1$ 整数。记 $A=g(r)$、$h_{ii}=A$。以下 $c_0$ 取足够小，常数与 $r,L$ 和块数无关。在同一块内比较 $G\asymp A$ 时，两个点须相距 $r$ 的固定正倍数。这个比较只用于指定的有限个点型，常数依赖所用固定比例。

目标是估计
$$
              C_Q(P)=C(Q+P)/C(Q),
                  \qquad Q=\sum_{i\in I}(p_i-m_i).
$$
在这个记号中 $C_Q$ 是数的比值，没有将带荷背景当作正概率。关键的两个结论如下。

* 对外添任意数目标签 $u_1,\ldots,u_k$ 和 $-v_1,\ldots,-v_k$，在同一个 $Q$ 上有
  $$
       C_Q\left(\sum_\alpha (u_\alpha-v_\alpha)\right)
            \le \sum_{\pi\in\mathfrak S_k}
                          \prod_{\alpha=1}^k C_Q(u_\alpha-v_{\pi(\alpha)}).
                                                                      \tag{1}
  $$
  这是[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)的直接归纳。每一步第二份总放 $Q$，冻结两份共有的 $Q$ 标签，取第一份中新添的首枚正腿即可。允许额外标签同点。所有比值非负。
* 若要插入两个异号的近对，可把各自的一枚根和辅助点放进 $Q$，再用 (1) 接剩余标签。下文式 (8) 给出每条边的费用，保留这条边两端各自的二荷系数，而且不同块间还有可和的 $h_{ij}$。这将[逐腿估计](../../large-charge/hardycharge.md)中依赖总阶的常数，换成可在任意长时间链上逐块相乘的常数。

## 背景的分母与普通腿

由[普通二点与严格指数](../normalization.md)及[轴向比较](../../infrared/scale.md#自由态与两个方向的反射)，$g$ 有指数 $-2\Delta<-1$ 的正则变化，$a\asymp a_L$。于是
$$
 \sum_{j\ne i} h_{ij}\le C a,\qquad
 \sum_{k\notin\{i,j\}}h_{ik}h_{kj}\le C a h_{ij}.                   \tag{2}
$$
第二式只须有一段的指标距离至少为 $|i-j|/2$，$i=j$ 时用 $h_{ii}=A\gtrsim a$。可取 $c_0$ 使 $a/A$ 任意小。不同块普通二点在 $h_{ij}$ 的固定正倍数之间，偶极本身的单独费用 $A_i=G(p_i-m_i)$ 在 $A$ 的固定正倍数之间。$c_0$ 的选择只用这些常数和 (2)。

有统一的估计
$$
 \begin{aligned}
   \tfrac12 A_i \le C_Q(\pm(p_i-m_i))&\le 2 A_i &&(i\notin I),\\
     C_Q(u_i-v_j)&\asymp h_{ij} &&(i,j\notin I,\ i\ne j).
 \end{aligned}                                                       \tag{3}
$$
第二式上界在 $i=j\notin I$ 且位置相距至少 $c' r$ 时亦成立。更一般地，对同块任意位置，允许重合，具体上界可取 $G(u_i-v_i)+C a^2/A$。

证明对 $|I|$ 归纳，两行同时进行。空背景显然。只用已知的较小背景结论，用真空配对抽出新增正腿，分成直接配对与接在第 $k$ 个背景偶极的负腿两种，得
$$
 C_Q(u_i-v_j)
   \le G(u_i-v_j)
       + \sum_{k\in I}
            G(u_i-m_k)
            \frac{C(Q-Q_k)}{C(Q)} C_{Q-Q_k}(p_k-v_j),
       \qquad Q_k=p_k-m_k .
$$
若上一步异块普通腿上界的常数为 $C_1$，则余项至多为 $C C_1 (a/A)h_{ij}$，同块时至多为 $C C_1 a^2/A$。先取 $C_1$ 大于未加背景的比较常数两倍，再选 $a/A$ 充分小，得到所需上界。由 Ginibre
$C_Q(u_i-v_j)+C_Q(v_j-u_i)\ge2G(u_i-v_j)$，
同一余项也控制反向损失。它对指定偶极值及异块二点均小于其一半。此即 (3) 的归纳。各分母在有限格图可先取连通图，极限中由所得下界严格为正。特别 $C(Q)$ 在 $(c_1 A)^{|I|}$ 与 $(C_2 A)^{|I|}$ 之间；以下始终用逐个比值而不把全表上下界相除。

## 带一枚和两枚近对的比值

取外部两块 $i,j\notin I$，$i\ne j$。在第 $i$ 块有 $x_i,x_i'$，其距离截在一以上记为 $s_i$，允许重合。令
$$
        P_i=x_i+x_i',\qquad
        s_i\le r/32,\qquad \lambda_i=d_r/d_{s_i}
$$
并在 $j$ 亦作此约定。可改用 $r$ 的其它足够小固定倍数。下文涉及 $u_k,v_l$ 为外部普通腿，块号 $k,l\notin I$，可为同块或取 $i,j$。若有与近对同块的位置，要求该普通腿到这一对相距至少 $r/2$ 且至多 $C r$。有
$$
 \begin{aligned}
 C_Q(P_i-u_k-v_l)&\le C\lambda_i h_{ik}h_{il},\\
 C_Q(P_i-P_j)&\le C\lambda_i\lambda_j h_{ij}^2,\\
 C_Q(P_i-u_i-P_j+v_j)&\le C\lambda_i\lambda_j A^2 h_{ij}.
 \end{aligned}                                                       \tag{4}
$$
单近对版允许普通腿彼此重合。整体换号时背景也可任意。对 $s_i=1$ 且重合的情形，$r$ 可为任何正整数。下文只要 $x_i'=x_i$ 或 $r\ge32$。

先说真空。由[历史比较式 (2)、(3)](../pole/history.md#结论)，$d_t/d_s\le C$ 对 $t\ge s$ 一致。以普通腿到近对的最小距离为长尺度，该文的单近对界给第一行，两个普通腿不必同距。对同点双荷和相距有界的情形亦可用该文的 $t$ 上界与[三点交换 (2)](../drift/cone.md#小锥和两端)。取两近对之间的距离为长尺度，双端界给第二行。只须保证辅助偶极和普通腿与各近对的间隔满足所用固定比例，可把 $32$ 加大为固定常数。

证明第一行带背景的版本。与真空交换，一次抽出两枚正标签 $P_i$，按两枚负伙伴分类，留下完整四点与余荷矩的乘积。可在[差方向](../../large-charge/dipole.md#输入和交换)中同时反向这两条开迹，不要求两枚正标签重合。

* 两个伙伴就是 $u_k,v_l$ 时，余荷矩消去分母。真空第一行已足够。
* 一个伙伴为某个背景负腿 $m_t$，例如另一个为 $u_k$，则余荷为 $Q-Q_t+p_t-v_l$。用 (3) 后至多付
  $$
               C\lambda_i h_{ik}\sum_{t\in I}h_{it}h_{tl}/A
                    \le C\lambda_i h_{ik}h_{il}.
  $$
* 两个伙伴都是背景腿 $m_t,m_w$，必有 $t\ne w$。用 (1)、(3)，余荷除回 $C(Q)$ 后至多为
  $$
                 C(h_{tk}h_{wl}+h_{tl}h_{wk})/A^2 .
  $$
  结合真空第一行及两次 (2) 得相同结论。

为了同时保住第二行的两个系数，记 $R=x_i-x_j$、$P=P_i-P_j$。若下一枚背景偶极为 $p_t-m_t$，$t\notin I\cup\{i,j\}$，则
$$
 \begin{aligned}
 C(Q+P+Q_t) C(Q+R)
  &\le C(Q+P) C(Q+R+Q_t)\\
  &\quad+ C(Q+P_i-x_j-m_t) C(Q+x_i-P_j+p_t).
 \end{aligned}                                                       \tag{5}
$$
事实上冻结 $Q+R$ 之后，差表为 $x_i'-x_j'+p_t-m_t$。从 $p_t$ 出发交换即可。故
$$
  \frac{C(Q+P+Q_t)}{C(Q+R+Q_t)}
    -\frac{C(Q+P)}{C(Q+R)}
             \le \frac{C\lambda_i\lambda_j}A\, h_{it}h_{tj}.         \tag{6}
$$
分子的一对四点用 (4) 第一行，两个分母用 (3)。把全部背景逐个加入，(2) 使右边的总费用至多为 $C\lambda_i\lambda_j h_{ij}$。起点用真空第二行和 $G(x_i-x_j)\asymp h_{ij}$，最后再乘 $C_Q(R)$。这给出带背景的第二行。若只抽新偶极而不保留分母 $C(Q+R)$，一次与双荷根相连就会损失一端的系数。

最后再冻结一次 $Q+R$，
$$
 \begin{aligned}
 C_Q(P-u_i+v_j) C_Q(R)
   &\le C_Q(P) C_Q(R-u_i+v_j)\\
   &\quad+C_Q(P_i-x_j-u_i) C_Q(x_i-P_j+v_j).
 \end{aligned}
$$
第一项用已证第二行和普通两对的 (1)、(3)，第二项用两次第一行。除掉 $C_Q(R)\gtrsim h_{ij}$，得 (4) 末行。

## 同一个背景中的两条补腿

现在每块放一个符号 $\sigma_i=\pm1$，取
$$
        Q_i=\sigma_i(x_i-v_i),\qquad Q=\sum_i Q_i,
        \qquad |x_i-v_i|=r .
$$
若该块最终要放的是 $\sigma_i P_i$，相对于 $Q$ 尚待补入的是同号的 $\sigma_i x_i',\sigma_i v_i$。赋权
$$
                  w(x_i')=\lambda_i,\qquad w(v_i)=1/A .             \tag{7}
$$
不同块的任意一正一负补腿 $p,u$ 满足
$$
                      C_Q(p-u)\le C h_{ij} w(p) w(u).               \tag{8}
$$
只须在 (4) 中用背景 $Q-Q_i-Q_j$，然后按 (3) 再除以加回这两枚偶极的费用 $\gtrsim A^2$。两枚补腿都在近对位置时用末行。仅一枚时，另一端的 $v$ 与对应偶极的该点相消，余下单近对用首行。若两枚都是辅助点，就只剩普通跨块二点。这一计算用到了 XY 同点异号直接相消。

于是对任意这样的 $n$ 个块有
$$
              \boxed{\quad
              C\left(\sum_i\sigma_i P_i\right)
                         \le C_3^n\prod_i (a\lambda_i).
                  \quad}                                            \tag{9}
$$
事实上在 (1) 中每条边必跨块。先提取全部 $w$ 的乘积，每一正腿按余下负腿求和，费用由 (2) 至多为 $C a$，共 $n$ 次。再乘 $C(Q)\le (C A)^n$，每块的 $1/A$ 恰被抵消。若总荷不平衡，左边本为零。允许端点删去固定数目标签后再使用这个估计，具体含普通标签的版本见[整层插入](chain.md)。

整个论证在一个有限的 $Q$ 上只多用两对普通标签及其比较。无须在每个递推步骤支付随 $|Q|$ 增长的系数，也不需要把全部跨块配对数按阶乘估计。
