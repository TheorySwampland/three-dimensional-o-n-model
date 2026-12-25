# 带重叠正场的开迹二阶矩，保留两层真空

**研究推导，待复核。** 有限零场铁磁 XY 图，两个独立副本写成 $\theta=\alpha+\delta,\theta'=\alpha-\delta$。记 $O_i=\cos 2\delta_i$。本页所有量都按未加重叠场的两份真空配分除过，不再按有场值归一。允许外端为任意非负线性组合的
$$
             B=\exp\left(\mathrm i\sum_j\sigma_j\alpha_{x_j}\right)
                          \prod_j \cos\delta_{x_j},
      \qquad \sigma_j\in\{1,-1\},\quad\sum_j\sigma_j=0 .
$$
例如 $U=(e^{\mathrm i\theta}+e^{\mathrm i\theta'})/\sqrt2$ 的每一枚正腿即为 $\sqrt2 e^{\mathrm i\alpha}\cos\delta$。取 $\lambda_i\ge0$，写
$$
       Z[F]=\left\langle B\, e^{\sum_i\lambda_i O_i} F\right\rangle,
           \qquad Z=Z[1],\qquad Z''_{zw}=Z[O_z O_w].
$$
$z,w$ 为不在重叠场支撑内的两个标记，允许同址。用 $G=G_{zw}=\langle e^{\mathrm i(\theta_z-\theta_w)}\rangle$。本页的所有二点都是原图零场二点。

## 要扣除的闭圈

展开各 $\lambda_i O_i$，同时展开所有 $\cos\delta$。每枚重叠标签在 $\delta$ 层给两条同号的外腿，每枚原端给一条。$\alpha$ 层不配对，$\delta$ 层均匀配对。记 $W_{zw}$ 为在此展开中加入 $z,w$ 两枚**中性标记**，它们落在同一条无外端的闭圈上的未归一化质量。新标记各有一入一出，作为有标号的自环接入原配对，约定如[标号局部时间](../../sector/annulus.md#标号局部时间与三访)。闭圈不经过任何 $\lambda$ 标记，同址时计入仅有这两枚中性标记的圈。

对于 $\sigma,\tau=\pm1$，记
$$
 Z_{\sigma\tau}=Z\left[
 e^{\mathrm i\sigma(\theta_z-\theta_w)+
              \mathrm i\tau(\theta'_z-\theta'_w)}\right],\qquad
 X=\tfrac12(Z_{++}+Z_{--}),\qquad Y=\tfrac12(Z_{+-}+Z_{-+}).
$$
另用
$$
 \begin{split}
    K&=\tfrac12\sum_{\sigma=\pm1}Z[e^{2\mathrm i\sigma(\delta_z+\delta_w)}],\\
    S&=\tfrac12\sum_{\sigma=\pm1}Z[
           e^{\mathrm i\sigma(\alpha_z-\alpha_w)-\mathrm i\sigma(\delta_z+\delta_w)}]
      =\tfrac12\sum_{\sigma=\pm1}Z[
                 e^{\mathrm i\sigma(\theta'_z-\theta_w)}].
 \end{split}
$$
这些数都非负，按物理两层的复荷展开即可。则有
$$
 \boxed{\qquad Z''_{zw}-W_{zw}
        \le \tfrac12\big(K+X+Y-2G^2 Z+4G S\big).\qquad}              \tag{1}
$$
在 $K$ 中，每层 $z,w$ 同号。在 $S$ 中，每层只有一枚标记腿。$X+Y-2G^2Z$ 有可直接消去双重短边的上界，见末节。所有这些量都完整保留各个 $\lambda$ 标签。

## 同一组披露向量

对固定原端及重叠标签数、位置、荷向，写物理两层的外荷为 $P,Q$，则 $\alpha$ 外荷为 $P+Q$，$\delta$ 外荷为 $P-Q$。只需考虑 $P,Q$ 各自平衡的项。若不平衡则 $Z,X,Y$、混合的单层偶极读数以及 $W_{zw}$ 在该项全为零。后文的 $K,S$ 仍对全部方向求和。

在 $\delta$ 配对中披露从所有原有外端出发的开迹，包括 $\lambda$ 的两条同号端。固定这些迹及其边在 $\alpha$ 层的方向。在每点将已披露的 $h$ 个配对从总共 $h+l$ 个配对中取出，使用
$$
 \frac1{(h+l)!}=\frac1{l!}\int_0^1 t^l\frac{(1-t)^{h-1}}{(h-1)!}\,dt
$$
及 $h=0$ 时的 $t=1$。未披露边和外腿在该点各得 $p_i=\sqrt{t_i}$，记 $p=p_zp_w$。余下 $\delta$ 层无散度，$\alpha$ 的指定外荷加上已披露方向留下偶荷 $2q$，余图耦合为 $J'_{ij}=p_i p_j J_{ij}$。按[同一删路内积](../../sector/residue/source.md#同一个删路内积)和[真空删环](../../ising-i/trace.md#真空删环)，以共同正测度积分所有披露数据及标签表，包含原展开系数、真空分母，保留余配分为向量
$$
          F_0=Z_{J'}(q),\qquad F_\pm=Z_{J'}(q\pm(z-w)),
$$
右侧 $Z_{J'}$ 指单层未归一化的带荷配分。$z-w$ 是点名作单位荷之差。零余配分处也保留，不作除法。于是
$$
      \|F_0\|^2=Z,\quad
      \tfrac12(\|F_+\|^2+\|F_-\|^2)=X,\quad
      2W_{zw}=\langle p F_+,p F_-\rangle .                           \tag{2}
$$
前两式只改变 $\alpha$ 的外荷取值。最后一式在余图 $\delta$ 层加 $2z-2w$，两条开迹都连接 $z,w$，四条端腿给 $p^2$。给各点新腿编号，指定一条正外腿连至第一条负外腿只占一半，反转这条指定线，再把两处一正一负接成中性标记，恰得同圈事件。方向可由标号恢复，局部配对分母恒定，零长线也作同样处理。原有开迹完全不变。原始的 $Z''_{zw}$ 则恰为 $(Y+K)/2$。

令 $J_\sigma=Z[e^{\mathrm i\sigma(\theta_z-\theta_w)}]$。它在两角均加 $\sigma(z-w)$，在 $\delta$ 层各加一条腿。两新腿在 $\delta$ 层直接相连的质量是 $\langle p F_\sigma,F_0\rangle$，这里的直接指中间不再接到已列出的外腿。设其余质量为 $E_\sigma$。下一节证明
$$
                            \tfrac12(E_++E_-)\le S.                   \tag{3}
$$
由单层余弦 Ginibre，$(J_++J_-)/2\ge G Z$。置 $U_\pm=p F_\pm$，有
$$
  2W_{zw}=2\|(U_++U_-)/2\|^2
                  -\tfrac12(\|U_+\|^2+\|U_-\|^2)
            \ge 2(G Z-S)_+^2/Z-X\ge 2G^2 Z-4G S-X .
$$
当 $Z=0$ 直接用 $W_{zw}\ge0$。结合 (2) 得 (1)。

## 不在一枚重叠标签中间停下

证明 (3) 时先对所有重叠标签数求和。固定物理边的无向副本、$\alpha$ 层方向、$\delta$ 的无向基本配对，$\delta$ 外端先只包括 $B$ 的单腿及 $z,w$ 各一条新腿。两边 $\alpha$ 的外荷相同。把 $\lambda$ 标签放回基本图时，一个标签在一条线上反转一次 $\delta$ 方向。准确地说，先将该标签的两条同号腿临时接成一枚拐点，忽略方向，再收缩所有拐点。余下无向段配对正是基本图。给定每条基本开线上的拐点位置和顺序，两端同号时只允许奇个，异号时只允许偶个。$B$ 的腿对两个方向取等权，故接至这类端头时无奇偶约束。基本闭线只允许偶个，可选两种起始方向。

说明固定图上求和的权重。若某点有 $l$ 个原配对段，加入 $k$ 枚有编号的重叠标签后，配对阶乘比为 $l!/(l+k)!$。每个标签的两腿有两种编号次序，抵消 $\cos 2\delta$ 展开的 $1/2$。在指定基本段上的标签可按任意次序排列，未放在线上的标签可自成纯标签圈。与[均匀单纯形插入](../../sector/local.md#可调的自环)相同，某一段放 $k_i$ 枚时次序数为 $k_i!$，空位的标签则按置换形成圈，每个圈只容许偶长。因而给 $l$ 个段及空位分配 $\operatorname{Dirichlet}(1,\ldots,1)$ 的权 $L$ 后，每条基本线 $\gamma$ 上的总插入级数取变量
$$
                         b_\gamma=\sum_{j\in\gamma}\lambda_{x_j}L_{x_j,j}.
$$
偶、奇两个级数分别为 $\cosh b_\gamma,\sinh b_\gamma$，自由端取 $e^{b_\gamma}$。纯标签圈只给各点空位相同的非负因子，与新腿方向无关。也可直接用[有符号环的条件积分](../../loop/conditional.md#有符号环)导出这个计数，见下段。

若两枚新腿分属不同基本开线，分别接至 $B$ 的端头。改动 $z$ 的新腿方向，沿其整条线同时改变相应拐点的两条腿及 $B$ 端头方向，等权且可逆。这些项转入 $S$ 中同样不在一条基本线的部分。若两新腿由同一基本线相连，则 $J_\sigma$ 要求偶个拐点；非直连要求至少一个，因而该线费用是 $\cosh b_\gamma-1$。将 $z$ 改成与 $w$ 同号的 $S$ 项，费用是 $\sinh b_\gamma$。因 $b_\gamma\ge0$，
$$
                         \cosh b_\gamma-1\le\sinh b_\gamma .
$$
其余因子逐项相同。故 $E_\sigma\le Z[e^{\mathrm i\sigma(\theta'_z-\theta_w)}]$。这一比较不会把一枚 $\lambda$ 标签改成无场的空位后丢掉其代价。

另一个看奇偶因子的方式是在 $\delta$ 的实两色展开中，将 $e^{\pm\mathrm i\delta}$ 写成 $\cos\delta\pm\mathrm i\sin\delta$。$B$ 的腿固定第一色。与 $B$ 相连的开线只选第一色，权 $e^{b_\gamma}$。两新腿互连时，第一色给 $e^{b_\gamma}$，第二色在异号端时给 $e^{-b_\gamma}$，同号端时给 $-e^{-b_\gamma}$。两色之和分别是 $2\cosh b_\gamma,2\sinh b_\gamma$。未插入标签的该线恰给常数项二，故非直连只留前者扣去常数。每个点空位再分成两个半参数的 Dirichlet 分量，所给因子与这条线无关。

## 保留实际真空

对原荷表 $P$，用 $C(P)$ 表单层原图归一矩，定义
$$
       R_\sigma(P)=\sum_{i,j} G_{zi}G_{wj}\,
                         C(P\setminus\{i,j\}).
$$
$i,j$ 分别为 $P$ 中与 $\sigma z,-\sigma w$ 异号的标签，按标签身份求和。在 $C(P+\sigma(z-w))$ 中按新腿的真实配偶分类，[先抽出指定路径](../stress/ring.md#保留真实配对)得到上界 $G C(P)+R_\sigma(P)$，且 $R_\sigma$ 这一项也可只用相应的真实非直配图。对 $X,Y$ 每个乘积均可扣去 $G^2 C(P)C(Q)$，剩下部分至多为
$$
            G C(P) R_\tau(Q)+G C(Q) R_\sigma(P)+R_\sigma(P)R_\tau(Q).
$$
可等价地直接保留两层的实际配对，删掉两层都直配 $z,w$ 的整类。这类质量不超过被扣去的量。如此每张余图至多一条 $z,w$ 直接边。由[标出开放路径及跨环圈](../stress/ring.md#只标记开放路径与跨壳圈)，两层中未标记的单壳闭合部分仍给原来的真空因子。
