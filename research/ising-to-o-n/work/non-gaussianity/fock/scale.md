# 在磁增长较快的尺度以后再取一次旋转流

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的[周期热力学极限](../../continuity/sphere.md)。记
$$
  z_i=s_i^1+\mathrm i s_i^2,\qquad G(i,j)=\langle z_i\bar z_j\rangle,\qquad
  b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\qquad
  X_r=\sum_{j\in Q_r}G(0,j),\qquad
  p=\limsup_r\log_r(r^3b_r),\qquad x=\limsup_r\log_r X_r .
$$
不用 W。若 $p=9/8$，则
$$
   \boxed{\qquad
          x<\frac{21}{16},\qquad
          \liminf_r\log_r X_r\le\frac{59-\sqrt{409}}{32}.
          \qquad}                                                   \tag{1}
$$
第一项也给出一个严格幂的二荷时间判据。若 $x\ge21/16$，用[已得下界](../returnpath/midpoint.md#二荷时间)即有 $p>9/8$。本页没有排除 $x=p=9/8$。

用[可见旋转流](current.md)及[热项的取样](border.md#在同一角图合并荷数)，保留可见实轴的指定配对。这里不要求两圈平方和估计，亦不作振幅格条件比较。对第一个结论，要利用磁增长较快的一列尺度 $D$ 对它以后各级高荷的约束，旋转流的窗放在更大的尺度 $R$。

## 选择磁窗

以下取
$$
  \lambda=\frac{15}{8},\qquad
  a_r=X_r/r^3,\qquad B_r=\max_{l\le r}(l/r)^3b_l,\qquad
  \theta_r=B_r/a_r,\qquad w_0=(3-x)/\lambda .
$$
由[截短的起点](../newton/cap.md)知 $w_0\ge3/4$。反设 $w_0\le9/10$。取二进 $D\to\infty$，$a_D=D^{-\lambda w_0+o(1)}$。用[逐边逐处 (2)](../returnpath/pair.md#两个尺度的比较)的记号，在 $D$ 的任意固定多项式范围内有
$$
       B_r\lesssim_* r^{-\lambda},\qquad
       a_r\lesssim(l/r)a_l,\qquad
       \theta_r\lesssim_*\theta_l\lesssim_*1
                                  \qquad (1\le l\le r).
$$
星号允许任给小幂 $D^\epsilon$。取
$$
              t_0=\frac{27-19w_0}{5}.
$$
令 $R$ 是不小于 $D^{t_0}$ 且 $g_R=G(0,Re_1)\ge c a_R$ 的首个二进尺度，$c>0$ 充分小。沿子列写
$$
     R=D^{t+o(1)},\qquad a_R=D^{-\lambda v+o(1)} .
$$
则
$$
          t_0\le t\le10,\qquad
          v\ge w_0 t_0+\frac32(t-t_0).                              \tag{2}
$$
确实在尚未取到的二进尺度 $r$ 有 $X_{2r}\le(1+C c)X_r$，由轴值上界。选 $c$ 使 $\log_2(1+C c)\le 3-3\lambda/2$。起始盒和至多 $D^{(3-\lambda w_0)t_0+o(1)}$，与 $X_r\gtrsim r$ 比较得所述上界，并由同一增长估计得 (2)。取到的 $g_R\asymp a_R$ 足以使用远窗，未要求 $\log_R X_R$ 取任一极值。

## 取样和三条直线

取[两枚远窗和光滑截断](border.md#选一列磁盒)。其中 $w$ 是以 $Re_1$ 为中心、半径 $c_0R$ 内的概率窗除以 $\sqrt{a_R}$。给出 $q_i=|z_i|^2$，帽表示条件圆周图，$K^X_{ij}=\mathbb E[s_i^3s_j^3\mid q]$。在 $i\in Q_{R/4}$，$r\le |i-j|_\infty<2r$ 的一档取底测度
$$
           d\Pi=(R^3 r^3)^{-1} K^X_{ij}\,d\mathbb P(q)
$$
并包含位置计数。将两点及其邻点的 $q$ 提到一为 $q'$。本页第二个下标**不取反号**，写
$$
 T_{ab,n}=\widehat{z_i^a z_j^b\,
          z_w^{(-a-b)_+}\bar z_w^{(a+b)_+}|z_w|^{2n}}_{q'},
        \qquad a,b\in\mathbb Z,\quad n\ge0 .
$$
负幂表示共轭正幂。由[旋转流正底 (4)](border.md#需要消去的和)，取样权 $W=T_{2,-2,0}T_{10,0}T_{01,0}$ 在某个二进档 $8\le r\le R^{12}$ 有
$$
    -\log_{D^\lambda}\int W\,d\Pi\le
       \begin{cases}
          (t+5s)/\lambda+o(1),& s\le t,\\
          (3t+3s)/\lambda+o(1),&s\ge t ,
       \end{cases}
       \qquad r=D^{s+o(1)} .                                       \tag{3}
$$
说明所需的两个界。近点项以 $\mathbb E L_i^2\lesssim_* (a_R R^{-\lambda})^{1/3}$ 控制，$L_i=\widehat{z_i\bar z_w}$，乘 $R$ 趋零，因为 $a_R\lesssim_* R^{-45/32}$。远尾 $r>R^{12}$ 直接用 $L_i,L_j\lesssim R$ 及[含可见轴的三荷 (4)](current.md#热项的一份三荷)，三荷由[逐处费用](../returnpath/slow.md#逐处只用二荷的分离代价)至多 $C_*r^{-3\lambda}$，总和趋零。这里尾项的小幂允许取成 $r^\epsilon$。固定尺度时取足够大偶周期图，热力学上极限、固定点升半径及无穷远截断如所引稿。没有先在整个大周期上要求幂界。

按 $W/\int W\,d\Pi$ 取样，令 $Z$ 为该密度以 $D^\lambda$ 为底的对数极限，$x_{ab}$ 为 $-\log_{D^\lambda}T_{ab,n}$ 各固定 $n$ 的极限的下确界。和[取样证明](border.md#在同一角图合并荷数)相同，可以同时使 $Z+x_{ab}$ 不低于任一对每个固定 $n$ 都成立的平均衰减幂。还可对纯表 $n=0$ 单用它自己的价格。用 $x^0_{ab}$ 表纯表指数。对任意两表 $U,V$ 有
$$
               2x_U+2x_V\ge x_{U+V}+x_{U-V}.
$$
这一步先固定两份中性窗对数，右侧允许更多中性窗对。$x_{00}=0$ 由条件高矩和取样的多项式代价得到。各指数有限，因两格点单荷具有有限指数，可从原点逐格用上式。以下用 $\bar x_{ab}=(x_{ab}+x_{ba})/2$，置
$$
    H=x^0_{2,-2},\quad u=(x^0_{10}+x^0_{01})/2,\quad
    Y=\bar x_{2,-1},\quad P=\bar x_{2,1},\quad B=\bar x_{3,-2},\quad
    E=\bar x_{2,0},\quad F=x_{2,2}.
$$
则 (3) 的左侧极限为 $Z+H+2u$。除[保留纯三荷 (8)](border.md#在同一角图合并荷数)以外，有
$$
   \begin{aligned}
       H+2u&\ge \tfrac14Y+\tfrac18P+\tfrac58 B,\\
       H+2u&\ge \tfrac12 x_{2,-2}+\tfrac1{10}F+\tfrac25 B .
   \end{aligned}                                                     \tag{4}
$$
确实以 $C=x_{2,-2}\le H$，对相邻荷作和差，再交换两点平均，给出
$$
  2C+2u\ge Y+B,\quad
  2Y+2u\ge C+E,\quad
  2E+2u\ge Y+P,\quad
  2P+2u\ge E+F.
$$
分别以 $(5/8,1/4,1/8,0)$ 与 $(2/5,3/10,1/5,1/10)$ 合并即得。

在 $s<t$ 时写
$$
             a_r=D^{-\lambda m+o(1)},\quad
             \theta_r=D^{-\lambda h+o(1)},\quad
             e=s-h .
$$
这里 $h\ge0$ 且 $m\ge e$。价格表为
$$
 \begin{array}{c|c}
    \text{指数}&\text{加上 }Z\text{ 后的下界}\\ \hline
     Y&3h+2m+v/2\\
     P&3h+m+3v/2\\
     B&5h+3m+v/2\\
     x_{2,-2}&4h+3m\\
     F&4h+m+2v\\
     (x^0_{3,-1}+x^0_{-1,3})/2&2s+t
 \end{array}                                                        \tag{5}
$$
前五项由[逐边逐处 (1)](../returnpath/pair.md#结论)。可见腿必须彼此配对，格点间每对付 $a_r$，格点去窗付 $\sqrt{a_R}$，中性窗对付任给小幂，两点分别再付与角荷数相等次的 $\theta_r$。取内部对数最大即可。最后一项是[纯表的钉点估计 (9)](border.md#圈两种三腿和四腿的幂次)，只用同号的两根去窗腿。

把 (5) 代入所引 (8) 及本页 (4) 两式。用 $m\ge e$ 化简，得到 $Z+H+2u$ 的三条下界
$$
 \begin{aligned}
   A_1 &= \tfrac72 s-\tfrac{13}{12}e+(v+t)/3,\\
   A_2 &= \tfrac{17}4s-\tfrac74e+5v/8,\\
   A_3 &= \tfrac{22}5s-\tfrac85e+2v/5 .
 \end{aligned}                                                       \tag{6}
$$

## 用早先的磁增长

令 $s_0=(15w_0-8)/7$，则 $0<s_0<1$。由 $a_r\gtrsim (D/r)a_D$ 在 $r\le D$ 时成立，以及 $\theta_r\lesssim_*\theta_D$ 在 $r\ge D$ 时成立，得到
$$
     h\ge
        \begin{cases}
            (7/15)(s-s_0)_+,&0\le s\le1,\\
            1-w_0,&s\ge1 .
        \end{cases}                                                  \tag{7}
$$
若 $s=1$，依 $r\le D$ 或 $r\ge D$ 任选相应一项即可。

* 当 $s\le1$，$A_1-(t+5s)/\lambda=-s/4+13h/12+v/3-t/5$。代入 (7)，关于 $s$ 的最小值在 $s_0$，故由 (2) 下界为
  $$
           -s_0/4+t_0(w_0/3-1/5).
  $$
* 当 $1\le s<t$，用 $4A_2/9+5A_3/9$。减去 $(t+5s)/\lambda$ 恰为 $5h/3+v/2-8t/15$，故下界为
  $$
            5(1-w_0)/3+t_0(w_0/2-8/15).
  $$

两项都是 $w_0$ 的凹二次式。在 $3/4,9/10$ 两端逐项代入，第一项均至少 $11/7000$，第二项均至少 $1/600$。故 (3) 不能发生在 $s<t$。

## 磁窗与第二点相遇

在 $s\ge t$ 时只用 (4) 第二式。先按 $r=R$ 计格点间及去窗边，不计分离，分别给 $v,v/2$。第一点 $i$ 固定远离窗，在该处使用半径 $c_1R$，若 $r$ 略小于 $R$ 则用 $c_1\min(r,R)$，其中 $c_1>0$ 为小常数。由 (7) 的第二个理由，每根额外腿可再给
$$
                        h_i=\max\{t-v,1-w_0\}.
$$
在 $j$ 处，角荷数为二时每根额外腿给 $h_j=(t-v)_+$，角荷数为三时全舍去。二荷的费用用[最近窗点的二进分档](border.md#磁窗可以碰到第二点)。具体地，若距 $j$ 最近的窗标签距离为 $l$，$l\le R$，则
$$
       (l/R)^3 a_l\theta_l^2\lesssim_* a_R D^{-2\lambda h_j}.
$$
$h_j=0$ 时用 $X_l\le X_R$，否则以 $B_l^2/a_l$ 上控 $a_l\theta_l^2$，由 $a_l\gtrsim(R/l)a_R$ 及 $2\lambda-1<3$ 得到。该标签不与 $j$ 配对时，一样可付此价格，先对其搭档求和即可。最近距离及分离半径取整下截一，若 $r<R$ 则再截到 $r$，在 $s=t$ 只损任给小幂。

当 $s>t$，$j$ 的每一条边都长达 $r$ 量级，含可见实轴至少三条。每条由 $a_r\lesssim (R/r)a_R$ 额外给 $(s-t)/\lambda$。取 (4) 第二式的配重，平均在 $i$ 处有 $11/5$ 根额外腿，在 $j$ 处仍计费的有 $8/5$ 根。因此
$$
            Z+H+2u\ge \frac{16}5v+\frac{11}5 h_i+\frac85 h_j
                                    +3(s-t)/\lambda .               \tag{8}
$$
前三项严格超过 $16t/5$。$v<t$ 时由 $19/5>16/5$，$v\ge t$ 时由 $h_i>0$。这也违背 (3)，证明 (1) 第一项。

## 磁下指数

置 $y=\limsup_r(-\log_r a_r)/\lambda$，则 $y\ge3/4$。若 $y<(37+\sqrt{409})/60$，改用[衰减最快的磁窗 (3)](border.md#选一列磁盒)，取 $D=R,\ t=1,\ v=y$。于是 $e\le m\le ys$ 在 $s<1$ 成立，(8) 在 $s\ge1$ 用 $h_i=h_j=1-y$ 仍足够。以下以 $ys$ 代替 (6) 的 $e$。

* $0\le s\le1/2$，$A_1-(1+5s)/\lambda$ 在两端分别为 $y/3-1/5$ 和 $13/60-5y/24$，均正。
* $1/2\le s<1$，$A_2,A_3$ 在 $s_*=3y/(2+2y)$ 相交。$A_2$ 在 $1/2$ 减去目标为 $31/120-y/4>0$。交点减去目标为
  $$
                -\frac{30y^2-37y+8}{15(1+y)}>0.
  $$
  $A_3$ 减去目标在交点以后递增。

这就排除了所设 $y$，得 (1) 第二项。两次选窗可以不同，结论没有假设普通磁增长指数存在。
