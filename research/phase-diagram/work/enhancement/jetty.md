# 由二荷质量选择标记，普通质量检测损失

研究推导，待复核。用[有限相对幂](turn.md)、[有限段格胞及弱端](pallet.md#单表格胞)、[端因子 (1)–(2)](vault.md)。在 $r\in\mathcal R_1$ 有[弱端的真损失 (1)](reef.md#结论)，包括任意预定幂小的例外概率和所列的同时性。特别，常数不读带宽，$A$ 可在 $\varepsilon$ 前固定。此处困难是原表上普通或二荷单位的二次平均可能无统一上界，两种单位在点上也未必可比。下文保留**实际的**时间和实际的磁损失。

## 两种选择

沿用[先停一次](reef.md#先停一次)。记 $[i]$ 为普通实际端除 $l_i$，二荷处不除，$l_i,j_i$ 用上述端因子，取 $n=r$，普通权用整表版。窗口 $V,W,W_{i,d}$ 仍以实际普通端在格点均匀平均。沿原文式 (2) 已有
$$
                c\varepsilon H g\le\alpha\beta'\le C H g,
$$
$H=G(X,Y),\ \alpha=G(X,V),\ \beta'=G(Y,V)$。令
$$
 H_i(U,V')=C(2i-U-V'),\qquad H_i=H_i(X,Y),\quad S_i=H_i(Y,W).
$$
在 $B_0$ 及 $u=2^{-m}r$ 的各座相似盒上取原文的辅助窗，$m$ 最后才选。照原文分到边长 $\theta u$ 的小格。$c,C$ 可随空间几何变，以下要求的常数不读 $m$。给 $\kappa>0$ 充分小，在 $B_0$ 中选标记集 $S$，满足
$$
 \begin{gathered}
         \sum_S j_i\gtrsim r^3,\qquad
          p_i(r),p_i(u)\gtrsim j_i,\qquad
          G(X,[i])\asymp\alpha,\quad G(Y,[i])\asymp\beta',\\
     G([i],W)\gtrsim g,\qquad G([i],W_{i,d})\gtrsim g_d,\qquad
          G([i],[k])\gtrsim g_d\quad(d\le |i-k|_\infty<2d,\ k\in S),\\
         H_i(X,W)\lesssim j_i b\alpha,\qquad
         H_i(X,W_{i,d})\lesssim j_i b_d\alpha(r/d)^\kappa .
                                                                    \tag{1}
 \end{gathered}
$$
最后一行也用 $Y,\beta'$ 版本，$d$ 为 $r^{1/4}$ 到 $2r$ 的二进档。每个非空的 $S\cap U$，$U$ 为上述 $\theta u$ 小格，有
$$
         \sum_{S\cap U}j_i\gtrsim |U| .
$$
在同一小格可取检测集 $D_U$，其上
$$
  \sum_{k\in D_U}l_k\gtrsim |U|,\qquad
       G([k],W)\gtrsim g,\quad G(Y,[k])\asymp\beta'.                 \tag{2}
$$
不要求 $\sum_{S\cap U}l_i$、$\sum_{D_U}j_i$ 有任何正底。

给出选择细节，各步损失均可按相应质量压至任意小固定比例。

1. [局部辅助窗](collapse.md#核心行与局部二荷)在 $v=r,u$ 的 $p_i(v)$ 只取两枚普通腿各在不同格胞的部分。全图下由 (2) 的[小胞替换](vault.md#两份单位)和[真三点下盖](azimuth.md)，读数至少为 $c j_i$ 减绝对值平均严格负幂的误差。两普通端的 $l$ 各自在所属格胞平均有正底。删到辅助自由图由[标记链保留](margin.md#整表平均的保留路)只损任意小的普通体积平均，完整倍数按此预取。
   同一结论对好表成立，按[局部二荷](collapse.md#核心行与局部二荷)所用的[自由图浓缩](margin.md#给定真表的上界)，单点势参数的单调变差和偏差只多 $W_{\rm 带}^2=r^{o(1)}$，这里 $W_{\rm 带}=1/q$。因而 $p_i(v)<c j_i/2$ 的点只损任意小的 $j$ 质量。此步在每座 $v$ 盒上平均，不要求在 $\theta u$ 小格分别达标。
2. [弱端权 (1)–(2)](carrier.md#结论)对 $j_i$、$l_i$ 都适用。按[核心好对和反平均](reef.md#同一批标记点)剔除普通的多项式稀疏坏点，仍为两种质量下的稀疏集。所用各档普通单位可替换为公共 $l_i$，先用[vault (1)–(3)](vault.md)的平均差和低尾，再删多项式稀疏点即可。故所有留下点均有归一化弱端下盖及普通窗和逐对下盖。对后一项，给定 $i,k\in S$ 用窗中公共好伙伴 $w$，中间权用 $l_w$，$l$ 质量有固定下界，按普通带权行和作反平均即可。对 $G(X,[i]),G(Y,[i])$ 按 $j$ 质量用 Markov 取得上盖，另对 $G(Y,[k])$ 按 $l$ 质量作同样选择。核心处还可取 $l_i\ge r^{-\zeta}$，$\zeta>0$ 为任意小固定数，后用以吸收端因子误差。

3. 由[单弱端时钟](mass.md)按原文的 $d$ 盒求和，
$$
            \sum_i H_i(X,W_{i,d})\lesssim b_d r^3\alpha .
$$
因此超出 (1) 末行足够大常数的点只损小常数乘 $(d/r)^\kappa$ 的 $j$ 比例，$Y$ 及 $W$ 同理。此处不将这些多档的例外转为 $l$ 损失。
4. 现在选 $\theta$ 足够小。若某个 $\theta u$ 格中标记 $j$ 或检测 $l$ 质量低于格体积的四分之一，则整格舍弃。此处只需所有这些格的初始 $j,l$ 平均都在 $[0.9,1.1]$，由[两种单位 (1)](vault.md#两份单位)同时满足。故舍弃的格总体积可小，(1)–(2) 成立。所有固定几何的核心条件均可在末步预留，先选定常数及 $m$ 后令格距增大。完整倍数只需对应 $r,u$ 两档原大盒，不因细分小格而增加。

## 由标记向检测

在 $S$ 上三点交换给
$$
                      H_i\lesssim j_i b H,\qquad
                  S_i\lesssim j_i b\beta'.
                                                                    \tag{3}
$$
把[正密度一访 (3)–(4)](harbor.md#不要求第二枚外端正常)的保留权换为 $c j_i\mathbf1_S$，在某一边长 $\theta r$ 的小格上有正的平均下界。只要求 $p_i(r)\gtrsim j_i$、辅助窗删稀疏点的损失可略及普通弱端的核心下盖，上盖只在标记点用。必要时先去掉 $j_i$ 小于足够小的固定数的点，只损任意小的 $j$ 质量，因而辅助窗的任意幂小误差可吸收。

取 $c$ 小使每个非空格仍有 $j$ 质量正底。用该权作 Gram 内积中的两个位置权，右侧仍只对实际 $H_i$ 求和，得
$$
                     \int T_S\,d\nu_{XY}\gtrsim\varepsilon^2 M_r H .
                                                                    \tag{4}
$$

对 $u$ 档，在一个非空小格 $U$ 内，$I=S\cap U,\ D=D_U$，有
$$
      \frac1{|U|}\sum_{i\in I,k\in D}j_i l_k M_{ik}
                          \lesssim d_u^{-1}\sum_{i\in I} H_i,
       \qquad M_{ik}=C([i]+[k]-X-Y).                               \tag{5}
$$
也有 $X$ 换 $W$、$H_i$ 换 $S_i$ 的版本。先要求 $i,k$ 为[分离好对](harbor.md#不要求第二枚外端正常)，则固定 $i$ 在该页 (4) 对 $j$ 的求和上改用 $l_k\mathbf1_D$。这只改最后一步反平均的中间权，行和上盖仍直接成立。其前一步转置核无需 $p_k$，只用 $p_i(u)\gtrsim j_i$。于是此部分逐 $i$ 有所求上盖。用 $j_k\mathbf1_I$ 替换 $l_k\mathbf1_D$ 同样成立。

对任一 $i,k$ 在 $I$ 中取同时与两者分离良好的 $w$，它们的 $j$ 质量至少 $c|U|$，由小盒上界及稀疏坏对，固定分离门槛取得足够小。按四标签三角及 $Y$ 的可比，
$$
          M_{ik}\le C(M_{iw}+M_{wk}).
$$
用 $j_w/|U|$ 在这些 $w$ 上平均，第一项先收去 $k$ 的总权再用 $I,I$ 分离好对，第二项先收去 $i$ 的总权再用 $I,D$ 分离好对。故得 (5)，不需要向 $j$ 的稀集传递 $l$ 的质量。

## 时间平方

按[两处标记交换 (8)](reef.md#二次时间只需两处二荷)，对 $i,k\in S$、$d\le |i-k|_\infty<2d$，有
$$
 \begin{aligned}
 C(2i-Y-2k+X)G([i],[k])
   &\le H_i([k],Y) H_k([i],X)\\
   &\quad+[G([i],[k])H+G([i],Y)G([k],X)] C(2i-2k),\\
 H_i([k],Y)G([i],W_{i,d})
   &\le H_i([k],W_{i,d})G([i],Y)
                           + G([i],[k])H_i(W_{i,d},Y) .
 \end{aligned}                                                       \tag{6}
$$
仍是物理单位二荷，只有普通腿除以原来的 $l$。在两座相距至多 $C d$ 的 $d$ 盒上对这批 $i,k$ 各按体积平均。下列三个量各由右边上盖，允许加一个**平均绝对值严格负幂、最大值次幂或小固定幂**的误差，

$$
       \frac{C(2i-2k)}{b_d^2}\lesssim j_i j_k,\qquad
       \frac{G([i],[k])}{g_d}\lesssim 1,\qquad
       \frac{H_i([k],W_{i,d})}{b_d g_d}\lesssim j_i .
$$
这是逐项补回全格，再用[分离格胞 (2)](vault.md#两份单位)及真分离上盖。最后一项的 $W_{i,d}$ 与两点皆有固定比例间隙，普通 $l$ 在其中平均有上界。用小固定比例子盒覆盖可保留上述间隙。令普通端门槛指数 $\zeta$ 足够小，三项中的误差即使与另一个量相乘仍有平均绝对值严格负幂，这只需 $r^{O(\zeta)+o(1)}$ 的逐点上盖。

于是用 (1)、(6)，第一式右侧在此两盒平均至多
$$
               C H b_d^2 g_d(r/d)^{2\kappa}.
$$
确实主项中 $j_i j_k$ 各指数只是一，两盒分别平均有上界。即使两盒重叠也可分开。左侧以 $G([i],[k])\gtrsim g_d$ 除去。交换 $X,Y$ 后，按原文求壳和，仍由 $d^3 b_d^2/(r^3 b_r^2)\lesssim(d/r)^{2\delta}$ 吸收。距离小于 $2r^{1/4}$ 按实际 $T_i\le1$、(3) 及 $\sum j_i\lesssim r^3$ 控制。得到
$$
                       \int T_S^2\,d\nu_{XY}\lesssim M_r^2 H .
                                                                    \tag{7}
$$

## 物理磁损失

对每个保留小格 $U$，$D=D_U$ 用物理普通端按 $1/|U|$ 求和。由 (2) 知 $G(D,W)\gtrsim g$。故在原文的物理磁损失 $\Delta<c_1(u/r)^3g$ 上，必有 $G^p(D,W)\gtrsim g$，只用 $|U|\gtrsim u^3$ 和逐对非负损失。对 $i\in I$，由[一枚时间与一对余端 (9)](sprout.md#留下损失足够大的路)，
$$
      \int T_i G^p(D,W)\,d\nu_{XY}
       \lesssim \frac{S_i C([i]+D-X-Y)+H_i C([i]+D-Y-W)}
                               {G([i],Y)} .
$$
在 $I$ 求和用 (1)、(3)、(5)，再以 (3) 上估 $\sum_I H_i$ 及 $\sum_I S_i$。故在上述小损失集合上，
$$
                 \int T_S\,d\nu_{XY}\lesssim
                     \frac{r^3 b^2 H}{g d_u}
                          \lesssim (u/r)^\delta M_r H .
$$
至此才令 $m$ 足够大。由 (4)、(7) 按[原证明末段](reef.md#留下实际磁损失)得所求。该过程不要求两种质量彼此绝对连续，不改变场插入或余图。
