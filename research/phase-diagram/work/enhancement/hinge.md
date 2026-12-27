# 条件亏损的三次幂比较

研究推导，待复核。用[次幂亏损 (A)](trace.md)及该页记号。则对 $1\le r\le R$ 的概率窗，
$$
          \boxed{\qquad d(f_r)/D\lesssim (R/r)^{3\rho}.\qquad}     \tag{1}
$$
常数不读 $r$。这里 $d(f_r)$ 始终以 $R$ 的真方差为单位。关键是不对固定半径表作空间反射。本页将[普通图的三次幂比较](../../../ising-to-o-n/work/xy-cft/virial/critical.md)中的最后两腿改用[重叠替换 (3)](trace.md#一次折叠与两枚独立的颜色检验)，再在真核上操作。

## 两套局部窗

记
$$
       g=f_R,\quad f=f_r,\quad L=d(f),\quad T=L^{2/3}D^{1/3},
                              \qquad P=(R/r)^\rho .
$$
$D\lesssim L$ 由[四窗乘积](link.md#分离相遇在两处有历史的真表尺度上的代价)及平移后分割大盒，$L\lesssim P^2$ 由条件二点正矩和普通历史。故 $r<R^{1-\delta}$ 时 (1) 已证，$\delta>0$ 可任取固定数。在下文先取小的 $\eta>0$，再取远小于 $\eta$ 的 $\delta>0$，只作 $r\ge R^{1-\delta}$。各半径可先限二进，所余由固定倍的盒比较补齐。对位置 $i$ 在给定紧盒内，$Gg\asymp1,\ Gf\lesssim P$ 由[真核 (1)](trace.md#两个同表副本在次幂亏损下的重叠替换)。

考虑 $R^{1-\eta}\le l\le r$ 上两座边长 $O(l)$ 的格胞，有号窗 $u,v$ 的质量密度分别至多 $C l^{-3}$，这里用未缩放的计数。任意实色表有
$$
           |\overline{\kappa_a(g,f,f,f,u,v)}|
                             \lesssim T\, d(f_l)^{1/2}.             \tag{2}
$$
说明与[一根大窗和五枚局部腿](../../../ising-to-o-n/work/xy-cft/virial/critical.md#一根大窗和五枚局部腿)的差别。取 $t=(L/d(f_l))^{1/4}\lesssim1$，$w=f+t|u|+t|v|$，$d(w)\lesssim L$。除去任意幂小的表概率，可使 $d_a(w)\lesssim L$。确实条件同窗二阶、四阶都满足[真表任意幂浓缩 (1)](tail.md#结论)；先在各自的格长按各自方差归一，改为 $R$ 的单位时至多损 $C R^{2\rho\eta}$，取 $\eta$ 足够小，绝对误差仍为负幂。各大盒 $d(f_l)\gtrsim D$，因 $D\ge R^{-o(1)}$ 可吸收误差。对局部读数可先放大为整盒再用各自的上盖，任意格胞位置可同时取。坏表贡献以确定多项式乘概率控制。

在任一好表上，由[不同色四窗的三次根](../../../ising-to-o-n/work/xy-cft/virial/near.md#有一对测试窗相同)，
$$
       S_a(w,w;w,g)\lesssim L^{2/3} S_a(w,g;g,g)^{1/3} .
$$
此处不能把含一枚小窗的 $S_a(w,g;g,g)$ 逐表上界为 $D$。按[两荷源的极点参数及方向测度](../../../ising-to-o-n/work/xy-cft/source.md)用于给定表的角图，$w$ 控制两源时，极点参数最大值为 $O(\sqrt L)$，方向一次矩至多为上式右端乘固定常数。故方向二次矩至多为
$$
                   C\sqrt L\,L^{2/3}S_a(w,g;g,g)^{1/3}.
$$
有限次取多项式系数，恰给含一枚 $g$ 及 $f,f,f,tu,tv$ 的六阶累积量绝对值上界。固定表上的半径可吸收入端窗，正负槽及颜色展开照同一证明。现在才对表取平均，$S(w,g;g,g)\lesssim D$ 由平移不变性，因为 $w$ 质量有界而三个 $g$ 是正比例大窗。用 Jensen 再除以 $t^2$，得 (2)。

## 最后两腿的真反射

由 (2) 有
$$
  \left|\sum_{i,j} f_i f_j G(i,j)
          \overline{\kappa_a(g,f,f,f,\delta_i,\delta_j)}\right|
                                             \lesssim T P^2 .       \tag{3}
$$
式中 $f_i$ 是格上概率。按[分离格胞对](../../../ising-to-o-n/work/xy-cft/virial/critical.md#在最后两腿间补一个二点)将两位置的区域分成二进边长 $l$ 的矩形。$l\ge R^{1-\eta}$ 的分离胞对上，由真核反射 Cauchy，
$G(i,j)=C (R/l)^\rho\langle p_i,q_j\rangle$，两向量范数至多一。共同高斯符号及正弦幂展开将内积分成有界有号两个标量测试的积，总绝对费用至多 $\sinh(\pi/2)$。故该层上盖为
$$
     C(l/r)^3(R/l)^\rho T d(f_l)^{1/2}
            \lesssim C T P^2 (l/r)^{3-2\rho}.
$$
余下两位置距离至多 $C R^{-\eta}$（缩放后）。按[每个位置至多两条边](trace.md#分开后按端点转移)的积分幂余量，取 $\delta$ 充分小后，即使 $f$ 的密度要付 $C R^{3\delta}$，仍只损 $O(R^{-c})$。这可由 $T P^2$ 吸收。得 (3)。

## 一阶、二阶的重叠变分

取折叠坐标 $O=\psi_1(g)\psi_2(f)\psi_3(f)\psi_4(f)$，$Q=Q_X(f)+Q_Y(f)$。由[重叠替换 (3)](trace.md#一次折叠与两枚独立的颜色检验)用 $P=1,Q,Q^2$，在代数规则 $\mathfrak E$ 中可用三项
$$
     \mathfrak E O\lesssim T,\qquad
     2\mathfrak E OQ\ge cL-CPT,\qquad
                 \mathfrak E OQ^2\lesssim PL+P^2T                  \tag{4}
$$
回到实际的 $c_2^{-1}Q$，各式只另付 $O(R^{-c})$。下面列明[低次变分](../../../ising-to-o-n/work/xy-cft/virial/critical.md#正交四腿的一二次变分)对 $\mathfrak E$ 所需的输入。

* 首项恰为 $\mathcal A(g,f;f,f)/2$，用 $S(f,f;f,g)\lesssim T$。一次变分恰为
$$
             2\mathfrak E OQ
             =\mathcal A(fGg,f;f,f)-\mathcal A(g,fGf;f,f).
$$
这是以 $G$ 及 $\overline{\kappa_a}$ 作为二次、四次块的恒等式。纯 Wick 项为零，第三、四腿的变分消去。$Gg\gtrsim1,\ Gf\lesssim P$ 即给下盖。
* 二次变分中一处四阶块的部分，若两重叠都未连接该块，至多付 $C P^2 T$，用 $f\otimes f$ 下的 $G^2$ 由 $2\rho<3$。否则沿普通核将受影响的一枚窗 $h$ 替换为 $fGh$。若 $g$ 未换，最多付 $P^2$ 乘 $C T$，若 $g$ 已换，至多付 $P$ 乘 $C L$。一处六阶时另一层仅有两枚重叠，故所需正是 (3)。
* 两处四阶时，含 $g$ 的一层另有一枚 $f$ 和两点 $i,j$。在条件图内，按点积 Ginibre 及同色 Wick，
$$
      |\kappa_a(g,f,\delta_i,\delta_j)|
         \lesssim G_a(g,i)G_a(f,j)+G_a(g,j)G_a(f,i).
$$
这是上述变分最后一项的有限图不等式。平均得 $\lesssim P$，用[全部正矩](unit.md#结论)。另一层两位置按 $f_i f_j$ 求和至多 $C L$。在 $\mathfrak E$ 中两个四阶块已各作表平均，故相乘即给 $CPL$。

由 (A)，所有固定阶误差都比 $D$ 的任意固定正幂小。于是若 $L$ 超过足够大常数倍的 $PT$，在原始 $O$ 权上对 $1,c_2^{-1}Q$ 用 Cauchy 得
$$
                   L^2\lesssim T(PL+P^2T).
$$
因此始终有 $L\lesssim P T$，即 $L\lesssim P^3 D$。证得 (1)。


## 按局部平方和付费

实际还得
$$
             d(f_r)/D\lesssim P_r^3,\qquad
        P_r=\left(r^{-3}\sum_{i\in Q_{Cr}}G(0,i)^2\right)^{1/2}.      \tag{5}
$$
$C$ 足够大，位置指标按未缩放格点求和，$G$ 单位仍为 $A_R$。只需在 $r\ge R^{1-\delta}$ 用，特别包括所有先固定比率再送格距的 $r$。确实 $P_r\gtrsim1$，$Gf\lesssim P_r$ 用 Cauchy，若位置偏远则用轴向上界和盒内轴值下盖。$d(f_l)^{1/2}\lesssim G(f_l,f_l)$ 用条件二点正矩。由[轴向位置比较](interior.md#空间位置)，分离胞的内积常数还可取 $U_l=C G(0,\lfloor c l\rfloor e_1)$，从而
$$
      \sum_{l\le r}(l/r)^3
                  [U_l^2+G(f_l,f_l)^2]\lesssim P_r^2 .
$$
这里是二进求和，第一项由内侧固定比例壳的真实下盖，第二项用 $G(f_l,f_l)\lesssim\sum_{p\le C'l}(p/l)^3 U_p$ 及乘 $l^{3/2}$ 后的可和卷积。于是 (3) 右侧可写 $C T P_r^2$，(4) 的 $P$ 也都只用 $P_r$。仍由 Cauchy 即得 (5)。
