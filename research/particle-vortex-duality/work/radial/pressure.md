# 应力零能量与有限自由环的正场

**条件定理，研究推导待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$，取同一条[磁共形子列 M](template.md)，$1/2<\Delta<1$、[磁应力四点](../../../ising-to-o-n/work/xy-cft/stress/diagonal.md) $B>0$ 和[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。下文用 $a$ 表物理格距，$T$ 表标准应力，$D$ 表应力的伸缩通量。

1. 这些条件下，[点插入空间](../../../ising-to-o-n/work/xy-cft/stress/tower.md)中不存在能量 $1/2$ 的标量初级或能量一的自旋 $1/2$ 初级。这里不需要匹配、正场压强或内部群条件。
2. 能量零的插入与全部按几何变换的场在互离核中相互独立。若另加[带内洞的有限环压强检验 (1)](../../../ising-to-o-n/work/xy-cft/stress/press.md#一个压强)，则零能量只有常数。这个检验对**全部**内部表示都够，特别适用于内部反射奇的角流。

## 沿同一子列使用点插入空间

说明为何此处可沿磁共形子列用到[包含未识别点的通量](../../../ising-to-o-n/work/xy-cft/stress/tower.md)及[通量伴随](../../../ising-to-o-n/work/xy-cft/stress/grading.md)。这些推导原取全格距磁收敛。我们只涉及同一条子列内的共同聚点，不在中间尺度重新选定磁理论。

记 $m_l$ 为自由 $Q_{4l}$ 下以 $\partial Q_l$ 为条件的预测的一阶绝对矩。$\mathcal V_p$ 中每份格点实现支在 $o(1/a)$ 格步内，且每个固定充分小的 $u>0$ 有
$$
              \limsup_a m_{\lfloor u/a\rfloor}(A_a)
                                      \le C_A u^{-p}.                \tag{1}
$$
取商用任一坐标镜面反射范数。若极限在一个固定正镜距为零，则在其它正镜距均为零。[单镜到自由盒 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)使所有固定正半径的 $m$ 趋零。故这份零向量可从任意互离核中去掉。可数族逐次添加插入时先前的等式保留。

* 归一磁点的 (1) 取 $p=\Delta$。事实上[正边界上盖](../../../ising-to-o-n/work/xy-cft/stress/fixed.md#用一阶预测控制全分离核)的平方只需付 $C z(a)^2 X_{\lfloor u/a\rfloor}/\lfloor u/a\rfloor^3$，其中 $X_l$ 是二点盒和。这在固定 $u$ 由 M 的二点测度极限至多为 $C u^{-2\Delta}$，常数与 $u$ 无关。正距点值及差商由同段的解析图取得。
* [六对磁腿模板](../../../ising-to-o-n/work/xy-cft/stress/diagonal.md)、[磁径向能带计数](../../../ising-to-o-n/work/xy-cft/stress/volume.md)、[多应力](../../../ising-to-o-n/work/xy-cft/stress/multiple.md)和[局部 Ward 作用](../../../ising-to-o-n/work/xy-cft/stress/remove.md)本已在子列上成立。[标准应力的壳界 (2)](../../../ising-to-o-n/work/xy-cft/stress/visitor.md#所用应力的壳界)先固定模板物理宽度 $l$。在 $16l$ 的 (1) 只用前一项的两个半径 $c l$ 的磁点，在 $32l$ 至任意固定 $H$ 的镜距上只用同列连续四点与径向收缩。故可照原证明在这条列上慢缩 $l$，得 $p=3$，即使把 (1) 要到每个固定的大 $u$ 也成立。
* 其后[分离核、通量和总通量](../../../ising-to-o-n/work/xy-cft/stress/tower.md)的外幂转移及切口、近镜与远镜比较全是原格统一估计。每次传到极限只固定有限个物理尺度，通量壳缩小、外半径送无穷和外幂串长度送无穷都在取极限之后。故得到同一套 $P,D,M_{ij},K_i$ 及 $L_i=\partial_i-P_i$，有 $[L_i,Q_v]=0$，$\dim\mathcal V_p<\infty$，$0\le D|_{\mathcal V_p}\le p$。其[剩余核](../../../ising-to-o-n/work/xy-cft/stress/remainder.md)和[三阶限制](../../../ising-to-o-n/work/xy-cft/stress/tier.md)只用这些等式、(1) 与极限反射正性。
* [自由通量方程](../../../ising-to-o-n/work/xy-cft/stress/free.md)中消去极部的新插入也由固定半径的 (1)、互离核和单镜比较取得。下文另用[第二份应力的唯一性](../../../ising-to-o-n/work/xy-cft/stress/split.md)，其同号短边消失在此取[磁荷二严格高于 $2\Delta$](../../../ising-to-o-n/work/xy-cft/surface/single.md)及径向收缩。若需核对非高斯性，广义自由磁四点的无迹自旋二面差去真空后为 $O(h^2)$，乘模板的 $h^{2\Delta-3}$ 趋零，违反 $B>0$。其余两个通量的交换、分离聚类与碰撞相容性都在同一份点插入空间内进行。

## 自由端点可直接排除

若 $A$ 是上述两类自由初级之一，取 $A'$ 为它的实际坐标镜像，能量同为 $d>0$。[双点换图 (1)](../../../ising-to-o-n/work/xy-cft/stress/freepair.md)给每个互离磁词 $F$ 的
$$
                [A A' F]=[A A']\, [F].
$$
其证明只移动磁点，使用上节的极部消失、总通量、远镜面聚类及分离预测。让 $F$ 为 $z$ 处的六对磁腿模板的任一极化。先固定宽度，再送至零，有
$$
                       [A A' T(z)]=0 .
$$
说明极限的合法性。可把对角列中标准应力与固定宽度模板之差投到一张离中心正距的镜面，其范数先送格距再送宽度为零，因为自配对只含纯磁模板。把 $A,A'$ 放在镜面另一侧用反射 Cauchy，得一开集的等式。标准应力的互离核实解析，遂得全域等式。等价地，可用[相差模板的自由盒预测](../../../ising-to-o-n/work/xy-cft/stress/class.md#两个守恒自旋二)直接传到任意分离外词。

把局部伸缩通量积分在只包围 $A$ 的壳上，得到 $0=[(DA)A']=d[A A']$，故 $A=0$。若取复自旋表示，先在相应实等型空间作此论证，或在镜像取复共轭。这里正能量是关键，以下零能量没有这个矛盾。

## 两组互离词

称一份点插入为几何初级，若 $K_i$ 消去它、$D$ 给固定能量，$M_{ij}$ 给通常张量转动且 $P_i=\partial_i$。这些点的几何导数也满足 $P_i=\partial_i$。取 $F$ 为这种点及其导数的互离词，$G$ 为任意数目的零能量点词。则
$$
                        [F G]=[F][G].                              \tag{2}
$$
确实，$D=0$ 由升降与正定性给全部 $Q_v=0$。在总平移通量中只剩 $F$ 的整体几何平移，故单独移动 $F$ 配对不变。三维的相对平移空间只挖掉有限点。沿一轴送至无穷，由[有间隙最大相关](../../../ising-to-o-n/work/ward/gap-parity.md#定理)第零级及两组的近镜面界得 (2)。各自固定词减均值后只需 $O(L^{-1})$ 的远距上界。特别每个中心化零能量点都磁不可见，且与自己的镜像满足[成对测试](../../../ising-to-o-n/work/xy-cft/stress/null.md#单插入不可见时的成对测试)的因式分解前提。

## 正场屏蔽无需内部反射偶性

沿用[压强的几何、记号及检验](../../../ising-to-o-n/work/xy-cft/stress/press.md#一个压强)。在 $L=Q_{8R}\setminus Q_{\lfloor R/8\rfloor}$ 内，$I=Q_R\cap L$、$C=\partial Q_{8R}$，正纵场支在 $Q_{6R}\setminus Q_{2R}$，大小 $t/(R^3 a_R)$，$a_R^2=E[s_0^1s_{R e_1}^1]$。设
$$
      \mathcal P_L=\log\frac{\Pr_L(I+,C+)}{\Pr_L(I+)\Pr_L(C+)}.
$$
假设 $\inf_{t>0}\limsup_{R\to\infty}\mathcal P_L(t)=0$。对一条指定子列，只须 $R=\lfloor u/a\rfloor$，其中固定 $u>0$ 足够小，可取 $u=1/1024$，镜像对放在 $0,2e_1$ 或其坐标置换。

把 $L$ 在 $C$ 接上外侧 $H$ 至 $Q_{128R}$ 得 $q_w$，$H$ 不重计 $C$ 的内部边。$O=Q_{64R}\setminus Q_{32R}$。对读 $I,O$ 的任意两份模至多一的函数 $f,g$，有
$$
         |\operatorname{Cov}_{q_w}(f,g)|
                        \le C_0\sqrt{e^{2\mathcal P_L}-1}.          \tag{3}
$$
证明如下。令 $\mu,\nu$ 为在 $L,H$ 分别计算的 $C$ 概率密度，$\mu_+,\nu_+$ 另给 $I+,O+$，$\mu_F,\nu_g$ 为插入 $F=f-E_L f,g$ 的边缘。对 $C$ 的任一 Fourier 字符 $\chi$ 置 $X=E_L[\chi\mid I]$。由[任意相位的模比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，$|X|\le\widehat\mu_+$，同时 $E_L X=\widehat\mu\ge0$。因此
$$
       |\widehat{\mu_F}|^2\le E_L|F|^2 E_L|X-\widehat\mu|^2
                               \le \widehat\mu_+^2-\widehat\mu^2,
          \qquad |\widehat{\nu_g}|\le\widehat\nu_+ .
$$
每一频率都用这个方差估计，允许 $f$ 取角反射奇部。Parseval 和加权 Cauchy 给
$$
 |E_{q_w}[F g]|\le
        \frac{\sqrt{\int(\mu_+-\mu)\nu_+\int(\mu_++\mu)\nu_+}}
                        {\int\mu\nu}.
$$
按[两图的压强比值](../../../ising-to-o-n/work/xy-cft/stress/press.md#从压强到两个任意有界读数)，$\int\mu\nu_+/\int\mu\nu\le C$，$1\le\int\mu_+\nu_+/\int\mu\nu_+\le e^{\mathcal P_L}$。把 $g$ 换为 $g-E_{q_w}g$ 即得 (3)。

现在对 (2) 中中心化的零能量镜像对用[内外两端换权](../../../ising-to-o-n/work/xy-cft/stress/press.md#单磁不可见和双磁因式分解)，该处两次协方差都改用 (3)。端权的一致有界性只用 (1) 与固定距离切口。对每个固定 $t$，有号端权下的正场矩极限仍可按同一证明取得。实际磁剂量因 $a_R z(a)\to u^{-\Delta}$ 有固定极限，碰撞带删除用 M 的二点局部有限性、无对角质量和逐色 Wick，固定剂量指数尾也由同一 Wick 界控制。所得
$$
                     |[A A']|\le C\limsup_a\sqrt{e^{2\mathcal P_L(t)}-1}
$$
中 $C$ 对 $t$ 一致，故零能量镜像平方为零。以上附加压强只用于最后一步。若直接有相应内部表示上的成对测试，同一结论成立。
