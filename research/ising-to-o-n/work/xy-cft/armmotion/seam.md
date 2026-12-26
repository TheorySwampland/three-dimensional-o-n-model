# 从面角细管到物理网的局部去缝

**研究推导，待复核。** 取[物理平面与时空局域网](boost.md)。对开平面片 $V$ 和相对闭缝 $\Gamma$，目标为
$$
                  \boxed{\qquad
                  \mathcal R(V\setminus\Gamma)=\mathcal R(V).
                         \qquad}                                    \tag{1}
$$
本页给一个只涉及**经典面角**的充分条件。对任意直缝和圆缝条件均由[图上的细管](../guard/arc.md)满足。允许 $V$ 无界，允许在已经去掉其它缝后逐条使用。不以磁压缩保持两个相接区域的算子乘法为前提。

## 所需的两项面角估计

由可加性，只须在每个缝点附近取小的坐标开方片 $V$。令 $\Gamma$ 在这里为固定直线段或圆弧的局部部分，先将曲线延至 $V$ 的边界之外，要求它在某一方向上为有界斜率的 Lipschitz 图。对端点处可用延长段，去掉更多点的结论蕴含所需结论。记 $W_h$ 为该固定有限段宽 $h$ 的闭邻域。以 $1/N$ 为格距，先送 $N\to\infty$，再令 $h\downarrow0$。所有信息均为真角经典信息，$\Pi$ 为整面。

* 取任意 $b>0$，$A\subset W_h$ 与 $B$ 正离至少 $b$。要求
  $$
                           I(A:B)\longrightarrow0 .                 \tag{2}
  $$
  只需 $B$ 也在面上，可无界。任意直缝和圆弧由[图上的原格真角细管 (2)](../guard/arc.md#原格真角细管)给出。
* 若 $H$ 为任一平面区域，$A\subset H\cap W_h$ 距 $H^c$ 至少 $b>0$，则
  $$
                     I(A:H^c\mid H\setminus W_h)\longrightarrow0.   \tag{3}
  $$
  这是[同一条缝的多次平移](../guard/translate.md#同一条缝的多次平移)。对本页的图直接沿竖向在 $[0,b/8]$ 中取固定个数互异的平移，取整到格点。各平移图之间的正距由竖向差除以 $\sqrt{1+\operatorname{Lip}^2}$ 给出。多份细带在固定单位片上遗漏的总面角数仍为 $o(N^2)$，因此该证明中的[稀疏双孔](../guard/translate.md#稀疏双孔)及其余各项原样成立。此处不需要 (2)。

## 有界磁乘子

在 $\overline E\subset V$ 的有界方片 $E$ 上取任一一致有界真角函数 $u$，使 $[u]\Omega$ 在磁空间中。则
$$
                         b(u)\in\mathcal R(V\setminus\Gamma).       \tag{4}
$$
取 $\overline E\subset H\Subset V$，置 $J=H\setminus W_h$，$A=E\cap W_h$。由[稀疏漏面的整面预测](../separated/aperture.md#整面预测)及[每个磁聚点的版本](subsequence.md)，有
$$
                     \|u-Q_{\Pi\setminus W_h}u\|_2\longrightarrow0 .
$$
$Q$ 表真角条件平均，$L^2$ 范数先沿同一格距超滤。$u$ 由 $J,A$ 读取，而 $\Pi\setminus W_h$ 只用 $J,H^c$。按 (3) 与条件 Pinsker，$\|(Q_{J\cup H^c}-Q_J)u\|_1\to0$，有界性给二阶收敛。故 $\|u-Q_Ju\|_2\to0$。固定 $h$ 时 $Q_Ju$ 支在 $V\setminus\Gamma$ 的紧内子集，故其物理压缩由[有限格形生成](../cofinal/exterior.md)属于右边。按[共同漏盒的分离](../cofinal/open.md#一个共同的小开盒)提升到强星极限，即得 (4)。没有要求 $Q_J$ 本身保持磁空间。

## 带缝的单枚条件投影

取同心方片 $D\Subset E\Subset V$，置 $Z=E\setminus D$，$R=\Pi\setminus E$。半径取[正则参数](../cofinal/reset.md#半径的选择)，并令曲线与各边只交于有限个点。直线与边共线的例外半径可避开。以
$$
                m=p(dD\mid Z),\qquad
                T_D=|\sqrt m\rangle\langle\sqrt m|_D
$$
记由 $Z$ 控制的真实量子投影，$p$ 为面角律。下面证
$$
                            b(T_D)\in\mathcal R(V\setminus\Gamma).
                                                                    \tag{5}
$$
对每个小 $w>0$ 选有限格形 $B\Subset C\Subset D\setminus\Gamma$，使
$$
        S=D\setminus B
              \subset W_w\cup\{x\in D:\operatorname{dist}(x,Z)<w\}.
                                                                    \tag{6}
$$
只须用足够细的坐标格网覆盖右侧补部，再作两次小增厚。$B,C$ 均可不连通。令 $J=C\setminus B$，$P=E\setminus C$，取使 $C,J,E\setminus B$ 有正则角投影的参数。具体可沿固定格形的外增厚方向取 $C$，内缩方向取 $B$，各留严格余量。用[格形的单调参数](../cofinal/shape.md#投影不增加物理支撑)及 Fubini 即可。格形个数及费用在本步允许依赖 $w$。

比较两份投影 $T_B,T_0$，它们在 $B$ 上分别使用
$$
            m_B=p(dB\mid S,Z)=p(dB\mid J,P),\qquad
            m_0=p(dB\mid J).
$$
设 $k=m_B/m_0$。用[固定距离带的条件振幅](../cofinal/collar.md#一端有界的面角振幅)，将 $B$ 看成一端，$P$ 为另一端，$J$ 包含二者之间的整道近带，$E$ 外真角不读取。由[条件密度的磁性](../cofinal/reset.md#分离两侧条件密度的磁性)知 $E_p\log k\le C_w$，$a_M=\min(\sqrt{k},M)$ 在真律下为有界磁函数。故由 (4) 及[有界磁乘子的约化](../cofinal/reset.md#有界磁乘子可移过中间的压缩)，
$$
         b(a_M T_0 a_M)=b(a_M)b(T_0)b(a_M)
                          \in\mathcal R(V\setminus\Gamma).
$$
这里 $T_0$ 的全部支撑在 $C$，故由有正余量的格形生成即可，无须把不连通的 $B$ 分成一组条件独立块。按每个 $J,P$ 的取值，$0\le a_M\sqrt{m_0}\le\sqrt{m_B}$，所以夹出的投影近似是正收缩，且
$$
     \|(a_M T_0 a_M-T_B)\Omega\|^2
         \le 4p(k>M^2)
         \le 4(C_w+1/e_{\rm nat})/\log M^2 .
$$
此为两枚秩一算子在各纤维的算子范数平方上盖，再按纤维权平均。因此固定 $w$ 送 $M$ 后，用共同漏盒即有
$b(T_B)\in\mathcal R(V\setminus\Gamma)$。

最后使 $w\downarrow0$。在
$$
              q=p(dZ)p(dD\mid Z)p(dR\mid Z)
$$
的 $L^2$ 中，$T_D$ 和 $T_B$ 分别是给定 $Z,R$ 和 $Z,R,S$ 的条件平均，真空为 $\sqrt{dp/dq}$。按[去缝的条件投影 (4)–(5)](../cofinal/reset.md#除去网格)，将此振幅用 $u(D,Z)v(R,Z)$ 的有限和逼近，$u,v$ 均为有界磁函数。只须在真律下证
$$
                         \|(Q_{Z\cup S}-Q_Z)u\|_2\to0.              \tag{7}
$$

取 $\delta>0$ 固定，将 $Z$ 先扩成 $Z_\delta$，向孔内扩厚 $\delta$，选与缝仅有有限交点的参数。取 $w<\delta/2$，则 $S\setminus Z_\delta\subset W_w$。按稀疏漏面先把 $u$ 用距缝至少 $\rho$ 的一致有界角函数二阶逼近， $\rho>0$ 可足够小，随后固定。将 $\partial Z_\delta$ 与缝的各交点的 $\epsilon$ 邻域留到最后。其它 $S\setminus Z_\delta$ 的部分同 $Z_\delta$ 以及近似函数的支撑均正离，把 $Z_\delta$ 并给远端，(2) 及条件 Pinsker 使预测增益消失。最后加入各交点部分，令 $\epsilon<\rho/10$，每一处按[任意已知面角下的小点费用 (1)](../guard/translate.md#交点的代价)付 $O_\rho(\epsilon^\lambda)$ 的条件信息。任意已知表均在同一平面上，允许先前各片形状随 $w$ 变化。用有界性和条件 Pinsker 得二阶增益趋零。依次送 $w,\epsilon$ 到零、移去近似，即得在 $Z_\delta$ 之外增读 $S$ 的二阶增益消失。再由 $Z$ 的正则性送 $\delta\downarrow0$，由投影比较得 (7)。因此 $\|(T_B-T_D)\Omega\|\to0$，共同漏盒给 (5)。

## 回到整片量子算子

给定更小的紧内方片 $Q\Subset D$，$Y$ 为 $Q$ 上一致有界的量子算子。按[有限秩的两侧插入](../cofinal/generate.md#在两侧同时插入有限秩收缩)和[逐聚点输入](../cofinal/open.md#逐聚点适用的输入)，可取正收缩 $P_n$ 使 $b(P_n Y P_n)\to b(Y)$ 弱，且每个 $P_n Y P_n$ 为 $u T_D v$ 的有限和，其中 $u,v$ 均为 $E$ 上有界磁乘子。由 (4)、(5) 和磁乘子的约化，$b(Y)$ 在 $\mathcal R(V\setminus\Gamma)$ 中。用任意小方片生成即证 (1)。

若以上曲线经任一 Poincaré 变换落在一张严格类空图上，图的其余邻域均可由给定代数读取，则该缝也可局部去掉。具体地，取缝点附近所需的图开邻域 $B$，在曲线所在的平面上取足够小的盘，使它对该图的因果影都在 $B$ 内。这种盘存在，因为图的严格 Lipschitz 常数给了[因果影的紧上盖](graph.md)。对盘中每个缝外点，它同整根缝的其它点均严格类空，故在图上的全部因果影已可读。由[图传播 (1)](graph.md)该点可读。将盘送回水平面用 (1)，再以[物理协变性](boost.md#从一只真楔沿整个外部传播)送回，得到缝点可读。最后再作整图传播。此处正是 [Ising 的移动圆缝](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/CircleSlice.lean#L30)所需的逐点条件。
## 允许任一局部 Lipschitz 图

同一结论也适用于固定有限条紧 Lipschitz 图的并以及局部形状。上面 (2)、(3) 已在[任一张 Lipschitz 图](../guard/arc.md#原格真角细管)上成立。在 (7) 中只需将 $D,E,Z_\delta$ 的边界与图的交点数取为有限。对几乎每个方片半径及几乎每个 $\delta$ 都可以这样取，理由如下。

图的参数可取在一紧线段上，任一坐标函数 $f$ 都是该参数的 Lipschitz 函数。按二进网格定义 $N_j(t)$ 为两个端值分处 $t$ 两侧的第 $j$ 级小区间数量。除去端值的可数集合，此数随 $j$ 不减，且 $\int N_j(t)\,dt$ 有总变差上界。局部极值的值域至多可数，因为每个这样的值都是某个有理端点区间的上确界或下确界，端点另计。故除上述例外，每个 $f^{-1}(t)$ 的点在任意小邻域内都有一次穿越。取任意有限多个不同的原像，选互不相交的邻域并在其中取两侧的二进点，则充分细网格已记录至少这么多次穿越。于是几乎所有 $t$ 的原像有限。对每条图、每个坐标分别用这一点即可。实际去掉多条图时在开补集上逐次用 (1)，无需控制不同图彼此相交的次数。
