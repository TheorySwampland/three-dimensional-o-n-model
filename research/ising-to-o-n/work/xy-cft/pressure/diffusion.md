# 由活动高斯切口得到后验动力学判据

取有限格点最近邻 XY，允许边界任意，或其无限体积 Gibbs 态。$A,B$ 为内外两端，之间有宽壳 $H$。每点可以有独立的单点观测，记全表为 $Y$。允许覆盖整个间隙，以及另给内端、外端单点报告。以下是研究推导，待复核。要估计的量为
$$
   d=\mathbb E\|\mathcal L(A,B\mid Y)
                   -\mathcal L(A\mid Y)\otimes\mathcal L(B\mid Y)\|_{\rm TV}.
$$
采用[逐环放大](../screen/variation.md)的总变差约定。这一页没有预设格点的分离核密度矩、任意钉扎下的强混合或先验热迹。

## 一　混合边界与扩散尺度

在 $H$ 内取顺序排列的分隔格层 $J_0,\ldots,J_m$。给定相邻两层间的全部真角后，内外独立。对于单层的结论，要求每层自身分隔两端，且在选用的格层之间没有边跨越整个中间层。立方格可用最大范数的等距壳。全部端角及报告不必与 $H$ 有正距离。

先按真实律抽 $(Y,B)=(y,b)$。用 $H$ 上的混合概率
$$
        \nu_{y,b}=\tfrac12\mathcal L(H\mid Y=y,B=b)
                             +\tfrac12\mathcal L(H\mid Y=y).          \tag{1}
$$
观测已固定。两项只在外端处理上不同，内端及内域的条件 Gibbs 核相同。后文只要这一个随机混合，$b$ 不取上确界。

对 $H$ 上函数，定义
$$
 \mathcal D_{\rm rot}(g)=
       \sum_{i\in H}\int|\partial_{\theta_i} g|^2\,d\nu_{y,b},
 \qquad
 \mathcal D_{\rm site}(g)=
       \sum_{i\in H}\mathbb E_{\nu_{y,b}}
                 \operatorname{Var}(g\mid H\setminus\{i\}).
$$
前者是角扩散能量，后者对应每点单位速率的重抽。取观测为高斯或无观测，边权统一为 $\beta>0$。对任一模至多一、取值于 $[0,1]$ 的端点检验 $F=F(y,A,b)$，令
$$
       h(y,b)=\mathbb E[F(y,A,b)\mid y,b]
                         -\int F(y,x,b)\,\mathcal L(dx\mid y).
$$
对每个 $(y,b)$ 几乎处处，有某个只读 $H$ 内所选格层的光滑 $0\le g\le1$ 满足
$$
 \boxed{\qquad
       \operatorname{Var}_{\nu_{y,b}} g\ \ge\ \tfrac14 h(y,b)^2,
          \qquad
       \mathcal D_{\rm rot}(g)+\mathcal D_{\rm site}(g)
                                         \le C_\beta/m^2 .
       \qquad}                                                       \tag{2}
$$
这里选用 $m$ 个相邻层对 $(J_j,J_{j+1})$，各对均是由它们之间的全部边形成的完整切口。若只估计转动能量，允许任意单点先验以及独立报告，能量取所构造光滑函数的普通导数。

由 (2)，在 $\beta_\chi$ 固定形状的壳中，若 $m\asymp L$、$L$ 为格距倒数，只需两种能量中的一种满足
$$
   \sup_{0\le g\le1,\ \mathcal D(g)\le C_\beta/m^2}
                \operatorname{Var}_{\nu_{Y,B}}g
                        \longrightarrow0\quad\text{于概率}.          \tag{3}
$$
转动版本上确界只取光滑函数。此时 $d\to0$。事实上取使 $\mathbb E h=d$ 的检验，再用 (2) 及有界性即可。在有限格表上可用可数稠密函数取带任意小能量余量的上确界。也可用整个后验核对应的 Poincaré 常数为 $o_{\Pr}(L^2)$ 这一较强条件。只要约束常概率事件，趋零概率集上很慢的动力学不妨碍 (3)。

(3) 尚未对 XY 的弱观测证明。若按[有噪外壳](box.md)取 $t$，极限次序是先 $L\to\infty$ 再 $t\to\infty$。将 (3) 用于内外有缓冲的观测壳即可得[有号屏蔽 (S)](kernel.md)。若能在观测覆盖全部过渡段时给 (3)，还可用于单环总变差。给定 $y$ 后允许两端另有记录，只要没有改变下面切口两侧的条件独立性。

## 二　活动切口的精确能量

以下给出 (2) 的证明。固定 $(y,b)$，将 (1) 中两份壳分布延拓到包括 $A$ 的全表，取同一半半混合。用 $\mathbb E_*$ 表这个概率的期望，记 $D=F(y,A,b)$。这里 $b$ 在检验中固定，第二份样本的外端可以与 $b$ 不同。

对每条从 $J_j$ 指向 $J_{j+1}$ 的边 $e=(i,k)$，记 $u_e=s_i$、$v_e=s_k$。取 $\alpha>0$ 并读独立的二维标准噪声报告
$$
     T_e=\sqrt{\beta\alpha}\,u_e
                       +\sqrt{\beta/\alpha}\,v_e+N_e .
$$
设 $T=(T_e)_e$。由于
$$
      -\tfrac12|\sqrt{\beta\alpha}\,u_e+
                    \sqrt{\beta/\alpha}\,v_e|^2
         =-\tfrac\beta2(\alpha+1/\alpha)-\beta u_e\cdot v_e ,
$$
给定 $T$ 后每条跨边精确消去，余下的场逐点分离。条件于 $T$ 的内端核在两份样本之间相同，也与整个右侧独立。这个切口与[一谐波增量](../channel/cut.md)使用同一种内外分离目的，改成每条跨边一对实数即可精确分离。

写
$$
       f_\alpha(T)=\mathbb E_*[D\mid T],\qquad
       q(\alpha)=\mathbb E_* f_\alpha(T)^2 .
$$
有
$$
  \nabla_{T_e} f_\alpha
      =\sqrt{\beta\alpha}\operatorname{Cov}_*(D,u_e\mid T),\qquad
  q'(\alpha)=\frac1\alpha\mathbb E_*\sum_e|\nabla_{T_e}f_\alpha|^2 .
                                                                    \tag{4}
$$
第一式来自条件似然微分，因 $\operatorname{Cov}_*(D,v_e\mid T)=0$。为证第二式，把 $T$ 写为 $M_\alpha+N$。将 $q$ 写成条件分子的平方除以密度，再对 $\alpha$ 求导。对分子密度的导数为 $-\operatorname{div}_T[p_T\,\mathbb E_*(D M'_\alpha\mid T)]$，对密度本身去掉 $D$。分部积分得到 $2\mathbb E_*[\nabla f_\alpha\cdot\operatorname{Cov}_*(D,M'_\alpha\mid T)]$，后一个向量恰为 $\nabla f_\alpha/(2\alpha)$。固定格表与紧精度区间下，信号和其导数均有界，分部积分的边项由高斯尾消去。

设 $q_j=\mathbb E_*\mathbb E_*[D\mid J_j]^2$。在链
$A-J_j-T-J_{j+1}$ 中沿顺序做预测，得
$$
                      q_{j+1}\le q(\alpha)\le q_j .
$$
这里 $A-J_j-T$ 用原分隔，$A-T-J_{j+1}$ 用消边。由 (4)，
$$
             \int_1^2 \mathbb E_*\|\nabla f_\alpha\|^2\,d\alpha
                            \le 2(q_j-q_{j+1}).                     \tag{5}
$$
这个差是有界检验的均方预测损失。对全壳望远镜求和至多为一。

## 三　撤去辅助高斯

固定原角后，定义
$$
        g_j=\int_1^2 \mathbb E_N f_\alpha(M_\alpha+N)\,d\alpha,
                    \qquad g=\frac1m\sum_{j=0}^{m-1}g_j .
$$
每个 $g_j$ 在两份壳分布下的期望差恰为 $h(y,b)$，因为 $f_\alpha$ 在给定 $T$ 后确实给两份概率中同一个内端条件期望。故混合方差至少有 $h(y,b)^2/4$。每个端点最多出现六次，$\alpha\in[1,2]$，由链式法则、Jensen 及 (5)，
$$
      \mathcal D_{\rm rot}(g_j)\le C_\beta(q_j-q_{j+1}).
$$
不同 $g_j$ 的梯度在任一点至多重叠两次。平均后即给 (2) 的转动能量界。

在任一活动点，固定其余壳内角。若所用层对均严格在 $H$ 的内部，则该点条件律是圆上的 von Mises 密度，作用为单一外场点积，场还包括高斯报告。对这种密度 $p$，旋至在 $0$ 最大，$p$ 沿 $[0,\pi]$、$[0,-\pi]$ 各自不增。单侧有
$$
       \int_0^\pi |g(\theta)-g(0)|^2p(\theta)\,d\theta
        \le \pi^2\int_0^\pi |g'(\theta)|^2p(\theta)\,d\theta ,
$$
由先在 $[0,\theta]$ 用 Cauchy，再换积分次序即得。另一侧相同，故条件方差由角导数能量控制。即使活动点贴住 $H$ 边界，也可将其余邻边全部先去掉作比较，密度相对只含独立单点场的 von Mises 律在 $e^{\pm12\beta}$ 之间，因邻边作用总和的绝对值至多 $6\beta$。故取常数倍仍得单点能量界。证明 (2)。

## 四　保留任意宽度的层

还可以只取 $m+1$ 个分隔格层，彼此不必相邻，允许层间任意宽度及任意逐点观测。对每一层 $J_j$，$0\le j<m$，指定一个包含该层但不接触其它所选层的块 $D_j\subset H$，其热浴能量为
$$
       \mathcal D_{\rm block}(g)=\sum_{j<m}
           \mathbb E_{\nu_{y,b}}\operatorname{Var}
                         (g\mid H\setminus D_j).
$$
此时 (2) 有一个不要求导数的版本。令 $g_j=\mathbb E_*[D\mid J_j]$，每项期望差仍为 $h(y,b)$。对 $g=m^{-1}\sum_j g_j$，有
$$
 \begin{aligned}
      \mathcal D_{\rm block}(g)
       &\le m^{-2}\sum_{j<m}
           \mathbb E_*\operatorname{Var}(g_j\mid J_{j+1})\\
       &= m^{-2}\sum_{j<m}(q_j-q_{j+1})\le m^{-2}.
 \end{aligned}
$$
可以对若干错开分界的块重复。更具体地，若各块涉及至多 $k$ 张连续所选层，每层属于至多 $k$ 个块，均不含最后一层，则整组能量至多 $k^3/m^2$。对每个块只取其所影响的和，用 Cauchy 后逐层向该块之后的第一张所选层作预测。对损失 $q_i-q_{i+1}$，有贡献的块均含第 $i$ 层，因其涉及的层连续。每块至多 $k$ 项，每项使用 Cauchy 系数至多 $k$，故一个直接上界为 $k^3/m^2$。若各层至多属于一个块，上界改为 $k^2/m^2$。

因而只需定量排除有界、常方差、重抽时能量为扩散尺度或更小的壳函数。等价的逆向障碍是若 $d$ 沿某列不趋零，这样的慢函数以正概率出现。它们由各分隔层对同一个内端检验的预测取平均得到。这个构造没有给出三维临界 XY 的后验动力学下界。
