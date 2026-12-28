# 三维最近邻 XY 磁场的全格距唯一性

**研究推导，待独立复核。** 下文给出由本单元及粒子涡旋单元的研究结果组成的一条候选证明。所用结论按各页的证明及其适用范围引用。没有把整条论证形式化。

## 结论

在 $\mathbb Z^3$ 上取 $s_x\in S^1$，相互作用为 $\beta\sum_{\langle x,y\rangle}s_x\cdot s_y$，无外场，取自由盒的热力学极限。$\beta=\beta_\chi$ 是这份自由态的磁化率端点。任意固定非零实 Schwartz 函数 $p$，令
$$
       S_a(f)=a^3\sum_x f(ax)s_x,\qquad
       b(a)=\|S_a^1(p)\|_2,\qquad \Phi_a=S_a/b(a).
$$
则
$$
   \boxed{\qquad \Phi_a\ \Longrightarrow\ \Phi\quad(a\downarrow0)
              \quad\text{且全部固定测试的联合矩收敛}.\qquad}           \tag{W}
$$
这里是两分量随机温和分布的律。$\Phi$ 非零、非高斯，全部互离磁核共形协变，磁维数 $1/2<\Delta<3/4$。其它确定性正标量归一的任一非零弱子列极限都等于 $c\Phi$ 的律，$c>0$。固定探针方差以后 $c=1$。未在此认定磁化率端点与其它定义的端点相同。

证明分两步。第一步只在一份临界磁聚点上处理升温，证明真正的逆相关长度具有严格正的缩放下界。第二步把升温限于中间一圈，用它排除真实尺度更新中恰好不收缩的非磁正底，应用已得的[单点选择定理](arrival/select.md)。

## 临界起点

[磁场紧性](../os/field.md)给非空紧的聚点集 $K$。[X1081](equator/global.md)给其中每一份场的归一伸缩不动性、非高斯性、共形性及同一角势。此处使用的是**逐聚点**结论，其证明在全格距选择之前。各场仍可有不同谱。用整数 $n$ 作单位长度足够，因为移动格距的倍率趋于一时不改极限，见[归一化](normalization.md#标度和指数)。

取任意实现列 $\Phi_{1/n}\Rightarrow Q$。在 $Q$ 的磁径向空间中以 $e=e(Q)$ 表内部 $O(2)$ 不变部去真空的首能量。真实角面给出的物理空间还可能有磁空间正交补，按保持每个磁观测的[紧交换群](comparison/symmetry.md)分解，以 $d_\chi$ 记非平凡特征标的最低能量。这里的 $\chi$ 与磁自旋的内部转角权不同。由[四点交叉和完整首层](temperature/crossing.md)，
$$
       2\Delta(Q)<e<\min\{4\Delta(Q),11/4\},\qquad
                    e<d_\chi\quad(\chi\ne1).                         \tag{1}
$$
这里对额外荷只使用[磁四荷比较](flux/fourth.md)的谱下界，不使用其中以选择为结论的推论。

以 $U(x)$ 表一条固定方向的最近邻点积减临界均值，取垂直方向 $e_2$。置
$$
       p_n^2=E_c[U(0)U(ne_2)],\qquad T_n=n^3p_n,
       \qquad \beta_n(t)=\beta_\chi-t/T_n .
$$
由[真实热键](temperature/unit.md)，$T_n\to\infty$ 且对固定 $a>0$ 有 $T_{\lfloor an\rfloor}/T_n\to a^{y}$，$y=3-e>0$。用同一份 $Q$ 的[紧支热级数](dose/table.md)及[齐次极限](dose/whole.md)，对固定 $t>0$ 在 $\beta_n(t)$ 得到磁律 $\Phi_t$，点积二点记 $G_t(x)$。这里的临界磁单位可乘一个只依赖 $Q$ 的正常数，使 $G_0(x)=|x|^{-2\Delta(Q)}$。$G_t$ 在小的正距上严格正，由剂量零处连续及伸缩律得到。

## 真质量不能在热单位下消失

记 $m(\beta)$ 为全格轴向普通二点的指数率。对每个 $t>0$ 有
$$
              \boxed{\qquad
          0<\liminf_{n\to\infty} n m(\beta_n(t))
             \le\limsup_{n\to\infty} n m(\beta_n(t))<\infty .
                     \qquad}                                      \tag{2}
$$
上界由[小倍率的两个轴值](dose/whole.md#进入硬端估计前的质量上界)。为证下界，若某子列 $n m(\beta_n(t))\to0$，只保留这列，以下 $S$ 为**连续场内的**物理长度。

### 得到可供第二次放大的场

固定 $A<\infty$，在当温行 $1\le l\le L\le An$，[X1457](reheat/length.md) 可取 $D=1$。因常数不依赖 $A$，先固定任意两正半径再送格距得
$$
   c (S/r)^{1+\eta}\le G_t(r)/G_t(S)
                              \le C(S/r)^{3/2-\eta}\quad (0<r\le S). \tag{3}
$$
分母严格为正也可先把 (3) 写成交叉乘积，由小正距传到每一正距。由此 $\Phi_t$ 改作当温盒和归一就在[变温聚点族](reheat/field.md)中。
$$
            P_S=\operatorname{Law}\left(
                 \Phi_t(S\,\cdot)/\sqrt{G_t(S)}\right)
$$
是这唯一指定的场伸缩后作单位距离归一。两种归一的转换在紧族上连续且非退化。由[连续轨道两端](reheat/orbit.md)，每个 $S\to\infty$ 的聚点 $P$ 都是共形不动场。关键是这条轨道的非负直臂缺额可积，故在其每个端点的所有倍率上处处为零，再用轴上的应力迹判别。此步不使用变温行列的全列选择。

### 同一个协方差的两幂

在[移动首线](infrared/line.md#测试与结论)的几何中取两份实磁偶极 $H,A$。每份是两枚非负、非零、互离平滑窗的异号磁乘积取实部，$H$ 在原点附近作立方平均，$A$ 留在远处。按 $s$ 放大并给每条腿除以 $\sqrt{G_t(s)}$ 得 $H_s,A_s$。写
$$
                  C(r,S)=\operatorname{Cov}_{\Phi_t}(H_r,A_S).
$$

* 固定 $r$，按[真实热标](dose/actual.md)、[同温有限阶消去](heated/transfer.md)、[单侧预算](heated/budget.md)、[局部热响应](heated/local.md)，有
$$
                0\le C(r,S)\le C_{r,t,\epsilon} S^{-3+\epsilon}
                                                       \quad(S\gg r). \tag{4}
$$
    只用这些结论中外词分母有多项式下盖的版本。由 (3)，在 $A$ 的支撑上 $G_t(S|x-y|)\asymp G_t(S)$ 且有该下盖。$H_r$ 的内腿间距有固定正下界。故先逐点再积分，幂次无损。没有在整空间上交换临界温度微分和无穷远积分。
* 存在充分大的固定 $r$ 和固定二进倍率 $K_0$，在 $S=2^jK_0r$ 上，
$$
                    C(r,S)\ge c_{r,t,\epsilon} S^{-11/4-\epsilon}.
                                                                      \tag{5}
$$
    这里用[只依靠磁空间和真壁的版本](infrared/magnetic.md)。给出主要的量词及其依据。

    1. 每个 $P$ 的[首磁单态](infrared/pair.md)是一条真正的标量线，与正偶极严格耦合，且 $e(P)<\min\{4\Delta(P),11/4\}$。整数交叉证书直接用于各自的共形核。
    2. 要把该能带用于真实内读数，先用[有界真壁](infrared/magnetic.md#两份有界壁)把二荷接线平方上盖为 $(l/R)^{4\Delta(P)}$ 的常数倍。借[两次切口](infrared/magnetic.md#自由盒和全格的一阶)，壁上一阶至多按 $u^{-p}$ 增长的中心插入，若 $p<4\Delta(P)$，以[先截高带再投到低带](infrared/magnetic.md#从有限高带退回所需低带)读取，只能留下磁能量 $(0,p]$。留零时真实一阶也趋零。这一结论同时防止单位低态在换聚点时消失，得到[共同谱隙](infrared/band.md#共同谱隙)。
    3. 每一档选择离 $P_S$ 最近的红外聚点 $P[S]$，只把 $2^{e(P[S])}$ 乘入权 $W_r(2S)/W_r(S)$，起步 $W_r(r)=1$。在任何 $P_{S_i}\to P$ 的列上，每个固定倍率的场仍趋于 $P$。因此历史最大值只须回看固定多档就有 $p=e(P)+\alpha$ 的缩点上盖，$\alpha>0$ 小于共同间隔。读数在首线上，下一档的 $2^{-e(P)}$ 正由新乘的因子抵消。在首线的读数消失时，新增的真实壁项也消失，旧项乘 $2^{-\alpha}$。这给[一步误差及不变不等式 (3)–(5)](infrared/line.md#历史上盖及一步误差)；起步上盖用[磁版 (10)–(12)](infrared/magnetic.md#两次起步估计)，下盖用两偶极在首线的共同正耦合。故 $W_r(S)C(r,S)$ 每步损失可小于任意固定 $1-2^{-\epsilon}$，而 $W_r(S)\le(S/r)^{11/4}$，证得 (5)。没有把一份场的首能量乘过整条链。

取 $\epsilon=1/16$，则 $45/16<47/16$，(4)–(5) 在 $j\to\infty$ 时矛盾。这证明 (2)。这部分可不经过 [Do6 的谱底等式](dose/mass.md)或 [He5 的流下界](heated/lower.md)。用 Do6 后还得到按同一聚点取极限时 $n m(\beta_n(t))\to M_Q t^{1/y}$，其中 $M_Q>0$。

## 用有限剂量排除非磁三次正底

先把 (2) 用在 $t=1$。若全体整数格长上的下极限为零，可在相应子列上先抽一份 $Q$，与 (2) 矛盾。故有 $c_*>0$ 使
$$
                       n\,m(\beta_n(1))\ge c_*                      \tag{6}
$$
对所有充分大整数成立。

现在回到任一临界聚点 $Q$ 的实现列。设有 $\chi\ne1$，$d_\chi<6\gamma$，$\gamma>1/2$ 为[多簇估计](risk/bands.md)的指数。取[中带删弱](flux/weaken.md)中固定的内外两端和参数 $B$，用[窗口选取](temperature/window.md#单荷给出的统一下界)的 $K=256$、$h=(8BK)^{-1}$、$\lambda=(32B)^{-3}/K$。仅在指定热环上将逆温改为 $\beta_n(q)$，其中 $q>0$ 任意固定，两端磁窗仍用临界单位。则
$$
  \begin{aligned}
   c\lambda^{d_\chi}
      &\le \liminf_n E_{\rm ring}
                         [M_{\lambda,n}^4\overline{M_{1,n}}^{\,4}],\\
   E_{\rm ring}[M_{\lambda,n}^4\overline{M_{1,n}}^{\,4}]
      &\le C k_K^4\exp[-4(K-21)\lfloor hn\rfloor\,m(\beta_n(q))].
  \end{aligned}                                                       \tag{7}
$$
两式中的常数与 $q$ 无关。

* 第一行是[单荷和磁四荷二择](flux/weaken.md)及[固定热剂量下单荷壁预测消失](dose/wall.md)。对后者要有同一行的真实临界热键、与壁有正距的热表和壁函数在切图上的一阶费用。[最近邻热标](temperature/template.md)、[紧支分母及森林界](dose/table.md)和[两壁](pairball/wall.md)正给这些条件。单荷在未切真空的均值趋零，有限阶的各个远热标先替换成磁制备，按绝对一阶费用消去。取定剂量后再去阶数，所得下盖的主常数沿用临界两端。有限剂量极限与端窗的取法见[统一下界 (3)](temperature/window.md#单荷给出的统一下界)。
* 第二行由[任意端相位](temperature/wire.md)、[闭合热环](temperature/belt.md)、[端窗八次矩](temperature/window.md#逐格归一)及[接线证书](../../../particle-vortex-duality/work/mass/certificate.md)。用第四谐波至多一次谐波的四次方，质量取热环所用温度的齐次全格值。因此两端磁窗单位没有留下随 $n$ 增大的因子。

故 $\limsup_n n m(\beta_n(q))\le C(Q,\chi)$ 对**每个固定 $q>0$** 都成立。取任意整数 $a>1$，$l=\lfloor n/a\rfloor$。在原来的列上 $T_n/T_l\to a^y$。固定 $q=2a^y$，最终 $\beta_n(q)\le\beta_l(1)$。质量单调及 (6) 给
$$
                \liminf_n n m(\beta_n(q))\ge a c_* .
$$
现在才送 $a\to\infty$，与 (7) 矛盾。

## 完成选择

因此任一临界聚点的每个非平凡物理荷都有
$$
                         d_\chi\ge6\gamma>3.                       \tag{8}
$$
取任一聚点就满足 [X1304](arrival/select.md#结论) 的条件。该选择定理允许对称磁能量三的任意有限重数。具体地，在无三次非磁正底的开片内取磁重数最小处，用[实际步与驻定表的相遇](arrival/meet.md)、[漂移次水平内的短路](arrival/path.md)及[弱原函数](isolation/weighted.md)排除从该点任意晚的离开，从而 $K$ 只有一点。此处不能只凭 X1081 的速度平方可积，也不用另加 $L_4\ge3$ 的假设。

由[归一化分类](normalization.md#只需要哪一种唯一性)即得 W 和全部其它正标量归一的结论。测试的共同高矩界使弱收敛给出全矩收敛。[不动场的性质](comparison/fixed.md#从直臂到共形不动场)给非高斯共形磁核，互离点和固定阶位置差商的收敛用[分离点解析性](../ward/flux/chart.md)。这里的结论针对同一最近邻模型的磁场律，没有断言所有物理荷消失，也没有断言其它晶格模型给出相同的场。

## 现有 Lean 声明与新命题

在 $O(2)$ 库的 [Planar.Scaling](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Definition.lean#L25) 中，$S_a$ 对应 IsRawField，$b(a)$ 为 probeNorm，目标是固定非零 $p$ 的 clusterLaws 只有一个元素。位于临界点的自由边界态在这里固定不动，变温行列只在中间的反证中使用。

* [full_limit_iff](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Criterion.lean#L17) 给出这个单点命题与 HasFullLimit 等价，并给出比较不同正单位的等价命题。
* [scaling_of_full_limit](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Result.lean#L23) 接收 HasFullLimit，输出该探针下的全列场、非高斯四阶亏损、伸缩律、联合重构以及每个竞争单位的分类。其磁维数上端允许 $3/4$，本稿的严格上端另用相对增长。
* 上述两条都没有单独证明本页要交付的单点命题。这里将 [X1081](equator/global.md)、(8) 和 [X1304](arrival/select.md) 的组合留作研究证明，未作 Lean 核验。[变温行列的旋转](reheat/rotation.md)也单列了移用声明和改动原格前提的界面。


## 依赖次序

下面实线只记录本稿所用方向。每个节点都须结合相应研究页的证明看待。

~~~mermaid
flowchart TD
    H["临界增长与柱上盖 X362"] --> R["温带内实际单根 X1453"]
    R --> L["相关长度内相对增长 X1457"]
    L --> I["任意长度分隔 X1458"]
    I --> F["变温磁恢复及连续轨道两端共形 X1459"]
    H --> K["每个临界聚点共形且同势 X1081"]
    K --> A["真实热键与第一单态 X1450"]
    K --> B["四臂、接线与任意中带删弱 X1411、X1415"]
    B --> A
    A --> U["固定剂量的同列热律 Do1、Do2、Do5、Do7–9"]
    U --> V["同一偶极协方差上盖 He1–4"]
    F --> D["红外首单态与移动下盖 Ir2–4、Ir8"]
    U --> D
    D --> M["原格热单位正质量下盖"]
    V --> M
    A --> E["有限热表不激活单荷 X1451"]
    E --> Z["若有低额外荷则任意剂量质量有共同上界 Te7"]
    B --> Z
    Z --> X["排除全部不高于三的额外正底"]
    M --> X
    K --> S["无三次非磁正底时的选择 X1304"]
    X --> W["磁场唯一 X1462"]
    S --> W
~~~

* [温度方向](temperature/README.md)及[实际剂量](dose/README.md)给两种使用热扰动的方式。局部升温的固定剂量级数和全空间的实际升温律分开使用。
* [变温行列](reheat/README.md)只移用首次平面取等以前的输入。[单侧热预算](heated/README.md)和[红外再放大](infrared/README.md)分别给 (4)、(5)。
