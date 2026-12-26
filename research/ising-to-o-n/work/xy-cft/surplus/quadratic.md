# 横场二次变分中的二荷端

**有限图推导，待复核。** 取有限铁磁 XY 图，纵场 $h\ge0$，$z_x=X_x+\mathrm iY_x$。在作用中另加
$$
                    -\sum_j\epsilon_j X_j^2,\qquad \epsilon_j\ge0 .
$$
以下期望均取这一倾斜，记作 $\langle\cdot\rangle_\epsilon$。$S_j=2X_jY_j$，下标为权表时表示线性组合。以 $i$ 作中心，允许的横向端为
$$
            F=Y_f+S_c,\qquad \operatorname{supp} c
                             \subset\{j:\epsilon_j>0\}.
$$
$f,c$ 实，定义中允许有号。写 $k(F)=\langle Y_i F\rangle_\epsilon$。只用真实横向路，不将带负系数的二次项视为一条可走的边。

## 一个单中心的二次式

按[一条被标记的路](../../continuity/real-wick.md#被标记的一条路)，用 $W_i(FG)$ 表 $\langle Y_i^2 F G\rangle_\epsilon$ 中两枚 $Y_i$ 沿普通边直接互配的部分。在 $W_i$ 中未使用的外腿全在余图上计算，外腿都带剩余振幅。常数等其它多项式也作同一定义。令
$$
    2D_i(F,G)=\langle Y_i^2 F G\rangle_\epsilon-W_i(FG).
$$
即两枚 $Y_i$ 分别接到 $F,G$ 的一枚 $Y$ 腿，按两种次序取平均。当 $\epsilon=0$ 且 $F,G$ 均为普通端时，$D_i(Y_f,Y_g)$ 即[指定两腿的 $B_i(f,g)$](../arm/pairing.md#一枚访问点)。

这里可逐项使用正的横色配对。先只展开普通边并给各副本指定 $X,Y$ 色。$Y$ 半边均匀配对，$X$ 则保留纵场及 $\exp(-\epsilon_j X_j^2)$。在每点对横号求和，$Y$ 的次数须为偶数，若为 $2k$，每个给定配对付 $(2k-1)!!$ 的倒数。对纵号求和只会留下非负的偶幂或奇幂乘双曲正弦。因而 $f,c$ 非负时，$F$ 中的每个横腿皆可计为横路端点，且 $k(F)$ 和两非负端的 $D_i$ 均非负。此配对与先展开纵向所有项再在同色半边中配对的结果相同，因为纵向项不影响给定横腿数时各横配对的相对权。特别 $W_i(1)=\langle Y_i^2\rangle_\epsilon$。

下列二次型非负，
$$
   \boxed{\quad
        k(F)^2-D_i(F,F)+
                    2\sum_{\epsilon_j>0}\frac{c_j^2}{\epsilon_j}
                                D_i(Y_j,Y_j)\ \ge0.
        \quad}                                                      \tag{1}
$$

确实，在现有作用上加 $tF-t^2 Z$，其中 $Z=\sum_{\epsilon_j>0} (c_j^2/\epsilon_j)Y_j^2$。总二次项逐点为
$$
    -\epsilon_j X_j^2+2t c_j X_jY_j-t^2 c_j^2Y_j^2/\epsilon_j
           =-\left(\sqrt{\epsilon_j}X_j-
                       t c_jY_j/\sqrt{\epsilon_j}\right)^2
$$
或零。故[任意实场和负半定二次项的协方差界 (1)](../../continuity/real-wick.md#被标记的一条路)在所有实 $t$ 可用。对于 $Y_i,Y_i$，标记的两端直接沿普通边相接，其余配分计入全部二次项。乘回 $\langle e^{tF-t^2 Z}\rangle_\epsilon$ 后，
$$
   \langle Y_i^2 e^{tF-t^2 Z}\rangle_\epsilon
       -\frac{\langle Y_i e^{tF-t^2 Z}\rangle_\epsilon^2}
                   {\langle e^{tF-t^2 Z}\rangle_\epsilon}
                 \le W_i(e^{tF-t^2 Z}).
$$
零阶相等，奇数阶为零，比较二次系数即得 (1)。其中 $Z$ 的每个 $Y_j^2$ 都取两枚普通外腿，故余项系数为二。

## 一枚普通端作中介

取非负 $c$ 及非负普通端 $Y_z$，其中 $z$ 可为位置或权。设 $k(Y_z)>0$，令
$$
      a=\frac{k(Y_h)}{k(Y_z)},\qquad b=\frac{k(S_c)}{k(Y_z)},\qquad
      E_c=2\sum_{\epsilon_j>0} (c_j^2/\epsilon_j)D_i(Y_j,Y_j).
$$
则
$$
 \boxed{\quad
 D_i(Y_h,S_c)
    \le 2aD_i(Y_z,S_c)+2bD_i(Y_h,Y_z)
                    +\sqrt{2aD_i(Y_h,Y_z)E_c}.
     \quad}                                                        \tag{2}
$$
事实上对 $F_1=Y_h-aY_z,\ F_2=S_c-bY_z$，有 $k(F_1)=k(F_2)=0$。(1) 两个自配对分别至多为
$2aD_i(Y_h,Y_z)$、$2bD_i(Y_z,S_c)+E_c$，混合项为 $-D_i(F_1,F_2)$。应用 Cauchy，再用 $2\sqrt{abD_i(Y_h,Y_z)D_i(Y_z,S_c)}\le aD_i(Y_z,S_c)+bD_i(Y_h,Y_z)$ 即得。

## 旋转的接触项

普通横路的端点加入二荷后，$Y_h$ 不能再直接代替一次旋转。这里有精确的补项，
$$
 \boxed{\quad
    \langle S_i S_c\rangle_\epsilon
       =2D_i(Y_h-S_\epsilon,S_c)+4\sum_j c_j D_i(Y_j,Y_j).
     \quad}                                                        \tag{3}
$$
因此 $c\ge0$ 时，可在右侧上盖中舍去 $-S_\epsilon$。

以 $\partial$ 表随全部角一起增加的导数，则对任意多项式 $V$，
$$
  \langle\partial V\rangle_\epsilon=
                 \langle V (Y_h-S_\epsilon)\rangle_\epsilon .
$$
对 $V=Y_i^2 S_c$ 使用，$\partial Y_i^2=S_i$。此外在 $W_i$ 上有
$$
                 W_i(\partial S_c)=W_i(S_c(Y_h-S_\epsilon)).
$$
确实沿直接的横路给出已用时间后，余图上仍是原纵向和二次项带剩余振幅的律。故可对其中的 $S_c$ 用同一旋转，二荷和二次作用都带一份剩余振幅平方。直接路的裸权与角度无关。这也可先按 $-\epsilon X^2$ 绝对收敛展开后应用[实色抽路](../arm/vacuum.md#记号与抽路)。两式相减，因 $\partial S_c=2\sum_j c_j(X_j^2-Y_j^2)$，$X_j^2$ 没有横腿，只有 $-Y_j^2$ 使 $\langle Y_i^2\partial S_c\rangle_\epsilon$ 与 $W_i(\partial S_c)$ 有差。代回即得 (3)。

## 回到原纵场的路

下式使用不带 $\epsilon$ 的[绝对时间](../pruning/field.md#在真实场中预删)。一条普通横路用 $\mu_{uv,h}$，总时间表为 $T$，留下的振幅为 $p$，即 $p_j^2=1-T_j$。令
$$
          \mathcal R_\epsilon(p)=
             \frac{\langle e^{-\sum_j\epsilon_j p_j^2 X_j^2}
                                     \rangle_{p,h}}
                  {\langle e^{-\sum_j\epsilon_j X_j^2}\rangle_h}
$$
为[倾斜的余配分比](../pulse/tilt.md#负纵向平方)，分子指数内 $X_j$ 表单位振幅的实坐标。写 $m_j^p,m_j^{p,\epsilon}$ 为两份余图磁化，均已带读数振幅。对非负普通端 $u,v$ 及位置 $j$，
$$
 \begin{aligned}
     k(Y_v)&=\int\mathcal R_\epsilon\,d\mu_{iv,h},\\
     k(S_j)&=2\int\mathcal R_\epsilon m_j^{p,\epsilon}
                                               \,d\mu_{ij,h},\\
     2D_i(Y_u,Y_v)&=\int T_i\mathcal R_\epsilon\,d\mu_{uv,h},\\
     D_i(Y_u,S_j)&=\int T_i\mathcal R_\epsilon m_j^{p,\epsilon}
                                               \,d\mu_{uj,h}.
 \end{aligned}                                                      \tag{4}
$$
首两行只须保留直接相接的两个横腿。后两行如[两枚同点腿 (3)](../arm/pairing.md#一枚访问点)，在路的 $i$ 处切开一次，$S_j$ 的另一枚纵腿仍在余图。

有 $0\le m_j^{p,\epsilon}\le m_j^p$。给定每点 $|X|$ 后，纵横号各为一套 Ising，纵号的条件磁化连同振幅随所有 $|X|$ 非降。[$|X|$ 的格条件](../amplitude/ward.md#一个逐窗估计)由两套 Ising 配分的乘积给出，乘逐点权 $e^{-\epsilon_j p_j^2 |X_j|^2}$ 只使递增读数的均值下降。故 (4) 上盖时可把余磁化换回 $m_j^p$。若 $\mathcal R_\epsilon$ 再用[实路指数权](../pulse/tilt.md#负纵向平方)上盖，保留一枚 $\mu_{uj,h}$ 与 $m_j^p$ 的接合即是一枚从 $u$ 到实际纵场的路在 $j$ 处切开一次。具体地，
$$
  \int T_i e^{\epsilon\cdot T/2}m_j^p\,d\mu_{uj,h}
          \ \le\ \tfrac12\int T_i T_j e^{\epsilon\cdot T/2}\,d\mu_{uh,h}.
                                                                    \tag{5}
$$
左侧的 $i$ 标记在 $j$ 切点前，右侧放宽到整程且把指数也记在整程上。因 $2B_j(u,h)=\int T_j\,d\mu_{uh,h}$，接合系数为 $1/2$。此处无需把真实配偶改成独立的两枚端点。
