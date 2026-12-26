# 唯一的点单极关联和高能谱

**研究推导，待复核。** 将[配平点上连续的单极余因子](../convex/merge.md#两个结论)和[实际带荷的热场磁通联合律](background.md)接到[正时间分离的点单极](monopole.md)。这里和[涡线角场](vortex.md)的差别是只扣每点自身的 Coulomb 能，保留点间 Maxwell 项。

## 逐点极限

仍取普通 GG 的固定配平处方、共同容许环面，热力学极限后去格距。对互异的连续位置 $x_i\in\mathbb R^3$ 及非零整数荷 $d_i$，$q=\sum_i d_i\delta_{x_i}$ 中性，用[点定标 (1)](monopole.md#定标和分离关联)。则
$$
 \boxed{\quad
 \left\langle\prod_i\mathsf m_{d_i}(x_i)\,
            e^{T(f)+iJ(v)}\right\rangle
   =e^{-\frac\pi{e^2}\sum_{i<j}d_i d_j/|x_i-x_j|
                         -F_{\boldsymbol d}(\boldsymbol x)}
                              R(q)\,{\cal C}_q(f,v).
      \quad}                                                       \tag{1}
$$
左边表示原格相应读数的**整个序列**极限，非中性表取零。$\mathcal C$ 是按带荷配分归一的联合母函数，$R(q)=\lim_N e^{\mathcal D(q_N)}H_{q_N}$。$F_{\boldsymbol d}$ 用[布朗回路有限部分](fusion.md#布朗回路的有限部分)。在固定物理紧集内的有界总变差中性整数表上，
$$
                    0<R(q)<\infty,\qquad R(0)=1.
$$
$R$ 和 $\mathcal C$ 关于荷表的弱拓扑连续，后者保留固定阶源导数。故实际位置可以按任意格内偏置逼近，时间层相同但位置不重合亦可。测试对有限组紧支光滑窗及其复线性组合成立。

确实原格按 (1) 型定标的读数恰是
$$
 \left(\prod_i\mathcal Z_{d_i,N}\right)
        e^{-E_{q_N}/(2c)-\mathcal D(q_N)}
         \ \mathcal R_N(q_N)\ E_{q_N}e^{T_N(f)+iJ_N(v)}.
$$
首因子由[无限格行列式有限部](fusion.md#逐点常数和全表公式)与格 Green 核极限给出显示的指数。$\mathcal R_N$ 按[合并律 (2)](../convex/merge.md#两个结论)取 $t=0$。余下就是[联合式 (1)](background.md#结论)。当两表以不同方式趋于同一极限，将每个极限位置缺少的正负荷成对补齐，两份有限格量不变，可按带重复标号的同一列表应用上述极限。这也是弱连续性的来源。

因此[反射空间、稠定可闭算子及跃变](monopole.md#改变磁荷的算子)全部可以不用再抽子列，其由这些基本词生成的部分由 (1) 唯一确定到保留各生成词的酉同构。也可增加同一正时间上不同空间点的基本词，仍取严格正时间、内部无碰撞。空间位置和时间的连续性直接用 (1) 于差的反射平方。允许与点时间分离的水平磁通相位加入基本词；这些相位由薄带平均按[水平跃变](endpoint.md#水平切片和-ward-式)逼近。因而[局部磁通公式 (9)](monopole.md#局部磁通公式)中的两侧值亦不依赖选择子列。

另有一项短距规则。将任意固定有限组各自缩到独立的宏观点，若 $q'$ 为保留每组总荷后的表，则 (1) 扣去显式的全部 Coulomb 交叉项和 $e^{-F_{\boldsymbol d}}$ 后，余下量趋于 $R(q'){\cal C}_{q'}(f,v)$。若各组内部还有不同的分离尺度，按[有限部分合并式 (7)](fusion.md#分组的合并律)再分出每组的内部因子。这里是分离点关联的渐近式，不能在碰撞点交换积分和极限。

## 真空一条带荷腿

固定整数 $d\ne0$，以 $\Omega$ 表真空。令
$$
    \Psi_d(s,x)=B_d(s,x)\Omega,\qquad
       A=\frac{\pi d^2}{e^2},\quad p=\Delta_d,\quad
    c_d=\exp(-F_{(-d,d)}(0,e_3)).
$$
$\Psi_d(s,x)$ 是位于严格正时间 $s$ 的点源向量，其 Euclidean 插入为 $-d$。由半群关系有一份局部有限正联合谱测度 $\nu$，支在 $E\ge c_0|k|$ 的谱锥内，且
$$
 \begin{aligned}
   S(t,y)&=(\Psi_d(t/2,0),\Psi_d(t/2,y))
                 =\int e^{-t E+i k\cdot y}\,d\nu(E,k),\\
         &= c_d\,r^{-2p}e^{A/r}\,
                 R\big(d\delta_0-d\delta_{(t,y)}\big),
                       \qquad r=(t^2+|y|^2)^{1/2}.
 \end{aligned}                                                     \tag{2}
$$
第二行允许同时反所有荷及相应坐标约定。第一式的测度可用任一 $\Psi_d(s,0)$ 的联合谱测度乘 $e^{2sE}$，不同 $s$ 相同。第二式用布朗有限部分的旋转与缩放。特别在任意方向上 $S(t,y)\sim c_d r^{-2p} e^{A/r}$。没有预设 $R$ 具有连续旋转对称性。

令 $\mathbb P_t$ 为概率 $e^{-tE}d\nu/S(t,0)$。当 $t\downarrow0$，
$$
     \boxed{\quad
     \big(t^{3/2}(E-A/t^2),\ t^{3/2} k\big)
         \ \Longrightarrow\
             {\mathcal N}(0,2A)\otimes{\mathcal N}(0,A I_2).
         \quad}                                                    \tag{3}
$$
对固定实 $a,u$，第一项作实母函数，第二项作相位，读数正好是
$$
       e^{-aA/\sqrt t}
          \frac{S(t-a t^{3/2},t^{3/2}u)}{S(t,0)}
             \ \longrightarrow\ \exp\big(Aa^2-A|u|^2/2\big).
$$
因为新半径为
$t(1-a\sqrt t+|u|^2t/2+O(t^{3/2}))$，且 $R\to1$。实参数更大紧段给第一项的指数一致可积性，由唯一性得 (3) 及第一项各阶矩收敛。这里不由弱收敛直接推出第二项的无界矩收敛。

累计联合谱满足
$$
           \log\nu\{E\le L\}
                 =2\sqrt{A L}+o(L^{1/4}) .
\tag{4}
$$
上界用 $t=\sqrt{A/L}$ 和 $e^{tL}S(t,0)$。下界在此 $t$ 保留 $[L-\delta t^{-3/2},L]$，由 (3) 其 $\mathbb P_t$ 概率趋于正数，额外对数损失至多 $\delta t^{-1/2}+O_\delta(1)$。令 $\delta$ 趋零即可。特别点腿的谱测度没有任意固定幂加权的总质量上界。

## 空间涂抹和实时间测试

对非零 $f\in C_c^\infty(\mathbb R^2)$，空间涂抹后的真空腿有测度
$d\nu_f=|\widehat f(k)|^2d\nu$，这里 Fourier 变换用无前因子的约定。它的 Laplace 变换满足
$$
     \boxed{\qquad
        S_f(t)\sim \frac{2\pi c_d}{A}
                   \,\|f\|_2^2\,t^{3-2p} e^{A/t}.
              \qquad}                                              \tag{5}
$$
确实被积式为 $\bar f(x)f(x+y)S(t,y)$。在 $|y|\le t$ 令 $y=t^{3/2}u$，除 $c_d t^{-2p}e^{A/t}$ 后由 $C e^{-c|u|^2}$ 控制，逐点趋于 $e^{-A|u|^2/2}$。余下支撑在固定紧集，指数最多 $e^{A/(\sqrt2t)}$。同理在 $e^{-tE}d\nu_f/S_f(t)$ 下，
$$
            \big(t^{3/2}(E-A/t^2), k\big)
                \ \Longrightarrow\
          {\mathcal N}(0,2A)\otimes
                \frac{|\widehat f(k)|^2}{(2\pi)^2\|f\|_2^2}\,d^2k .
$$
只需对第二项加固定空间平移，按 (5) 把 $\|f\|_2^2$ 换为与平移后函数的内积。特别 (4) 对 $\nu_f$ 也成立。若在点型 (7) 的一端固定真空，另一端仅取单位 Hilbert 范数，未加正时间的线性泛函不连续。否则可由一个有限范数向量表示，按半群传播到任意小正时间后与已知真空腿相合，与 (2) 或 (5) 矛盾。

还可定义一类真正实时间涂抹的真空向量。取紧支光滑时间函数 $u$，满足某个 $1<\beta<2$ 的 Gevrey 界 $\|u^{(n)}\|_\infty\le C L^n(n!)^\beta$。重复分部积分并取 $n$ 为 $c |E|^{1/\beta}$ 的整数部，得 $|\widehat u(E)|\le C'e^{-c'|E|^{1/\beta}}$。因 (4)，在实时间传播中对 $\Psi_d(s,0)$ 作 $u$ 涂抹，$s\downarrow0$ 时有 Hilbert 极限，且在每个固定能量图范数中亦然。确实向量的谱振幅已有共同的 $e^{-sE}$ 因子，可按 $|\widehat u|^2d\nu$ 的加权可积性作支配极限。也可同时作上述空间涂抹。这只构造了涂抹真空腿，未证明一般实时间点场乘积。

最后，(2) 的正分离二点在零点附近无法由常规 Schwartz 分布延拓。取非负光滑测试支在单位环壳，至少在一个开小球上严格正，把支撑缩小 $r$ 倍。任何固定紧集上的分布只能按 $r^{-1}$ 的有限次幂增长，而实际分离二点积分至少为 $c r^{3-2p}e^{c'/r}$。支在碰撞点的接触项对这些测试恒为零。故本页并不与[固定电荷的点状匹配障碍](shell.md#任意符号的局部端点与-xy-磁配对)冲突。
