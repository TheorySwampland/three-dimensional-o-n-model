# 三维粒子–涡旋对偶研究交接

**2026-12-27 本轮暂停。** 三维最近邻余弦 XY 与标准齐次单位电荷标量 QED₃ 的完整粒子–涡旋对偶仍未建立。最接近临界对偶的结论是 [P58](work/dopant/contact.md)。它把全部单位点与流的比较归结到同一列上几个具体输入，尚缺一条在真实齐次模型中同时满足它们的质量列。

本轮已写成的证明均为研究推导，待独立复核。文中“已写成”指陈述、使用条件和推导已落稿。Lean 输入只按[固定版本](input/README.md)的原量词使用。查结论先读[阶段概览](output/status.md)，查一条结论如何接到另一条用[结果清单](RESULT.md)的第三列。不同节点的附加条件须另行核对。

## 先固定比较的单位

* XY 取零场自由耗尽的 $\beta_\chi$。原密度 $j_e=\beta\sin(\theta_y-\theta_x)$ 在分离槽和 Fourier 净流 $X$ 相差每槽一个 $i$。重叠槽取逐键背景角导数，保留同键项。外荷按净出流记。见 [S2](work/current/start.md)。
* 规范侧以 GG 简记 Goldstein–Guevara 的指定齐次模型。单位磁通 $J=*F/(2\pi)=e*F_{\rm kin}/(2\pi)$。正半空间的点表在反射空间按向上穿过切面的通量标荷，与该侧欧氏出流标号相反。两侧同时使用[相位板约定](work/match/generator.md)。
* GG 每层先送体积，随后去格距，最后放大物理观察长度 $R$。保持所选反项、体积序列和单侧一致。热压强可微点和指定单侧的范围见 [L93](work/current/unique.md)。固定格步的无穷距离率、先连续的谱底及先大荷的体积率有不同的量词。
* GG 的 $t$ 是物理质量平方平移。升温 XY 的 $t$ 是降逆温的剂量。两者尚未由同一参数变换联系起来。

## 临界对偶的接续顺序

1. **自旋输入。** [S2](work/current/start.md) 只需在已有非高斯见证列上再抽，给一次非零 Ward。[B17](work/current/coverage.md) 给正下密度尺度的两向下界。[I7](work/insertion/strong.md) 的局域流与 [S12](work/current/harmonic.md) 的全格距真流须分开使用。下文的 S12 取非零全格距共形磁极限、$1/2<\Delta<1$、标准柱曲率一致有界和单盒恢复 (P)。这些输入没有联合证明。另见 [R86](work/screen/result.md) 的正场替代条件，及 [M168](work/guard/stair.md) 的柱检验。
2. **真实单位点。** 定标按真实反荷二点 $S_{t,1}(R)$ 的平方根逐腿相除，保留点间 Maxwell 因子。所需的[纯核匹配](work/match/sharp.md#只比较点单极的前提)覆盖任意固定阶的互异中性 $\pm1$ 表，在互离紧集上一致。固定一份 GG 时的 [M163](work/mass/pure-charge.md) 给单位点词稠密性，尚未给随 $R$ 一致的逼近。
3. **两种强收敛入口。** 固定质量全倍率纯核匹配时，[P48–P51](work/match/record.md) 只加一个双锥的内部行列式扇区的实局部空间热迹上界，得到法向真空向量强收敛和完整二点乘子 $|p|\Pi_T(p)/(32B_J)$。移动质量时，[P52](work/match/unitary.md) 使用 [P38](work/match/packet.md)、[单尺度选频上盖](work/critical/wave.md)及缩小双锥的[高斯宽度上界](work/phasebox/width.md)。两种条件都能接 [G271](work/dopant/boost.md) 的实时间三分量酉群。单纯的两点数值收敛没有自动给出这些强收敛。
4. **含接触的欧氏联合律。** [P58](work/dopant/contact.md) 采用第二条路线的 S12、P38、选频上盖和法向真空向量强收敛，$R\in d\mathbb N$。小胞复制和[穿点矩界](work/dopant/charged.md)允许原流窗穿点及互相重叠，结论含有限组复参数、固定阶源导数及相应位置导数。另有 [G248–G250](work/critical/identity.md) 的单频取等路线，保留额外的磁应力或角检验，且通常先留孔后缩孔。
5. **实际选数的瓶颈。** [G218](work/critical/joint.md) 可联合限制磁点与真空源，[G228](work/critical/horizon.md) 给两长度窗口。均未保证非零 XY 磁极限。再开时可对照 [R112](work/radial/ratio.md) 的二点到正方形控制和 [G275](work/critical/witness.md) 的单相位见证，先辨别选出的极限是否退化。

## 质量形变和两相比较

* **升温 XY。** [T43](work/crossover/floor.md) 以临界平行热键协方差的平方根 $p_R$ 给实际单位 $T_R=R^3p_R$，去真空内部单态底 $d<11/4$。[T44–T47](work/crossover/wider.md) 已去掉早稿 $d<2$ 的额外条件。在 S12 下，$\beta_R=\beta_\chi-t_R/T_R$、$t_R\ge0$ 趋于 $t$ 时，磁律和[实际流接触](work/crossover/phase.md)沿全格距确定。原格轴质量乘 $R$ 的极限和可见磁谱底同为 $Mt^{1/(3-d)}$，两种分离流谱底都是其两倍。[T48](work/crossover/slope.md) 的原格斜率仍需 $M>0$。证明单位剂量磁化率有限即可排除 $M=0$，现有 [T50](work/crossover/unbounded.md) 只排除了无质量分支上同时有非零全倍率共形磁极限和新尺度单盒恢复的情形。
* **固定格温。** [I128](work/thermal/oz.md)、[I134](work/thermal/first-shell.md) 和 [I135](work/thermal/vertex.md) 处理固定 $0<\beta<\beta_\chi$ 的方向渐近、一荷首带与单次前向 Ward。没有临界一致余隙。固定格步两向指数率读 [M1](work/mass/threshold.md)，跨格距读 [M16](work/thermal/edge.md)。
* **GG 的相界。** [G61](work/current/floor.md)、[D44](work/diagonal/penetration.md)、[L63](work/current/ordered.md) 已把各自处方的阈值压在有界物理质量段。旧裸质量估计换单位后的发散余项不再代表这些结果。L63 的 $b_N$ 依层，D44 有周期要求。各阈值尚未证聚并。
  连续点单极需另用 [L82](work/current/puncture.md) 的逐点定标及 [R72](work/radial/rotation.md)、[P34–P35](work/lattice/wedgeall.md) 的直管和局域论证。尚未证明其在所需临界质量的红外匹配。[M164](work/mass/endpoint-rank.md) 表明正质量底壳原子若存在则单重，尚无存在性结论。
* **可比较的范围。** [M72–M74](work/mass/corridor.md) 在校准的弱耦合族中排除了远离配平中心的正两倍质量匹配。[P10](work/match/finite.md)、[P16](work/match/phase.md) 分别比较有限横向系数和正留数的长波律。[L192](work/uniform/visible.md) 在另一族半径趋于冻结的齐次规则格上得到两向单面率和每单位荷率。该页按层先送距离，参考质量来自 Villain。[L27](work/lattice/physical.md) 的特选周期二次势也应单列。

## 大荷和压强系数

* [U25](work/match/pointlaw.md) 和 [U39](work/determinant/absolute.md) 分别用参考点对和逐点绝对定标，给真实 GG 多点大磁荷的变分费用与流的大偏差。[U47](work/localcost/limit.md) 允许整表定标及碰撞。[P27](work/match/mountain.md) 对照 [S34](work/current/many.md)，仍需 [P20](work/match/ring.md) 的小恒源系数，内层先大荷、外层再拉开端距。
* 有序侧看 [U97](work/determinant/duality.md)、[U99](work/determinant/compare.md) 和 [U110](work/determinant/origin.md)。正平台端团看 [U109](work/dilution/joint.md)。各自的单位平台、留数与横向增长条件随原稿保留。
* [P44](work/match/sharp.md) 从固定质量的全倍率单位纯核匹配和 S12 得到 $\liminf_{H\to0}G(t,H)/|H|^3\ge c_*$。$c_*$ 是 XY 恒源系数。反向上界未得。优先对照 [L203](work/phasebox/pressure.md) 的稀有投影方阵、[P47](work/match/flip.md) 的交换时间谱和 [H64](work/shell/strip.md) 的薄边带制备。若能实现所需的局部正规化学势基态并识别每个压强聚点在单位源强处有斜率 $3c_*$，就能按该稿的伸缩论证读回系数。局部强收敛本身不足以交换大面积和红外极限。

## 中断位置

| 入口 | 已留下的内容 | 缺失步骤 |
| --- | --- | --- |
| [P59](work/match/oblique.md) | 单方向相位板的换轴设定、收缩界。法向的 [P55](work/match/resolvent.md) 已写成 | 任意换轴的强收敛及一般背景拼接。若重新接续，可并读 [L198](work/lattice/closephase.md) 与 [L202](work/lattice/squarephase.md) 的收孔结果 |
| [G280](work/wallfield/mask.md) | 随机开启外源、截顶单胞读数的定义。有限阵列的壁费用已在 [G267](work/wallfield/detour.md) | 体积增长中截断误差的一致控制 |
| [L201](work/uniform/branch.md) | 单次局部递归穿越估计至式 (3) | 相关长度以上的相交盒链求和未写。全距离衰减只用 [L200](work/uniform/covering.md) 的较强半径条件 |

另有几项后续设想未留完整论证，本轮不登记为结果。包括从 [G273](work/dopant/charged.md) 推到对数加权负二阶空间的精确端点、从 [R113](work/screen/split.md) 的和差核推出各因子的完整经典特征正定性、从 [H64](work/shell/strip.md) 去掉薄边带的能量条件，以及给 [G279](work/gauge/geodesic.md) 一般三维欧氏运输上界配上同精度下界。

## 接手时的核对项

1. 先从 [ENTRY](ENTRY.md) 和[固定输入](input/README.md)区分两版规范理论、允许的周期、反项和质量族。GG 校准、混合旋转、真单极的局部实现贯穿多条链，优先核对相应接口。
2. 固定临界点的全倍率结论与移动质量的子列结论分别使用。P51 的热迹、P52 的高斯宽度和 P58 的选频压强是不同的控制量。要从 L203 接入 P46，还应核对基态所作用的磁代数与含流局部网、局部正规性和均方遍历的范围。
3. [结果清单](RESULT.md)保留早期节点及当时的边界，后文加强不改早稿的前提。本轮已检查新增稿覆盖、链接、依赖节点和有向无环性，未做独立数学复核。
