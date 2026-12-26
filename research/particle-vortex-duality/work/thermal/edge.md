# 缩放后的单流谱底恰为原格缩放磁质量的两倍

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY。假设 $\beta_c=\beta_\chi$ 的[标准柱曲率一致有界](../insertion/period.md)。取任意 $b_R\in[\beta_c/2,\beta_c]$，
$$
                 R\to\infty,\qquad Rm_{\rm ax}(b_R)\to\mu<\infty .
$$
选一轴为欧氏时间 $\tau$。取一切已有下列分离二点极限的子列，$n/R\to u>0$，
$$
   C_\parallel(u)=\lim_R -R^4\mathbb E_{b_R}
                     j_\tau(0)j_\tau(ne_\tau),\qquad
   C_\perp(u)=\lim_R R^4\mathbb E_{b_R}
                     j_i(0)j_i(ne_\tau),\qquad i\ne\tau ,
$$
其中 $j_\alpha=b_R\sin\nabla_\alpha\theta$。两者是正测度的 Laplace 变换，测度分别记为 $\sigma_\parallel,\sigma_\perp$。则
$$
        \boxed{\qquad
                \inf\operatorname{supp}\sigma_\parallel
                   =\inf\operatorname{supp}\sigma_\perp=2\mu .
        \qquad}                                                      \tag{1}
$$
任一原列都有这样的子列。若已取[局部流的共同重构](../insertion/reconstruction.md)，这也是其单流平移谱的下端。**不假设归一磁场保留谱底、不假定有粒子极点。** 这里识别的是分离流的谱支撑，既没有证明阈值上有原子，也没有由 (1) 得到任一预定热剂量使 $\mu>0$。

## 下界与辅助场

采用[有限能量直和](plate.md#共同的有限能量空间)。其构造可使用所取子列上的任意非主超滤。点流实时间矩阵 $J^\alpha$ 用 $J^0=-\mathrm iJ_E^\tau$，$J^i=J_E^i$。因 $J_E^\tau$ 反自伴，$C_\parallel(u)=\|e^{-uH/2}J^0\Omega\|^2$，切向同理。这里真空作用按能带读取，乘正时间衰减后才求和。格点[带间估计](band.md)给 $C_\parallel(u),C_\perp(u)\le C u^{-4}$，对 $u$ 的任意正紧集有等度连续的谱插值，故总可再选列。原格[反号偶部的谱下界 (2)](../mass/threshold.md#谱的下限)逐格距给出 (1) 中的两个下界。可以先用格点的自配对在间隙 $u$ 与 $u+h$ 间比较，取极限后得到 $C(u+h)\le e^{-2\mu h}C(u)$。

固定整数 $K\ge1$，取[时间零带荷平面片](plate.md) $V$，以 $D=[-4K,4K]^2$ 记其空间支撑。每枚 $V_R$ 都是时间零的有限格点乘子。记 $\theta=2/3$，由[带间估计 (4)](plate.md#共同的有限能量空间)，
$$
      \|\Pi_i V\Pi_j\|\le C e^{C_K(i+j+1)^\theta},\qquad
      \|\Pi_i J^\alpha\Pi_j\|\le C(i+j+1)^2 .
                                                                    \tag{2}
$$
下文只对有限能量外态验证 $V$ 的电荷交换子。不需要把整张平面片定义成多项式能量有界的实时间场。

## 两个排序及横向读取

取外向量
$$
       \Psi_{s,\mathbf y}=e^{-sH}U(0,\mathbf y)V^*\Omega,\qquad
                         s>0 .
$$
以 $u$ 表插入流的相对欧氏时间，流的空间点为 $\mathbf x$。在 $u<0$ 和 $0<u<s$ 的两个排序，格点三点的极限分别为
$$
 \begin{aligned}
       F_-^\alpha(u,\mathbf x;\Psi)
          &=\langle\Omega,J_E^\alpha(\mathbf x)e^{uH}V\Psi\rangle ,\\
       F_+^\alpha(u,\mathbf x;\Psi)
          &=\langle\Omega,V e^{-uH} J_E^\alpha(\mathbf x)e^{uH}\Psi\rangle ,
          \qquad \Psi=\Psi_{s,\mathbf y} .
 \end{aligned}                                                       \tag{3}
$$
空间移动取通常的传递共轭。按 (2) 两式各在相应的开竖带全纯，实部严格留空时绝对收敛。

若 $\mathbf x$ 到 $D$ 的最大范数距离大于 $d>0$，把 $\mathbf y$ 限在零附近使 $\mathbf x$ 到 $D+\mathbf y$ 在同一坐标方向也留有大于 $d$ 的间隙。则 (3) 是一份在 $|\Im u|<d$ 内共同全纯读数的两个限制。只在各自竖带与此带相交的部分要求相符。具体沿有间隙的空间轴改读时间，使 $J_E^\alpha$ 为最右一组，其余两片放在左侧。两侧各保留一小段正间隙作为反射范数，中间保留宽 $d'>d$ 的空带，适当缩小所用的空间邻域即可。改变 $u$ 只在该带给出
$$
                    e^{-d'H_{\rm 横}} e^{\pm i u P_\tau}.
$$
横向读取中的空带两端向量范数在格距趋零时一致有界，理由如下。

* 点流侧取宽度为正物理长度的空带，所需二阶界由[原格点流 (1)](band.md#输入和格点结论)沿这根轴使用。反射改变方向时取实际镜像键。
* 两片侧的反射平方中，原两片和它们的镜像彼此至少有固定正物理间隔。原两片之间用 $s>0$，与镜像之间用横向空带。把四个角 Fourier 变量取绝对值，再按[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)将不同角向量的配分上盖到全正方向。也可在各外场展开后逐项取模。所得联合归一权的均值由[分离正场比较 (3)](../shell/wire.md#仅两片有场时的比较)逐组控制，因为各组直径与间隔之比固定。

因 $H_{\rm 横}\ge|P_\tau|$，上式给出所需全纯带。对实 $u$，格点读数由横向反射两向量及其间的正转移精确给出，正空带使高能尾一致可去。在相应带的实轴开区间同时等于 (3)，故得延拓。空间位置的格距极限可一起取。确切地，先固定点的近旁一张横向切面和两侧留量，改变流位置的法向坐标只改变中间的正转移时间，另两坐标给出切向平移，均在稍缩小的空带上一致连续。对空间紧集作有限覆盖即可。这个读法还在 $u=0$ 附近给出格点三点的一致上界，包括与片在同一原时间层而空间分开的键。未对 $V$ 作空间旋转协变假设。

## 空间积分的跳跃

取 $\chi\in C_c^\infty(\mathbb R^2)$ 在 $D$ 附近为一，$\operatorname{supp}\nabla\chi$ 到 $D$ 的最大范数距离大于 $d$。仍取 $\mathbf y$ 足够靠近零。令 $F_\pm(u;\Psi)$ 为 (3) 的法向分量按 $\chi$ 积分，$B(u;\Psi)$ 为两个切向分量按相应 $\partial_i\chi$ 积分之和。由上一节，$B$ 在 $|\Im u|<d$ 有共同全纯延拓。

直接对原格作角变分。$V_R$ 整体旋转的导数为 $\mathrm i V_R$，外片时间在 $s$ 附近。在 $-s/2<u< s/2$ 中，每一层角变分用权 $\chi(\mathbf x/R)$。设 $F_R(k+1/2)$ 是法向键的加权和与两片的共同矩，$B_R(k)$ 是切向键按 $\chi$ 的格差分加权后的同一矩。则
$$
       F_R(k-1/2)-F_R(k+1/2)+B_R(k)
              =\mathrm i\mathbf1_{k=0}\mathbb E[V_R V_{R,\rm 外}^*] .
                                                                    \tag{4}
$$
这里沿正向键取终点减起点，$F_R$ 的空间求和本身就等于 $R^2 j_\tau$ 乘 $R^{-2}$ 体元。对负、正两枚固定时间端点之间的整数层求和，端点由 (3) 读出。切向和按横向读取的统一正隙，给 $\int B(u;\Psi)\,du$。格差分余项也由同一上界消失。故两个排序在过零处的导数同为 $B$，由其全纯原函数给出延拓，满足
$$
                F_-(u;\Psi)-F_+(u;\Psi)
                            =\mathrm i\langle\Omega,V\Psi\rangle
                                                                    \tag{5}
$$
于 $|\Im u|<d$。具体从各自在实轴小区间的积分式延拓，各延拓仅在与原开带相交处认同原排序。式 (4) 只使用正负两个固定分离的端点，未先假设碰撞处法向键流存在分布极限。

## 边界值和可用的外态

取 $1<h<3/2$。以下实时间先用紧支 Gevrey 测试 $\rho$，即对某 $A$ 有 $\|\rho^{(n)}\|_\infty\le A^{n+1}(n!)^h$。这样的单位积分窗可取[紧频乘子的构造](commutator.md#乘子和辅助波方程)中无穷卷积的光滑密度，适当缩放。也可直接对其伸缩指数 Fourier 尾积分取导数。

在 (3) 取 $u=\mp\delta-\mathrm i t$ 时，分别从 $\Re u<0,\Re u>0$ 逼近。以 $\rho(t)$ 积分后可令 $\delta\downarrow0$。说明所需一致性。若中间带号为 $i$，外带号为 $j$，第一排序的时间积分给衰减 $C_\rho e^{-c_\rho i^{1/h}}$，第二排序给 $C_\rho e^{-c_\rho|i-j|^{1/h}}$。在各带剥去整数中心相位，剩余频率算子范数至多一，逐次分部积分给 $C_\rho^{n+1}(n!)^h$ 除以相应整数频率的 $n$ 次幂，再取最优整数。实部因子在第一排序不超过一，在第二排序至多 $e^{\delta(j+1)}$，由 $\Psi_{s,\mathbf y}$ 的正时间指数尾吸收。由于 $1/h>2/3$，(2) 余下的增长被压倒。于是对 $\rho$ 支在 $(-d,d)$ 时，(3) 的共同横向延拓给
$$
         \int\rho(t)\langle\Omega,[J^\alpha(t,\mathbf x),V]\Psi\rangle\,dt
                              =0
                                                                    \tag{6}
$$
对距 $D$ 大于 $d$ 的点成立。这里和下式中的符号先按两份已涂抹的带和定义。法向分量乘 $-\mathrm i$ 后，(5) 给
$$
       \int \rho(t)\!\int\chi(\mathbf x)
           \langle\Omega,[J^0(t,\mathbf x),V]\Psi\rangle\,d^2x\,dt
                    =\langle\Omega,V\Psi\rangle\int\rho .          \tag{7}
$$
约定 $U(t,\mathbf x)=e^{i(tH-\mathbf x\cdot\mathbf P)}$，故 (3) 的负虚时间边界确为实时间矩阵元。

在 $\delta=0$ 后，上述时间积分按 (2) 连续地作用在带权空间
$$
                  \|\Psi\|_*=\|e^{A_0(1+H)^\theta}\Psi\| ,
                       \qquad \theta=2/3
$$
上，固定 $A_0$ 充分大。事实上 $i^\theta\le |i-j|^\theta+j^\theta$，整数频率尾一律吸收含差的部分；$A_0$ 可独立于 $\rho$。令 $\mathcal L$ 为 $e^{-H}V^*\Omega$ 的联合谱循环子空间。在 $\mathcal L$ 与此带权空间之交，$\Psi_{s,\mathbf y}$ 对任一开 $s$ 区间及任一 $\mathbf y$ 小开盒的线性包按 $\|\cdot\|_*$ 稠密。确实带权正交的向量给一份空间 Fourier、能量 Laplace 变换，在该开集消失。$H\ge|\mathbf P|$ 使它实解析，故在所有 $s>0,\mathbf y$ 消失。固定正热隙吸收权后由 Fourier 和 Laplace 唯一性即得该向量为零。因此 (6)–(7) 对 $\mathcal L$ 的每个紧能量外态成立。这个稠密步骤允许在证明单独一个空间间隙时把外片放在零附近，不限制最终的谱投影。

## 真正的温和交换子

令 $v$ 为上述类型的紧支实时间窗，支在 $[-a,a]$。定义带矩阵
$$
                    V(v)=\int v(l)e^{ilH}V e^{-ilH}\,dl .
$$
其 $i,j$ 块至多为
$$
        C_v\exp\!\left[C_K(1+i+j)^\theta-c_v|i-j|^{1/h}\right].
$$
所以对紧能量的 $\Psi\in\mathcal L$，$V(v)\Psi$ 与 $V(v)^*\Omega$ 是真正向量，并有任意阶能量矩。因而
$$
    C^\alpha(t,\mathbf x)=
       \langle\Omega,J^\alpha(t,\mathbf x)V(v)\Psi\rangle
        -\langle V(v)^*\Omega,J^\alpha(t,\mathbf x)\Psi\rangle
$$
是光滑且各阶导数有界的函数。由 (6)，
$$
               C^\alpha(t,\mathbf x)=0
                       \qquad(|\mathbf x|_\infty>4K+a+|t|).
                                                                    \tag{8}
$$
由 (7)，对任意固定紧时间区间，任取足够大的空间切口 $\chi_L$，
$$
                 \int\chi_L(\mathbf x)C^0(t,\mathbf x)d^2x
                            =\langle\Omega,V(v)\Psi\rangle .
                                                                    \tag{9}
$$
具体先按 $\rho(t)$ 积分，对每个 $l$ 在 (6)–(7) 中换成 $\rho(t+l)$ 和 $e^{-ilH}\Psi$，再按 $v(l)$ 积分。外向量仍在同一循环空间和同一紧能带内，平移 $\rho$ 的导数界不变，故可逐带交换积分。对 (8) 选 $\rho$ 的小邻域使 $|t-l|$ 严格小于分离距离，(9) 则把梯度支撑取得足够远。由可任意缩小的单位积分窗和光滑性，得到点值式。这里只需要一份局部交换子的真空矩阵元，不要求高能到高能之间 $V(v)$ 有界。

## 频谱矛盾

若 $m_{j^0}=\inf\operatorname{supp}\sigma_\parallel>2\mu$，取 $K$ 大、$\epsilon>0$ 小，使[平面片的上界 (5)](plate.md#真质量上方任意窄的谱窗)中的 $d_K$ 满足
$$
                       2(d_K+2\epsilon)<m_{j^0}.
$$
取 $v$ 为偶的非负单位积分窗，支撑充分小使其 Fourier 变换在 $[0,d_K+\epsilon]$ 严格为正。取 $\Psi$ 为 $V(v)^*\Omega$ 在 $E\le d_K+\epsilon,\ |\mathbf p|\le\epsilon$ 的联合投影。由[低频检出 (6)](plate.md#真质量上方任意窄的谱窗)，$\Psi\ne0$，它属于 $\mathcal L$，且 $\langle\Omega,V(v)\Psi\rangle=\|\Psi\|^2$。

于是 $\widehat C^0$ 的第一项只在 $\omega\ge m_{j^0}$，第二项只在 $\omega\le d_K+2\epsilon-|\mathbf k|$。支撑直接用 (2) 逐带截断及平移谱定理，再按快速能量尾求和。由 (8) 及[因果分布引理的坐标轴版本](commutator.md#用于二倍阈值)，$\widehat C^0$ 在零频动量的开邻域消失。具体只用 $\omega\le d_K+2\epsilon-|k_1|$，把 $k_2$ 作为参数，用 $t^2-x_1^2$ 作辅助波方程的乘子。由[紧频时间测试与扩张空间切口](commutator.md#零动量与局部荷)，这与 (9) 矛盾。故 $m_{j^0}=2\mu$。

最后，格点角变分在单个无标号的整层给局部守恒。对任意两侧均有正空隙的矩阵元，法向插入在相邻两层之差等于切向插入的空间散度，按正向键约定取相应符号。具体在零层用角变分，写成平面算子就是
$$
    B_\tau A_R-A_R B_\tau
          = A_R\sum_i [B_i(0)-B_i(-e_i)] A_R ,
$$
其中 $B_\tau$ 是[一步法向插入](band.md#输入和格点结论)，左右测试分别放在负一层、正一层，若按终点减起点读流则入边减出边等于向外的切向散度。压缩到固定有限能带，乘 $R^3$ 后取极限，得到 $H J_E^\tau\Omega$ 是两份 $P_i J_E^i\Omega$ 的线性组合，系数仅有符号和 $\mathrm i$。因此在正能谱中，两切向分量若同时有更大的隙，法向分量也必有同样的隙。空间两轴对称且 $C_\parallel(u)\le C u^{-4}$ 排除零能原子，故 $m_{j^\perp}\le m_{j^0}$，包括 $\mu=0$。由前述下界完成 (1)。

分离点核的任一共同重构中，同一 Laplace 变换由单点空间的能带矩阵恢复，见[物理能带上的点值](band.md#物理能带上的点值)。以空间近似单位逼近点值，再用平移及正能谱，可知这份阈值就是紧支光滑流窗所生单流空间的谱下确界。整个证明没有要求极限 Hilbert 空间包含 $V$ 作为可观测量，辅助片只在原格扩大的带空间内用于确定同一份流真空二点。
