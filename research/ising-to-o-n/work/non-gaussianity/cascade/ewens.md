# 给定删除历史后，同次数的路径乘积由同一个磁矩决定

**研究推导，待复核。** [路径乘积的漂移](chain.md)会在一枚开链上继续插入时间，或另外添一枚闭圈。以下说明，在磁极点处，即使保留自适应程序的完整历史，任意同一总次数的两项仍只有趋零的平均绝对差。证明用[末图的二荷恢复](unweighted.md)逐圈比较实际时间与新增边数，再用新增边的排列圈。最后仍留下一维未知量，即末图磁向量长度的条件分布。

## 每张有限图上的公式

取有限零场铁磁球面图，$N\ge2,\ \kappa=N/2$。用[磁极点的增边记号](../arrival/puncture.md#两份多项式)，$0<\delta<1,\ \tau=1-\delta,\ \ell,H\ge0$，
$$
              J'=J+\tau\ell\ell^{\mathsf T},\qquad
                   F=\sqrt\delta\,\ell,\qquad d_0=\delta/\tau.
$$
包括自边，新增边保留各自独立的边种标号。取任意平方半径 $q$，在 $J'$ 的零场球面律下记
$$
       z_i=s_i^1+\mathrm i s_i^2,\quad M=z_F,\quad B=\sum_i H_i z_i^2,
          \qquad G_j(q)=\frac{\langle|M|^{2j}\rangle_q}{2^j j!}.
$$
在同一 $q$ 的真空圈表中，每枚圈的新增边数记为 $n_\gamma$，总数为 $n$，并设
$$
      x_\gamma=H\cdot T^\gamma/2,\qquad
      y_\gamma=d_0 n_\gamma,\qquad X=d_0 n .
$$
真空期望写 $\mathbb E_q$。有精确等式
$$
     \boxed{\quad
         \mathbb E_q\sum_\gamma(x_\gamma-y_\gamma)^2
                   =\frac\kappa8\langle |B-M^2|^2\rangle_q
                                       +\kappa d_0 G_1(q).
                 \quad}                                             \tag{1}
$$

具体地，用[路径乘积的符号](chain.md#乘子与标记)，写 $Y$ 为 $C_b=F^{\mathsf T}A(HA)^b F$、$b\ge0$ 和 $P_j=\operatorname{tr}((HA)^j)$、$j\ge2$ 的任意有限乘积，$A=(\operatorname{diag}(m)-J')^{-1}$，$H$ 在矩阵乘积中取对角。$d(Y)$ 为全部 $A$ 的枚数。每个因子给一枚指定圈，各枚互异，取有编号的和后再对真空作平均，规则为
$$
      \boxed{\qquad
            C_b\rightsquigarrow \frac{y_\gamma x_\gamma^b}{\kappa b!},
       \qquad
            P_j\rightsquigarrow \frac{x_\gamma^j}{\kappa(j-1)!}.
              \qquad}                                               \tag{2}
$$
得到的数就是该页的物理读数 $\mathcal I_q(Y)$。确实在一枚圈上求一次新增边标记导数，等于在 $-\kappa\log\det(L-sH)$ 中对 $\tau$ 取 $\tau\partial_\tau$，$L=\operatorname{diag}(m)-J'$。乘 $d_0$ 后得到 $\kappa F^{\mathsf T}(L-sH)^{-1}F$。取 $s^b$ 项即得开链规则。闭圈规则直接由原对数取 $s^j$ 项。不同圈的阶乘矩给乘积，限制到 $q$ 后仍是同一式子。同一枚圈上在不同新增边处取两次有序标记，得到
$$
        d_0^2\mathbb E_q\sum_\gamma n_\gamma(n_\gamma-1)
                              =\kappa\,\mathcal I_q(C_0^2).
$$
左侧对应 $d_0^2\tau^2\partial_\tau^2$ 作用在对数上。由[真实二荷的三项](unweighted.md#改权后的真实二荷)，
$$
    \mathcal I_q(P_2)=\langle |B|^2\rangle_q/8,\quad
    \mathcal I_q(C_1)=\langle B\bar M^2\rangle_q/8,\quad
    \mathcal I_q(C_0^2)=G_2(q)=\langle |M|^4\rangle_q/8 .
$$
合并及 $d_0\mathbb E_q n=\kappa G_1(q)$ 就给出 (1)。

## 按总数分组

令 $(b)_{\uparrow l}$ 和 $(b)_{\downarrow l}$ 分别为上升与下降阶乘。给定 $n$，含有新增边的各圈在这些边上的划分恰是 Ewens 参数 $\kappa$ 的排列圈。更具体地，给各新增边均匀编号，对任一给定的集合分拆 $\pi$，该分拆的概率为
$$
              \frac{\kappa^{|\pi|}\prod_{A\in\pi}(|A|-1)!}
                                    {(\kappa)_{\uparrow n}} .
$$
这是[切开新增边 (5)](../arrival/law.md#切开新增边)在一般半径的同一计数。沿新增边切开，全部 $n$ 段都是首尾为同一 $\ell$ 的指定配对路。给定 $n$，段的联合质量与连接次序无关，每枚排列圈额外付 $\kappa$。按 $l$ 枚编号形成一圈有 $(l-1)!$ 种顺序，得到分拆权。归一常数由逐个插入新编号计算，每次可在每个旧编号后插入或以权 $\kappa$ 新开一圈。这也说明均匀抽任意固定数目的不同编号，分拆仍用同一规则。

于是对 $d_1,\ldots,d_k\ge1$ 及 $d=\sum_l d_l$，
$$
    \mathbb E_q\!\left[
        \sum_{\gamma_1,\ldots,\gamma_k\ \rm 互异}
                \prod_l(n_{\gamma_l})_{\downarrow d_l}
                         \,\middle|\, n\right]
         =(n)_{\downarrow d}\,
              \frac{\kappa^k\prod_l(d_l-1)!}{(\kappa)_{\uparrow d}} .
                                                                    \tag{3}
$$
确实对抽出的 $d$ 枚编号，要求在每个指定组内同圈而各组间不同圈即可。

另由边种的生成式，
$$
     \mathbb E_q u^n
        =\left\langle
           \exp\left((u-1)|s_F|^2/(2d_0)\right)\right\rangle_q .
$$
右侧用的是整个 $N$ 维磁向量长度。故总数的单独分布是由 $|s_F|^2/(2d_0)$ 混合的 Poisson 数，特别有
$$
             d_0^d\mathbb E_q(n)_{\downarrow d}
                     =(\kappa)_{\uparrow d}G_d(q).                   \tag{4}
$$
这里用共同旋转不变性，$\langle (|s_F|^2/2)^d\rangle_q=(\kappa)_{\uparrow d}G_d(q)$。这一混合说明无需把原真空表与真实方向同时固定。

## 每个历史上的比较

以下取[改权前的二荷恢复](unweighted.md#取限与结论)的三维最近邻、偶周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、W、可积二荷牛顿纪录、$J',F,H$，使用同样取限次序。对任意使用完规定总剂量 $tH$ 的[自适应程序](flow.md#可依历史的程序)，$t>0$ 固定，记 $q$ 为末图半径表。对该程序原律或路径改权律的任意固定 $1\le p<\infty$，
$$
        \boxed{\qquad
               \|\mathcal I_q(Y)-G_{d(Y)}(q)\|_p\to0 .
                 \qquad}                                           \tag{5}
$$
这两个读数都在给定程序的全部已知历史以后计算。对确定的初始 $q=\mathbf1$，同一结论由[磁极点的二次型](../arrival/polemode.md#逼近磁极点)成立。也可在所有点速率参数为 $H_i$ 的程序里，对任意固定时段 $[0,T]$ 内的任意确定时刻同时取各个范数的上界。这里上确界只作用于范数。

先证对每个固定时刻成立。由 (1) 及末图二荷恢复，抽取历史再重抽真空的联合平均下 $\sum_\gamma(x_\gamma-y_\gamma)^2$ 趋零。$X$ 的各阶矩由 (4) 和未改权磁矩上界控制，改权时密度至多 $e^{tT_0}/P_t=O_t(1)$。而 $\sum_\gamma x_\gamma^2$ 的各阶矩由 $\langle |B|^{2j}\rangle_q$ 控制。具体地，在变换内展开各次方，要求属于同一圈的时间标记归一组，得到若干只有 $P_n,\ n\ge2$ 的乘积。也可更直接，给定全部圈后各圈独立染上 $N$ 个均匀实轴颜色。按[实轴分色](../traceaxis/color.md#一份公共的底层测度)，前两色总 $H$ 时间之差与 $\Re B$ 同律，给定圈表后其二阶矩为 $8\sum x_\gamma^2/N$。由条件 Jensen 和[未改权的上鞅界](unweighted.md#去掉路径改权)即得所需矩界。

在 (2) 中把每个 $x_\gamma$ 换成 $y_\gamma$。对每个次数至少二的因子，所有编号上的绝对差之和至多为
$$
       C_d\|x-y\|_{\ell^2}
          (\|x\|_{\ell^2}+\|y\|_{\ell^2})^{d_l-1}.
$$
用 $d_l$ 表该因子中的 $A$ 的枚数。一次的因子已经只读 $y$。其余因子求绝对值上界时可去掉编号互异条件，用 $X$ 和 $\sum x_\gamma^2$ 的固定多项式支付。由上述各阶矩界，替换误差在任意固定阶平均中都趋零。

再用 $d_0^{d_l}(n_\gamma)_{\downarrow d_l}$ 代替 $y_\gamma^{d_l}$。当 $d_l\ge2$，在全部编号上的绝对差之和至多为 $C_d d_0 X^{d_l-1}$，由 $0\le n^l-(n)_{\downarrow l}\le C_l n^{l-1}$ 得到。当 $d_l=1$ 无误差。由 (3)–(4)，替换后的条件期望正是 $G_d(q)$，证明 (5)。

最后说明固定区间内的时刻选择。若仍取速率 $H_i$，在程序到达任意确定时刻 $s$ 时，$\mathcal I_{q(s)}(Y)$ 和 $G_{d(Y)}(q(s))$ 都是非负上鞅读数，均值的下降率由[条件漂移式 (1)](chain.md#条件漂移和带跳量的条件漂移)及[初值界 (3)](jump.md#初始的路径乘积)控制。于是对 $s\le s'$，
$$
   \left\|\mathbb E[\mathcal I_{q(s')}(Y)\mid\mathcal F_s]
                               -\mathcal I_{q(s)}(Y)\right\|_1
          \le C_{Y,T}(s'-s)
$$
在充分靠后的图上一致成立，$G_d$ 亦然。$\mathcal F_s$ 是程序到 $s$ 为止全部已知资料。将 $s'$ 取比 $s$ 稍大的固定网格点，在 (5) 中先对该网格点条件平均，可得所有确定 $s$ 的一致一次平均结论。高阶结论用前述给定时刻各阶矩的统一上界插值。路径改权因子在 $0\le s\le T$ 上有统一上界，由[极点公式](../arrival/puncture.md#两份多项式)和去掉线性指数后沿正轴不增得到。

## 条件跳量的径向核

继续取速率参数 $H_i$。记 $x=|s_F|^2/2$，$D_s=H\cdot(\mathbf1-q(s))/N$。若 $k\ge0,\ j\ge1$，用[带跳量的条件漂移](chain.md#条件漂移和带跳量的条件漂移)，(5) 给
$$
  \mathscr J_j(C_0^k;q(s))
           =\frac{j!(\kappa+1)}{\kappa^j}G_{k+j+1}(q(s))
                                                   +o_{L^1}(1).
$$
误差在固定时间区间上一致，因接触上界由初值的趋零量控制。乘 $(\kappa)_{\uparrow k}$ 后，主项等于
$$
       \left\langle
          a x\int_0^1 \left(\frac{(1-b)x}\kappa\right)^j
                        (b x)^k\,\kappa b^{\kappa-1}db
                                \right\rangle_{q(s)}.
$$
确实把 Beta 积分写成 Gamma 函数之比即可。再用[磁矩的条件漂移 (2)](unweighted.md#取限与结论)，可见在所有固定次混合多项式测试下，条件漂移恰按
$$
           (D,x)\longmapsto (D+(1-b)x/\kappa,\ b x),
           \qquad \text{率 }a x,\quad b\sim\operatorname{Beta}(\kappa,1)
$$
的跳跃增量对当前 $x$ 的真实条件律取均值。若乘上 $D_s$ 的幂，可先在 $D_s$ 到达任意固定上界以前停下，因 (5) 的一次平均误差允许乘有界可预测权。这个识别仍是条件漂移式，不直接断言给定微观历史以后当前 $x$ 是 Gamma 变量。
