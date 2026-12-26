# 任意固定层数与逐边空间收缩

**研究推导，待复核。** 取[双层压强](../largefield/pressure.md#记号和结论)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点、W 及可积二荷纪录。先在该温度取偶周期热力学极限，所用磁窗随后的各尺度上按充分大有限偶周期逼近操作。初图单轴协方差 $K$ 用算子范数一的单位写，$Kv=v>0$，$\|v\|_2=1$。空间格盒直径与 $R$ 同阶，$v_x\asymp R^{-3/2}$。取定磁根和空间谱的共同子列，主窗单轴四阶亏损 $d=\eta^4=\tau^2\to0$，用 $\mathcal L$ 表[磁根剖面](../continuation/response/ising.md#固定空间分块的双层窗口)。以下把两层推广到任意固定层数。空间耦合可以随格距变。

## 层和空间

取整数 $m\ge2$ 和固定 $m\times m$ 非负对称矩阵 $A$，对角为零、不可约、算子范数一。取单位正向量 $a$ 满足 $Aa=a$。在每条层边上取逐项非负的空间矩阵 $L_{ij}$，满足
$$
     L_{ji}=L_{ij}^{\mathsf T},\quad L_{ij}v=L_{ij}^{\mathsf T}v=v,
                      \quad \|L_{ij}\|_{\rm op}\le1 .
$$
其实最后一条由前两条及 Schur 检验即得，行和、列和均有固定上界。令 $\mathcal A$ 的 $i,j$ 块为 $A_{ij} L_{ij}$，对角块为零。它在直和上自伴，且 $\|\mathcal A\|_{\rm op}=1$，因为各层的二范数经它至多由 $A$ 作用。取同律独立的自旋层 $Y_i$，每层有全部 $N$ 个坐标。以下实向量内积均包括全部坐标。写
$$
 \begin{gathered}
     M_i=v^{\mathsf T}Y_i,\quad
     \bar M=\sum_i a_i M_i,\quad P=I-vv^{\mathsf T},\\
     W=\tfrac12\sum_{i,j}A_{ij}\langle Y_i,L_{ij}Y_j\rangle ,
       \quad U=\tfrac12\sum_{i,j}A_{ij} M_i\cdot M_j,\qquad
     U_+=|\bar M|^2/2,\qquad B=W-U .
 \end{gathered}
$$
$B$ 恰将 $W$ 中各层投向 $P$。$\bar M$ 是全空间和层共同的主模。

在每张图用 $K$ 的降序本征基，首根为 $v$。以 $K_\perp$ 表 $K$ 限在 $v^\perp$，以 $\mathcal A_\perp$ 表 $\mathcal A$ 限在各层的这个正交补。必要时补零、再取子列，使各 $L_{ij}$ 的矩阵元逐个收敛。有二范数收敛
$$
     (I_m\otimes K_\perp^{1/2})\mathcal A_\perp
                   (I_m\otimes K_\perp^{1/2})\longrightarrow T,
           \qquad \|T\|_{\rm op}\le\ell_2<1 .
$$
确实 $K_\perp$ 的谱在平方可和范数收敛，最大值极限 $\ell_2<1$，由[二点平方尾及谱隙](../largefield/pressure.md#初始强场的重叠)。两侧平方根在 Schatten 四范数的尾小，中间算子一致有界。先截在固定有限维即可。置
$$
  D_0(q)=\det{}_{a^\perp}(I-q A)^{-N/2},\qquad
  D_1(q)=\det{}_2(I-qT)^{-N/2},
$$
$\det_2$ 在每个本征值 $z$ 上取 $(1-z)e^z$ 相乘，$z$ 为 $qT$ 的本征值。由于层对角为零，每个完整有限模式截断中的一次迹为零。两项在 $0\le q\le1$ 都有限且正。

## 压强

有
$$
 \boxed{\qquad
   \lim_R\eta^N\,\mathbb E e^W =
       D_0(1)D_1(1)\,(2\pi)^{-N/2}
                     \int_{\mathbb R^N}\prod_{i=1}^m\mathcal L(a_i u)\,du .
            \qquad}                                                \tag{1}
$$
这里的 $W$ 仅在空间实际所选的边上耦合，每条边为同方向的内积。$L_{ij}=I$ 时允许所有格点上的竖边。$m=2$ 时 $a_i=1/\sqrt2$，$D_0(1)=2^{-N/2}$，与[双层公式](terminal.md)的单位相同。本页给固定次临界比较，末端证明见[层网络的极点](network.md)。

## 只给主模耦合

先用 $U$ 或 $U_+$ 倾斜。两种归一常数分别满足
$$
   \begin{aligned}
   \eta^N\mathbb E e^U&\longrightarrow D_0(1)\,I_a,\\
   \eta^N\mathbb E e^{U_+}&\longrightarrow I_a,\qquad
    I_a=(2\pi)^{-N/2}\int_{\mathbb R^N}\prod_i\mathcal L(a_i u)\,du .
   \end{aligned}                                                     \tag{2}
$$
在这两种律下都有联合收敛
$$
        (\eta M_i)_{1\le i\le m}\ \longrightarrow\ (a_i u)_i,\qquad
         B\longrightarrow B_\infty
                 =\tfrac12\sum_{\nu=1}^N {:G_\nu^{\mathsf T}T G_\nu:}.
                                                                    \tag{3}
$$
$u$ 的密度正比于 $\prod_i\mathcal L(a_i u)$，$G_\nu$ 是独立的标准实高斯列，与 $u$ 独立。正规序表示先在有限维扣去迹，再取二次均值极限。特别 $\mathbb E e^{q B_\infty}=D_1(q)$ 对 $0\le q\le1$ 成立。

给出理由。令 $\theta_j,\alpha_j$ 为 $A$ 的特征值、单位特征向量，$\theta_1=1,\ \alpha_1=a$。主模用 $u/\eta$ 的高斯积分，另对 $0<\theta_j<1$ 用标准向量 $z_j$ 的积分。于是每层初始实轴源是
$$
                  y_i=a_i u/\eta+
                     \sum_{j\ge2:\,\theta_j>0}\sqrt{\theta_j}
                                              \alpha_{j,i} z_j .
$$
在只用 $U_+$ 时不加后项。把各自原图配分中的线性高斯部分提出，正特征值 $j\ge2$ 的密度只改为正比于
$\exp\{-(1-\theta_j)|z_j|^2/2\}$，余下乘各层
$$
        l_R(y_i)=e^{-|y_i|^2/2}\mathbb E e^{y_i\cdot M_i}.
$$
在 $U$ 的情形还保留
$\exp\{\frac12\sum_{\theta_j<0}\theta_j|\alpha_j^{\mathsf T}M|^2\}\le1$，这里 $M$ 表所有层的阵列。单层根乘积和[平方半径上的弦斜率](../largefield/pressure.md#只在线性化主模时通过临界值)给 $l_R(y)\le C e^{-c\eta^2 |y|^2}$，故 $u$ 有可积高斯上界。

固定这些参数，在各层独立的 $y_i$ 实场中，中心读数 $Y_i-v y_i$ 在任意固定个正极限特征值的空间模式上有原高斯极限。中心协方差矩阵按 Frobenius 范数回到 $K\otimes I_N$，均值误差的二范数趋零，均由[初始强场估计 (2)](../largefield/pressure.md#初始强场的重叠)。层间的 $L_{ij}$ 可以保留。确实若独立两列 $G,H$ 的二阶矩阵为 $C_G,C_H$，则
$$
      \mathbb E|\langle G,L H\rangle|^2
                  =\operatorname{tr}(C_G L C_H L^{\mathsf T})
                       \le \|C_G\|_{\rm F}\|C_H\|_{\rm F}
                          \qquad(\|L\|_{\rm op}\le1).
$$
因此先将任一端的高空间模式去掉，误差在二次均值下可任意小。对两端各用一次，得到 (3) 的高斯重叠。主模式和其余模式在极限独立，$\theta_j<0$ 的因子给 $(1-\theta_j)^{-N/2}$。合并各项给 (2)–(3)。

## 补偿场及矩估计

对 $s=1-q,\ 0\le q<1$，$\eta |h|\le L$，记
$$
   J_q(h)=\mathbb E e^{q W+s h\cdot\bar M-s |h|^2/2},\qquad
   X_i=\sqrt{s}(Y_i-v a_i h),\qquad
   Z=\tfrac12\sum_{i,j} A_{ij}\langle X_i,L_{ij}X_j\rangle .
$$
记归一化后的实际图为 $Q_{q,h}$，令
$$
          j_q(u)=s^{N/2} J_q(u/\eta) .
$$
由 $A a=a$ 及 $L_{ij} v=v$ 等式，$Z/s=W-h\cdot\bar M+|h|^2/2$。故固定 $h$ 时用增量 $\lambda Z$ 再倾斜，参数就变成 $q+\lambda s$。有
$$
   \eta^N\mathbb E e^{qW+s U_+}
                =(2\pi)^{-N/2}\int j_q(u)\,du .                   \tag{4}
$$

记录空间收缩的重叠矩界。对任一具有同轴实场的球面铁磁图，取两份点表 $G,H$，可以属于同图，或是两份独立图。使用已减去真实均值的任一单轴列，令 $\mathcal T$ 为它们点位上的横向二点总阵，独立时取块对角。对逐项非负、行列和均至多 $c_0$ 的 $L$，
$$
       \|\langle G,L H\rangle\|_p
              \lesssim_{c_0} p\,
          \big(\sum_{xy} L_{xy}\mathcal T_{Gx,Hy}
                                    +\|\mathcal T\|_{\rm F}\big),
                              \qquad p\ge1 .                        \tag{5}
$$
两点表可选任意单轴，但同图时此处仅需选择同一轴。确实先令各 $L_{xy}$ 是有理数。取公分母 $n$，将 $x,y$ 重复 $n L_{xy}$ 次应用[同图重叠 (2)](../largefield/center.md#同一图或两份独立图上的重叠)，再除以 $n$。所得对角和如式中所示。平方和的四种表项中每个位置在任一端出现不超过 $n c_0$ 次，开根后至多多出固定倍数。取极限即得。若另有确定偏移，均值列的二范数平方加在括号中即可，用同文 (3)。

## 固定次临界系数

对任意固定 $0\le q_0<1$，$0\le q\le q_0$，在 $u$ 的紧集上一致有
$$
     j_q(u)= D_0(q)D_1(q)\prod_i\mathcal L(a_i u)+o(1).
                                                                    \tag{6}
$$
在 $Q_{q,h}$ 上，所有固定个正极限空间模式的中心读数、任一对的带 $L_{ij}$ 中心重叠以及任意两份独立图之间的同类重叠，都联合有相应高斯极限及全部固定矩。中心取 $Y_i-v a_i h$。高斯律是 (3) 证明中的独立标准主模与各余模式，对每张图按
$$
       \exp\{q(\tfrac12 G^{\mathsf T} A G +B_\infty)\}
$$
倾斜归一，其中 $G$ 是各主模组成的标准阵列，二次型对全部内部坐标求和。$Z$ 所用的中心读数还要各乘 $\sqrt s$。

说明固定区间上的推进。$q=0$ 是 (3) 的独立实场步骤，固定矩收敛用 (5) 及强场平方估计，单层配分直接给 (6)。在独立的两份图上另保留对应层以空间恒等矩阵作的中心重叠。在已证到的每个 $q$，从这些额外读数得到每一层中心均值的二范数平方趋零，并得到每层横向核的平方和极限有界，方法同[双层的 (5)](../largefield/pressure.md#把竖直系数从零移到任意固定次临界值)。事实上均值平方是两份中心读数的同层内积期望，横向平方和是单轴内积的二阶矩。联合横向核的非对角块二范数也有界，由半正定分块的 Cauchy 或对两份上述同层内积取协方差即可。每一条图内的层边上，(5) 的一阶迹项是这条边的横轴重叠均值，极限有界。

以上高斯极限的各上界可对 $q\le q_0$ 统一取定，因为 $A$ 的最大本征值为一，余块的范数严格小于一，且 $T$ 的二范数有限。故按 (5) 有统一正半径的指数矩，可将 $q$ 至少提高一固定步长。此时乘入的权仅用已经联合控制的少数图内重叠。按有限步迭代即得高斯律，允许最后的步长随图变化。归一因子按高斯行列式计算，主模分离出 $s^{-N/2}$，故给 (6)。

最后，$\log j_q(u)$ 是 $|u|^2$ 的凹函数，因真实 $qW$ 图上 $\bar M$ 是非负磁窗，使用单轴根乘积。由 (6) 在 $|u|=0,1$ 的弦斜率得
$j_q(u)\le C_{q_0} e^{-c |u|^2}$。故 (4) 的右边可过极限。下一节也给出在 $U$ 处分离首项时所需的控制。

## 在任一有界压强水平上还原层主窗

给出一个转换步骤。设沿一列 $q$、$\epsilon=\eta/\sqrt s\to0$，在 $Q_{q,h}$ 中记
$$
       R_i=\sqrt{s}\,M_i,\qquad
       V_i=R_i-a_i \sqrt{s}\, h.
$$
下文把 $R$ 用在列阵上时指 $R_i$ 组成的阵列。假设以下三条成立。

* $j_q(u)$ 在 $u$ 紧集上有一致正下界，并有上界 $C e^{-c|u|^2}$。
* 在 $Q_{q,0}$ 中，令 $C$ 是 $R_i$ 的单轴 $m\times m$ 协方差，则 $\|C\|\le1+o(1)$。
* 对每个固定 $u$，在 $h=u/\eta$ 时 $\mathbb E_{Q_{q,h}}V=o(1)$，且 $\mathbb E_{Q_{q,h}}(\sum_i a_i V_i)=O(\epsilon)$。

则对任意固定 $0<b<1$ 有
$$
    j_q(u)\,\mathbb E_{Q_{q,h}}
                e^{b\|(I-aa^{\mathsf T})R\|^2/2}
                   \le C_b e^{-c_b |u|^2},
                            \qquad h=u/\eta .                       \tag{7}
$$
所有量都对足够大的图而言。第二条的算子范数上界仅需限制于 $a^\perp$。

先从第一条得到 $a^{\mathsf T} Ca=1+O(\epsilon^2)$。在 $Q_{q,0}$ 给 $\sum_i a_i R_i$ 加单轴场 $y$，对数配分比减去 $y^2/2$ 恰是
$\log(j_q(\epsilon y e_1)/j_q(0))$。按[同一根乘积的二阶弦差](center.md#真竖边图上的小值事件)取平方参数 $0,1/\epsilon^2,2/\epsilon^2$ 即得。这里及下文的共同场用单轴实源时取任意固定方向。

对 $Q_{q,0}$ 中沿各层主窗的单轴非负场 $x$ 记亏损函数
$$
       D(x)=\tfrac12 x^{\mathsf T} Cx-
                 \log\mathbb E_{Q_{q,0}} e^{\sum_i x_i R_i^1}.
$$
它逐坐标不减，由[弱腿交错](../arrival/linear.md#一根弱腿的两场亲和度)将整个场当一窗使用。在 $x=a/\epsilon$ 各偏导非负，按 $a$ 加权的和由第三条及 $a^{\mathsf T}Ca=1+O(\epsilon^2)$ 至多 $O(\epsilon)$。由于 $a_i>0$，每一项均如此。再由第三条的均值误差有
$$
                   (I-aa^{\mathsf T})Ca=o(\epsilon).
$$

令 $y=u/\epsilon$，$z$ 为任意 $m$ 个内部向量构成的阵列，满足 $a^{\mathsf T}z=0$。把各层的实向量磁源转到共同正向只增加配分，用初图及层间实际边的非负配对。置
$$
       \beta_i=|a_i y+z_i|,\qquad
       l=(|y|-\|z\|/\min a_i)_+ .
$$
于是 $\beta\ge l a$，$\|\beta\|^2=|y|^2+\|z\|^2$，$\|\beta-a|y|\|\le\|z\|$。由 $D$ 的单调性，
$$
 \begin{aligned}
  \log\!\left[j_q(u)\mathbb E_{Q_{q,h}} e^{\langle z,R\rangle}\right]
    &\le \log j_q(\epsilon l e_1)
      +\tfrac12\left(\beta^{\mathsf T} C\beta-|y|^2
                                  -(a^{\mathsf T}Ca-1) l^2\right).
 \end{aligned}
$$
后一括号至多为
$$
       (1+o(1))\|z\|^2+o(\epsilon)|y|\,\|z\|
$$
因为 $|(a^{\mathsf T}\beta)^2-l^2|\lesssim |y|\|z\|+\|z\|^2$。第一条上界给出 $-c\epsilon^2 l^2$ 的代价，保留 $-c'|u|^2$ 后足以吸收交叉项，且 $\|z\|^2$ 的系数只多 $o(1)$。令 $z$ 为该正交补上方差 $b$ 的高斯并积分即得 (7)。

这里第三条的第二个均值界其实已由第一条给出。对任意 $h$，沿单位方向读 $\sum a_i V_i$，中心对数配分在 $t$ 点等于
$$
     \tfrac12 t^2+\log j_q(u+\epsilon t e)-\log j_q(u),
$$
其中 $e$ 为该方向。上述根乘积的二阶弦差使 $\log j_q$ 作为平方半径的函数在每个紧集各固定正阶导数都有界，和[主模增量](../duplicate/approach.md#增加一根轴的作用)的证明相同。因此中心均值是 $O(\epsilon)$、方差是 $1+O(\epsilon^2)$、四阶累积量是 $O(\epsilon^4)$。

对固定 $q<1$，三条由 (6) 与高斯模式极限成立。第二条也可直接读出 $s(I-qA)^{-1}$。所以在 (4) 的被积式中加入
$$
          e^{s(U-U_+)}
                  =\exp\{\tfrac12
                       \langle (I-aa^{\mathsf T})R,
                                     A(I-aa^{\mathsf T})R\rangle\}
$$
时可用 (7) 通过极限，选 $b$ 严格大于 $A$ 在 $a^\perp$ 上的最大特征值与零。对每个 $i\ge2$，所乘的期望因子在极限中为
$(1-s\theta_i/(1-q\theta_i))^{-N/2}$，连乘后将 $D_0(q)$ 换成 $D_0(1)$。故
$$
    \eta^N\mathbb E e^{U+qB}=D_0(1)D_1(q)I_a+o(1)
                       \qquad(0\le q\le q_0<1).                    \tag{8}
$$
整个转换在后续 $q\to1$ 时仍用同一引理，只需另证三个条件。
