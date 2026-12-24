# 横向二次读数的方差随远臂条数凹

**研究推导，待复核。** 取[同根臂平均占用](occupation.md)的条件，固定有限 $N\ge3$。两端 $L\ll R$ 都取 $p$ 时间纪录，内尺度另为可积牛顿纪录，$C_m>0$，$b_L/g_L$ 有正下界。外端的 $R g_R/(L g_L)$ 可趋零。用 $E_k$ 抽取 $k$ 条到远端、$m-k$ 条到普通端的共图同根臂，并在余图上重抽一次含半径实自旋。记其垂直于两种平面端色的实际横色表为 $Y$。给定光滑紧支向量窗 $a$ 和光滑紧支的实对称矩阵窗 $H$，均只用这 $N-2$ 轴。写
$$
  M(a)=L^{-3}\sum_i\sqrt{2/g_L}\ a(i/L)\cdot Y_i,\qquad
  U_H=\frac1{m_L}\sum_i
     \left[Y_i^{\mathsf T}H(i/L)Y_i-\frac{\operatorname{tr}H(i/L)}N\right].
$$
$H$ 在未用的两轴补零。$E_k^a$ 为 $E_k$ 按 $e^{M(a)}$ 倾斜后归一。下文 $\operatorname{tf}H=H-I_N\operatorname{tr}H/N$ 为全色去迹。

## 仿射与凹性

对每个固定 $1\le k<m$，有
$$
 \boxed{\begin{aligned}
    E^a_{k-1} U_H+E^a_{k+1} U_H-2E^a_k U_H&\to0 ,\\
    \limsup\big(\operatorname{Var}_{k-1}^a U_H+
           \operatorname{Var}_{k+1}^a U_H-2\operatorname{Var}_{k}^a U_H\big)
                        &\le0 .
 \end{aligned}}                                                       \tag{1}
$$
这里先取热力学，再按内外尺度取上极限。任意有限组矩阵窗可取实线性组合，故第二式也给协方差矩阵的序。此节只需内端可积纪录及两种正下界，不用牛顿核。

取非负光滑大窗 $\chi$ 满足 $\chi I\succeq\pm H$，置 $\lambda_i=\chi(i/L)/m_L$，两副本间的交叉项为
$$
                      V=\sum_i\lambda_i Y_i\cdot Y'_i .
$$
在每个横向位置独立加协方差 $t\lambda_i I$ 的中心实高斯场，另保留 $M(a)$ 及逐点的负二次势 $-t(\chi I\mp H)/(2m_L)$。由[远端条数的判别式](every.md#对远端的条数取二阶差)，两种符号都有
$$
 \begin{aligned}
        d_{k-1}^a d_{k+1}^a E_{k-1,k+1}^a e^{t J_\pm}
                           &\le (d_k^a)^2 E_{k,k}^a e^{t J_\pm},\\
        J_\pm &= V\pm(U_H+U'_H)/2,\qquad
              d_k^a=d_k E_k e^{M(a)} .
 \end{aligned}                                                       \tag{2}
$$
原图取高斯平均前用的是平面以外的矩阵势，故[锥管 (2)](../../continuity/cone-source.md#两个独立荷源及定向作用)可用。高斯对角项抵掉 $\chi I$，再减去两边同一确定常数。$d_k^a$ 趋于与 $k$ 无关的正值，由[任意倍率的横色恢复](degree.md#结论)。$J_\pm$ 有某个小正强度的绝对值指数矩，先用[时间及横色界](occupation.md#至多一枚外窗时的时间及横色界)和[全部时间指数](occupation.md#正时间指数与仿射均值)控零场，再用磁指数与 Hölder。矩阵窗可用固定有限组旋转后的单实色平方和有号标量窗线性展开。

在 (2) 中 $V$ 的前两矩在所有副本类型上有同一极限。事实上[任意远臂强核 (1)](every.md#结论)使 $V$ 可按[两份表的重叠](kernel.md#两份表的重叠)用两层普通磁窗乘积和作二阶逼近，先对无场的两份分别归一，再用指数矩和插值处理倾斜。为核对逼近项的高矩，取 $\chi$ 配两份平滑半径 $\epsilon$ 的乘积。在真空侧直接用[矩阵重叠](overlap.md)，其平方和由平滑后的磁核二阶范数上控。抽去端点时，系数阵的行列和至多 $C/(L^3g_L)$，即使 $\chi$ 含根也有一致界。确实抽走一个特殊标号时，定标一次场的窗由[标号权 $h_a$](occupation.md#至多一枚外窗时的时间及横色界)经过一个二阶算子范数有界的平均给出；抽走两个时为同一平均作用于两个 $h_a$ 的内积。先固定 $\epsilon$ 送格距，常数可对 $\epsilon\downarrow0$ 一致选取。由[横色磁指数极限](degree.md#光滑横场)，任一固定平滑读数在两份独立余图上都取同一高斯极限，因而所述逼近也确定 $V$ 的两矩。

现沿任一共同子列先取齐 (2) 右侧及左侧 Taylor 系数的极限，余项三阶一致。常数项相等，$V$ 一次项相等。用正负两种符号取线性项，即得 (1) 首式。两边线性项既已相同，取二次项再对两种符号平均，去掉含 $V$ 的交叉项及 $V^2$ 的同一极限。余下的是两副本 $U_H+U'_H$ 的二阶矩比较。两边的和有相同均值，独立性给出 (1) 第二式。

## 两条远臂

现取 $m=2$。令 $\mathbf X$ 为 $N$ 轴磁高斯场，协方差 $G(x)=1/|x|$。另取两条彼此独立且独立于磁场、从原点出发的无穷布朗运动，生成元 $\Delta/(4\pi\alpha)$，$\alpha=1/\sqrt2$，占用总和为 $\mathcal L$。定义
$$
       Q_H=\frac\alpha2\int
             {: \mathbf X(x)^{\mathsf T}\operatorname{tf}H(x)\mathbf X(x):}\,dx,
                 \qquad
       U_H^*=Q_H-\mathcal L(\operatorname{tr}H)/N .
$$
右侧上标 $a$ 表磁高斯律按 $\exp\mathbf X(a)$ 倾斜。则
$$
 \boxed{\begin{aligned}
               E_2^a U_H &\longrightarrow E^a U_H^* ,\\
                 \limsup\operatorname{Var}_2^a U_H
                                    &\le \operatorname{Var}^a U_H^* .
 \end{aligned}}                                                       \tag{3}
$$

确实对 $k=0,1$，$M,U_H$ 的联合极限和参考值相同，只需把两份无穷布朗运动中的 $2-k$ 份换成普通端的有限时间臂。给定普通端窗 $l$，从零出发的布朗运动按 $l(B_s)\,ds/(\alpha p_l(0))$ 加权，保留到 $s$ 的轨迹。为证，按[固定切口公式 (5)](rest.md#一根弱腿与一根普通腿)的根平均论证，两侧的时间势分别由[普通切口](../saturation/zero.md#宽纪录)及[单弱端切口](../arrival/clock.md#结论)识别。该论证中只用 $m_L\asymp L^3 g_L$、在固定内盒远窗的一荷趋一、三份质量有正下界及内端牛顿核。允许 $L g_L$ 趋零，全部比值仍按这些同一单位消去。给定两臂，
$$
         U_H=\frac1{m_L}\sum_i s_i^{\mathsf T}
                 \operatorname{tf}H(i/L)\,s_i-L(\operatorname{tr}H)/N ,
$$
$s_i$ 为含半径的余图全色。根平均之前的普通桥或带一枚远腿的桥，末图全部磁窗和无迹张量的矩，按[单弱端末图 (3)](../arrival/integral.md#结论)在取完条件磁平均后趋于相同的高斯及 Wick 平方矩。普通桥也可把一端列为弱腿。用时钟高矩可乘一枚实际根切口和任意有界时间测试。去掉根平均时，光滑磁窗和无迹张量的平移差由[固定根矩界](occupation.md#至多一枚外窗时的时间及横色界)控制为 $O(\delta)$，时间势同样用全时钟的指数矩。故混合矩收敛且两部分独立，也能再乘磁指数。参考侧均值与方差均为固定磁项加上两个独立臂的各自项，故均随 $k$ 仿射。把 $k=0,1$ 代入 (1) 即得 (3)。

## 至少四种实色

若 $N\ge4$，则在 $k=m=2$ 的任一联合极限中，令 $\mathbf Z$ 为余图全色磁场，余图上每个全色无迹矩阵窗 $H$ 的极限满足
$$
   \boxed{\qquad
        \lim \frac1{m_L}\sum_i s_i^{\mathsf T} H(i/L)s_i
             = \frac\alpha2\int {: \mathbf Z^{\mathsf T}H\mathbf Z:}\,dx .
           \qquad}                                                   \tag{4}
$$
此式指联合取限后的随机变量相等，也等价于先以固定小半径平滑普通磁腿，再送平滑半径到零的二阶逼近。另有
$$
          \boxed{\quad
               \limsup\operatorname{Var}_2 L(v)
                          \le\operatorname{Var}\mathcal L(v)
                  \quad}                                             \tag{5}
$$
对任意实光滑紧支 $v$ 成立。

先对 $H$ 取横色中的两色平方差乘光滑窗。在 (3) 中 $U_H^*=Q_H$ 仅用横色磁场，且 $\mathbf Z$ 的横色部分已知为同一高斯。由 (3) 的第一式在任意横色磁窗上取指数，并用实指数唯一性，余图张量极限给定横色磁场后的均值等于这个 Wick 平方差。第二式在零磁窗上给二阶矩不超过此条件均值的二阶矩。故两者相等。余图给定路径后仍有全色旋转不变性，所以任意一对正交轴均可用，任意全色无迹矩阵由这些差张成。这就证明 (4)。未在此推出超过 $N-2$ 轴的整个磁场联合高斯。

对于单位轴 $e$，单轴去迹平方的方差等于任意两轴平方差方差的 $(N-1)/(2N)$ 倍，由所有去迹平方之和为零和旋转不变性即得。故其方差取参考值。取 $H=v\,ee^{\mathsf T}$，$e$ 在横色内，$U_H$ 的两项在零场不相关，因为给定路径后的去迹均值为零。在 (3) 的零场方差式减去上述已知参考值，得到 (5)。三分量时仍有 (3)，但不能只从一个横色中取平方差。
