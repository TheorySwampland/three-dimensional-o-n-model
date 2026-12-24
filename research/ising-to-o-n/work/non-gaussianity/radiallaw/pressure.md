# 两根轴合起来削弱可给出二荷真实单位的指数矩

**研究推导，待复核。** 取任意有限无自环图、零场、非负铁磁边强、单位球面自旋。非负实权 $h_i$ 不全为零。记
$$
    D=\sum_i h_i(s_i s_i^{\mathsf T}-I/N),\qquad
    Q=D_{12},\qquad K=\langle Q^2\rangle,\qquad B=-D_{11}-D_{22}.
$$
$K>0$ 由对角严格正及球面配对展开的非负性得出。以下矩阵用 Frobenius 范数。

## 结论

对 $N=3,4$，存在仅依赖于 $N$ 的 $c,C>0$ 使
$$
           \boxed{\qquad
        \left\langle\exp\{c\|D\|/\sqrt K\}\right\rangle\le C .
               \qquad}                                            \tag{1}
$$
尺度是二荷自己的标准差，不需[普通磁二点的平方和](../../large-charge/tensorpressure.md)。允许确定的非负半径，把半径吸收入边强，半径平方吸收入 $h_i$，中心化项也按半径平方缩放即可。对有限支撑权，(1) 传到相应有限图的局部弱极限。

任意固定有限 $N\ge3$ 也有以下充分条件。仅需对某个常数 $C_0$ 及 $c_0>0$ 有
$$
        \langle Q^2 e^{tB}\rangle
               \le C_0 K\langle e^{tB}\rangle
                    \qquad(0<t\le c_0/\sqrt K) .                   \tag{2}
$$
所得常数可再依赖于 $C_0,c_0$。这个条件只比较压低前两轴以后的同一平面的二荷二阶矩。

## 整体转动的下界

记 $L=\|D\|$。任意整体旋转不变的无迹实对称随机矩阵 $D$，满足
$$
       t^2\langle Q^2 e^{tB}\rangle
              \ge c_N \langle \mathbf1_{\{tL\ge1\}}e^{tB}\rangle,
                    \qquad t>0 .                                   \tag{3}
$$
这里先假设 $L$ 有界即可。固定 $L>0$ 和 $A=D/L$。取实反对称矩阵空间的单位球，记其均匀概率为 $dU$。对 $R=e^{\delta U}$ 定义
$$
      f(\delta U)=(RAR^{\mathsf T})_{12},\qquad
      b(\delta U)=-(RAR^{\mathsf T})_{11}-(RAR^{\mathsf T})_{22}.
$$
在任何由过原点的超平面切出的半球 $H$ 上，均有
$$
           \int_H f(\delta U)^2\,dU\ge a_N\delta^4
                        \qquad (0<\delta\le\delta_N).             \tag{4}
$$

先证 $f$ 在零点处从零阶到二阶的 Taylor 系数不全为零。否则 $A_{12}=0$，由在 $12,1j,2j$ 平面分别旋转的一阶导数知
$A_{11}=A_{22}=a$，$A_{1j}=A_{2j}=0$ 对每个 $j\ge3$ 成立。对后 $N-2$ 轴中任意单位向量 $v$，在 $(e_1+e_2)/\sqrt2$ 和 $v$ 的平面内旋转角 $u$，有 $f=(v^{\mathsf T} A v-a)\sin^2(u)/2$。于是二阶导数全零迫使 $A=aI$，与无迹及单位范数冲突。因此系数向量的范数在这些 $A$ 上有严格正的下界。用 $\delta U$ 代入后，二阶 Taylor 多项式的系数范数至少是这个下界乘 $\delta^2$，取 $\delta\le1$。次数至多二的多项式在半球上的 $L^2$ 范数控制系数范数，常数按半球法向的紧性统一。余项一致为 $O_N(\delta^3)$，故有 (4)。

现在只取 $tL\ge1$，令 $\delta=\delta_N/\sqrt{tL}$，取 $b$ 在零处的一阶导数非负的半球，一阶导数全零时任取半球。其上 $b(\delta U)\ge b(0)-C_N\delta^2$。连同 (4) 得
$$
      \int t^2 L^2 f(\delta U)^2 e^{tL b(\delta U)}dU
                \ge c_N e^{tB} .
$$
左边积分取整个球。给定 $L$，$D$ 的律保持整体旋转不变，故平均以后左边等于 $t^2 Q^2e^{tB}$ 在相应条件下的均值。撤掉左边的指示即得 (3)。

## 从一个压强到整个矩阵

由 (2) 和 (3)，取 $t=c'/\sqrt K$，$c'>0$ 足够小，有
$$
    \langle\mathbf1_{\{tL\ge1\}}e^{tB}\rangle
                            \le \tfrac12\langle e^{tB}\rangle .
$$
余下部分由 $|B|\le\sqrt2 L$ 至多为 $e^{\sqrt2}$。因此 $\langle e^{tB}\rangle\le 2e^{\sqrt2}$。在每个固定 $A$ 的整体转动下，$b$ 的 Haar 平均为零，且 $b$ 不恒为零。事实上若任意两枚本征值之和为零，因 $N\ge3$ 知每枚本征值均为零。由紧性和连续性，存在 $u_N,v_N>0$，使 $b\ge u_N$ 的整体转动集的 Haar 测度至少为 $v_N$。再用整体转动不变性即得 (1)。

## 三轴和四轴的倾斜

给定前两轴的平方振幅表 $r_i=(s_i^1)^2+(s_i^2)^2$。写前两轴为 $\sqrt{r_i}(\cos\theta_i,\sin\theta_i)$。条件角图是边强 $J_{ij}\sqrt{r_i r_j}$ 的 XY 模型，余块独立。于是
$$
  \mathbb E[Q^2\mid r]=\tfrac18\sum_{ij}h_i h_j r_i r_j
      \mathbb E[\cos(2\theta_i-2\theta_j)\mid r] .
$$
右边非负且逐坐标递增。这里用 XY 的 Ginibre 不等式，将两份角取和差角也可直接得到。$B=\sum_i h_i(2/N-r_i)$ 是递减函数。$N=3,4$ 时余块分别是一轴和两轴，故 $r$ 满足[两块振幅格条件](../cascade/switch.md#两个相反方向的开关)。明确地，密度是两块各自的角配分乘逐点先验。每块配分的对数混合二阶导数由非负边均值与非负两边协方差的非负组合给出，余块把各坐标改为 $1-r_i$，两个负号抵消。于是 FKG 给出 (2)，可取 $C_0=1$ 且 $t$ 任意正。

此处尚未将 (2) 推到 $N\ge5$。前两轴的条件二荷仍递增，所缺只在对其与指数权作比较。
