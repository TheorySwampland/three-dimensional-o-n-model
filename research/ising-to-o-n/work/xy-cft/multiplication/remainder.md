# 真实有限盒 Taylor 余项的祖先四角差

**原格条件推导，待复核。** 沿用[真实割线的四配置](../armmotion/rectangle.md)。在归一余项之外加入完全由低阶概率系数决定的一项，便能沿同一条祖先链做任意固定阶。在二阶只需一阶密度有略高于二的矩、二阶余项有略高于一的矩。最小归一量可取实际步长与位移的 $m$ 次幂之和，不需预设二者的大小关系。

## 多项式输入

令 $m\ge2$ 固定，取 $P>m$。尺度 $j$ 增加表示向细的祖先走，$j=0$ 为目标。取两条经过[固定通道](../relative/step.md#只用固定概率通道) $K$ 的真实字母链，实部基准 $q_j$ 和待比较的 $Q_j$，均有共同的[匹配分隔](../relative/matched.md#结果)及单点正底。可取所有 $q_j$ 为同一份固定律。数据都允许依赖原序列 $i$，下文省略 $i$。取实数 $d\downarrow0,\ \tau\ge0$，要求
$$
           \tau^m\le C d,\qquad
           T=\left\lceil 2\log_b(2+|\log d|)\right\rceil .
$$
只用 $0\le j\le T$。给 $1\le k<m$ 的低阶系数 $D_{j,U,k}$，为相容的平移不变有限盒有符号测度关于 $q_{j,U}$ 的密度，均值零；经过 $K$ 后给上一级系数。即同一尺度缩小读数区域和跨一级取粗格时，分别按真实基准律取相应条件期望。记
$$
 \begin{aligned}
     P_{j,U}(t)&=1+\sum_{1\le k<m}t^k D_{j,U,k},\qquad
      L_{j,U,k}=[t^k]\log P_{j,U}(t)\quad(1\le k\le m),\\
     M_{j,U}&=(q_{j,U}+Q_{j,U})/2,\qquad
     Z_{j,U}=\frac{Q_{j,U}-q_{j,U}P_{j,U}(\tau)}{d M_{j,U}},\\
     W_{j,U}&=Z_{j,U}+\lambda L_{j,U,m},\qquad \lambda=\tau^m/d .
 \end{aligned}                                                       \tag{1}
$$
尤其 $L_{j,U,m}$ 的多项式中没有新的 $m$ 阶概率系数。若给 $D_{j,U,k}$ 的是多元齐次式，可在当前单位方向上先取值，方向随 $i$ 改变亦可。

对立方 $U=B_N$ 假设
$$
 \begin{aligned}
      \|D_{j,U,k}\|_{P/k,q_j} &\le C e^{Cj}(1+N)^C \quad(k<m),\\
      \|Z_{j,U}\|_{P/m,M_j}&\le C e^{Cj}(1+N)^C,\\
      E|\delta_\square L_{j,U,k}|
         &\le C M e^{Cj}(1+N)^C e^{-c g} \quad(k<m).              \tag{2}
 \end{aligned}
$$
$g$ 是内外改动的半径间隔，矩形每角受 $M q_{j,U}$ 上盖，含次概率，定义见[四角差 (1)](slice.md#距离和量词)。各个盒以格点为中心。在给固定目标盒时，(2) 可只要求到半宽 $C'b^T$，常数 $C'$ 依目标盒取足够大。若低阶 $L_k$ 已由同一结论逐次获得，则最后一项在这些有限盒上正是已有估计。低阶假设只用于 $k<m$，没有对新余项的根比作任何空间假设。

**结论。** 对固定 $N$，目标盒 $U=B_N$ 的任一上述矩形，
$$
       E|\delta_\square W_{0,U}|
           \le C M(1+N)^C \left(e^{-c' g}
                            +d^\epsilon(2+|\log d|)^C\right) .     \tag{3}
$$
常数与目标盒无关，$d$ 取充分小，$c',\epsilon>0$。因而逐盒取极限时，$m$ 阶的**对数系数**在[有限盒四角估计 (8)](../armmotion/rectangle.md#其它矩与量词)中仍有指数误差。确实目标基准律有逐盒正极限时，极限矩形的支配常数在有限盒只需乘二。$\lambda\to0$ 时新系数只剩 $Z$ 的极限。$\lambda\to\lambda_*>0$ 时，按 $\tau^m$ 作单位即得通常 Taylor 提升 $D_m=\lim Z/\lambda_*$ 及其对数系数 $D_m+L_m$。这里说逐盒极限时均取低阶系数也收敛的共同子列。

## 高阶项怎样传到粗表

记 $U$ 为细表，$V$ 为整块对应的粗表，$q$ 的条件平均记为 $E_0[\cdot\mid Y]$。省略尺度下标。$Z$ 用共同平均律取条件期望恰得粗端 $Z^+$。把它换成 $q$ 后验，误差满足
$$
      \|Z^+-E_0[Z\mid Y]\|_{1,q^+}
                           \le C e^{Cj}(1+N)^C d^\epsilon .         \tag{4}
$$
这里及以下 $N$ 可用参与这一步的较大半宽。由 (1)、(2)，有
$\|M-q\|_{\rm TV}\le C e^{Cj}(1+N)^C(\tau+d)$。对 $Z$ 截到 $d^{-1/(2m)}$，用两份后验的平均总变差上盖，再用 $P/m>1$ 的矩去尾，且 $q\le2M$（此处 $M$ 表两律平均），即得 (4)。

把 $\sum_{k<m}t^k L_k$ 取为正阶多项式 $L_{<m}$。在 $t^{m+1}=0$ 下逐项展开 $\log E_0[P_U(t)\mid Y]$，得
$$
 \begin{aligned}
      L_m^+&=E_0[L_m\mid Y]+C_m(Y),\\
      C_m(Y)&=\sum_{r=2}^m\frac1{r!}
         \sum_{\substack{k_1+\cdots+k_r=m\\k_i\ge1}}
                \operatorname{cum}_0(L_{k_1},\dots,L_{k_r}\mid Y).
 \end{aligned}                                                       \tag{5}
$$
即便 $L_m$ 本身含长距离乘积，(5) 第二项只用已知低阶对数。由[薄片分解及条件累积量 (4)](slice.md#条件累积量仍有四角差)，$\sum k_i/P=m/P<1$，故
$$
                  E|\delta_\square C_m|
                  \le C M e^{Cj}(1+N)^C e^{-c g}.
$$
此处 $M$ 恢复为矩形的边缘支配常数。对 $M$ 倍支配的粗四角，按[三段精确后验耦合](../armmotion/rectangle.md#让中间的细字母完全相同)补出四个细角。成功次概率 $E'$ 仍有相同的边缘上盖，失败质量至多 $C M(1+N)^C e^{-cu}$，其中 $u$ 为中间向两端让出的宽度，$1\le u\le g/4$。失败时用 $W$ 在 $q$ 下的 $P/m$ 阶矩，此矩由 (1)、(2) 及 Hölder 得到。于是
$$
       E|\delta_\square W^+|
         \le E'|\delta_\square W|
                  + C M e^{Cj}(1+N)^C(e^{-c u}+d^\epsilon).         \tag{6}
$$
这里至关重要的是前项系数一，边缘支配常数只使用一次。先对 (5) 整个校正取四角差，才对 $W$ 的条件期望用耦合。

## 真概率终止

在末级用 $x=Q/q$，记
$$
       A_*=\max_{k<m,\ k\ge1}\tau |D_k|^{1/k},
                   \qquad B_*=d|Z|.
$$
取好角 $A_*+B_*\le c_m$，$c_m>0$ 充分小。在此有
$$
              x=\frac{P_U(\tau)+dZ/2}{1-dZ/2}\in[1/2,2].
$$
因此任取充分小 $\alpha>0$，在好角上
$$
 \left|\frac{\log x-\sum_{k=1}^{m-1}\tau^k L_k}{d}-W\right|
       \le C_m\left(
            \frac{A_*^{m+\alpha}}d+A_*^\alpha |Z|
                                     +d^\alpha |Z|^{1+\alpha}\right).
                                                                    \tag{7}
$$
第一项按 $\log P_U(\tau)$ 的收敛级数把总次数超过 $m$ 的项合起来，后两项来自两个 $\log(1\pm dZ/(2P_U(\tau)))$ 型余量，其中分母为一的情形也包括。取 $\alpha<1$ 使 $m+\alpha<P$、$m(1+\alpha)<P$。由 (2)、$\tau^m\le C d$，右端在 $q$ 的一阶平均至多为 $C e^{Cj}(1+N)^C d^\epsilon$。坏角的 $q$ 质量也有此类上界。在任意给定矩形中，若有一角坏，只须以 $P/m$ 阶矩对全部四个 $W$ 去尾，缩小 $\epsilon$ 后仍有该界乘 $M$。

保留四角都好的次概率。每份边缘同时受 $M q$ 和 $2M Q$ 上盖。对 $R=q,Q$，由[祖先真实终止 (4)](../armmotion/rectangle.md#祖先上的真实终止)证明中的条件密度比估计，$E|\delta_\square\log R|\le C M(1+N)^C e^{-cg}$。对低阶 $L_k$ 用 (2)。由 (7) 合计得末级上盖
$$
                C M e^{Cj}(1+N)^C (d^{-1}e^{-cg}+d^\epsilon).
$$

最后沿[加宽的祖先间隙](../armmotion/rectangle.md#每次失败只用当层的矩)取第 $j$ 步让宽 $\lfloor c_* g b^j/(1+j)^2\rfloor$。间隙至少 $g b^j/2$、盒宽至多 $C(1+N)b^j$。小的初始 $g$ 用目标盒的直接矩上界。其它情形求和 (6)，空间指数项至多 $C M(1+N)^C e^{-c'g}$，$d^\epsilon$ 项只多付 $e^{CT}\le (2+|\log d|)^C$，而末级 $d^{-1}e^{-cgb^T/2}$ 也可吸收。这证明 (3)。

## 与法向余项的关系

令 $\xi$ 为一组实际坐标的位移，$\tau=|\xi|$、$d=d_{\rm step}+\tau^m$，低阶 $D_k$ 用 $\xi/\tau$ 方向的多项式值。则 (3) 同时覆盖 $\tau^m/d_{\rm step}$ 有界及趋于无穷的两类列。前者一旦把余项在有限组物理读数上的极限识别到 $o(d)$，即为 $o(d_{\rm step})$。后者若识别到 $o(d)$，就是 $o(\tau^m)$。这里的估计保证余项极限保有局部闭路结构。它没有证明低阶概率系数已在实际位移上给出 (2) 的多项式盒权，也没有单独证明余项极限唯一。
