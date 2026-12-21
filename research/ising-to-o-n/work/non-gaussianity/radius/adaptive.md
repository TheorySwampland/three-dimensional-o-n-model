# 单列合格时弱外端的停后时间不集中在自选小集

**研究推导，待复核。** 用[单列的准备 (1)](bound.md)及其 $D,D^+,H,\mathbb P_D,N,m_R$。不预读真实终点 $t$，允许对从 $w$ 出发的普通桥在任一到达步停止，尚未读该次时间及是否终止。可使用先前的步列、时间、独立随机数及事件筛选。在到达步选出任意集合 $\mathcal A\subset D$，未停取空集。$T_x^+$ 计从这次到达开始的绝对时间。则有固定 $\gamma>0$，一致于图、外端、规则和终点响应的大小，
$$
       \boxed{\qquad
       \mathbb E_D\sum_{x\in\mathcal A} T_x^+/m_R
           \lesssim (\mathbb E_D|\mathcal A|/N+1/R)^\gamma .
       \qquad}                                                       \tag{1}
$$
只要求大端 $3/2<\rho<14/5$ 的合格性及 W，允许另有纯接触子列。此处自选集合不要求离已读步列有空隙。

## 已读图仍保有一枚偶极的点

记停止时剩余半径为 $p$，活动点为 $u$，前缀正测度为 $\nu_w$，未乘真实终点。写 $F^p_{ij},U^p_x(i,j),C^p(P)$ 为当前图的各读数，每枚外腿另乘所在点半径，同址各标签仍保留各自的因子。实钟换端给
$$
        \int F^p_{uz}\,d\nu_w\le h_z,\qquad
        \int U_x^p(u,z)\,d\nu_w\le U_x(w,z).                         \tag{2}
$$
因为规则不使用 $t$，右端是换成 $z$ 以后放开停止限制的上界。第二式先在后段作一枚时间切口，详见[停时换端 (2)](../clock/active.md#截止到任一前缀)。

任给二进 $1\le s\le R$，用[宏观补腿 (6)](bound.md#外腿接一枚短辅助端)选 $h\le s$，记 $M=g_h,\ v(x)=x+h e_1$，$Q=q_R(R/s)^\chi$。由于真实内盒未动，$F^1_{xv(x)}\ge2cM$。令
$$
               \mathcal B_s(p)=\{x\in D:F^p_{xv(x)}<c M\}.
$$
在未停时取 $p=1$。由[有限图的共轭四点比较 (2)](../interior/adaptive.md#一个有限图不等式)，
$$
        \mathbb E_D|\mathcal B_s|/N
                        \lesssim \frac{X_R}{N M}
                        \lesssim g_R/g_h\lesssim s/R .              \tag{3}
$$
确实将该页 (2) 对 $t\in D$ 及 $x\in D$ 求和，含 $w$ 的两种和分别至多 $C H$，另一个二点行和至多 $C X_R$。读完整条桥的损失上控任一前缀的损失。这里的辅助距离 $h$ 既不必接近 $s$，也不必在 $s$ 改变时单调。

## 相干的多枚小偶极

固定偶数 $m\ge2$。给定 $s,l$，$1\le s<l\le R$，令
$$
        A=g_R (R/l)^{2\rho},\qquad
                (s/R)(R/l)^{2\rho}\le c_m                         \tag{4}
$$
其中 $c_m$ 充分小。设停止选出的 $\mathcal D\subset D\setminus\mathcal B_s$，$|\mathcal D|\le n\le |D|$。撇号限制 $t,x_1,\ldots,x_m$ 彼此相距至少 $l$。则对于 $\epsilon_i=\pm1,\ \sum\epsilon_i=0$，
$$
 \boxed{\quad
   \int\sum_{t\in D}\sum_{x_1,\ldots,x_m\in\mathcal D}'
       C^p\left(t-u+2\sum_i\epsilon_i x_i\right)d\nu_w
        \ \lesssim_m\ H (Q A)^m N^2 n^{m-2}.
       \quad}                                                       \tag{5}
$$
若不用任何偶极条件，同一式可取 $Q=1$（无需 (4) 右式）。零体积时直接读零。

给出与[宽指数的多偶极 (4)](../ratio/wide.md#变更本地腿)相比的变更。所有辅助点用同一个位移 $h e_1$，不以新选位置再改 $h$。对每一张当前图，所需的分母条件只有各本地 $F^p_{x_i v(x_i)}\gtrsim M$。由 (4) 及 $g_R/M\lesssim s/R$，$A/M$ 足够小。跨中心的普通对、三点及六点分别有
$$
   F^p_{ij}\lesssim A,\qquad
   U^p_{x_i}(z,z')\lesssim
         \begin{cases} Q A^2&\text{两腿都跨中心},\\
                        Q M A&\text{一腿在本地},
         \end{cases}
  \qquad
   C^p(2x_i-v(x_i)-2x_j+v(x_j))\lesssim Q^2 M^2 A .
$$
这些正是所引宽指数证明的三种全格上界。三点由普通臂的两个尺度比较取得，六点在两中心之间反射，反射范数里的分母只用固定倍 $R$ 的普通二点下界。当前小偶极周围即使还有别处受损，保留每枚标签的半径，再用 Ginibre 放大全格即可。原外端 $w$ 不在这些上界里。

因此直接使用[相干背景归纳 (3)](../ratio/dipole.md#交换时让活动端始终留在主表)。在每步的第二表，给所选负二荷和所有仍在的正二荷配同一组本地辅助端，逐个去掉不相关偶极时分母的累计误差至多 $C_m A^2/M$。从选定负二荷交换一腿，目的地只能是正标签，$-u$ 始终保留在主表。负二荷用完后把各正二荷的两根伙伴一起抽出。初始权
$Q^m A^{m+1}$ 包含一份普通端对的 $A$。最终唯一含活动端的因子暂时不估计，其余付该权除以此因子的预留费用。按[末项分类](../ratio/dipole.md#末项和求和)，只有三种费用，
$$
 \begin{array}{c|c}
       \text{保留的因子}&\text{在总权中预留的费用}\\ \hline
       F^p_{uz}& A\\
       U^p_x(u,z),\ z\text{ 在其它中心或为 }t& Q A^2\\
       U^p_x(u,v(x))& Q M A .
 \end{array}
$$
辅助腿同址的标签即使在差方向被配消，半径仍在两份物理表上计入。例如从 $-2x_i$ 换到正中心 $x_j$ 尚无负腿的辅助点 $v_j$ 时，第二表 $x_j-v_j$ 中的 $-v_j$ 被去掉，半径随新标签移到主表。在其它辅助点已带负腿时，两份同号标签都不动。故不需除以 $p_u$ 或任何可能很小的 $p_t$。

在每一项先将没有在末因子里的标记以 $n$ 计数，然后去掉其余坐标的随机集合限制，使用 (2)。现将费用表的每一行与实际求和对照。

* 第一行若 $z=t$，对终点求和共不超过 $H$。若 $z$ 为标记或其辅助点，对那枚标记求和至多 $C H$，再对 $t$ 付 $O(N)$。相对于预留的 $A$，均至多多付 $C(H/A)N^2n^{m-2}$，此处包括前面各自由标记的计数。
* 第二行保留两个独立坐标。由[两枚自由位置 (7)](bound.md#外腿接一枚短辅助端)，两者之和至多 $C H N b_R\le C H N Q A$。若其中无 $t$，再付一个 $O(N)$。除以 $Q A^2$ 后合计仍至多 $C(H/A)N^2 n^{m-2}$。
* 第三行只保留一个标记，不能再把辅助点当作独立坐标。由[大端补腿 (6)](bound.md#外腿接一枚短辅助端)，对该标记的和至多 $C H Q M$。对 $t$ 付 $O(N)$，乘 $n^{m-1}$，除以 $Q M A$ 后同样足够。

将这些界乘回初始权便得 (5)。若不用偶极，直接将各二荷拆为普通标签，复 Wick 中留住含 $u$ 的普通二点，其余普通配对都是跨中心的。用第一种末项即得无偶极版。

## 体积损失与辅助腿损失的平衡

令 $1/R\le d\ll1$，先设 $\mathbb E_D|\mathcal D|\lesssim N d$，且 $\mathcal D$ 避开 $\mathcal B_s$，其中 $s\asymp dR$。取
$$
       \zeta=(1+\chi)/2,\qquad
       0<\theta<\min\left(\frac1{4\rho},
                            \frac{\zeta-\chi}{4\rho}\right),
          \qquad l=\lfloor R d^\theta\rfloor .
$$
在 $d$ 足够小时 (4) 成立。先把 $|\mathcal D|>N d^\zeta$ 的记录删掉，以 Markov 和全程二阶矩，一阶损失至多 $C d^{(1-\zeta)/2}$。对余下记录取足够大的偶数 $m$，令 $n=\lceil N d^\zeta\rceil$。在当前后段放 $m$ 枚实际时间标记，两点相撞或接近 $t$ 的总费用至多 $C_m d^{\theta\eta}$，由[最大胞时间 (5)](bound.md#小胞最大时间)给出。对分离部分，按[交替符号切口](../ratio/volume.md#体积与空隙的付费)及 (5) 除以 $H m_R^m$，上界为
$$
       C_m (Q/q_R)^m (A/g_R)^m (n/N)^{m-2}
                \lesssim_m d^{\zeta(m-2)-\chi m-2\rho\theta m}.
$$
$m$ 取得充分大使最后指数为正。开 $m$ 次根，连同大体积项给出 $C d^{\gamma_0}$，某个固定 $\gamma_0>0$。若 $d\asymp R^{-1}$，可不用任何偶极，因[短腿选择 (6)](../ratio/arm.md#寻找一条可用的本地腿)在 $s=1$ 给 $1/q_R\lesssim R^\chi$。

取 $d_0$ 为不小于 $\max(1/R,\mathbb E_D|\mathcal A|/N)$ 的最小二进倍率。若其不够小，直接用全程时间矩。否则依次取 $d_0,d_0/2,\ldots$，每级保留尚未计入而当前偶极良好的位置。第一级平均体积满足所需条件，以后由上一级的坏点界 (3) 保证。最后未计入的点一起用 $d\asymp R^{-1}$ 的无偶极版。即使各级坏集并不嵌套，这个分拆也成立。几何求和得到 (1)。
