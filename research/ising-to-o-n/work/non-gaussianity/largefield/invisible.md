# 同一空带中的两份磁向量与全部磁方向的迹

**研究推导，待复核。** 在[分开反射面与停止面](collar.md)的几何中，保留两侧真前缀，然后测量两条桥各自接到一枚磁端的联合质量。两停止面有正的相对间隙。以下无须把见证测试限制到面磁空间，也没有[真面二次型 (4)](../schur/trace.md#二次型及磁空间外的费用)的秩限制。所得界按两停止面间距给出。若取间距下降的对角极限，仍保留这批界。

## 两面与结论

取三维最近邻单位球面、固定有限 $N\ge3$、零场、偶周期磁化率端点的周期热力学极限、W 与宽二荷纪录。沿用[空带](collar.md#反射面与首段的停止面分开)及[共同核](../schur/empirical.md#一个随机核)。左侧停止于 $x_1=0$，右侧停止于 $x_1=2b$，在中间 $x_1=b$ 反射，$b>0$ 固定。可用真格面或首穿边。取有限个标号 $\alpha=(f_\alpha,u_\alpha)$，$f_\alpha$ 为负侧非负磁体窗，$u_\alpha$ 为有界实前缀测试，可随格距改变。各右侧标号从左侧按中间反射 $\theta_b$ 取得。记
$$
 \begin{aligned}
  M_{\alpha\beta}&=\lim_R\int u_\alpha(\omega_L)u_\beta(\omega_R)
                                         d\mu_{f_\alpha,\theta_b f_\beta},\\
  p_\alpha(g)&=\lim_R \int u_\alpha(\omega_L)d\mu_{f_\alpha,\theta g},\\
  K_{\alpha\beta}(g,l)&=\lim_R\int u_\alpha(\omega_L)u_\beta(\omega_R)
            \,d\Pi_{f_\alpha,\theta g\,;\,\theta_b f_\beta,\theta_b\theta l}.
 \end{aligned}                                                       \tag{1}
$$
格距以前先热力学。$\theta$ 为原分界的反射。$g,l$ 先取负侧光滑紧支磁窗，均可有号。第一行用同一条桥的两端，第三行用两条指定配对共时间表的桥，前缀从各自第一枚端窗出发。取可数窗表上的共同极限。记 $\mathcal H$ 为原跨镜磁空间，$p_\alpha$ 也代表相应的 Riesz 向量。

$K_{\alpha\beta}$ 在 $\mathcal H\times\mathcal H$ 上连续，因在多桥共同极限上它是两份 $\mu_g(u_\alpha)$、$\mu_l(u_\beta)$ 之积的均值。两端都可用[实收缩或平方收缩](collar.md#结论)，不同起窗时各自按 $B(f_\alpha,f_\alpha)^{1/2}$ 换回。两组桥即便互相交叠也允许此表示，联合构造在经验标签中把起窗和两种出发方向一起记下即可。

用[空带谱表示](collar.md#对称空带窗的稠密性)，以 $T_b$ 表乘 $e^{-b\ell}$，$\ell=\sqrt{|p|^2+s}$。对任何有限实磁向量表 $g_j$，以及任意有限正交单位表 $e_j\in\mathcal H$，分别有
$$
 \boxed{\begin{aligned}
   &\big[K_{\alpha\beta}(g_j,g_l)
                  -p_\alpha(g_j)p_\beta(g_l)\big]_{\alpha j,\beta l}
                                                           \succeq0,\\
   &\left[\sum_j K_{\alpha\beta}(T_b e_j,T_b e_j)\right]_{\alpha,\beta}
                                                           \preceq M .
 \end{aligned}}                                                       \tag{2}
$$
尤其记 $D_{\alpha\beta}=K_{\alpha\beta}-p_\alpha\otimes p_\beta$，则可按整份正交基求和，
$$
         0\preceq\left[\sum_j D_{\alpha\beta}(T_b e_j,T_b e_j)\right]
           \preceq
             M-\big[\langle T_b p_\alpha,T_b p_\beta\rangle\big].     \tag{3}
$$
以上只使用一根实轴。$M,K$ 取于本页的两份实际停止面。没有假定按格距选择的任意前缀筛选能在两面合并时连续。

## 两份位置图像可独立指定

取实光滑窗 $h$ 紧支在 $0<x_1<b$。在同一份谱空间里定义
$$
      a_h=\int h(x,y)e^{-x\ell-\mathrm i p\cdot y}\,dx\,dy,
      \qquad
      q_h=\int h(x,y)e^{-(b-x)\ell-\mathrm i p\cdot y}\,dx\,dy.
$$
前者从原停止面看 $h$，后者从中间反射面看 $h$。从右侧停止面看它为 $T_b q_h$。跨中间镜面的两窗内积为 $\langle q_h,q_k\rangle$。

有
$$
            \overline{\{(a_h,q_h):h\in C_c^\infty(0<x_1<b)\}}
                                  =\mathcal H\oplus\mathcal H .     \tag{4}
$$
确实若 $(\psi,\phi)$ 垂直于所有这些对，则每个 $0<x<b$、$y\in\mathbb R^2$ 都满足
$$
   \int e^{-\mathrm i p\cdot y}
     \big(\overline\psi e^{-x\ell}+\overline\phi e^{-(b-x)\ell}\big)
                                                  d\Gamma(p,s)=0 .
$$
按[空带的全纯延拓](collar.md#对称空带窗的稠密性)取 $x=b/2+\mathrm i t$。这成为两份有限测度之和的 Fourier 变换，分别送到 $(p,\ell)$ 和 $(p,-\ell)$。交集 $\ell=0$ 是零测集，因空间的二维动量有 Lebesgue 密度。故两份都为零。这里 $\mathcal H$ 在谱空间中的闭包确为整份带实共轭对称的空间，同一论证中只放一份测度即得。将上述证明先作复化，再取实共轭对称部即得 (4)。

实际使用时，固定每一批近似窗先取格距极限。两份谱向量可以有界而同侧磁方差很大，以下要先扣去同侧的 Wick 自配项。

## 空带的磁插入

在左侧用 $X_\alpha$ 表[首段的裸因子及活动腿](transfer.md#反射给出二阶算子界)乘 $u_\alpha$ 的积分，活动腿用 $Q=\sqrt2s^1$。在原图中它支在中间镜面的左侧，包含第一张停止面。左侧另插入空带中的普通磁读数 $Q_h$。用 $[\ ,\ ]$ 表跨中间镜面的反射内积的格距极限。以 $:\!\exp(t Q_h)\!:$ 代表按 $G(h,h)$ 扣自配的形式生成函数，仅用固定阶系数。则
$$
 \begin{split}
    [X_\alpha :\!e^{t Q_h}\!:,\,
       X_\beta :\!e^{r Q_k}\!:]
      ={}&\exp\big(t r\langle q_h,q_k\rangle\big)\\
       &{}\cdot
       \big[M_{\alpha\beta}
        +K_{\alpha\beta}(t a_h+r T_b q_k,\
                                   r a_k+t T_b q_h)\big].
 \end{split}                                                        \tag{5}
$$
另有 $[X_\alpha Q_h,1]=p_\alpha(a_h)$。

为证 (5)，同一份配对中两枚活动腿相接时，只需一条 $f_\alpha\to\theta_b f_\beta$ 桥，两端首达段由它唯一恢复。否则两枚活动腿各自接到普通磁腿，给两条指定桥。所用每一枚普通腿都在两张停止面之间，故不论它来自哪一侧，实际连接都必须先到相应停止面。左端能取到的普通窗向量之和为 $t a_h+r T_b q_k$，右端同理。其余普通配对用[撤掉未读桥](../schur/particle.md#任意旧桥上的固定配对)恢复初图 Wick 值，自配扣除后只剩跨中间镜面的配对。于是得到 (5)。各固定系数可先对光滑窗的实正负分解使用，在选择辅助近似窗以后才逐份取极限。把 $t h$ 换成任意固定多元线性组合即可同时读不同窗。

## 两个正交投影

对给定 $g_j$，用 (4) 取一列 $h_j$ 满足 $a_{h_j}\to g_j,\ q_{h_j}\to0$。由 (5)，在此顺序的极限上
$$
   [X_\alpha Q_{h_j},X_\beta Q_{h_l}]
                       \longrightarrow K_{\alpha\beta}(g_j,g_l),
       \qquad [X_\alpha Q_{h_j},1]\longrightarrow p_\alpha(g_j).
$$
在 Gram 阵上扣掉常数方向即得 (2) 首行。这个步骤没有把一个秩有限的内部张量当成任意秩的位置测试。

再取 $g_j=T_b e_j$，另选 $k_j$ 满足 $a_{k_j}\to0,\ q_{k_j}\to e_j$。用一阶各一次的 Wick 词
$$
       C_{\alpha j}=X_\alpha
                      \big(Q_{h_j}Q_{k_j}-G(h_j,k_j)\big).
$$
在两级极限下，
$$
 \begin{aligned}
  [C_{\alpha j},X_\beta]&\longrightarrow
                                 K_{\alpha\beta}(T_b e_j,T_b e_j),\\
  [C_{\alpha j},C_{\beta l}]&\longrightarrow
                \delta_{jl} K_{\alpha\beta}(T_b e_j,T_b e_l).
 \end{aligned}                                                       \tag{6}
$$
首式中 $h_j$ 只能接左活动腿，$k_j$ 只能接右活动腿。次式中左、右的 $h$ 各接本侧活动腿，剩余两枚 $k$ 跨面相接。其余项都含趋于零的系数，或已由 Wick 正规序消去。由 (5) 的多元版本直接读出 (6)，无需估计同侧大方差乘格距误差的同时极限。取 $X_\alpha-\sum_j C_{\alpha j}$ 的反射 Gram 阵，正得 (2) 次行。最后用 (2) 首行及 Parseval 取极限，得 (3)。

## 与第一张面靠拢

若沿 $b\downarrow0$ 对固定窗表再取共同极限，(2) 的第一行保留，第二行中的 $T_b$ 可换成恒等。事实上 $T_b\to I$ 强收敛，对 $K_{\alpha\beta}$ 在每个变量都有与 $b$ 无关的连续界，$M$ 也一致有界。先用固定有限正交表，再取整份基即可。因此这种靠拢方式给出了全磁空间的迹上界。这里保留的是先格距后 $b$ 的两面极限，未把它认成在同一张原格面停止两端所给的联合读数。
