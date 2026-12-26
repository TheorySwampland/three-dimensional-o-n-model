# 同一能量域上的实时间点单极和磁流

**研究推导，待复核。** 用[可缩短的单极板](shrink.md)、[唯一的点词空间](point.md#逐点极限)和[热场磁通板](thermal.md)。固定普通 GG 配平点，在所有点词磁荷空间的直和工作，正时间半群记 $e^{-rH}$。约定实时间共轭为 $A(t)=e^{itH}Ae^{-itH}$。由于[点腿的高能谱](point.md#真空一条带荷腿)，点单极的时空测试先用紧支 Gevrey 函数，阶数严格小于二。

## 从空板撤去到有限能带

以 $\Pi_j=\mathbf1_{[j,j+1)}(H)$，$P_E=\mathbf1_{[0,E]}(H)$。定义点单极 $\mathcal M_d(x)$ 的有限能带矩阵元，$x$ 为二维空间点，
$$
      P_E\mathcal M_d(x)P_E=P_E e^{rH} B_d(r,x)e^{rH}P_E,\quad r>0 .
\tag{1}
$$
由[双侧时间传播 (2)](bounded.md#结论)与 $r$ 无关，关于能量上限相容。在正时间的基本词端点上与[点型 (7)](monopole.md#改变磁荷的算子)相同，这时用余量 $r$ 移到两边，再作谱截断即可。对每个 $\gamma>1/2$，
$$
       \sup_x\|P_E\mathcal M_d(x)P_E\|
                    \le C_{\gamma,d}\exp(C_{\gamma,d}(1+E)^\gamma).
\tag{2}
$$
确实[短时上界 (2)](shrink.md#结论)给指数 $2rE+C_\eta r^{-1-\eta}$，取 $r=(1+E)^{-1/(2+\eta)}$，再取 $\eta$ 足够小。有限能带内的空间平移由有界动量给出，因此点位置在带内解析。把 $\mathcal M_d(x)$ 的**实时间**共轭写成 $\mathcal M_d(t,x)$。带内的伴随为 $\mathcal M_{-d}(t,x)$。

对实空间测试 $a\in L^2(\mathbb R^2)$，一枚 Euclidean 热场或磁通分量的一次插入记为 $A_{\rm E}(a)$。其有限能带型直接由板确定，满足
$$
                   \|P_E A_{\rm E}(a)P_E\|
                                   \le C\sqrt{1+E}\|a\|_2 .
\tag{3}
$$
具体取 $F_r$ 为两端压在 $P_E$、开板内部读时间恒定测试 $a$ 的总一次插入，已去掉相位导数中的虚单位。由[实热场与磁通的板界](thermal.md#同列极限和能量压缩)，
$$
       \|F_r\|\le C\sqrt r\,\|a\|_2,\qquad
        F_{r+s}=F_r e^{-sH_E}+e^{-rH_E}F_s,
               \quad H_E=H|_{P_E\mathcal H}.
$$
$G_r=e^{rH_E}F_r$ 满足 $G_{r+s}=G_r+e^{rH_E}G_s e^{-rH_E}$。在 $s\in[0,1]$ 取积分，左边可对 $r$ 求导，因 $G$ 连续。故 $G$ 可微，右导数在零处即所需型 $D_E$，且
$$
           F_r=\int_0^r e^{-uH_E}D_E e^{-(r-u)H_E}\,du .
$$
取 $r=c/(1+E)$、$c$ 固定充分小，$F_r/r-D_E$ 范数至多 $2c\|D_E\|$，得 (3)。压低能带保持相容。对分段常时间测试用相接公式，对一般 $L^2$ 测试用原板界。这就说明在有正余量的两端之间，$A_{\rm E}(a)$ 的矩阵元是开板一次插入的连续时间密度。由 (3) 还可在严格分隔的多插入中对各时刻作此读法，插入之间留空时间后的双能带级数绝对收敛。

对时间分量 $A_{\rm E}^0(h)=Q(h)$，由[水平切片的守恒式](sector.md#原格的板范数)及板平均可知与原水平算符一致。时间反射使此分量和热场厄米，空间分量反厄米。记
$$
    j^0(h)=Q(h),\qquad j^i(a)=-i A_{\rm E}^i(a)\quad (i=1,2),
             \qquad \mathcal T(a)=A_{\rm E}^{\rm heat}(a).
$$
这三个分量用轴向量磁通的约定。由紧支板内 $\partial X=0$ 或[片间恒等式 (4)](sector.md#原格的板范数)，
$$
        \frac{d}{dt}j^0(t,h)=i[H,Q(h)](t)
                       =\sum_{i=1}^2 j^i(t,\partial_i h).
\tag{4}
$$
先在带内解释。事实上从下端到上端移动 Euclidean 插入，配对为 $e^{-uH}Q(h)e^{-(r-u)H}$，$u$ 导数恰为 Euclidean 空间磁通对 $\nabla h$ 的配对。所取 $-i$ 使实时间式为 (4)。

## 共同的实时间测试域

选
$$
        1<\beta<2,\qquad \tfrac12<\alpha<1/\beta,\qquad
       \mathscr E_\alpha=\bigcap_{L>0}\operatorname{Dom}
                                     e^{L(1+H)^\alpha}.
$$
赋予各能量指数半范数的拓扑。这是稠密 Fréchet 空间，包含正时间留空的点词。取紧支测试 $F(t,x)$，要求在时间上
$$
     \int\|\partial_t^m F(t,\cdot)\|_X\,dt
                          \le C B^m(m!)^\beta \qquad(m\ge0).
$$
对点单极可取 $X$ 为有限空间测度的全变差范数，允许固定空间点；对线性磁流和热场取 $X=L^2$。可先用张量测试或光滑 Gevrey 函数。以下关于测试的连续性取固定紧支撑及固定 $B$ 的上界，再对这些类取并。则
$$
        \boxed{\qquad
           \mathcal M_d(F),\ j^\mu(F),\ \mathcal T(F):
                         \mathscr E_\alpha\longrightarrow\mathscr E_\alpha
                         \quad\text{连续线性}.
             \qquad}                                               \tag{5}
$$
它们在此域上任意有限相乘，按 $F\mapsto\bar F$ 及 $d\mapsto-d$ 给出形式伴随，故各自可闭。实时间与空间平移保持此域，(4) 在测试后成立。固定时间的点单极仍先是 $\mathscr E_\alpha\times\mathscr E_\alpha$ 上连续的型。

**证明。** 对 $1/2<\gamma<\alpha$，写带编号 $j,l\ge0$。由 (1)–(3) 与重复分部积分，
$$
 \begin{aligned}
     \|\Pi_j\mathcal M_d(F)\Pi_l\|
        &\le C_F e^{C(1+j+l)^\gamma-c_F |j-l|^{1/\beta}},\\
     \|\Pi_j A(F)\Pi_l\|
        &\le C_F \sqrt{1+j+l}\,
                                  e^{-c_F |j-l|^{1/\beta}}
                          \qquad(A=j^\mu,\mathcal T).
 \end{aligned}                                                     \tag{6}
$$
先从时间共轭中提出 $e^{it(j-l)}$，余下两端的带内生成元均至多一，Leibniz 式只将 $B$ 增大固定倍数。分部 $m$ 次后取 $m=\lfloor c|j-l|^{1/\beta}\rfloor$，$c$ 充分小即得。又
$(1+j)^\alpha\le(1+l)^\alpha+|j-l|^\alpha$，所以任一固定输出权 $e^{L(1+j)^\alpha}$ 可用较大的输入权和部分带差下降吸收。按行列求和即得 (5)。这一步只对能带积分求导，未逐谱点把算子矩阵元当作绝对收敛的标量积分。

对两个类型的场还可用时间测试的**有限和逼近**。当空间测试在 $L^2$ 中、时间上有上述导数界时，用空间正交投影逼近，每个固定时间阶先在积分范数收敛，再将 $B$ 加倍，阶数尾一致小。对点场的光滑空间积分，同样可在任一较大 $\gamma<\alpha$ 的 (6) 界下作 Riemann 和，先取有限能带，再用 (6) 控制尾。故后续局域公式可先对固定空间点和紧支平滑空间窗证明。

## 线性场的指数

对任一实的时间 Gevrey 测试和前述空间测试，令 $A$ 是实线性组合的 $j^\mu(F),\mathcal T(F)$。则 $A$ 在 $\mathscr E_\alpha$ 上本质自伴，$e^{iz\bar A}$ 对实 $z$ 保持此域，并可在此域按任意复 $z$ 的整级数计算。具体写 $\|\psi\|_L=\|e^{L(1+H)^\alpha}\psi\|$，若 $0<b\le1$，
$$
                   \|A\psi\|_L\le C_L b^{-1/(2\alpha)}
                                                    \|\psi\|_{L+b}.
$$
由 (6) 第二式，将带差下降的一半留作行列求和，另一半吸收 $|j-l|^\alpha$ 的额外权，$\sqrt{1+l}$ 用 $b$ 支付。将 $L$ 到 $L+1$ 分成 $n$ 等份得
$$
                \|A^n\psi\|_L
                  \le (C_{L+1} n^{1/(2\alpha)})^n\|\psi\|_{L+1}.
$$
因 $1/(2\alpha)<1$，全部向量均为整解析向量。用解析向量定理或在此域对幂级数求导并构成等距群，便得所述自伴性和指数。这个论证没有将指数能量增长的点单极也当成本质自伴的线性场。
