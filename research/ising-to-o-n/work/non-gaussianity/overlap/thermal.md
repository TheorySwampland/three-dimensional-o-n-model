# 任意空间矩阵势下的磁配分和入点行

**研究推导，待复核。** 沿用[裸表的正单槽展开](../fock/trigger.md#结论)的三维最近邻零场单位球面、固定整数 $N\ge5$、偶周期磁化率端点和原温度周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录。先热力学后格距。在首达真面报告的候选列上保留 $a>0$，原入点 $b$ 按 $V_q(b,h)=1$ 规范，未动开侧 $H$，$\ell=G\nu$ 为入口势，$\ell(h)=1$。时间按 $m_R=R^3 b_R$ 定标。以下用[删圈](../twoplane/tilt.md#历史的正核)容纳矩阵势，未要求未平滑二荷在体窗上有有限二次矩。

## 测度和结论

在 $q$ 另开固定 $m$ 条裸桥，体窗光滑紧支在 $H$，允许重叠。用 $\mu_m$ 表指定共表测度，$\tau_m=Z_m\mu_m$，$Z_m=V_{q_m}(b,h)$。可按旧桥的全部格步和停留作任意筛选 $0\le W\le1$。取共同极限
$$
     M=\lim\mu_m[W]>0,\qquad
     \beta=\lim\tau_m[W]/M,\qquad b_0=a\beta .
$$
在 $W\mu_m/\mu_m[W]$ 下，给出旧桥后在余图 $q_m$ 上进行下节的删圈，势为 $V(i/R)/m_R$。这里 $V$ 是 $H$ 内任一光滑紧支的实对称半正定 $N$ 阶矩阵窗。删完后抽一份带该真实负二次势的自旋，实坐标 $X$ 含 $\sqrt2$ 倍实际半径，窗和点腿用磁单位，所有平均包括旧表和删量。对不同的 $V$ 可以分别作试验。记
$$
 \begin{aligned}
    G_V&=G-\alpha G\sqrt V(I+\alpha\sqrt V G\sqrt V)^{-1}\sqrt V G,
                     &&\alpha=1/\sqrt2,\\
    l_V(g)&=\int (G_V g)\,d\nu,\qquad
    K_V=\iint G_V(x,y)\,d\nu(x)d\nu(y).
 \end{aligned}
$$
$G$ 对各色逐个作用，$l_V$ 将向量窗送到 $\mathbb R^N$。$K_V$ 用[入口的能量逼近](tilt.md#两根轴的局部质量可以读出)定义，那里逼近 $\nu$ 只用[入口能量界](../onset/atom.md#记录与条件能量)。$K_V$ 正定，因对磁能量中任一窗有
$$
     (1+\alpha\|\sqrt V G\sqrt V\|)^{-1}G\preceq G_V\preceq G
$$
作为二次型，且 $\nu\ne0$。算子界由在 $G$ 的能量完备化中用映射 $g\mapsto\sqrt V Gg$ 配方得到，其范数平方为 $\|\sqrt V G\sqrt V\|$。下式把格图上的自旋和有限磁窗写成 $X(g)$，$X_b$ 是整组原入点磁腿，规范仍按给出首达报告的 $q$。

有实对称矩阵 $C_V$，对任一固定有限表的实向量测试窗 $g$，
$$
 \boxed{\begin{aligned}
       E e^{X(g)}
          &\longrightarrow
           e^{G_V(g,g)/2}\bigl(1+\tfrac12 l_V(g)^\top C_V l_V(g)\bigr),\\
       E[X_b e^{X(g)}]
          &\longrightarrow \beta e^{G_V(g,g)/2}l_V(g),\\
       C_V&\succeq0,\qquad \operatorname{tr}(K_V C_V)\le2 .
 \end{aligned}}                                                     \tag{1}
$$
前两行在有限复系数紧集上一致。$C_0=b_0 I$。若 $V=\operatorname{diag}(v_1,\ldots,v_N)$，则 $C_V=\operatorname{diag}(b_{v_1},\ldots,b_{v_N})$，$b_v$ 是[一行杀死系数](outer.md#任意杀死率的上界与下界) $c_v$ 除以 $M$。可以保留任意固定旧表筛选，故矩阵结论适用于给定旧表后的混合试验。这里没有对给定每一份删量以后的自旋律作相同断言。

## 有限图的正删圈

本节的步时为原始时间，势写作 $D_i=V(i/R)/m_R$，也可用任意逐点实对称半正定矩阵。令 $s_i$ 含实际半径。记 $B_D(p)$ 为平方半径 $p$ 上带 $-\sum_i s_i^\top D_i s_i$ 的方向配分乘 $\prod p_i^{N/2-1}$，向外零延拓。对[普通裸路径](../twoplane/tilt.md#负二次势和两条路)保留步列和每次停留时间，取
$$
              U_D(\gamma)=
                \prod_{\text{沿途 }(i,t)\ \text{从左向右}} e^{-tD_i}.
$$
它是收缩，倒读取转置。用 $R_{ij}$ 表裸路径测度，$T_\gamma$ 为逐点时间，$|\gamma|$ 为总时间。令
$$
    dL_D=\frac12\sum_i
              \frac{N-\operatorname{tr} U_D(\gamma)}{|\gamma|}\,
                                                   dR_{ii}(\gamma),
       \qquad
    \Phi_D=\sum_{n\ge0}\frac{L_D^{*n}}{n!}
$$
其中先把每枚闭迹推到 $T_\gamma$，再对时间表卷积。$L_D$ 非负，零步也要保留。因逐段比较 $I-e^{-tD_i}$，分子至多 $N |\gamma|\max_i\|D_i\|$。于是
$$
       B_0=\Phi_D* B_D,\qquad
       \frac{\Phi_D(dT)B_D(p-T)}{B_0(p)}                            \tag{2}
$$
给出一份删量概率。

为证，对 $p$ 作 Laplace 变换，令 $A=\operatorname{diag}(s)-J/2$，其中 $s$ 此处为充分大的实参数，$J$ 是格点边强。令 $\mathcal A=A\otimes I$。实高斯积分给
$$
               \log\frac{\widehat B_0}{\widehat B_D}
          =\frac12\log\frac{\det(\mathcal A+D)}{\det\mathcal A}
          =\frac12\int_0^\infty\operatorname{tr}
                \left[(\mathcal A+r I)^{-1}
                      -(\mathcal A+D+r I)^{-1}\right]dr .
$$
对两个逆阵逐步展开，每次停留积分用
$\int_0^\infty e^{-(s_i+r)t} e^{-D_i t}\,dt$。取迹要求闭合，$r$ 积分给总时长的倒数，正好是 $\widehat L_D$。逐项可先取 $s$ 大，用收缩和上面的总时长界支配。Laplace 唯一性及[时间单纯形的连续性](../twoplane/tilt.md#负二次势和两条路)给 (2)。

在 (2) 的新图 $p-T$ 抽带势自旋，读固定磁腿的物理矩。变换中每个配对只多一个逆阵 $\mathcal A+D$ 的逆的相应矩阵元，因实腿已带 $\sqrt2$。因此在取删量平均以后，按普通 $p$ 图的指定共表取路径，每条路径的端点颜色用 $U_D$ 收缩，所有其它权完全不变。确实 $B_D$ 与 $\Phi_D$ 在扣完这些开路后卷积，恢复的正是 $B_0$。这给出同一图上任意固定条数开路的矩阵读法。有限周期图上先证明，固定格距时对实际触及的数据作有限截断，按普通桥的有限前缀近似及有限支撑读数放开。也可直接沿周期逼近取各项极限，下面的支配只用普通桥。

## 正单槽项的两端

按[正单槽展开](../fock/trigger.md#结论)，在归一筛选后的测度上，新增普通桥的开侧可见律是参考段 $Q$ 加一份正测度 $S$，后者从非负标量端 $f$ 到 $g$ 的质量是 $b_0\ell(f)\ell(g)$。多条桥的联合律只允许一条使用 $S$。可同时读取路径两端和 $U_D$，因为它按定标时间已是 $V$ 的有序指数。选标量光滑紧支速率在 $V$ 的支撑上为一，先限总钟长再展开有序积分，按时间无原子取限，余下用矩阵收缩和紧性。写 $S_V(f,g)$ 表以向量端 $f,g$ 对这份 $S$ 从起到终按 $U_D$ 收缩得到的量。包含端窗的定标体积积分，向量端逐坐标读取。倒读给对称性。

有
$$
                    S_V(f,g)=l_V(f)^\top C_V l_V(g).               \tag{3}
$$
给出矩阵版本的[终窗消去](../fock/killed.md#把最后一枚标记改成终端)。记 $U_{0,t}$ 为从起步到 $t$ 的有序指数。逐路有
$$
       U_{0,T}
          =I-\int_0^T V(I_s)\,ds+
              \int_{r<s}U_{0,r}V(I_r)V(I_s)\,drds .
$$
若每个坐标都满足 $\ell(g_j)=0$，第二项用首标记，第三项用[五分量有号换端](../fock/align.md#只留两维末块)于 $r,s$，把 $U_{0,r}$ 作为适应测试。它有界，且可见，所以两式也可用于从裸测度减去参考段后的 $S$。末标记改为终窗 $\alpha V Gg$，得到
$$
                       S_V(f,g+\alpha V Gg)=0 .
$$
同一计算对参考段给 $Q_V(f,g+\alpha V Gg)=G(f,g)$，因而 $Q_V=G_V$。$I+\alpha V G$ 的逆为 $I-\alpha V G_V$，把光滑紧支向量窗仍送到同类窗，按[差商论证](../fock/killed.md#把最后一枚标记改成终端)逐分量即可。这时 $\ell(g-\alpha V G_Vg)=l_V(g)$ 按坐标成立。故 $S_V$ 在 $\ker l_V$ 上为零，两端对称。$l_V$ 满射，因为 $l_V(h e_j+\alpha V G(h e_j))=e_j$，即得 (3)。$C_V$ 的定义不用除以很小的杀死后行。

## 磁矩与正性

每份新增开路给一个 $G_V$，其中至多一份可另取 (3)。以同一向量窗读 $2n$ 枚腿，故除以 $(2n-1)!!$ 的矩为
$$
              G_V(g,g)^n+n G_V(g,g)^{n-1} S_V(g,g).
$$
若多插一根 $b$ 腿，它必须接到一根磁腿。乘回原报告概率以后，$b$ 分母消去，成为原主桥和全部辅助桥的一份指定共表。由[给定旧表的可见律](../onset/guest.md#结论)在所有附加普通桥上恢复参考段，再用[着陆点的条件律](../largefield/landing.md#条件预测之差)及[入口换窗](../onset/atom.md#真前缀上的换窗)，从 $b$ 向 $g$ 的矩阵传递给出 $\beta l_V(g)$。此处用势只在 $H$ 内，真实入步以前无此时间。剩余各配对均取 $G_V$，没有第二个额外项。

磁源的 Taylor 尾以全部端窗之模放大到同一正窗，删圈的矩阵元逐路以一上控。所需尾在原裸表和激活表上分别由[普通倍率配分](vanish.md#一组候选图)的矩界与原图普通磁矩界支付。具体地，旧端用同一实色放开配对，普通配分用单轴根乘积；含 $b$ 时把全部读数用正相同端窗放大，使用[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)。在两倍剂量处有界就控制当前剂量的尾。故给出 (1) 两母式。

取高斯参考场 $\mathcal X$，协方差 $G_V$。令 $U_j=\mathcal X(\nu e_j)$，按能量逼近读取。由 (3)，第一行母式对应的有号密度相对参考场为
$$
                      1+\tfrac12
                        (U^\top C_V U-\operatorname{tr}(K_V C_V)).
$$
它必须非负，因真实自旋的有限维边缘均为正测度，取逼近 $\nu$ 的有限窗表后用二阶收敛即可。$K_V$ 正定，所以 $U$ 有满支撑，给出 (1) 的末行。对角势下的各项直接按轴读 (3)，得到所述 $b_v$。
