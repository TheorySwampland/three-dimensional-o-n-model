# 把新壳异常送到正侧壁腰部的一枚非负切口

**原格至极限推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$。在[单壁检验](../twoleg/space.md#只在一张壁上检验)中只需使用一枚非负切口。这样按[新壳交线](notch.md)固定外壳的细棱后，可把内洞和观测壁一并撤去。用[保正算子的实现](../fixed/bright.md#结论)与[物理特征标](../comparison/symmetry.md#从有限表取出酉)，不要求伸缩不动性、W 或共形性。

## 结论

取任一方差单位磁聚点及相应超滤。若 $\mathcal H\ne\mathcal K$，沿用[单壁记号](../twoleg/space.md#有界的壁读数)，$x$ 为时间，$n=64h$，$l=n/2$，$S=\partial Q_l$，$I=Q_{n/8}$，$P$ 为全格律。令 $D$ 为 $I$ 关于 $x=8n$ 的镜像，盒记号作改动时指删掉全部穿壁键。置
$$
           u=\lfloor\epsilon n\rfloor,\qquad
           W=\{ |x|\le u,\ \max(|y|,|z|)=n\}.
$$
硬钉 $W$ 在 $(1,0)$，沿时间得到一段正侧壁方筒。分别用 $P_W,P_{W,D}$ 表只钉 $W$ 和再删 $D$ 的两图，仍取全格自由边界。则存在固定 $\epsilon>0$、$b>0$ 和支于 $x=0$ 上半宽 $h$ 方片的逐核非负连续有限秩收缩 $A_n$，使得
$$
       \boxed{\qquad
           E_{P_W} Z_{D_h}(A_n)\longrightarrow0,\qquad
           E_{P_{W,D}} Z_{D_h}(A_n)\ge b .
                    \qquad}                                        \tag{1}
$$
不等式只要求在超滤大集上成立。这里 $D_h$ 表原点处的时零方片，与远盒 $D$ 分开记。$Z$ 为[整数插入](../energy/band.md#整数插入的欧氏块)。因此要排除该种异常，可以使用只在正侧壁筒内腰部插入的一枚非负算子，外筒没有另一份切口或删键。

## 非平凡荷的保正测试

取紧交换群的非平凡出现荷 $\chi$，记荷空间投影为 $P_\chi$。在足够小的内部方片取[本圈正投影](../cofinal/rotate.md#同一枚正投影的两种坐标)的物理算子 $T$，使 $T\Omega$ 在两孔表示中严格正。其制备及支撑见[保正实现的分箱](../fixed/bright.md#投影到分箱后检验每个矩阵元)。$T$ 保正，因其实际角核保正且真实正锥给出物理正锥。取共轭作用的 Fourier 分量
$$
               A=T[\chi]=\sum_\alpha P_{\chi\alpha}T P_\alpha .
$$
未出现的投影取零。群保局部代数，故 $A$ 仍在同一局部代数；它是收缩。各投影都是两孔表示中的指标乘子，按正交块求和保正。这一步只用[保正的制备](../fixed/fusion.md#可选保正的制备)中的 Fourier 恒等式，不用其后径向谱。因 $P_\chi\ne0$，严格正性给
$$
               A\Omega=P_\chi T\Omega\ne0,\qquad
                          P_{\mathcal H} A P_{\mathcal H}=0 .
$$
由[逐核非负实现 (1)](../fixed/bright.md#结论)取稍大方片中的 $\widetilde A_n$ 在真空上强实现 $A$。只需这一份输入。记
$$
      Z_n= Z_{D_h}(\widetilde A_n),\qquad
      \ell(s)=E_P[Z_n\mid S=s],\qquad
      w(s)=\int_0^{2\pi}\ell(R_\theta s)\,\frac{d\theta}{2\pi},
$$
其中 $R_\theta$ 同时旋转全表。现在 $Z_n,\ell,w$ 都非负，故
$$
       P(w)=P(Z_n)\longrightarrow\langle\Omega,A\Omega\rangle=0 .
$$
不需从弱压缩另推带绝对值的真壁预测消失。

记 $P_D$ 为只删 $D$ 的自由律，$b_D=dP_D/dP$，$b_I$ 类同，$d=8n$。由[远盒反射 (3)](../twoleg/space.md#直接用一只远盒)，用 $T_{\rm time}$ 表原格正时间传递，
$$
       \|T_{\rm time}^{d}\widetilde A_n\Omega\|_2^2
              \le C E_P[b_I\,\alpha\ell\,b_D]
               = C E_{P_D} \ell=C P_D(w),\qquad
           \alpha=\frac{dP_S}{d(b_I P)_S}.
$$
第一处等号因 $1/\alpha=E_P[b_I\mid S]$ 且两处删键给定 $S$ 后条件独立，第二处因 $P_D$ 旋转不变。左侧由[物理热步的实现](../cofinal/family.md#一个共同的嵌入)趋向某个固定正时间下 $A\Omega$ 的热像范数平方。它严格正，故 $P_D(w)$ 有固定正下界。

## 用有界壁读数支付细棱

把 $D$ 和 $W$ 中的任意几组记为 $M$。记 $P_M$ 为改动后的律，$P_{I,M}$ 另删 $I$ 出边。给定 $S$ 后的独立性仍给
$$
      P_{I,M}(\alpha w)=\frac{P_M(w)}{P_M(b_I)},\qquad
                       c\le P_M(b_I)\le C .                         \tag{2}
$$
分母由[分离改动 (2)](../twoleg/pillar.md#分离改动的费用)给出。即使 $\epsilon$ 变化，$I$ 到全部外改动仍有固定正比例余量。硬钉可先作有限正场后取极限。固定格距，$w$ 和 $b_I$ 都有界，外改动不碰 $S$ 或其内侧。

先对 $M$ 为空或 $D$ 用 (2)。[有界壁读数 (2)](../twoleg/space.md#有界的壁读数)给 $0\le\alpha w\le C$，因 $\alpha$ 旋转不变。故 $\alpha w/C$ 满足[新壳假设 (1)](notch.md#从两个交点到一组交线)。这里取 $W$ 为一张坐标镜与新壳交线在该壳上的 $u$ 邻域，只钉一组交线时证明中覆盖的盒数只减。选择固定 $\epsilon$ 后用 (2) 在 $M=W$ 和 $M=W,D$ 上换回原内盒未删时的两份测度，得到
$$
                    P_W(w)\to0,\qquad P_{W,D}(w)\ge b>0 .
$$
最后，$\ell(R_\theta s)$ 在给定 $S=s$ 时等于将切口核在输入输出同时作相同转角后的插入预测，这是内盒条件核的旋转协变性。$W$ 和 $D$ 只在外部，同一公式仍成立。在两个均值中同时将 $w$ 换成公角平均后的切口即可。可令实现 $\widetilde A_n$ 已经是有限 Fourier 核，因为[保正实现](../fixed/bright.md#保留收缩界)最后一步以 Fejér 卷积从两侧夹持。于是所取平均核 $A_n$ 仍连续有限秩、逐点非负且为收缩。这证明 (1)。未要求 $A_n$ 本身继续强实现 $A$。

## 可用的空隙

在 $|x|\le u$ 内，去掉固定的一圈，横截面分为 $\max(|y|,|z|)<n$ 的内筒和 $\max(|y|,|z|)>n$ 的外部。两侧邻点各自只受到常数正场。因而给定两端整层，内外桥核各自只用自身端值，时间传递在两个截面上分解，切口只插于内筒。外部可先在有限横盒取自由边界，再传到全格。两端未给出时，内外仍可能经 $|x|>u$ 的区域耦合。此处没有把两端或整套内外记录视为独立。
