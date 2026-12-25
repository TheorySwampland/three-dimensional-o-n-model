# 一次时间分半只在空段支付角棱压强

**研究推导，待复核。** 在[方柱的三个幂迹](pillow.md)中，普通时间取
$T=2L+2g$，$g$ 为四的正倍数。任取两处宽 $g$ 的完整空段，中部为时间 $0,T/2$，余下两段各长 $L$，互为时间镜像。下文在这两段的全部公共虚腿上各取一份相同的权，第二份取镜像共轭。空段上不放权。可把时间端面偏置半格以使分界穿过键。实际插入切口仍可取两个整数层，只需在空图计算中将两份半权合并为等距的 Gram 实现。

## 结论

仍以 $Z_j(s)$ 记[单方柱的矩阵](pillow.md#四分之一截面)在普通时间周期 $s$ 下的三个幂迹，$j=1,2,3$ 分别是内双、平环面和外双。它们也等于 $\operatorname{Tr}T_j^s$，其中 $T_j$ 是相应空间截面的正时间转移。$k,b$ 为完整时间周期 $T$ 的内、外振幅，未归一化。对一段活动期上的正有界可逆算子 $h$，在两时段放置
$H=h\otimes\bar h$，其余处恒等。则
$$
 \boxed{\qquad
 \inf_h \sqrt{\langle k,Hk\rangle\langle b,H^{-1}b\rangle}
     \ \le\ Z_1(g/4)^4 Z_3(g/4)^4 Z_2(L)^2 .
 \qquad}                                                             \tag{1}
$$
指数按总体积完全配平。令 $L,g$ 各为 $d$ 的固定正比例，采用[平环面热迹界](../../ising-iii/cone.md#正交与对角周期的热迹)。设 $\Psi(s)$ 为周期 $s$ 的[角棱损失 (1)](pillow.md#四分之一截面)，则 (1) 右侧除以 $Z_2(T)$ 至多
$$
                        \exp\{8\Psi(g/4)+o(d)\}.                      \tag{2}
$$
因 $2L+8(g/4)=T$，只用普通平环面的次指数热迹。若 $\sum_{j\ge0}2^{-j}\mathcal T_{2^j}<\infty$，可先取 $g/d$ 为任意小正数，按[多尺度上界](pillow.md#双盖与四条棱)使 (2) 的指数小于任意指定的 $\eta d$。这里只完成[伸长判据](../equality/extend.md#空图条件)中普通时间的分半，还须在同一权上分开空间正负两侧。

## 一段的双重对偶

先在有限维实基下计算。单段的内侧时间端空间记为 $A$，外侧为 $B$，两端分别各有一份。用跨键 Gram 指标作时间端标号。单段全部公共侧面为 $U$。开口振幅写为
$$
                V:A\otimes A\longrightarrow U,\qquad
                W:B\otimes B\longrightarrow U.
$$
例如内部单段的所有键均保留，时间端的每条跨键用单个特征向量，侧面也一样。合回侧面就是平截面正转移 $T_2^L$。因此 $V^*W$ 是将 $T_2^L$ 的两个 $A$ 指标合为行、两个 $B$ 指标合为列的重排。若把两份 $V$ 的侧面相接，则同样说明 $V^*V$ 是 $T_1^L$ 的重排，$W^*W$ 类似。

令 $\mathscr R$ 将 $A\otimes A$ 上的端点矩阵按左右端分行列，即
$(\mathscr R M)_{ii',jj'}=M_{ij,i'j'}$。在 $B$ 上同样定义。空段反射给
$$
 \begin{aligned}
 f(h)&=\langle k,H k\rangle^{1/2}
        =\|T_1^{g/2}\mathscr R(V^*hV)T_1^{g/2}\|_2,\\
 u(h^{-1})&=\langle b,H^{-1} b\rangle^{1/2}
        =\|T_3^{g/2}\mathscr R(W^*h^{-1}W)T_3^{g/2}\|_2 .
 \end{aligned}                                                        \tag{3}
$$
这里 $\|\cdot\|_2$ 为 Hilbert–Schmidt 范数。以 $M=T_1^{g/2}$ 为例，每步 $T_1$ 是以空侧面配对的单层开口核。故它作为从左端矩阵到右端矩阵的映射完全正。也可以直接用 $\mathscr R T_1\ge0$ 及矩阵乘法验证。因 $g/2$ 为整数，$M$ 仍有此性质。

于是
$$
 f(h)=\max_{Z}\operatorname{Tr}(h V R_Z V^*),\qquad
 R_Z=\mathscr R(M Z M)\ge0,\qquad
 \mathscr R Z\ge0,\quad\|Z\|_2\le1 .                                  \tag{4}
$$
确实，$\mathscr R$ 是 Hilbert–Schmidt 等距对合。取范数的对偶矩阵为 (3) 内的乘积除以其范数，正重排条件由完全正映射的复合保持。$u$ 用 $N=T_3^{g/2}$ 和 $S_{Z'}$ 作同样表示。取实对称的 $h$ 已足够，因整组振幅及热转移均为实。

对 (4) 两端分别作极小极大交换，得
$$
 \inf_h\sqrt{f(h)u(h^{-1})}
   =\max_{Z,Z'} F(V R_Z V^*, W S_{Z'} W^*),\qquad
              F(P,Q)=\|\sqrt P\sqrt Q\|_1 .                           \tag{5}
$$
具体地，先用缩放将左侧写成 $(f(h)+u(h^{-1}))/2$ 的下确界。$Z,Z'$ 的约束是紧凸集，测试函数对它们仿射，对 $h>0$ 凸且连续，因 $h\mapsto h^{-1}$ 算子凸，故极小极大可交换。内层对 $h$ 的优化为[正矩阵保真度变分](../equality/face.md#只在角帽优化权)。上式的平方才是 (1) 的左侧。

## 两个时间端分开

对 $M$ 取实正交谱展开，$M=\sum_i \alpha_i |e_i\rangle\langle e_i|$，把 $e_i$ 看作 Hilbert–Schmidt 范数一的实方阵 $E_i$。于是
$$
          R_Z=\sum_{i,j}\alpha_i\alpha_j Z_{ij} E_i\otimes E_j .
$$
$|Z_{ij}|\le1$。由于整个和自伴，逐项取实对称部分。用
$\pm(X+X^*)\le |X|+|X^*|$，得
$$
  0\le R_Z\le
    \frac12\sum_{i,j}\alpha_i\alpha_j
      \big(|E_i|\otimes|E_j|+|E_i^*|\otimes|E_j^*|\big).              \tag{6}
$$
右端每个单端因子皆正且 Hilbert–Schmidt 范数一。两类项可合并为
$R_Z\le 2\sum_{ij}\alpha_i\alpha_j D_i\otimes D_j$，
$D_i=(|E_i|+|E_i^*|)/2$。为得到 (1) 的常数一，可利用 $T_1$ 与交换两张方柱的对称性同时对角化，令各 $E_i$ 对称或反对称，故 $|E_i^*|=|E_i|$。$T_3$ 同理用交换两张外柱的对称性。若舍弃此对称性，按 (6) 至多给 (1) 增加固定常数因子。

保真度在两矩阵各自的正次序下单调，且
$$
 F\left(\sum_i P_i,\sum_j Q_j\right)
                       \le\sum_{i,j} F(P_i,Q_j).
$$
后式把各平方根横向并列成一份矩阵，两个并列矩阵的伴随乘积按分块迹范数三角不等式即可。故只需估计 (5) 中 $R_Z,S_{Z'}$ 分别换成 $D_1\otimes D_2$、$D_3\otimes D_4$ 的值，$D_i$ 均为单端正收缩，Hilbert–Schmidt 范数至多一。取极分解后，该值为
$$
   \left\|(D_1^{1/2}\otimes D_2^{1/2})V^*W
                    (D_3^{1/2}\otimes D_4^{1/2})\right\|_1 .
$$
将 $T_2^L$ 作实谱展开 $\sum_j \lambda_j^L |v_j\rangle\langle v_j|$，$v_j$ 改读为 $A,B$ 间的矩阵 $X_j$，故 $\|X_j\|_2=1$。重排后 $V^*W=\sum_j\lambda_j^L X_j\otimes X_j$。每个单端因子由 Schatten Hölder 给
$$
               \|D_i^{1/2}X_j D_k^{1/2}\|_1
                 \le\|D_i^{1/2}\|_4\|X_j\|_2\|D_k^{1/2}\|_4\le1.
$$
总计至多 $Z_2(L)$。而 (6) 中系数开平方的和是
$(\sum_i\sqrt{\alpha_i})^2=Z_1(g/4)^2$，另一侧为 $Z_3(g/4)^2$。代入 (5) 并平方即得 (1)。

## 连续自旋

可直接取原图的可分 Gram 空间。每个开口振幅为 Hilbert–Schmidt 矩阵，因特征向量逐点范数有界，积分体积有限。对偶中 $Z,Z'$ 的 Hilbert–Schmidt 单位球是弱紧的，正重排条件弱闭。每个固定 $h$ 的测试弱连续，因为 $V^*hV$ 为迹类。$h$ 在有界实自伴算子的正可逆开锥内按范数拓扑变化，仍可作同一凸紧极小极大交换。$M,N$ 至少含两步正转移，(6) 的系数平方根和有限。该式可先以有限和对各二次型估计，再以迹范数收敛的外层 $V,W$ 夹回。保真度变分对于非忠实迹类矩阵使用[有限角落逼近](../equality/face.md#只在角帽优化权)即可。故 (1) 不要求给角帽权的算子范数施加格距一致上界。
