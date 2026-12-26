# 齐次正场的远端横向二荷与同一路两次计时

**原格推导，待复核。** 三维最近邻铁磁 XY，在自由态的磁化率端点 $\beta_\chi$ 假设[非零全格距磁极限 W](../normalization.md)。取齐次正场 $h>0$，按自由盒穷竭。记
$$
 \begin{aligned}
   Y_x&=\sin\theta_x,\quad X_x=\cos\theta_x,\quad
             S_x=2X_xY_x=\sin(2\theta_x),\\
   L(x,y)&=\langle S_x S_y\rangle_h,\qquad
             P(x,y)=\langle S_xY_y\rangle_h,\\
   a_s^2&=\langle z_0\bar z_{s e_1}\rangle_0,\qquad
           b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_0,\qquad
           \Gamma_s=s^3 b_s .
 \end{aligned}
$$
这里 $a_s$ 按轴向单位取，与[盒和单位](scale.md)一致可比。选 $s\ge1$ 使 $m=M(h)\le\epsilon_0 a_s$，其中 $\epsilon_0$ 是[弱磁化平面](../amplitude/layer.md#弱磁化平面的二荷二点不增阶)中的常数。无需正场的幂次上界或全正边界估计。

## 两个远端

对 $l=|x-y|_\infty\ge s$，
$$
 \boxed{\qquad
       0\le L(x,y)\le C b_s^2\,s/l,\qquad
       0\le P(x,y)\le C b_s a_l\sqrt{s/l}.
 \qquad}                                                           \tag{1}
$$
对 $1\le l\le s$ 则取 $s=l$ 的右端。第一项还给 $\sum_{|x|_\infty\ge s} L(0,x)^p\le C_p s^3 b_s^{2p}$ 对任意固定 $p>3$ 成立。

确实两种相关都非负，按[实色路分解](../arm/vacuum.md#记号与抽路)，先接两枚 $Y$ 腿，余图上的一、二枚 $X$ 腿期望均在 $[0,1]$。因此两项均至多 $4 K_h(x,y)$，其中 $K_h(x,y)=\langle Y_xY_y\rangle_h$。因 $2K_h$ 至多撤场点积，对固定 $h$ 的 $S,Y$ 两个自配对均随轴距趋零。正场各方向的轴值相同。又有
$$
  2 L(0,r e_1)=
     \langle z_0^2\bar z_{r e_1}^2\rangle_h-
     \langle z_0^2 z_{r e_1}^2\rangle_h\le C b_r^2,\qquad 1\le r\le s ,
$$
末步用所引弱磁化平面 (1)，短半径可直接取常数。

现用[六面反射范数 (1)](../../continuity/prediction.md#结论)，先说明齐次正场的适用性。其证明中所需的混合性只在对转移谱消去 $E=0$ 原子时使用。此处只考察 $S_0$，对每个坐标反射它都是偶部，上述轴值趋零已经足够。坐标整面、半整面与面对角面反射正性均保留，齐次场分成镜像两份，固定面上各分一半。每个有限点 Fourier 矩均可由补一枚幽灵点后增边、增场取共同自由极限，故极限也平移及立方对称。所用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)的证明只需[整组平移](../../ward/flux/chart.md#整组平移的解析延拓)对有界局部插入的版本。对此版本，转移乘子在坐标和对角方向仍为正收缩的幂，端向量以读数的上确界计费，插值和所得锥常数都与 $h$ 无关。因而无须带场的零场 Wick 型上界。

在距原点 $\lfloor s/2\rfloor$ 的六面用上面的 $L$ 上界，故距原点 $d\ge s$ 的反射平方范数至多 $C b_s^2 s/d$。$s=1$ 时起始面改用一格。对任意 $l\ge 4s$ 在最大坐标的中间取整面，用反射 Cauchy，另一侧若是 $Y$ 则直接用零场的 $C a_l^2$。较小的固定倍率仍在中间取面，使用尺度 $r\asymp l$ 且 $r\le s$ 的自配对上界及轴向转移单调性。固定有界 $l$ 另取常数。得 (1)。

## 一条实色路

在有限盒上给实色路记 $T_x=1-p_x^2$ 为在 $x$ 消耗的绝对时间。$\mu_{hh,h}$ 是两端分别按同一纵场混合的有序横向路，$\mu_{yh,h}$ 则只在一端混合。对互异的 $x,y$，
$$
 \boxed{\qquad
     \int T_x\,d\mu_{yh,h}=P(x,y),\qquad
     \int T_xT_y\,d\mu_{hh,h}\le 2 L(x,y).
 \qquad}                                                           \tag{2}
$$
第一式是[一枚访问点 (3)](../arm/pairing.md#一枚访问点)，其中 $B_x(y,h)=\langle X_xY_xY_y\rangle_h$。为证第二式，在 $\langle X_xY_xX_yY_y\rangle_h$ 中只留两枚 $X$ 腿各接一枚实际场腿的部分。把 $x,y$ 上的两条腿各自接回，即得一条场路，定向为先见所标的 $x$ 接合，再见所标的 $y$ 接合。反过来，切开两个所标接合，靠近两场端的分支接 $X$，中间一段接 $Y$。原来点 $i$ 有 $n_i$ 对时，切开所选的一个接合后顶点配对权之比是 $1/[2(n_i+1)]$。枚举该路在每点的所选接合，即得该点条件平均时间的一半。两点时间给定配对后独立。反向场路计入另一种顺序，刚好再给系数二，故所留部分等于 $\tfrac18\int T_xT_y\,d\mu_{hh,h}$。其余实际配对非负，得 (2)。

取边长 $s$ 的两盒 $A,B$，距离 $l\ge s$，记 $D_A=\sum_{x\in A}T_x$。先固定两盒和场，再取自由穷竭。由 (1)–(2) 得
$$
 \begin{aligned}
    \limsup_\Lambda \int D_A\,d\mu_{yh,h}^\Lambda
                       &\le C\Gamma_s a_l\sqrt{s/l}
                         &&(y\in B),\\
    \limsup_\Lambda \int D_A D_B\,d\mu_{hh,h}^\Lambda
                       &\le C\Gamma_s^2 s/l .
 \end{aligned}                                                     \tag{3}
$$
特别地对任意固定 $c>0$，在 $A,B$ 各占至少 $c\Gamma_s$ 时间的同一条场路，未归一质量随 $l/s\to\infty$ 趋零。若 $m\asymp a_s$，首式除以单端路总质量 $m$ 后在 $\Gamma_s$ 单位下也趋零。

## 平方和

设 $hms^3\to0$。若还可得行和界 $\sum_x L(0,x)\le C b_s^2/(hm)$，则
$$
                  \sum_{|x|_\infty\ge s} L(0,x)^2
                                   =o(b_s^4/(hm)).                 \tag{4}
$$
确实在 $s\le |x|_\infty\le D s$ 用 (1) 的平方求和，上界为 $C D s^3 b_s^4$。更远处只用 (1) 压一个因子再取行和。先送 $hms^3\to0$ 再送 $D\to\infty$ 即可。仅凭 (1) 还不能得到所用行和界。
