# 固定总自旋的虚平移平均

**条件定理，研究推导待复核。** 同[保持两端的运动](orbit.md)，取磁共形列 M 及有限维径向能带。对 $D_0\ge2$，$l\le 2D_0$，有
$$
       \boxed{\qquad
      \sum_{D_0\le d<2D_0}4^d c_{d,l}^2
                         \min\{\sqrt{D_0},D_0/l\}
                         \le C l D_0^{4\Delta-2}.
                      \qquad}                                     \tag{1}
$$
这给[自旋一后裔估计](descendant.md)的另一条证明，并将它提升到增长的自旋。下面的运动与[三参数估计](orbit.md)不同，取虚平移方向的球面平均后，所有向量都留在同一总自旋。

## 一份归一化的虚平移

固定 $d,l,n$，记 $O=O^{d,l}(n)$，$|n|=1$。$d\in[D_0,2D_0)$，$q=\exp(-1/(2D_0))$，球面概率测度为 $d\omega$。令
$$
            U_t=t\sqrt d\,(1-t^2)^d
                         \int_{S^2}e^{\mathrm i t P_m}O\,d\omega(m)
                                   \qquad(0<t<t_0).
$$
$t_0$ 固定充分小。这里 $e^{\mathrm i t P_m}$ 仅按平移幂级数理解，$P_m=m\cdot P$，不称其为酉。收敛由[带上生成元幂界](../../../ising-to-o-n/work/xy-cft/stress/radial.md#截能生成元)给出。球平均留下 $(P\cdot P)^j O$，因而只含自旋 $l$ 的向量。

当 $t,s<t_0$，内积满足
$$
             |\langle U_t,U_s\rangle|
                               \le C e^{-c d(t-s)^2}.              \tag{2}
$$
事实上在两枚平移的配对中，一边方向向量为 $-\mathrm i t m$，另一边为 $\mathrm i s m'$。按[反演二点](descendant.md#计算范数)，长度因子为
$$
               ((1-st)^2+2st(1-m\cdot m'))^{-d}.
$$
方向矩阵仍为两次**实**反射的积，因为一枚法向是 $m$ 的复倍数，另一枚是 $m-st m'$ 的复倍数。故取角配对绝对值至多一。对 $m,m'$ 积分后，除 $((1-st)^2)^{-d}$ 外至多还有 $C/(1+dst)$。其余归一化给
$$
                \left(\frac{(1-t^2)(1-s^2)}{(1-st)^2}\right)^d
                    =\left(1-\frac{(t-s)^2}{(1-st)^2}\right)^d ,
$$
即 (2)。

## 双腿的重叠

固定小的 $\epsilon>0$，若
$$
                    t\sqrt d\ge1,\qquad lt\le\epsilon\sqrt d ,
                                                               \tag{3}
$$
则
$$
                |\langle U_t,V_q(n)\rangle|
                                 \ge c\, |c_{d,l}|(2q)^d .          \tag{4}
$$
为证，将虚平移移到双腿，得到 $e^{-\mathrm i t K_m}$。同[点裂配对 (5)](descendant.md#计算配对)，改取秩 $l$ 的方向核。记 $a=qt$，$x=m\cdot n$，$B=(1-a^2)^2+4a^2 x^2$，则左端未取绝对值前，除去 $c_{d,l}(2q)^d$ 后是
$$
       t\sqrt d\,
             \left(\frac{1-t^2}{1-a^2}\right)^d
           \int_0^1
              \left(1+\frac{4a^2 x^2}{(1-a^2)^2}\right)^{-d/2}
                  P_l\left(\frac{1-a^2+2a^2 x^2}{\sqrt B}\right) dx .
                                                               \tag{5}
$$
球面平均使 $x$ 在 $[-1,1]$ 均匀，核为偶。前面的 $d$ 次幂在统一常数之间，因为 $d(1-q)\le1$。复推前的合法性也可按[保持球面两点的局部解析](orbit.md#局部酉作用)从近零展开得到；$B$ 在充分小的复 $t$ 盘一致离零。

(5) 的角自变量为一枚实单位方向与 $n$ 的点积，对应的偏角至多 $C t x$。确实像方向是 $((1-a^2)n+2a^2 x m)/\sqrt B$。由 Legendre 积分式，对角距 $\theta$ 有 $|P_l(\cos\theta)-1|\le C l |\theta|$，且模至多一。在 $x\le M/(t\sqrt d)$ 上由 (3) 得 $P_l\ge1/2$，只须在固定大 $M$ 后取 $\epsilon$ 充分小。无角因子的权介于 $e^{-C d t^2 x^2}$ 和 $e^{-c d t^2 x^2}$ 之间，前段积分至少 $c'/(t\sqrt d)$，后段至多 $C'e^{-c'M^2}/(t\sqrt d)$，故 (4) 成立。

## 同一自旋的总费用

令 $t_*=c\min(1,\sqrt d/l)$，常数 $c$ 固定使 $[t_*,2t_*]$ 上满足 (3) 的第二条及 $t<t_0$。若 $t_*\sqrt d\ge1$，由 (2) 的行和，$v\mapsto\langle U_t,v\rangle$ 到该时间段 $L^2(dt)$ 的算子范数平方至多 $C d^{-1/2}$。在 $V_q(n)$ 上用 (4)，可知它在该初级块中**总自旋仍为 $l$** 的正交投影范数平方至少为
$$
                  c'\min(\sqrt d,d/l) 4^d c_{d,l}^2 .
$$
若 $t_*\sqrt d<1$，该乘数有绝对上界，原初级本身就给同一结论。

最后对不同初级块求和。$V_q(n)$ 的总自旋 $l$ 投影范数平方至多 $C l D_0^{4\Delta-2}$。这是[角投影 (7)](density.md#固定角度的系数)的同一次积分，其中保留全部总自旋 $l$ 项。具体旋转协变使 $V_q(n)$ 在每一份该自旋中的投影都沿固定 $n$ 的轴对称方向，故对 $(n,m)$ 的 Gram 核取 $P_l$ 系数，正好是该投影的范数平方。得到 (1)。这里不需要每份初级都恰好只有长表示。
