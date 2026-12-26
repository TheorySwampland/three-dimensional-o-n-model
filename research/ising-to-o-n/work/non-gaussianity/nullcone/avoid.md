# 方差变化以后不再访问已指定的稀疏点集

**研究推导，待复核。** [真返程](revisit.md)只考察重新回到最初一点的事件。这里可改为在出发时任选的格点，不要求它已被访问，或与出发点相邻。先以未知的指定格点为终端，在[两场亲和度](probe.md)里对**该终端上的实场方向作球平均**。于是只支付真正的磁响应一次，没有任何已选点到出发点的二点分母。

## 有限图

有限连通零场铁磁球面，固定整数 $N\ge2$，$0<q_i\le1$，$\alpha=N/2$，实际向量 $X_i=\sqrt{2q_i}\,s_i$。非负磁窗 $f$ 满足 $P_0=V_q(f,f)\le K$，$K\ge1$，$V$ 为任一单色二点。给起点 $i$，$h=V_q(i,f)>0$。沿[普通桥](../traceaxis/active.md#普通链的绝对时间)记 $P_t=V_{q_t}(f,f)$，包括读完时刻。给任意固定 $0<\epsilon<1$，$0<\eta\le1$，对**每个**格点 $y$ 的未归一桥有
$$
   \boxed{\quad
       \mu^q_{i,y}\{\sup_t |P_t-P_0|\ge\eta\}
                        \le C_{K,\epsilon}\eta^{-2-\epsilon}
                                               h\sqrt{q_y}.
           \quad}                                                   \tag{1}
$$
无需 $i,y$ 分离。所有常数可依赖 $N$。

在真实 $i\to f$ 的归一桥上，$I_t$ 是活动点，设
$$
  c_t=V_{q_t}(I_t,f)/q_t(I_t),\qquad
     \tau=\inf\{t:|P_t-P_0|\ge\eta\}.
$$
没有变化到该门槛时 $\tau=\infty$。取任意起始时已知的点集 $B$，有
$$
 \boxed{\quad
   \Pr_{i f}^q\!\left\{\exists t\in[\tau,\zeta):
                             I_t\in B,\ c_t\le r\right\}
        \le C_{K,\epsilon}\eta^{-2-\epsilon}\,r
                                               \sum_{y\in B}\sqrt{q_y}.
      \quad}                                                        \tag{2}
$$
这里 $\zeta$ 为寿命。达到门槛以后可以先离开再回来，也可以等方差回到原值才选取访问。所选格点允许在 $\tau$ 前后均经历任意多次别的访问。

## 用两个方向不必相同的实场

记 $p=\delta_y/\sqrt{q_y}$，$e$ 为固定实单位向量，$\xi$ 为遍历单位球的实向量，令
$$
                 A=p\xi+s f e,\qquad D=-p\xi,
                             \qquad 0<s\le1 .
$$
用 $\mathcal P(A)$ 表磁配分比，撇号表示读完被积桥的剩余图，$R_A=\mathcal P'(A)/\mathcal P(A)$，$K_{u,v}(A)=\int R_A\,d\mu^q_{u,v}$。给定 $\xi$，对[亲和度 (2)](probe.md#带局部场的亲和度)取微分端 $i$，微分方向 $\xi$。因 $|A_j-D_j|\le 2p_j+s f_j$，且场下磁化展开为
$$
 \langle \xi\cdot X_i\rangle_A
         =K_{i,p}(A)+s(\xi\cdot e)K_{i,f}(A),\qquad
 \langle \xi\cdot X_i\rangle_D=-K_{i,p}(D),
$$
得到
$$
    \int(\sqrt{R_A}-\sqrt{R_D})^2\,d\mu^q_{i,p}
       \le s\big(\sqrt{K_{i,f}(A)K_{i,f}(D)}+K_{i,f}(A)\big)
       \lesssim s h .                                               \tag{3}
$$
确实 $p$ 场总作用至多 $\sqrt2$，可从任何剩余图上先按常数倍放掉，$K_{i,f}(s f e)\le h$ 再用[单腿交错](../plateau/current.md#无场时的任意弱探针)。$R_D$ 在每份桥上都有统一正底。

置
$$
     W(\xi)=\mathcal P(A)/\mathcal P(D),\qquad
                       W'(\xi)=\mathcal P'(A)/\mathcal P'(D).
$$
$W(\xi)\lesssim_K1$，因为 $\mathcal P(s f e)\le\exp(Ks^2/2)$。在每份图上 $\mathcal P(D)$ 与方向无关，且给任意自旋构形，
$$
        \int e^{p_y\xi\cdot X_y}\,d\xi=\mathcal P(D)
$$
按球面概率成立。对余图亦然，此时 $X_y$ 取余图长度，**仍用初图所给的 $p_y$**。因此
$$
        \int W(\xi)d\xi=\mathcal P(s f e),\qquad
        \int W'(\xi)d\xi=\mathcal P'(s f e).
$$
在球面平方范数中用反三角不等式，再用
$|\sqrt{W'}-\sqrt W|^2=(W/R_D)|\sqrt{R_A}-\sqrt{R_D}|^2$ 及 (3)，得到
$$
  \boxed{\quad
       \int\left|\sqrt{\mathcal P'(s f e)}-
                   \sqrt{\mathcal P(s f e)}\right|^2\,d\mu^q_{i,p}
                                \lesssim_K s h .
      \quad}                                                       \tag{4}
$$
这一步没有用未知余图内从 $y$ 到 $f$ 的响应。

## 先读末图

设 $P_*=V_{q_*}(f,f)$，$X=P_*-P_0$。由 (4) 有
$$
        \int |X|\mathbf1_{\{|X|\ge\eta/2\}}\,d\mu^q_{i,p}
                           \lesssim_{K,\epsilon} h\,\eta^{-1-\epsilon}.
                                                                    \tag{5}
$$
给出系数估计。对 $|X|\ge1$，固定只依赖 $K$ 的小 $s>0$。若 $X\ge1$，用 $\mathcal P'(s f e)\ge 1+s^2P_*/2$ 以及
$\mathcal P(s f e)\le e^{s^2 P_0/2}$，则两配分之差至少 $s^2|X|/4$。若 $X\le-1$，反过来用。平方根之差的平方于上述部分至少是 $c_K|X|$，因为初图配分有固定上界，故 (4) 足够。

在 $\eta/2\le |X|\le1$，两配分在 $s=1$ 都至多 $e^{(K+1)/2}$。将它们看作 $s^2$ 的幂级数，系数非负。在 $0,l_0,2l_0,\ldots,m l_0$ 处用 Lagrange 插值求零处导数，$m$ 固定，$m l_0\le1$。权绝对值和至多 $C_m/l_0$，高于 $m$ 次的项在导数估计中合计至多 $C_{K,m} l_0^m$。取 $l_0=c_{K,m}\eta^{1/m}$ 且常数充分小，导数之差为 $X/2$，故至少在一枚节点 $s=\sqrt{j l_0}$ 处有
$$
       \left|\sqrt{\mathcal P'(s f e)}
                       -\sqrt{\mathcal P(s f e)}\right|^2
                        \gtrsim_{m,K} l_0^2 |X|^2
                        \gtrsim_{m,K} l_0^2\eta |X| .
$$
合计各节点的 (4) 得这部分的上界为 $C_{m,K}h l_0^{-3/2}/\eta$。取 $3/(2m)\le\epsilon$ 即得 (5)。

## 先后换两次终端

按 $\mu^q_{i,p}$ 在 $\tau$ 停下，先只计真桥读完以前成功，质量为 $m$。在该处省去当前表下标，记 $j=I_\tau$，$B_*=V(j,f)V(p,f)/V(j,p)$。由[根闭迹中停下时的两桥比较](revisit.md#在闭迹上停下)，
$$
     |P_\tau-\mathbb E[P_*\mid\mathcal H_\tau]|
                           \le B_*+2\sqrt{(K+1) B_*}.
$$
确实该处的终窗 $i$ 改为 $p$，只用同一张半正定型。$p$ 是已指定的单点乘一常数，$V(p,p)\le1/\alpha$，所以 $V(p,f)\lesssim_K1$。在裸前缀上换回终窗 $f$ 得
$$
           \int_{\rm 成功} B_*\,d\mu^q_{i,p}\lesssim_K h .
$$
将 (5) 用在末值上，得
$$
        \eta m\le \tfrac12\eta m+
             C_{K,\epsilon}\big(\eta^{-1-\epsilon} h+\sqrt{hm}\big).
$$
这给出 (1)，其中若只在读完时才触及，直接用 (5)，最后乘回 $\sqrt{q_y}$。

反过来在真实 $i\to f$ 桥上，在 $\tau$ 以后用任意成功停法，读完以前的当时资料记作 $\mathcal H_s$。对每个固定 $y$ 有
$$
   \mathbb E_{if}^q\left[
       \mathbf1_{\rm 成功}\frac{V_{q_s}(I_s,y)}{V_{q_s}(I_s,f)}
                         \right]
                 \le C_{K,\epsilon}\eta^{-2-\epsilon}\sqrt{q_y}.
                                                                    \tag{6}
$$
因为分子换成终端 $y$，在该桥上此前已经触及门槛，正好用 (1) 再除以 $h$。在 $I_s=y$ 时比值是 $1/(\alpha c_s)$。取首次发现 $I_s=y,\ c_s<2r$ 时停止即可，再对 $y$ 求和。严格门槛可先在入步及各次停留中的稠密时刻检测，$c_s$ 在同一次停留内连续，故有限检测表加密给出 (2)。

## 应用于上冲与回落

在[实际长度](duration.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、$\beta_*$ 的偶周期热力学极限、W 及 $3/2<\rho<2$ 的宽二荷纪录下，在主桥的任意真实停时 $\sigma_R$ 选出一份点集 $B_R$，只看至此已知资料。若 $|B_R|=o_{\Pr}(R^{5/198})$，对任意固定 $\eta>0$ 有
$$
    \Pr\big\{\exists\,\sigma_R\le u\le t<\zeta:
                |P_u-P_{\sigma_R}|\ge\eta,\ I_t\in B_R\big\}
                                                  \longrightarrow0 .
                                                                    \tag{7}
$$
把 $q_{\sigma_R}$ 用作 (2) 的初图。$P_{\sigma_R}$ 一致紧，且 $\sup_t c_t=O_{\Pr}(R^{-5/198})$，故先选 $K$ 和 $r=C R^{-5/198}$，将点集大小也截在 $\epsilon_0 R^{5/198}$，用 (2) 后放开各截断即可。整个论证按[实际长度](duration.md)的次序，先在有限图施行，再取热力学极限，最后送格距。

例如可把 $I_{\sigma_R}$ 的整座半径 $R^\kappa$ 的格球选入 $B_R$，$\kappa<5/594$。也可选择过去任意一段足够短的去重格点表。更一般地，若某个固定 $n$ 的 $E_n\to0$，可以把 (7) 的点数上限换为 $o_{\Pr}(E_n^{-1/(n^2-1)})$。在方差首次达到指定改变量以后，这些已选点即便还在真实路径的附近也不应被再次访问。估计未让 $B_R$ 达到定标正体积，也未控制观察到将来以后再挑选的点集。
