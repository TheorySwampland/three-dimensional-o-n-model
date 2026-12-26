# 中间步的局部规范二次型和真实方差下界

**研究推导，待复核。** 沿用[保留中间步的展开](history.md)，取 $i=h+1$，$s=5^{N-i}$，$n=M5^N$。$M$ 充分大，$i$ 充分大，所有误差对更细的 $N$ 及允许环面一致。下文始终以格面表示磁通。$d$ 是不除格距的外差分，大小写的 $D$ 用于相应线性算子。

## 结论

在高度 $i$ 上取实面模板 $v$，$\|v\|_1\le C_0$，格步支撑半径 $R\le \exp(l_i/100)$。置
$$
      X_i(v)=\big(v,s^{-1/2}\mathcal Q_s\mathfrak f\big)
$$
其中 $\mathcal Q_s$ 为[原面平均的迭代](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L123)，$s$ 是线尺度。令 $H^0$ 为[对应的无移除零背景步 Hessian](window.md#统一的一步输入)，即步前高度 $i$、步后高度 $h$，背景取零标量、零键角。记
$$
      D\eta=d\,\mathrm{extB}(\eta_{\rm bond}),
      \qquad V^0_i(v)=(D^*v,(H^0)^{-1}D^*v).
$$
$\mathrm{extB}$ 为零块平均、块树上为零的自由键提升。则存在 $\alpha>0$ 使
$$
       \boxed{\quad
          \mathbb E_{\rm fine} X_i(v)^2
                         \ge V^0_i(v)-C e^{-\alpha l_i} .
                     \quad}                                       \tag{1}
$$
常数可依赖 $C_0$。这是保留一个中间步能给出的方差，下一步将在[无移除高斯投影](projection.md)中识别它。

## 内部的 Hessian 比较

对给定的较粗数据与保留变量，记 $H$ 为[条件二次型](history.md#所需结论)。视两个 Hessian 都定义在同一标签空间，保留标签处按原定义添虚设的单位阵。称一个标签在内部，若其站点到 $H_h$ 的距离大于 $4r_i$。记 $I$ 为内部的自由键标签。以下估计只取这个子矩阵，
$$
                     \|(H-H^0)_{I,I}\|\le C e^{-\alpha_1 l_i}.     \tag{2}
$$
不要求关于全部粗背景的平移不变性。

**一步的键变化。** 按[原构形的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L80-L100)，在移心处加 $\eta$ 只把自由键的原参数加 $g_i\eta_b$，站点场不变。若在所读键起点的九步邻域内全为活动标签，则在整个窗口，对这一部分的键相位恰乘
$\exp(i g_i(\mathrm{extB}\,\eta)_b)$。这是[局部实提升公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTayRProof.lean#L775-L785)。核实小角条件时，移心处的构形由[参考场界 (5)](history.md#全部窗口内的小参考场)给出所有所需面的主角绝对值至多 $\omega_i$。块树键已为一，每条内部自由键的角、每个跨面自由键相对于参考键的角都由至多固定个这样的面角求和得到。具体闭路用一块或相邻两块的树路径闭合，故原参数的主角为 $O(\omega_i)$。又 $g_i\|\eta\|_\infty\le 9 g_i K^2p_i/8$。两者对大 $i$ 都小于 $1/100$。这里用九步邻域时，以下所有应用都在距 $H_h$ 大于 $2r_i$ 的区域。由[自由键提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L73-L99)，每行列只有固定个非零项、绝对值不超过六且作用距离有固定上界。因块树键不动，[步核](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L132-L135)不见这些键变化。

**单个局部能量。** 取 $r=\lfloor r_i/4\rfloor$。由[实际二次型的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L117-L135)，在两个内部自由键 $u,v$ 上取混合导数，只须将高度 $i$ 上以 $q$ 为中心、半径 $r$ 折叠后的无移除能量逐站求和。凡受影响的 $q$ 都是活动站点，且离两个标签的距离均至多 $r+O(1)$，因此没有漏在能量求和集外。先考虑这些 $q$ 以及相邻的一层。设 $\mathcal E_q(b,z)$ 是以高度 $i$ 的角 $b$ 和缩放数据 $z$ 求解得到的局部能量 $g_i^2\,\mathrm{eL}$，这里暂以整环面上的小数据代替折叠的数据。规范单位为 $b$ 等于真实键角，$z=g_i z_{\rm actual}$。传到[最细单位](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L66-L80)再分别除以 $s$。$\mathcal E_q$ 即 $s\,\mathrm{mE}$。由[小数据解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L60-L67)、[能量的局部类](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L30-L46)及[全纯性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L20-L28)，在一致的复最大范数球中，$\mathcal E_q$ 有一致的绝对值界。标量及其共轭用独立变量，Cauchy 给固定阶导数在最大范数单位方向上的统一界。

还用这个类的局部性。若两套数据只在离 $q$ 至少 $d_0$ 的地方不同，则在较小复球中，
$$
         |\mathcal E_q(\mathcal D_1)-\mathcal E_q(\mathcal D_2)|
                        \le C e^{-c d_0}.                           \tag{3}
$$
具体地，在[系统的权定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L23-L49)中取一个布尔参数，非空权为
$\exp(\gamma\,\operatorname{dist}(x,A)/s)$，其中 $A$ 是两套数据不同处下方的细格点，键用起点。取 $\gamma$ 不超过小数据解及局部能量类允许的速率。两套数据共有部分作空集项，差在权为一处出现，故系统的初始数据界至多普通界的三倍。调用两项结论后，在 $q$ 下方的任一点取非空项界，即得 (3)，允许一个块直径的固定损失。对同样的两组全纯数据，缩小参数盘即得导数版本。

**由折叠回到零背景。** 在 $q$ 的折叠球上，[径向规范和折叠](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L24-L72)把实角降到 $O(r\omega_i)$，所有标量归一数据是 $O(u_i)$。记 $\delta_i=C(u_i+r\omega_i)$，则 $\delta_i\le C e^{-c l_i}$。沿所选两个标签作原始角变化 $b\mapsto b+t_1 A_1+t_2 A_2$，其中 $A_1,A_2$ 分别为对应单位自由键的 $\mathrm{extB}$。对标签求导时 $t_j$ 还要乘 $g_i$，恰好抵消局部能量前的 $g_i^{-2}$。在原点附近，径向规范角是原角加上线性路径和形成的梯度。支撑内相位已足够小，折叠后的角数据沿 $t_1,t_2$ 为仿射函数，导数大小 $O(1+r)$。标量数据的变化只有径向相位，一阶导数 $O((1+r)\delta_i)$，二阶导数 $O((1+r)^2\delta_i)$。由 $\mathcal E_q$ 的前三阶界，所求混合导数与在零标量、零角处按同一折叠角方向求出的混合导数相差至多
$C(1+r)^2\delta_i$。

在零标量背景，折叠角的两个线性方向在球内分别是 $A_j$ 加一个梯度。将这两个径向规范函数在球外延为零，大小仍为 $O(1+r)$。带此全局梯度的方向在半径 $r-1$ 以内与折叠方向相同。用 (3) 及半径 $c/(1+r)$ 的参数盘，混合导数误差至多 $C(1+r)^2 e^{-c'r}$。带全局梯度时则与原方向 $A_j$ 的局部能量完全相同，因为零标量数据不变，[Loc 的规范等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L37-L40)正允许此变化。这里可先沿实参数求导。在更远的 $q$ 上，未折叠的零背景混合导数直接用 (3) 按到标签支撑的距离指数求和。故逐项相加得到每个内部矩阵元的误差至多
$$
             C(1+r)^5(\delta_i+e^{-c''r}).
$$
未折叠零背景的求和就是 $H^0$ 相应矩阵元。距离大于 $r_i$ 时直接用两种 Hessian 的指数衰减。每行求和只再付三次多项式因子，即得 (2)。

## 高斯方差的局部下界

对与保留集距离足够大的 $v$ 平移本 $v_z$，在 $G_H$ 下有
$$
  (D^*v_z,H^{-1}D^*v_z)
             \ge V_i^0(v)-C e^{-\alpha_2 l_i}.                      \tag{4}
$$
这里平移量取 $5z$，$z$ 遍历高度 $h$。要求中心 $5z$ 离 $H_h$ 大于 $2R+7r_i$。事实上 $H^0$ 的标量与键二次块分离，在零标量处混合导数为零。在
$$
     \sup_b\,\{2(D^*v_z,b)-(b,Hb)\}
$$
中取 $(H^0)^{-1}D^*v_z$ 在 $I$ 内的部分。$H^0$ 的谱上下界及指数矩阵元界使其逆也按格步指数衰减，证明见[高斯行和](window.md#变动窗口的实参数代价)。因 $\|v\|_1\le C_0$，截去的 $\ell^2$ 余项至多 $Ce^{-c r_i}$。使用 (2) 即得 (4)，零背景值在这些平移下相同。

## 用负平方倾斜求真实二阶矩

令 $\widehat F_i$ 为高度 $i$ 的圆周键环量主角除以 $g_i$。取 $\theta=e^{-l_i/8}$，考虑有界规范不变函数
$$
               T=\exp\Big(-\theta\sum_z (v_z,\widehat F_i)^2\Big).
$$
对[中间步积分](history.md#所需结论)的每份条件律，把未满足 (4) 距离要求的 $z$ 从和中去掉，只增大 $T$。去掉的总数至多
$C(1+R+r_i)^3 |H_h^+|$，因为每个位置的格步邻域至多含有该多项式个中心。其余 $z$ 上，读数在整个条件窗口内恰为
$$
                     (v_z,\widehat F_i)=b_z+(v_z,D\eta).
$$
确实上面的键相位变化是线性的，基点及全部窗口上的相关面主角均小，不出现绕回。$b_z$ 可任意依赖较粗数据。

将这些仿射函数延到全部标签空间，用[条件高斯支配 (4)](history.md#所需结论)。以 $\mathcal G$ 表示留下的中心。记高斯下此组读数的协方差为 $C_G$。其算子范数一致有界，因为 $D$ 一致有界，平移卷积范数至多 $\|v\|_1$，且 $H$ 有正下界。高斯积分给
$$
 \mathbb E_{G_H}\exp\Big(-\theta\sum_{z\in\mathcal G}
                       (b_z+(v_z,D\eta))^2\Big)
  \le \det(I+2\theta C_G)^{-1/2}
  \le \exp(-\theta\operatorname{Tr} C_G+C\theta^2 V_h).
$$
第一式对任意均值成立。由 (4) 及每个方差的统一上界，去掉坏中心的对数损失至多 $C\theta(1+R+r_i)^3 |H_h^+|$。因 $R\le e^{l_i/100}$，该项由[保留区代价 (2)](history.md#所需结论)吸收。条件估计对所有较粗构形一致，逐层积分后对有符号和取绝对值，得
$$
 \log\mathbb E_{\rm fine}T
  \le -\theta V_h V_i^0(v)
          +C V_h(\theta e^{-\alpha_2 l_i}+\theta^2+g_i^{1/4})
          +C V_0 .
$$
此处 $V_i=125V_h$。真实模型是正概率测度，按平移协变各个 $z$ 均值相同。用 Jensen 下界并除以 $\theta V_h$，得到
$$
      \mathbb E_{\rm fine}(v,\widehat F_i)^2
         \ge V_i^0(v)-C(e^{-\alpha_2 l_i}
                          +e^{-l_i/8}+125^{-h}e^{l_i/8}).
$$

最后改回真实平均 $X_i(v)$。把[逐步小角恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L37-L68)及[逐层并集界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L239-L247)应用在前 $N-i$ 步，目标环面边长为 $M5^i$。对每个面，$\widehat F_i$ 与真实平均相等的例外概率至多 $C g_i^8$。前者绝对值至多 $\pi/g_i$，后者有一致四阶矩，由[曲率高斯支配](../gauge/source.md#极限和全阶界)及面平均行的 $\ell^2$ 界即得。所以每个面的读数差在普通 $L^2$ 中为 $O(g_i^2)$。以 $\|v\|_1$ 求和，得到 (1)。
