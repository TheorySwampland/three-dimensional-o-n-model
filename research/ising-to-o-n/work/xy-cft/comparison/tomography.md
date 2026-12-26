# 只测同一方框的角矩阵元

**研究推导，待复核。** 在三维自由 XY、$\beta_\chi$ 的任一磁聚点工作。取[开片磁压缩](../pulserow/join.md#连通开集)的 $\mathcal R,N_0,p_{\rm m}$ 和[面角乘子](../cofinal/shape.md#外部或有孔部分的局部磁乘子)。以 $\mathcal D(V)$ 记由开面片 $V$ 内紧支的磁角乘子生成的物理代数，以 $D(V)$ 记它在磁空间的限制。两份空间上的真空都记作 $\Omega$。

取同心开坐标方片 $X\Subset E$，写
$$
             Y=\Pi\setminus\overline E,\qquad Z=E\setminus\overline X .
$$
取几乎处处的内外半径，特别可在任意预给的两段正余量内选取。则
$$
  \boxed{\quad
     S\in N_0(E),\quad [S,D(Z)]=0,\quad
     \langle f\Omega,Sg\Omega\rangle=0\quad(f,g\in D(E))
                \quad\Longrightarrow\quad S=0 .
        \quad}                                                      \tag{1}
$$
因此给出这些矩阵元就确定该类读数。外面无需再测第三份远角。没有假设真面两端相对条件积的密度处处为正。

## 整个外部作第二孔

用正则半径，使 $E,Z,X^c$ 上的角条件投影保持磁空间，且从内外都有强连续性，见[有限格形的正则性](../cofinal/shape.md#投影不增加物理支撑)。同样保留以下论证中有限多种形状的正则性，另有参数时按 Fubini 取几乎每个值，最后只用其中一列。沿用[同一枚正投影的两种坐标](../cofinal/rotate.md#同一枚正投影的两种坐标)，$X$ 配控制圈 $Z$ 的原格投影 $T_X$ 在物理空间约化，且 $T_X\Omega$ 对 $\mathcal D$ 循环。

以下先在每一格距用真实角 $x,y,z$。设 $p_n$ 为原面律，$q_n=p_n(dz)p_n(dx\mid z)p_n(dy\mid z)$，换图乘 $\sqrt{k_n}=\sqrt{dp_n/dq_n}$。用 $a,c$ 和 $b,c$ 分别表示 $x,z$ 和 $y,z$ 上的磁坐标。按[条件振幅的有限表](../fixed/turn.md#条件振幅没有额外变量)，在换图后的超积中，$\sqrt{k_n}$ 的向量恰为
$$
              \sqrt k\in L^2(q),\qquad
     q=\pi(dc)\,\mu_c(da)\,\nu_c(db),\qquad k=dp/dq ,
$$
其中 $p$ 是磁坐标的真联合律。特别给定 $c$ 后，$k$ 对任一槽积分等于一，另一槽几乎处处如此。

此次用整外部作孔仍给出**满**物理表示 $\mathcal K_{\rm loc}=L^2(q)$。确实 $T_X$ 在 $q_n$ 中对 $x$ 作条件平均，故其真空向量在 $L^2(q)$ 中为
$$
               h(b,c)=\int \sqrt{k(a,b,c)}\,\mu_c(da)>0 .
$$
对有界单侧乘积先算，用 $Z$ 上的投影正则性传入极限，再用二阶收缩即可。两个单侧乘子族均属 $\mathcal D$，合在一起生成 $\mathcal D$，见[乘子及正向量](../cofinal/rotate.md#用乘子测量正向量)。每份乘积在 $h$ 上的作用正是普通乘法。其闭包一方面是全部 $L^2(q)$，另一方面由上述循环性就是整个物理空间。磁投影 $p_{\rm m}$ 对应 $1_{\{k>0\}}$，因为真空的乘子循环空间为磁空间。单侧磁坐标在正则半径上由紧内小片生成，这也说明 $D(E)$ 可取为 $a,c$ 上的所有有界函数。

## 在外沿把角记录分开

有
$$
              \mathcal D(X^c)=\mathcal D(Z)\vee\mathcal D(Y).
                                                                    \tag{2}
$$
左侧指只用 $y,z$ 的磁乘子，按正则性可由开外部的紧内乘子生成。说明如何除去夹在两部间的固定边界。设 $W$ 是 $\partial E$ 的宽 $w$ 小带，$H=X^c$。对只读 $H$ 的有界磁函数 $f$，有
$$
          \|f-Q_{H\setminus W}f\|_2\longrightarrow0
                            \quad(w\downarrow0).
$$
先在超滤下取同列极限。由[任意固定折线的条件信息](../guard/translate.md#同一条缝的多次平移)，$I(W:X\mid H\setminus W)\to0$。而 $Q_{\Pi\setminus W} f\to f$ 由[稀疏漏面](../separated/aperture.md)。给定 $H\setminus W$ 后，用条件 Pinsker 比较 $W,X$ 与两者独立的情况，正如[细缝删除](../cofinal/grid.md#平移交点的处理)的 (3)–(4)。在独立时两份预测相同，故得结论。必要时将 $H$ 换为略微缩入、仍含 $W$ 的正则外区，先以其条件平均逼近 $f$。于是原格读数有离开 $\partial X$ 的余量。对删去 $W$ 后的逼近作磁投影，按[有限格形 (2)、(4)](../cofinal/shape.md#外部或有孔部分的局部磁乘子)，支撑仅需放大任意小量，保持与两道边界的正距，故可分入 $Z,Y$ 两部。共同漏去 $X$ 的一只小盒，真空二阶有界逼近给物理强星逼近。这就证明 (2)。

将 $S$ 用[开片上的正规提升](../pulserow/join.md#连通开集)记作 $\widetilde S\in\mathcal R(E)\cap\{p_{\rm m}\}'$。它与 $\mathcal R(Y)$ 对易，与 $\mathcal D(Z)$ 对易由提升的忠实性及其在磁空间的交换得到。因而它与 $b,c$ 的全部乘子交换。

## 外部的条件平均

还要证明 $\widetilde S$ 同 $q$ 上给定 $a,c$ 后平均 $b$ 的投影 $P_Y$ 交换。仅知道它同 $b,c$ 乘子对易还不够。

取 $E_\delta$ 将 $E$ 各边向外移 $\delta$，$Y_\delta=E_\delta^c$，$Z_\delta=E_\delta\setminus X$。在 $Y_\delta$ 上取给定 $Z_\delta$ 后的原格条件根投影 $T_\delta$。先证
$$
       b(T_\delta)\in\mathcal R(Y)\vee\mathcal D(X^c).              \tag{3}
$$
这里的 $b(\cdot)$ 表物理一次压缩。取一圈 $V\subset Z_\delta$，介于 $E_{\delta/2}$ 和 $E_\delta$ 之间，贴到 $Y_\delta$。以只给 $V$ 的投影 $T'$ 代替 $T_\delta$，则 $b(T')\in\mathcal R(Y)$，因为[整补的量子生成](../pulserow/far.md)允许在保留正余量时使用整个外部因子。写
$$
       d_n=\frac{dp_n(dy_\delta\mid Z_\delta)}
                       {dp_n(dy_\delta\mid V)},\qquad
           m_M=\min(\sqrt{d_n},M).
$$
由[一端有界的条件振幅](../cofinal/collar.md#一端有界的面角振幅)，$E\log d_n$ 一致有界，且 $m_M$ 是只读 $X^c$ 的有界磁乘子列。应用时有界端为 $Z_\delta\setminus V$，另一端为 $Y_\delta$，中间给出 $V$，允许漏读 $X$。亦可先用 $V$ 所围的内框作有界端再限到所需端。按[截断密度的乘法](../cofinal/reset.md#分离两侧条件密度的磁性)，$b(m_M T'm_M)$ 属 (3) 的右侧。截断前后各条件根的平方差至多为给定 $Z_\delta$ 后 $d_n>M^2$ 的概率，故截断所得正收缩与 $T_\delta$ 作用于真空之差的平方至多 $4\Pr(d_n>M^2)$。固定 $\delta$ 后随 $M\to\infty$ 一致趋零。用共同漏片上制备稠密得 (3)。

在 $q_n$ 图上，$T_\delta$ 正是给定 $x,Z_\delta$ 后的条件平均。对于一份 $u(x,z)v(y,z)$，结果为 $u E_{p_n}[v\mid Z_\delta]$。由 $Z$ 的投影正则性，沿合格的 $\delta\downarrow0$ 在磁侧二阶收敛至 $u E_p[v\mid c]$，这里 $u,v$ 均取有界磁函数。该范数比较在 $q_n$ 中成立，因为 $y,z$ 边缘未变且 $u$ 一致有界。乘积稠密给 $b(T_\delta)\to P_Y$ 强成立。由 (2)–(3)，$\widetilde S$ 与 $P_Y$ 对易。

于是按 $c$ 分解，
$$
                \widetilde S=\int^\oplus A_c\otimes1\,\pi(dc).
                                                                    \tag{4}
$$
确实在 $b$ 纤维上，全部乘子及投到常数一的秩一投影生成全部有界算子。这里没有用 $S$ 本身支在一个比 $E$ 更小的开集。

## 密度有零区时的矩阵元

按 $c$ 固定一份纤维，省略下标。令 $r_a(b)=\sqrt{k(a,b)}$，$\|r_a\|_{L^2(\nu)}=1$。式 (1) 的矩阵元条件对 $c$ 作分箱，给几乎处处
$$
       J^*(A\otimes1)J=0,\qquad (Jf)(a,b)=f(a)r_a(b)
                  \quad\big(f\in L^2(\mu)\big).                    \tag{5}
$$
只需一份可数生成表即可逐纤维传递。另由 (4) 和 $\widetilde S$ 同 $p_{\rm m}$ 对易，$A$ 与下列函数的所有谱投影交换，
$$
             a\longmapsto\int_D 1_{\{r_a>0\}}(b)\,\nu(db).
$$
这是把交换式在 $b$ 槽与 $1_D$ 配对。取 $D$ 为可数生成代数中的集合，故 $A$ 关于 $a\mapsto1_{\{r_a>0\}}\in L^2(\nu)$ 可分解。等价地，先按该函数把 $\mu$ 条件分解，再由与该坐标全部指标的交换逐纤维读取 $A$。$J$ 也保留这一坐标，所以 (5) 逐份仍成立。

现在每份纤维内 $r_a$ 都是同一非零支撑上的严格正单位向量，允许舍去零测集。任意两枚这样的向量 $v,w$ 满足 $\alpha=\langle v,w\rangle>0$。取两个球，半径 $\epsilon<\alpha/4$，中心分别为 $v,w$，其在 $a$ 上的原像为 $D_1,D_2$。令 $A_{12}=1_{D_1}A1_{D_2}$。由 (5)，$J^*(A_{12}\otimes1)J=0$。在两侧分别把 $J$ 换成张量 $v,w$，算子范数误差各至多 $\epsilon$，故
$$
               \alpha\|A_{12}\|\le 2\epsilon\|A_{12}\|,
                            \qquad A_{12}=0 .
$$
这一步用有界算子而未假定其有可测积分核。为从局部矩形得到整个 $A=0$，取 $r_a$ 的分布下质量任意接近一的紧集，含于同支撑的严格正单位向量集内。该集合为 Borel 集，紧集的自乘积可由上述开矩形有限覆盖。按有限多球的隶属关系细分为有限分割，任意两份非空格的交叉压缩均为零。让紧集的质量趋于一，其指标乘子强趋一，得到 $A=0$。逐次撤去条件分解即证 (1)。

结论也适用于两份满足外圈对易的读数之差。只比较其真空均值或只比较同一枚乘子的期望，均没有用到 (5) 所需的两侧矩阵元。
