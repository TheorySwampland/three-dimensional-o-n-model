# 用原格的一荷与二荷比选白表精度

**原格推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。这里把[真壁稀释](../fractal/block.md)、[撤去壁边再放回](../fractal/fill.md)、[按剩余信息计费](../fractal/gain.md)中按两个确定幂选择的计划改为按实际尺度比选择。不要求磁场全列收敛或指数存在。以下两点贯穿取参。给定一对原格半径，所有参数都在抽场、选位置和生成噪声**以前**确定。同一对半径内的全部档位要使用一组可相乘的真实尺度比。

## 单步的原格输入

记 $g_r=a_r^2$ 为全格轴向点积，$b_r$ 为轴向真二荷二点的平方根，$X_r$ 为普通盒和。由[普通增长的两侧幂](../operator/drop.md)、[真二荷的区间增长](../aperture/interval.md)、[普通历史](../pole/history.md)，有固定 $\alpha>0$ 使
$$
  X_R\asymp R^3g_R,\qquad
  (R/r)^{1+\alpha}\lesssim g_r/g_R,\qquad
  (R/r)^\alpha\,g_r/g_R\lesssim b_r/b_R\lesssim (R/r)^{3/2-\alpha}
                    \qquad(1\le r\le R).                            \tag{1}
$$
可减小 $\alpha$。另有[柱曲率界 H](../column/history.md#只检验真二荷磁化率)和[正场检验 U](annulus.md)。

单步使用如下[真壁的平方根近似 (5)](../fractal/block.md#检查长度比的限制)的原格版本。半径 $s<l<D_0$，令 $C$ 为 $Q_l$ 整表，$H_0$ 为 $\partial Q_{D_0}$ 真角。以 $\mu$ 为参考自由律，$h_l$ 为外壁接成一个自由角后的首荷向量密度。对任意 $\xi>0$、固定 $p<\infty$，存在只读外壁的二维向量 $v$，$|v|\le1$，使
$$
 \begin{aligned}
   \big\|\mathsf H^2\big(\mathcal L(C\mid H_0),
              (1+2h_l^{\mathsf T}v(H_0))\mu_C\big)\big\|_p
      &\lesssim_{\xi,p}
            (D_0/l)^\xi (b_{D_0}/b_l)^2\,g_l/g_{D_0},\\
     \|h_l\|_\infty&\lesssim a_{D_0}/a_l,\qquad
     \|\mathbb E[h_l\mid s_{Q_s}]\|_\infty\lesssim a_{D_0}/a_s .
 \end{aligned}                                                      \tag{2}
$$
$\mathsf H^2$ 为平方 Hellinger 距离。这里 $s_{Q_s}$ 是小盒的真角。[原格接线与真盒条件密度 (4)、(6)](../aperture/kernel.md#内表的一项主积)同时在全格和半径 $128D_0$ 的局部自由参考上给出 (2)，允许 $\xi=0$。同一结果还给[试读线性窗的一阶系数 (4)](../fractal/relay.md#一阶的共同系数)的最小奇异值至少为 $c\omega_* a_{D_0}/a_l$。下文核算从这些输入到整张表的代价。

## 结论与精度

$r$ 为二幂，$N=R/r$，取 $N$ 充分大且 $r\ge N^{2\sigma}$，$\sigma>0$ 为后面选取的小常数。取固定充分小的 $\varepsilon>0$。写
$$
       L(R,r)=N^{2\varepsilon}\frac{b_r/g_r}{b_R/g_R},\qquad
       L_+(R,r)=N^\varepsilon L(R,r).
$$
在[条件信息预算](../fractal/gain.md#条件信息预算)及其[局部自由图版本](../fractal/local.md#完整区域)的假设下，采用本页下述真盒计划 $\mathcal A$、磁窗计划 $\mathcal B$。$T,S$ 联合只读 $U$ 外的真角和独立随机数，$U$ 包含任一可能中心周围的全部母盒和试读区域。写 $Z=s_U$，$J=I(T:Z\mid S)$。要求有固定 $c>0$、$\kappa_0\ge0$，对每个事件 $\mathcal E$，
$$
             \mathbb E[\mathbf1_{\mathcal E}\,
                      i(T:Z\mid S)_+]
                         \le C N^{\kappa_0}\Pr(\mathcal E)^c ,
$$
$i$ 为信息密度。$Y$ 是 $U$ 中任意预定的逐点独立双轴高斯报告，点总精度至多 $C_* L_+(R,r)/X_R$。则有统一 $\eta>0$，对任意预定 $K$，
$$
 \boxed{\quad
       I(T:\mathcal A\mid S,Y)
            \le I(T:\mathcal B\mid S,Y)
                        +C_K N^{-\eta} J+C_K N^{-K}.
       \quad}                                                       \tag{3}
$$
若另在含全部试读窗支撑的预定点集 $W_0\subset U$ 上给独立高斯报告 $Y_t$，精度 $t f_i^2 L(R,r)/X_R$，$1/2\le f_i\le2,\ 1\le t\le2$，则
$$
 \boxed{\quad
    \int_1^2 I(T:\mathcal A\mid S,Y,Y_t)\,dt
                           \le C_K N^{-\eta} J+C_K N^{-K}.
       \quad}                                                       \tag{4}
$$
这里 $U,W_0,Y$ 的设计及 $T,S$ 的规则均在候选计划以前确定，且与 $t$ 无关。$\eta$ 与 $K,c,\kappa_0$ 无关。这两式分别用于有任意底表时的一次替换和去掉真角附近白报告后的第一次分隔。

## 逐档取值

对 $0\le x\le1$ 以 $r_x=\lfloor rN^x\rfloor$ 记当前半径。定义
$$
       Q(x)=\log_N(g_r/g_{r_x}),\quad D(x)=\log_N(b_r/b_{r_x}),
              \quad P(x)=2D(x)-Q(x) .
$$
与各半径相差固定倍的值在这些对数上只差 $O(1/\log N)$，以下统一记为 $o(1)$。若 $y\ge x$，用 $\Delta Q=Q(y)-Q(x)$ 等记号，(1) 给出
$$
  (1+\alpha)(y-x)-o(1)\le\Delta Q,\qquad
  \Delta Q+\alpha(y-x)-o(1)\le\Delta D\le(3/2-\alpha)(y-x)+o(1).
                                                                    \tag{5}
$$
所以 $\Delta P\le(2-3\alpha)(y-x)+o(1)$。取
$$
          d=D(1)+\varepsilon,\qquad
          k(x)=P(x)-\varepsilon x,\qquad
          m=d-Q(1)+\varepsilon .
$$
这样 $N^m=L(R,r)$。$d\le3/2-\alpha/2$，$m$ 在固定的正紧区间 $[m_-,m_+]$ 内，$k(x)-Q(x)\ge\alpha x-o(1)$。取固定小步长 $h=1/J_0$，$x_j=jh$，在首个 $k(x_j)\ge d+\varepsilon$ 处停止，称为 $x_f$。由 $k(1)-d\ge\alpha-2\varepsilon-o(1)$ 及 (5)，$x_f$ 与零、一都有仅依赖 $\alpha$ 的正间隙。大 $N$ 时每步 $\Delta k>0$，实际保留概率取 $N^{-\Delta k}$。

存在只依赖 $\alpha$ 的 $c_0>0$，使在整个 $[0,x_f]$ 上，
$$
 \begin{aligned}
      d-3+3x-Q(x)+2\varepsilon&<-c_0,\\
      2d-3+3x-Q(x)-k(x)+2\varepsilon&<-c_0,\\
      2d-3+3x-2k(x)&<-c_0 .
 \end{aligned}                                                      \tag{6}
$$
第二式左边等于 $2[D(1)-D(x)]-3(1-x)+(4+x)\varepsilon$，由 (5) 有严格负上界。第三式由 $k(x)\ge Q(x)-o(1)$。第一式只需在 $x_f$ 检查，因 $3x-Q(x)$ 在 $o(1)$ 误差内不降，而 $k(x_f)-d\le\varepsilon+2h+o(1)$。先固定 $\varepsilon$ 足够小，再令 $h$ 充分小。这里没有把不相邻区间的上、下幂当作同一个指数。

## 候选位置和旧磁窗

用步长 $r$ 的格网，取每轴 $g=\lceil N^{1-d/3}\rceil$ 个小胞作大块。预选 $O(N^d)$ 座不交大块，在每块内独立均匀选一小胞中心。按[间距与避壁](../fractal/near.md#适用于整盒中心的禁区)舍弃冲突者及靠壁者。实际保留中心间距至少 $c r N^{1-d/3}$，距档位 $x_j>0$ 的格壁至少 $rN^{x_j-\sigma}$，壁网格边长取 $r\,2^{\lfloor x_j\log_2 N\rfloor}$。所用尺度都以 $r$ 为最小网格，只需在 $O(N^3)$ 个相关位置查数量。$\mathcal A$ 给这些中心半径 $r$ 内的真角。对每个中心独立地按上述概率逐档留存，首次失败在 $x\to x+h$ 时只读[截断双位磁窗](../fractal/buffer.md#条件与结论)，窗的尺度、振幅和系数取
$$
       l\asymp rN^{x+\epsilon h},\qquad
           \omega_*=N^{-\epsilon h/4},\qquad
              \lambda_*=\omega_*/a_l ,
$$
$0<\epsilon\ll\varepsilon$ 固定。试读窗与[一步的几何](../fractal/relay.md#一步的几何和历史)一致。全程留存时终表不读。$\mathcal B$ 包含各停止读数及计划，独立的计划在比较双方均可公开。

在[每档的局部计数 (3)](../fractal/thin.md#计划中的局部计数)中将 $R$ 换成 $N$、长度 $N^x$ 换成 $rN^x$、$\kappa x$ 换成 $k(x)$。即到 $u$ 档的中心在半径 $rN^t$ 中的期望计数上界用
$$
                  H_u(t)=N^{d-3+3t-k(u)} .
$$
始终只对不同中心使用独立性。由 (6) 第三项和 (5)，存在固定小 $\gamma>0$，使档位相差至多 $\gamma$ 的不同留存中心，距至少 $rN^{\max(u,v)+\gamma}$，除去概率为固定负幂的计划。确实违反者的期望至多
$C N^{2d-3+3\max(u,v)+3\gamma-k(u)-k(v)}$，原始间距内直接为空。其余单点及点对计数由该文的 Chernoff 和不交点对抽取原样成立，因为每中心的留存概率正是 $N^{-k(u)}$。失败计划只在其首次被发现的档处理。

验证[旧磁窗的两项平方和](../fractal/thin.md#当前墙内的旧磁窗)。固定当前档 $x$，下一档 $z=x+h$。在本母盒内已停止的旧窗，其档位 $u<x-\gamma$，只须 $h<\gamma/4$。所有系数允许 $N^{O(\epsilon+\xi+\sigma)+o(1)}$ 的因子，$\xi$ 为固定小的计数余量。$g_r\lambda_i^2\le N^{Q(u)+O(\epsilon)+o(1)}$。每一旧档的均值平方和以及与试读窗的交叉平方和至多
$$
                    C N^{Q(u)-Q(x)}[1+H_u(z)] .
$$
常数项有负余量，计数项的指数至多 $d-3+3x-Q(x)+3h+o(1)$。对两枚旧窗，取两窗尺度及间距的最大值 $\asymp rN^t$，每一对给出的平方费用至多
$$
                     C N^{Q(u)+Q(v)-2Q(t)} .
$$
用该文 (3) 的四种计数。常数项因两档分离或位置分离有固定负余量。乘 $H_u(t)$ 后的指数至多 $d-3+3t-Q(t)+o(1)$，$H_v(t)$ 同理。最后一项的指数至多
$$
              2d-6+3z+3t-2Q(t)+o(1)
                 \le 2[d-3+3x_f-Q(x_f)]+o(1).
$$
末步用 $3t-2Q(t)$ 在 $o(1)$ 误差内不降。各项均有固定负余量，$O(\log N)$ 个距离档数可吸收。逐个对角由 $\omega_*^2$ 控制。给壁后的逐腿上界只用全正一臂 $\lesssim a_l$、全格点积及复 Wick，见[壁角下的逐腿比较](../fractal/buffer.md#真壁下的逐腿估计)。


## 暂撤壁边与一次替换

取当前母盒边长 $D_*\asymp rN^{z}$。用[两道壁的扩张](../fractal/fill.md#每次只撤当前位置附近的窄带)，在当前活跃通道 $A$ 外扩出内壁 $X$，以母盒壁为 $Z_*$，本步暂撤距离两壁至多 $w/32$ 的逐点高斯，其中 $w=rN^{x-\sigma}$。保留其余报告。先有母盒内及试读点到所用壁的几何条件，因试读窗在 $x+\epsilon h$ 档，稍早档停止的窗直径及到中心的偏移和至多 $C rN^{x-(1-\epsilon)h}=o(w)$。

点精度总上盖记为 $u_+=C_*L_+(R,r)/X_R$。对于[含高斯行的联合似然 (1)](../fractal/white.md#似然条件)，增加的均值平方和至多
$$
         C u_+ D_*^3 a_{\lfloor c w\rfloor}^2
            \le C N^{d-3+2\varepsilon+3x-Q(x)+3h+2\sigma+o(1)} .
                                                                    \tag{7}
$$
这是用 $X_R\asymp R^3g_R$ 和 $g_R/g_r=N^{-Q(1)}$ 消去 $Q(1)$。由 (1) 有 $\sum_{Q_{C D_*}}G_\infty(i)^2\lesssim D_*^3 g_{D_*}^2$，因为 $g_l/g_{D_*}$ 所需的幂严格小于 $3/2$。故新增高斯的点对平方和至多 $C(u_+D_*^3 g_{D_*})^2$。高斯与旧窗的交叉平方和至多 $C u_+D_*^3 g_{D_*}\sum_i \lambda_i^2 g_{D_*}$，后一个和由旧窗计数有界。新窗另有 $\lambda_*^2 g_{D_*}\lesssim1$。这些项也均有固定负余量。

由 (6) 首行，以上可取[预置白表条件](../fractal/white.md#计入新增的所有行)的 $b>0$ 与充分小的 $h$ 无关。对角小量 $b'>0$ 可依赖固定档宽。上述似然、试读及截断的推导在设定格点后只用这些平方和，因而内壁后验的变差改动及试读均值改动至多 $C N^{-b/2}$，除去概率可取任意负幂的坏输入。

在 (2) 中取内宽 $s\asymp rN^x$、试读尺度 $l\asymp rN^{x+\epsilon h}$ 与 $D_0\asymp rN^{z-\sigma}$。则
$$
      \log_N\big[(D_0/l)^\xi(b_{D_0}/b_l)^2 g_l/g_{D_0}\big]
               \le -P(z)+P(x)+C(\xi h+\epsilon h+\sigma)+o(1)
               \le -[k(z)-k(x)]-\varepsilon h/2
$$
对充分大的 $N$ 成立，先使 $\epsilon,\xi$ 充分小，再使 $\sigma/h$ 充分小。另一方面令 $M_*$ 为[两坐标的试读系数](../fractal/block.md#增加旧回答)，由 (2) 的小盒投影及一阶系数，
$$
        \|\mathbb E[h_l\mid X]\|_\infty \|M_*^{-1}\|_{\rm op}
              \lesssim \frac{a_l}{a_s\omega_*}
                          \lesssim N^{-\epsilon h/4+o(1)} .
$$
取 $h$ 足够小使 $k(z)-k(x)+\varepsilon h/4<b/2$，$\sigma$ 最后确定。把 (2) 投影到 $Z_*$ 及内壁，加入其余报告后，在去掉概率为任意指定负幂的输入以外，平方 Hellinger 误差至多 $N^{-[k(z)-k(x)]-\varepsilon h/4}$，试读均值误差至多这个量的平方根乘常数。有限图中取局部自由参考，给定局部外壁后的内核不变。坏输入的边缘概率只需从参考向实际图作一次[删边上盖](../fractal/local.md#只在辅助壁用一次自由参考)。

故[平方响应比较](../transmission/compare.md#平方响应比较)中，可把试读项与母壁项的系数分别提高到 $1-p_x,p_x$，其中 $p_x=N^{-[k(z)-k(x)]}$。确实前者原系数趋零，后者为 $o(p_x)$。于是给定其余历史 $\mathcal D$，暂不读所撤的高斯 $W$ 时，
$$
    I(T:A\mid\mathcal D)
       \le(1-p_x)I(T:B_*\mid\mathcal D)
                       +p_x I(T:Z_*\mid\mathcal D)+C_K N^{-K},
$$
$B_*$ 为该步试读窗。这里及下文的 $K$ 可按需预先放大。对于坏输入，若判定依赖实际资料，使用[条件坏集的费用](../fractal/gain.md#条件坏集)，条件信息密度的假设恰给期望上界 $C N^{\kappa_0}\Pr(\mathcal E)^c$，另加坏位的二元熵。坏位只须由 $U$ 的真角及报告私有随机数给出。核比较在给定外壁及母盒内的旧报告后判定，使用的外壁在 $U$ 内，没有用到目标的真实回答。

## 恢复高斯的总费用

按[两壁放回时的链式法则 (3)](../fractal/fill.md#放回时只付一项)，上述条件共同改成 $(\mathcal D,W)$，另付一项 $I(T:W\mid\mathcal D,A)$。每个被撤点附近半径 $c w$ 的开盒只含逐点高斯资料，由 (7) 有 $u_+ X_{\lfloor c w\rfloor}\lesssim1$。在这一盒给定外壁，利用[匹配预测 (4)](../witten/lattice.md#模型与位置)，其条件只需 (1) 及 H 给出的全正一臂上界。具体取 $\nu<3/4$ 使 $g_s/g_t\lesssim(t/s)^{2\nu}$ 于 $s\le t$。该文的 $g$ 是 $\sqrt{X_s/s^3}\asymp a_s$。因此[再读一张局部真壁 (2)](../fractal/gain.md#再知道一张局部真壁的费用)及沿白表的高斯信息微分给
$$
     I(T:W\mid\mathcal D,A)
              \lesssim_p u_+ D_*^3 a_{\lfloor c w\rfloor}^2
                                             J^{1-1/p}
                   \qquad(p>1\text{ 固定}).
$$
此处 $J$ 仍是给定原始 $S$ 后、整个 $U$ 能提供的剩余信息。每档活跃数的期望至多 $C N^{d-k(x)}$。乘进 (7) 后指数为
$$
        2d-3+2\varepsilon+3x-Q(x)-k(x)+3h+2\sigma+o(1),
$$
由 (6) 次行统一小于某个负常数 $-\eta_0$。计划失败或终档仍留存的概率至多 $C N^{-\eta_1}$，后者用 $k(x_f)\ge d+\varepsilon$。这两类按独立计划计，费用为 $C N^{-\eta_1}J$。每步只检查此前的计划，未看后续的留存结果。所有成功步的加法余项按至多 $O(J_0 N^d)$ 步支付。

迭代后，若 $J\ge N^{-2K}$，取 $p>4K/\eta_0$，则 $N^{-\eta_0}J^{1-1/p}\le N^{-\eta_0/2}J$。否则按数据处理直接付 $J$。减小 $\eta$ 即得 (3)。

## 最终磁窗与精度区间

在 (3) 右端将未入选的候选位置也按相同规则独立配备磁窗，给出这些额外读数只增大右侧费用。补完以后，各大块的候选位置及档号均可延迟到该块将被读时才公开。随机排列后，若还余 $k$ 块，则对下一位置 $o$ 的均匀窗有
$$
       \mathbb E_o f_{oj}(i)\lesssim \frac{N^d}{k R^3},\qquad
       \mathbb E_j\lambda_j^2\lesssim
              g_r^{-1}\sum_{x<x_f}N^{Q(x)-k(x)+O(\epsilon h)+o(1)}
                       \le \frac{C N^{-Q(1)+\varepsilon/3}}{g_R}.
                                                                    \tag{8}
$$
首式按步长 $r$ 的网格和各大块内 $g^3$ 个候选求和，次式用进入该档的实际概率。旧表的设计不得透露后续位置。给定前缀和固定资料，以 $e_i(t)$ 表再给 $T$ 的预测增量的平方期望，目标为 $s_i$。由[掩膜上的高斯信息微分](../fractal/gain.md#一张任意掩膜的-fisher-费用)，
$$
            \int_1^2\sum_{i\in W_0} e_i(t)\,dt
                               \lesssim J X_R/L(R,r).
$$
在每个前缀上以[单个线性磁窗 (5)](../fractal/fisher.md#任意历史后的线性读数)计费，按 (8) 相乘再对 $k$ 求和。因 $X_R\asymp R^3g_R$，总费用除去可任意小的负幂余项，至多为
$$
     C J\log(2+N)\frac{N^{d-Q(1)+\varepsilon/3}}{L(R,r)}
                         = C J\log(2+N)N^{-2\varepsilon/3}.
$$
故 (4) 成立。若改成在指定大壳上每点精度为一条绝对连续非降曲线，影响本次读取的全部试读位置上该导数至少为 $c_* L(R,r)/X_R$，且各点精度不超过 $C_* L_+(R,r)/X_R$，同一 Fisher 求和只需换固定常数。允许在壳的其余位置同时变化，前提是对该参数积分时保留的磁窗前缀及外部已读记录不随它变化。

最后给定希望使用的任意大 $L$，对充分大的 $R$，可选二幂 $r$ 使
$$
       L\le L(R,r)\le C L,\qquad
       (L/C)^{1/m_+}\lesssim N\lesssim (C L)^{1/m_-},
               \qquad r\ge N^{2\sigma}.                            \tag{9}
$$
由不超过 $R$ 的最大二幂开始，每次减半 $r$，取首次 $L(R,r)\ge L$。固定倍率下 $g,b$ 均可比，故上冲有界。由 (1)，$N^{m_-}\lesssim L(R,r)\lesssim N^{m_+}$，可预先放宽 $m_-,m_+$。因此所需 $N$ 在仅依赖 $L$ 的固定区间内，只要 $R$ 大于 $L$ 的一个固定幂即可。这个选择只依赖公用的全格零场尺度，不依赖所给白表或实际样本。
