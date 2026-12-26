# 只用近处的路径支撑接回横向大簇

**原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，假设[非零全格距磁极限](../normalization.md)。记 $G_\infty$ 为单分量零场二点，$a_s^2=g_s=G_\infty(0,se_1)$，$b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle_\infty$。$a,b$ [正则变化](../pole/harmonic.md)，指数分别为 $-\Delta,-D_2$，其中 $1/2<\Delta<3/4$，$2\Delta<D_2<3/2$。距离取最大范数，$Q_l=[-l,l]^3\cap\mathbb Z^3$，核的距离参数下截到一。

## 局部结论

在有限自由子图中允许削边、加任意非负第一轴场 $h$。$f$ 是边长 $s$ 的立方体的均匀概率。给定[横向开路](attach.md#路径给定后的补开)及其余振幅 $p$，写 $S$ 为这条路的顶点集，$A$ 为原横向 FK 表中含它的簇，$r_x=|\sin\theta_x|$。可选任意端权。固定 $C_0\ge2$，平移后要求 $f$ 在 $Q_{C_0s}$ 内，$S\cap Q_{C_0s}$ 在连续 $s$ 个坐标层各有至少一点。

有充分大的 $L$、充分小的 $\epsilon,\eta>0$ 及 $c>0$，与位置、端权和 $s$ 无关，满足下述性质。要求 $Q_{Ls}$ 及邻边为完整原格，其内无外场，在 $Q_{(C_0+1)s}$ 内原图磁化至多 $\epsilon a_s$。令 $D=\lfloor s^\eta\rfloor$。对于充分大的 $s$，
$$
 \boxed{\quad
   |S\cap Q_{Ls}|\le\epsilon\,\frac{s}{D b_D}
     \quad\Longrightarrow\quad
  \Pr\left\{\sum_{x\in A} f_x r_x\ge c a_s\mid\gamma,p\right\}\ge c .
       \quad}                                                       \tag{1}
$$
右侧条件保留了路径次序、各点次数和所有振幅削弱，$Q_{Ls}$ 外再多次访问都不计。阈值是 $s^{1+(D_2-1)\eta+o(1)}$。与[平移检测线](../channel/trace.md#幂距离与稀疏支撑)相比，改用一条局部试探桥完全不碰 $S$ 的质量，故不需要再平均 $-\log p$，也不要求同一量级的完整邻域能控制正边界磁化。

## 格点试探桥

全格零场取一条端点为 $f,x$ 的普通桥，总质量为 $G_\infty(f,x)$，$x\in Q_{(C_0+1)s}$。对任意 $z$ 有
$$
 \begin{aligned}
   \mu_{fx}\{z\in\gamma'\}&\le C g_s b_{|z-x|},\\
   \mu_{ff}\{z\in\gamma'\}&\le C g_s b_s .
 \end{aligned}                                                       \tag{2}
$$
确实[一访公式](../../switch/visit/ordinary.md#一访与二访)给两点 $x,y$ 间的该质量为 $\langle z_z^2\bar z_x\bar z_y\rangle_\infty/2$。置 $t=1\vee |z-x|$、$u=1\vee|z-y|$。由[任意近端 (3)](../../non-gaussianity/twoplane/regular.md#结论)，因 $b$ 正则变化可在全部半径使用，质量至多
$$
                   C g_{\max(t,u)}b_{\min(t,u)} .
$$
有界距离用 Wick 处理。当 $u\ge t$ 或 $u\ge t/2$ 时，上式至多 $C' b_t g_u$。对 $y$ 求平均用 $g$ 的指数绝对值小于三。若 $u<t/2$，则 $t\le 2|x-y|\le 4(C_0+1)s$，这部分对 $y$ 的平均至多
$$
               C s^{-3} g_t t^3 b_t\le C' g_s b_t ,
$$
其中先用 $D_2<3$ 作壳和，再用 $2\Delta<3$。这就得首式。再对 $x$ 求平均即得第二式。

下文 $G_p$ 是原有限图在余振幅下的**零场**单分量核，读数也乘振幅。全格试探桥留在 $Q_{Ls}$ 的部分，若还避开 $S\cap Q_{Ls}$，它在余图上的权只会增加。这由[未用边削弱](../amplitude/reach.md#反射后只看没走到镜像的路径)逐步列得到，余图中保留的路径不经过任何实际削弱点。可以先将有限图嵌入自由耗尽图，补边取零，再送全格。依[出盒上界 (1)](../amplitude/reach.md)及 $L\ge16(C_0+1)$，出盒部分至多 $C g_{\lfloor Ls\rfloor}$。故写 $S_0=S\cap Q_{Ls}$，有
$$
 \begin{aligned}
 G_\infty(f,x)-G_p(f,x)
      &\le C g_{\lfloor Ls\rfloor}
                          + C g_s \sum_{z\in S_0} b_{|x-z|},\\
 G_\infty(f,f)-G_p(f,f)
      &\le C g_{\lfloor Ls\rfloor}+C g_s b_s |S_0| .
 \end{aligned}                                                       \tag{3}
$$
普通复桥和单实色桥在零场的步列权只差二。也可在 $G_p$ 的下界中删掉整个 $S_0$ 后再用普通复桥。如此不涉及两种配对的额外标记。

## 选择线和接合

按指定的 $s$ 个层各取一点 $y_j\in S_0$，把全部点在另外两个坐标上同时作均匀的格点平移，两个位移各在 $[-D,D]$ 内。记新点为 $x_j$。对任意 $z$ 有
$$
             \mathbb E_{\rm shift}\sum_j b_{|x_j-z|}
                          \le C D b_D .                              \tag{4}
$$
层差超过 $D$ 的部分用 $D_2>1$ 作一维尾和。余下至多 $2D+1$ 层，每层至多 $C b_D$，因为距离不超过 $D$ 的候选点按二维格壳求和，用了 $D_2<2$。更远点用 $b_t\lesssim b_D$。因此只依赖 $S$ 即可选一次平移，使 $\ell=s^{-1}\sum_j\delta_{x_j}$ 对应 (3) 首行的第二项平均至多 $C g_s D b_D |S_0|/s$。第二行中
$$
              b_s |S_0|\le C D b_D |S_0|/s
$$
又由 $D_2>1$。故 (1) 左侧也可换成两项
$$
         b_s |S_0|\le\epsilon,\qquad
         \frac1s\sum_j\sum_{z\in S_0} b_{|x_j-z|}\le\epsilon
                                                                    \tag{5}
$$
对某条与 $S$ 距离至多 $D$ 的检测线成立，仍要求这条线在 $Q_{(C_0+1)s}$ 内。

由固定比例的原格二点下界，$G_\infty(f,\ell)\ge c_0g_s$。先按 $c_0$ 选择[余图接合](attach.md#量化的余图条件)中的各阈值，再取 $L$ 大、$\epsilon$ 小，(3) 给足够小的体窗方差损失及 $G_p(f,\ell)\ge c_0g_s/2$。纵磁化随振幅削弱不增，所以余图以固定正概率有同一簇在 $f$ 和 $\ell$ 上的质量都至少为 $u a_s$，$u>0$ 固定。最后由[局部 Ward 的重抽估计](pin.md#线点周围的局部应用)，接到原簇只失去至多
$$
                        \frac{C D^{A+17/2}}{u^2 s a_s}.
$$
该处 $A$ 为固定幂。选 $0<\eta<(1-\Delta)/(A+17/2)$，所有重抽盒都落在上述完整邻域，此项趋零。这证明 (1)。

## 只计外沿

还可把[外沿接合 (1)](../channel/surface.md#几何条件与结论)中的 $D a_D^2$ 换成 $D b_D$。具体地，若 $S_0\subset B\cup\bigcup_j Q_{t_j}(w_j)$，$1\le t_j\le s$，$B$ 为任意有限集，$\partial B$ 是其内沿，则 (1) 的左端可以换成
$$
     f(B)+|\partial B|D b_D/s+\sum_j(t_j/s)^d\le\epsilon,\qquad
                    \Delta<d<3/2-\Delta .
$$
从 $f$ 启动的两种试探桥，若从 $B$ 内出发，上界为 $C g_s f(B)^{1/3}$，由普通二点的 $3/2$ 次行和及 Hölder。其余命中 $B$ 的桥必触及 $\partial B$，照 (2)–(4) 只对这些点求和。其它格盒直接用[小盒命中 (1)](../channel/landing.md#两种端点的命中界)。于是原有的体窗损失和位移平均损失均至多 $C g_s(\epsilon^{1/3}+g_{\lfloor Ls\rfloor}/g_s)$。这就给出同一接合与下段的端号结论。比如一条长度 $O(s)$ 的直线允许整个半径 $s^{\eta'}$ 的邻域被访问，任意 $\eta'<(D_2-1)\eta$ 都适用。

## 两枚端号的实际概率

考虑[小端角试验](../amplitude/angle.md#一个有序耦合)的两个额外 Ising 端号 $A_-,A_+$，端场为 $u,v$，共同取角度幅值 $\alpha\in(0,\pi/2)$。普通图的纵场是 $\cos\alpha\,(u+v)$。以 $\mathbb P_{\rm path}$ 表 $A_- A_+$ 插入后按质量归一的横向实际路径律，$\tau=\mathbb E A_- A_+>0$。记 $m_f$ 为端角都取零时 $X_f$ 的均值。要求 $u,v$ 不在 $Q_{Ls}$ 及其邻点上，磁化条件也可直接用两角取零时的值。写 $E_f$ 为普通支撑满足第一节的跨层要求及 (1) 左侧的事件，或把后者换成 (5)。则
$$
      \boxed{\qquad \mathbb P_{\rm path}(E_f)
                \le C\frac{\sin\alpha\,m_f}{\tau a_s} .\qquad}       \tag{6}
$$
确实路径所用的两枚 Ising 点允许重访。[带端号的抽路](../channel/potential.md#接回原簇)在给定路径以后把两枚 Ising 点从余图去掉，可以向下耦合普通余图的横振幅和开边。对被路径经过的普通点仍保留原来的 $p$。在这个较小的表上作上述接合即可。具体地，重抽使用的独立补开只在 $p_x<1/4$ 的路径点 $x$ 和相邻的 $w\notin S$ 间，当余图单位横振幅 $q_w\ge1/2$ 时保留一枚固定成功率的独立位。该位可与较大表共用，由[补开概率 (2)](tunnel.md#余图到原图的独立补开)的统一下界。故成功质量也由原簇质量支配。

插入后的簇表恰是两端号连通的条件律。在未插入时，给定簇表，两端连通时端号必相等，且与 $A_-$ 相连的点都取它的号。由簇号平均及全局旋转，
$$
 \tau\,\mathbb E_{\rm path}\sum_{i\in A}f_i r_i
 \le \Pr(A_-=A_+)\,\mathbb E[A_-Y_f\mid A_-=A_+]
 = \Pr(A_-=A_+)\sin\alpha\,m_f .
$$
与 (1) 合用得 (6)。例如沿无界曲率纪录取 $\alpha=T^{-1/2+\rho}$，$0<\rho<1/2$，则 $\tau\to1$，任一符合弱磁化条件的预定窗口的这类稀疏贯穿概率至多 $C T^{-1/2+\rho}$。逐窗上界尚不能对跨越整个中面的所有可能位置无损求和，也没有控制每条线邻域中的稠密支撑。
