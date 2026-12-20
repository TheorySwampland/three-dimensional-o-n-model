# 有限多条成对源的实参数空间尾

在[总球谐次数不变的横向作用](hopping.md)上只于若干指定横键 $S$ 恢复改变总次数的项。对这些项的强度不作级数展开。允许它们的作用次数和所有中间球谐次数任意大。以下给出在真实强度下可对第二条源的位置求和的空间尾。推导待复核。

## 记号与结论

横层为正方格有限子图 $\Lambda$，单点竖向强度 $v>0$。$C$ 为保持常函数的竖向乘积核，$N\ge2$ 固定，$\mathcal P_m$ 为总球谐次数 $m$ 的投影，$L=\sum_m m\mathcal P_m$，$\mathcal P_{\le M}=\sum_{m\le M}\mathcal P_m$。横向势 $B=\sum_e J_e V_e$，$V_{ik}=x_i\cdot x_k$。记
$$
 \begin{aligned}
    B_0&=\sum_m\mathcal P_m B\mathcal P_m,\qquad
    W_e=V_e-\sum_m\mathcal P_m V_e\mathcal P_m,\\
    D_S&=\sum_{e\in S} t_e W_e,\qquad Y=B_0+D_S,\qquad
    G=C^{1/2}e^Y C^{1/2},\qquad K=-\log G .
 \end{aligned}
$$
$G$ 未作额外首值归一。$B_0$ 沿全层允许所有横键，$D_S$ 的实系数任意，记 $w=2\sum_{e\in S}|t_e|$。其中 $t_e=J_e$ 在 $S$ 上正是恢复该键的完整点积。假设
$$
  r=\frac1N\sup_i\sum_{j\sim i}|J_{ij}|
     <\kappa=\log\frac{I_{N/2-1}(v)}{I_{N/2}(v)} .
$$
由[搬运压缩](hopping.md#搬运一次的精确单点权)，这覆盖三维普通各向同性模型的 $0<\beta\le\beta_{\rm ord}$。

取非空点集 $F$ 包含全部源键端点，距离用正方格 $\ell^1$ 距离。将 $B_0$ 中两端距 $F$ 均至少 $R$ 的若干搬运项删去，记所得算子 $Y',G',K'$。为简洁先在原全层的同一空间比较。记 $P_{F,M}$ 为支在 $F$、总次数不超过 $M$ 的向量空间的投影，即 $F$ 外只取常函数。则对任意固定 $M<\infty$、$\epsilon>0$，
$$
 \boxed{\qquad
 \begin{aligned}
  \|\mathcal P_{\le M}(K-K')P_{F,M}\|
                 &\le C_{M,\epsilon}(1+R)^{-4+\epsilon},\\
  \|C^{1/2}(K-K')P_{F,M}\|
                 &\le C_{M,\epsilon}(1+R)^{-2-\kappa/(\kappa+r)+\epsilon}.
 \end{aligned}
 \qquad}                                                            \tag{1}
$$
常数还依赖 $N,v,r$ 及 $w$ 的上界，与横截面面积、$F$ 的大小和各源间距离无关。第二式在 $M=0$ 时正是对[常函数端点的一阶物理输出](endpoint.md#变换到自由端点)的二阶范数控制。若 $S$ 未覆盖所有横键，这里只指相同的算子表达式，不把中间模型当作原始 Gibbs 律。

## 指数中间过程的次数权

令 $D=-\log C$，故 $D\ge\kappa L$ 且与 $L$ 对易。按[单点谱差](descent.md#逐键升阶与连通性)，有
$$
             \|C^{-1/2}\mathcal P_m\|\le C_0^m\sqrt{m!}.               \tag{2}
$$
确实单点相邻本征值比的倒数至多 $C_0^2(1+l)$，在次数表 $\mathbf l$ 上使用 $\prod_i l_i!\le m!$。

在次数表上定义 $P=\exp(\alpha\sum_i d(i,F) l_i)$，取 $\alpha>0$ 使 $r_\alpha=e^\alpha r<\kappa$。由[有向搬运](hopping.md#搬运一次的精确单点权)，$P B_0 P^{-1}$ 保持总次数，在 $m$ 次上范数至多 $r_\alpha m$。$D_S$ 与 $P$ 对易，在总次数中只跳 $\pm2$。记 $\widetilde Y$ 为 $Y$、$Y'$ 或它们的 $P$ 共轭。若 $a(t)=a(0)-r_\alpha t$，则在 $t\ge0$ 有
$$
 \|e^{a(t)L} e^{t\widetilde Y}e^{-a(0)L}\|
       \le \exp\!\left(w\int_0^t e^{2|a(s)|}ds\right).               \tag{3}
$$
事实上左侧演化的生成元为 $-r_\alpha L$ 加共轭后的搬运和成对源。前两项之和 Hermitian 部非正，成对源的两种次数变动各付 $e^{\pm2a(t)}$，用范数微分即可。没有 $P$ 共轭时 $r_\alpha$ 可换成 $r$，$\widetilde Y$ 也可换成 $-Y$ 或 $-Y'$。先在有限总次数截断下证明，各项界与截断无关。固定有限层时未加权指数生成元有界，截断的指数在任意有界时间段上强收敛。任取两个有限次数向量，可将两端的次数权和空间权移到它们上面取极限。因而 (3) 严格地给出了相应矩阵元的有界延拓，不需要空间权本身有界。

特别取 $a(0)=\kappa/2$，在 $0\le t\le1$ 有 $|a(t)|\le\kappa/2$。把两端剩余的次数权与 $C^{1/2}$ 合并成收缩，得
$$
   \|G\|,\ \|G'\|,\ \|P G P^{-1}\|,\ \|P G' P^{-1}\|
                       \le e^{w e^\kappa}=:D_0 .                     \tag{4}
$$
还可在比较被删搬运时保留严格余量 $\kappa-r_\alpha$。指数的积分差中，$B_{\rm cut}=Y-Y'$ 保持总次数，在 $m$ 次上范数至多 $rm$，并且若全部非常数点距 $F$ 小于 $R$ 则为零。于是
$$
       \|B_{\rm cut} P^{-1}\mathcal P_m\|\le rm e^{-\alpha R}.
$$
在 $(G-G')P^{-1}$ 的积分差中用
$$
  C^{1/2}e^{(1-t)Y}e^{-a_-(t)L}
  \ \cdot\
  e^{a_-(t)L}B_{\rm cut}P^{-1} e^{-a_+(t)L}
  \ \cdot\
  e^{a_+(t)L}e^{t P Y' P^{-1}} C^{1/2},
$$
其中 $a_-(t)=r_\alpha(1-t)-\kappa/2$，$a_+(t)=\kappa/2-r_\alpha t$。左右因子分别用 (3)，左因子的初始权为 $a_-(t)$，结束权为 $-\kappa/2$。中间因子另付 $\sup_m rm e^{-(\kappa-r_\alpha)m}$。故
$$
                  \|(G-G')P^{-1}\|\le C e^{-\alpha R}.               \tag{5}
$$
从而每个非负整数 $k$ 有
$$
           \|(G^k-G'^k)P_{F,M}\|
                     \le C k D_0^{k-1}e^{-\alpha R} .                \tag{6}
$$
这是用 $P P_{F,M}=P_{F,M}$ 作望远镜和，或先在同一总次数截断下处理再取极限。

## 两类输入的负幂矩

对 $0<q<1$ 和 $0<\sigma<\kappa/(2(\kappa+r))$，有
$$
 \boxed{\qquad
   \|G^{-q}\mathcal P_{\le M}\|\le C_{M,q},\qquad
   \|G^{-\sigma} C^{1/2}\|\le C_\sigma .
 \qquad}                                                            \tag{7}
$$
同样的界适用于 $G'$。这里 $\mathcal P_{\le M}$ 对输入次数的位置没有限制。

置 $X=e^{Y/2}C^{1/2}$、$T=XX^*$，按极分解 $X=QG^{1/2}$，则 $T=QGQ^*$。由于 $X$ 与 $X^*$ 单射，$Q$ 为酉。任取次数有限的 $f$，
$$
       QG^{-1/2}f=e^{-Y/2}C^{-1/2}f,\qquad
       \|T^{-1/2}e^{Y/2} f\|=\|C^{-1/2}f\| .                         \tag{8}
$$
这两式分别由 $X^*$ 和 $X$ 的逆给出。用 (3) 取起始权 $r/2$、结束权零，有
$$
                 \|e^{\pm Y/2}\mathcal P_m\|\le C e^{rm/2}.
$$
故 $\|G^{-1/2} C^{1/2}\mathcal P_m\|\le C e^{rm/2}$，而 $\|C^{1/2}\mathcal P_m\|\le e^{-\kappa m/2}$。在两者间对每个向量的谱积分用 Hölder，
$$
        \|G^{-\sigma} C^{1/2}\mathcal P_m\|
             \le C e^{-[\kappa(1-2\sigma)-2\sigma r]m/2}.
$$
按 $m$ 求和得第二式。

第一式只需证 $1/2<q<1$，令 $\delta=q-1/2$。若 $f=\mathcal P_{\le M}f$ 是单位向量，以
$$
       h=e^{-Y}C^{-1/2} f,\qquad h_m=\mathcal P_m h
$$
记各次输出。展开 $e^{-Y}$ 时保留 $-B_0$ 完整演化，只展开 $-D_S$。出现 $k$ 次 $D_S$ 的项在所有中间时刻总次数至多 $M+2k$，所以 $k$ 次插入的范数至多
$e^{r(M+2k)} w^k/k!$。由 (2) 得
$$
                \|h_m\|\le C_M\sum_{k\ge(m-M)/2}
                                       (w e^{2r})^k/k! ,             \tag{9}
$$
求和只取非负整数。用 (8)、谱 Hölder 和 (2)，
$$
      \|T^{-\delta} e^{Y/2}h_m\|
              \le C C_1^m(m!)^\delta\|h_m\|.
$$
因 $\delta<1/2$，由 (9) 右边的级数按 $m$ 求和收敛。例如交换两个求和，内层仅至 $M+2k$，增长至多为常数的 $k$ 次幂乘 $((2k+M)!)^\delta$ 及一个一次因子，外层还有 $1/k!$。于是按闭性可对 $e^{Y/2}h$ 作用 $T^{-\delta}$，而
$$
          T^{-\delta} e^{Y/2}h
          =T^{-\delta} e^{-Y/2} C^{-1/2} f
          =Q G^{-q} f.
$$
这也证明右端的定义域声明。由此得到 (7)。这些常数可以随 $w$ 很快放大。

## 带幂权的对数多项式

对任意 $s>0$，存在次数至多 $n$ 的实多项式 $p_n$，使
$$
    \sup_{0<x\le1} x^s |\log x-p_n(x)|\le C_s n^{-2s},
     \qquad \sum_k|[x^k]p_n|\le C_2^n,\qquad n\ge2 .                 \tag{10}
$$
为证明，取光滑 $\chi$ 在 $[0,1/2]$ 上为一、在 $[1,\infty)$ 上为零。用 $x=\sin^2(\theta/2)$，$0<\theta\le\pi$，取
$$
     p_n(x)=-2\log2-2\sum_{k\ge1}\frac{\chi(k/n)}k\cos(k\theta).
$$
余项就是将 $\chi(k/n)$ 换成 $1-\chi(k/n)$ 后的余下和，不含常数项。这一 Fourier 展开由 $-\log(1-z)$ 的级数取实部、径向送到单位圆得到。若 $n\theta\le1$，则 $p_n=-2\log n+O(1)$，因为 $\sum_{k\le n}|1-\cos(k\theta)|/k\le C n^2\theta^2$，故误差至多 $C(1+|\log(n\theta)|)$。若 $n\theta\ge1$，对余项作 $p>2s$ 次整数分部求和，得误差至多 $C_p(n\theta)^{-p}$。确实 $(1-\chi(k/n))/k$ 按非正指标补零后，$p$ 次差的绝对值和至多 $C_p n^{-p}$，由在 $[n/2,\infty)$ 上积分相应导数即可，且 $|1-e^{i\theta}|\ge2\theta/\pi$。两个范围均给第一式。$\cos(k\theta)$ 是 $1-2x$ 的 Chebyshev 多项式，由其三项递推得系数和至多按固定常数的 $k$ 次幂增长，证毕。

## 比较真实对数

令 $G_*=G/D_0$，$G'_*=G'/D_0$。按 (7)、(10)，
$$
 \begin{aligned}
 \|\mathcal P_{\le M}(\log G_* -p_n(G_*))P_{F,M}\|
                         &\le C_{M,q} n^{-4q},\\
 \|C^{1/2}(\log G_* -p_n(G_*))P_{F,M}\|
                         &\le C_{M,q,\sigma} n^{-2(q+\sigma)}.
 \end{aligned}
$$
第一式将 $G_*^{-q}$ 分配到两侧，第二式在左侧用 $\sigma$、右侧用 $q$，中间都是单个谱乘子。同样估计 $G'_*$。由 (6)、(10) 的第二式，比较两多项式时只付 $C e^{C_3 n-\alpha R}$。取 $n$ 为充分小的固定正倍数的 $R$ 向下取整，必要时至少取二。两标量的对数相消，令 $q,\sigma$ 分别充分靠近允许上端，即得 (1)。

## 两组源的相互作用

定义 $g_S=C^{1/2}K1$。相同 $B_0$ 下 $g_\varnothing=0$。取两组源 $S_1,S_2$，其端点集距离为 $D$，总绝对强度有固定上界，则
$$
 \|g_{S_1\cup S_2}-g_{S_1}-g_{S_2}\|_2
          \le C_\epsilon(1+D)^{-2-\kappa/(\kappa+r)+\epsilon}.         \tag{11}
$$
确实在距第一组 $\lfloor D/2\rfloor$ 的邻域与外部之间删去搬运键。这些键距两组都至少 $D/2-2$。删后两组在不同张量因子上，对数相加，输入是常函数，故交替差恰为零。对三项分别用 (1) 即得。特别是固定第一条源边，把第二条边在二维横层中任意移动，取 $0<\epsilon<\kappa/(\kappa+r)$，则 (11) 的右端求和一致有界。若只测总次数至多 $M$ 的输出，同样有 $O((1+D)^{-4+\epsilon})$。

这里没有按源强取零附近的系数。与[固定次数展开](hopping.md#适用范围)相比，(11) 在两组指定区域内允许任意多次总次数的上升和下降。还不能把 (11) 的常数取成与源总强度无关，因而未覆盖在全横层同时恢复所有成对作用时的端点估计。
