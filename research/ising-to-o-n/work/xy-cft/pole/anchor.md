# 带中性磁腿的两个窄对及有向背景核

**研究推导，待复核。** 沿用[两个中间宽度](mesoscopic.md)的三维临界自由 XY、非零全格距磁场极限和 $g_r,b_r,\kappa_r$。记 $P=x+x',Q=y+y'$。左、右团的直径至多 $C r,C h$，相互距离与 $R$ 同阶，$r,h=o(R)$。设 $P$ 在左，$Q$ 在右，宽度
$$
       l=1\vee|x-x'|,\qquad k=1\vee|y-y'|.
$$
每团另放任意固定枚数的带号普通腿，组成中性表 $H,H'$，分别有 $m,n$ 枚正腿。每团内额外标签离该团两枚指定腿的距离均不小于相应半径的固定正倍，额外异号腿也满足这一分离。注意这里没有要求 $l/r,k/h$ 有正下界。

## 同时保留两处增益

有
$$
 \boxed{\qquad
       C(P-Q+H-H')\lesssim
             \frac{b_R^2}{\kappa_l\kappa_k}\,g_r^m g_h^n .
        \qquad}                                                     \tag{1}
$$
若各团额外标签还分别两两分离到各自半径的固定正倍，则也有同阶下界。允许 $l,k$ 任一个为一，或以任意慢的速度趋于无穷。

记 $B=P-Q$，则
$$
                  C(B)\asymp b_R^2/(\kappa_l\kappa_k).
$$
两宽度都趋无穷时用[原格首项 (1)](mesoscopic.md#结论)。有界宽度由[有界荷换位 (3)](../../embedding/energy.md#有界电荷的局部换位)移为零，再用单端版本或真二荷的正规变化。任意列均可取此种子列，故常数一致。

对 $D(i,j)=C(B+i-j)/C(B)$，取 $i,j$ 各在一团中，均与所在团指定对分离，同团时另要求二者分离。下表中的 $i,j$ 用总表的正负号，即 $i$ 为正腿，$j$ 为负腿。则
$$
 \begin{array}{c|c|c}
    i&j&D(i,j)\ \text{的上界乘常数}\\\hline
    左&左& g_r\\
    右&右& g_h\\
    左&右& b_R^2/(g_R\kappa_r\kappa_h)\\
    右&左& b_r b_h g_R/b_R^2
 \end{array}                                                       \tag{2}
$$
由[背景配对 (4)](../../embedding/association/harmonic-chart.md#背景下的配对)，在背景 $x-y$ 上加 $x'-y'$ 及 $i-j$ 得
$$
     G_{xy} C(B+i-j)
     \le C(B) C(x-y+i-j)+F(P,y+j)F(Q,x+i).
$$
其中 $F(A,D)=C(A-D)$。若 $j$ 在左，$F(P,y+j)\lesssim b_r g_R/\kappa_l$，若 $j$ 在右则 $\lesssim b_R^2/(\kappa_l\kappa_h)$。这是[全半径上界 (3)](history.md#结论)；在 $l$ 与 $r$ 同阶时前一界也直接由 Wick 成立。对 $F(Q,x+i)$ 对称使用，即得乘积项的四个界。

第一项中 $C(x-y+i-j)$ 依表中次序至多为
$$
        C g_R g_r,\qquad C g_R g_h,\qquad
        C b_R^2/(\kappa_r\kappa_h),\qquad C g_r g_h .
$$
最后一项除以 $G_{xy}$ 后用 $\kappa_R^2\lesssim\kappa_r\kappa_h$。故 (2) 成立。现在直接在背景 $B$ 上对额外腿用同一背景配对上界。每种配对里跨团的两个方向条数相等，而表中两项跨团代价之积恰为 $g_r g_h$。得 (1)。若额外腿全部分离，$C(H-H')\gtrsim g_r^m g_h^n$，见[净零表](word.md#正常化读数的连续性)。由
$$
           C(B+H-H')C(B-H+H')\ge C(B)^2 C(H-H')^2
$$
及反向表的 (1) 得到相应下界。

## 同一团的两个反号窄对

另取左团内的 $A=u+u'$，到 $P$ 的全部距离与 $r$ 同阶，$a=1\vee|u-u'|$，令 $B=P-A$。现在以两对同时为左团的指定腿，$r\to\infty$，额外普通腿同样与它们分离，右团只有普通腿。则
$$
          C(B)\asymp b_r^2/(\kappa_l\kappa_a).                      \tag{3}
$$
上面关于 $C(P-Q)$ 的证明包括两宽度均为 $o(r)$ 的情况。若其中一个与 $r$ 同阶，另一个为 $o(r)$，则用[普通宏观两腿 (5)](mesoscopic.md#外端条件)，其中 $h$ 严格正由[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)和[真二荷识别](harmonic.md#结论)给出。有界宽度仍可先用有限步换位。两宽度都与 $r$ 同阶时用普通分离磁矩的上下界。

这次 $D^B(i,j)$ 在左内、右内、跨团时分别至多为
$$
                      C g_r,\qquad C g_h,\qquad C g_R.
$$
在背景 $x-u$ 下交换，
$$
 G_{xu} C(B+i-j)
   \le C(B) C(x-u+i-j)+ F(P,u+j)F(A,x+i).
$$
对最后一项用 $F(P,u+j)\lesssim b_r g_d/\kappa_l$，$d=r$ 或 $R$ 按 $j$ 位置选取。对 $F(A,x+i)$ 同理，除回 (3) 和 $G_{xu}$ 即得，右内时用 $g_R^2/g_r\lesssim g_h$。第一项用 Wick。故在 $B$ 上加入净一的普通左表 $U$、净负一的普通右表 $-V$，若它们反向腿数分别为 $m-1,n$，则
$$
     C(B+U-V)\lesssim
        \frac{b_r^2}{\kappa_l\kappa_a}\, g_r^{m-1} g_h^n g_R.       \tag{4}
$$
直接用背景配对，每种配对至少有一条跨边。

## 额外磁腿的相对连续性

设 $r\to\infty$，$J=C(P-Q+H-H')$，$P,Q,H,H'$ 如 (1)，各团内的额外腿分别两两分离。取
$$
    M=C(x'-y'+H-H'),\quad E_1=g_R g_r^m g_h^n,\quad
    E_2=b_R^2 g_r^m g_h^n/(\kappa_l\kappa_k).
$$
则 $J/E_2$ 关于左侧额外腿的单位位置渐近等度连续。对右侧在 $h\to\infty$ 时同样成立；一侧没有额外腿时不对其指定对宽度设任何下限。

事实上，$M/E_1$ 上下可比且渐近等度连续，见[普通净一词 (2)](word.md#正常化读数的连续性)。当 $H$ 中移动一腿 $v\to v'$，$a=1\vee|v-v'|\ll r$ 时，
$$
       |J_v M_{v'}-J_{v'} M_v|
                          \lesssim E_1 E_2\, \kappa_r/\kappa_a .     \tag{5}
$$
仍用[逐腿交换 (3)](word.md#正常化读数的连续性)，差向从 $x$ 出发。若移动正腿，第一余表以 $v+v'$ 和 $Q$ 为两端指定对，另有中性腿，包括 $x'$。由 (1) 付 $C E_2\kappa_l/\kappa_a$。第二余表为净一，左侧保留 $P$，由[普通近对上界 (1)](word.md#两团上界)付 $C E_1\kappa_r/\kappa_l$。

若移动负腿，第一余表左端为 $x'+H+v$。在其中任取两枚正腿作指定对，另端仍取 $Q$。由 (1) 付 $C E_2\kappa_l/(g_r\kappa_r)$。第二余表在左含 $P-v-v'$，用 (4) 付 $C E_1 b_r^2/(g_r\kappa_l\kappa_a)$。相乘仍是 (5) 右边。除回 $M$ 即得所述连续性，因为 $\kappa_r/\kappa_a\lesssim(a/r)^\epsilon$。
