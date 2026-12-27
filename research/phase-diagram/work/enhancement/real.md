# 真实活动平面的升温与被动减键

研究推导，待复核。取三维最近邻四分量，作用为
$$
         \sum_{ij}(\gamma P_i\cdot P_j+K Q_i\cdot Q_j)
                         +h\sum_i X_i,\qquad P=(X,Y),\quad Q=(Z,W).
$$
以 $M(\gamma,K,h)$ 表示 $X$ 轴体压强右导数，$h=0$ 时也如此。取 $\beta>0$ 且 $0<q_*<\beta$。以下假设
$$
                           M(\beta,\beta-q_*,0)=0 .                  \tag{A}
$$
这是假设在削弱另一块后仍无平面有序，强于原模型 $m_*(\beta)=0$。[冻结版](shelf.md)说明在 (A) 下抽取原半径后再增加活动角键的小场界。这里的升温同时改变原抽表律。

## 结论

对任意固定 $0\le q<q_*$ 有常数 $c,\rho>0$，对充分小的 $h,b>0$，
$$
 \boxed{\begin{aligned}
 M\left(\beta+c\frac{\log\log(1/h)}{\log(1/h)},\beta-q,h\right)
                                          &\le h^\rho,\\
 m_*(\beta+b)\le M(\beta+b,\beta-q,0)
                        &\le\exp\left[-c b^{-1}\log(1/b)\right].
 \end{aligned}}                                                     \tag{1}
$$
特别是原各向同性射线上，若在一列右邻温度有一个磁化下界，慢于 (1) 中任意给定 $c>0$ 的上盖，则一切实际被动减键已经有序。证明并没有建立这样的下界。

下文另得固定范围的任意非负活动平面中性角作用的小场版，此时 $\log\log(1/h)/\log(1/h)$ 需再取固定正幂。无需假设 $\beta\in\mathcal D_4$。

## 一条真边只损失一次截断次数

先取有界度有限图、正紧区间的非齐次两块键，单点 $h_i X_i+u_iX_i^2$ 非负有界。$F$ 是[局部中性读数](word.md#结论)的一份活动测试，例如 $X_x$。假设 $F$ 的绝对值至多一，径向因子为非降的逐点乘积，在 $i$ 的因子为有界非负整数次幂 $r_i^m$。记
$$
              d_i=\operatorname{Cov}(F,a_i),\qquad
              A_e=\operatorname{Cov}(F,P_i\cdot P_j)
                     \quad(e=ij),\qquad a_i=|P_i|^2 .
$$
对每个整数 $n\ge2$，
$$
   \boxed{\qquad c d_i\le A_e
                 \le C n d_i+C\exp[-n\log n+C n] .\qquad}         \tag{2}
$$

下界沿用[被动边比较 (2)](passive.md#不动活动平面的上尾比较)，现在用主动边。给定 $a$ 后另有一项非负的角条件协方差。$H_e=\langle P_i\cdot P_j\rangle_a$ 满足 $\partial_{a_i}H_e\ge c a_j$，由单边下界及角 Ginibre 即可。故 $\operatorname{Cov}(F,H_e)\ge c d_i$。

上界给定 $a_i=z$，余下作完整积分，记 $E_z$ 为该条件期望，$f(z)=E_z F$。先取 $F$ 的径向因子为非降光滑函数，随后用逼近。由[双副本](../anisotropy/replica.md#允许的读数)，
$$
      f'(z)\ge \frac{\gamma_e}{2z} D(z),\qquad
          D(z)=\operatorname{Cov}_{z}(F,P_i\cdot P_j)\ge0 .
$$
事实上所有其它活动键、场、势和显式非降因子的导数都给非负项，被动块键因子的导数为负而其条件协方差非正。给定 $z$ 在副本中只将该点的半径先验换成点质量。记 $Z(z)$ 为给定 $z$ 的配分，$Z_-$ 为去掉该点星边及单点势、场后的配分。该点度有界，$Z(z)/Z_-$ 在固定正紧区间。

先令 $F$ 在 $i$ 的显式因子为 $z^{m/2}$，$m$ 为有固定上界的非负整数。将 $D(z) Z(z)^2/Z_-^2$ 的触点作用按 Taylor 次数展开。[双副本逐项正性](../anisotropy/replica.md#逐点展开)给出非负系数，$z$ 的依赖仅为
$$
                   z^{k/2}(1-z)^{l/2}\qquad(k,l\ge0).
$$
次数不超过 $n$ 的项有 $k+l\le 2n+1+m$。更高次数的总余项由局部作用的固定上界至多为 $C\exp[-n\log n+C n]$，这里可在原来的两份积分中整体估尾。每一低次项对 $dz$ 积分时多乘 $1-z$ 只损失 $(k+l+4)/(l+2)\le C n$ 倍。因 $z$ 的边缘密度与一可比，故
$$
          E D(z)\le C n\int_0^1 z(1-z) f'(z)\,dz
                                +C\exp[-n\log n+C n] .
$$
积分至多 $C d_i$。对非降 $f$ 作阈值分解，用 $z$ 的密度上下界即可。条件均值间的协方差 $\operatorname{Cov}(f(z),E_z[P_i\cdot P_j])$ 亦至多为 $C d_i$，因第二个读数模至多一。证得 (2)。上界只用于上述幂因子，常数可读幂次上界；若 $F$ 不接触该点则 $m=0$。

## 从有限周期回到体量

写 $K_j=\beta-q_j$，其中 $q_0=q<q_1<q_2<q_*$ 固定。对充分小的 $h$，令 $L=\log(1/h)$、$b_0=c_0\log L/L$，$c_0$ 足够小。在偶周期 $\Lambda$ 上写 $M_\Lambda$ 为正场均值。由 (2) 和[被动边下界](passive.md#不动活动平面的上尾比较)，
$$
     \partial_\gamma M_\Lambda
                   \le C n(-\partial_K M_\Lambda)
                                 + C|\Lambda|\exp[-n\log n+C n] .
$$
这里保留给定半径后的角场，表律使用同一真场，格条件和单点条件密度界不变。取边长最接近 $h^{-4}$ 的偶周期和 $n=\lceil40 L/\log L\rceil$，同时降低 $\gamma,K$，后者的速度至少为前者的 $C n$ 倍，得到
$$
     M_\Lambda(\beta+b_0,K_0,2h)
                         \le M_\Lambda(\beta-b_0,K_1,2h)+h^{10}.     \tag{3}
$$
按正场的有限体积协方差，两块的这两个单调方向均可由压强割线传给 $M$。

设 (1) 第一行失败，即左边在 $b_0$ 处大于 $h^\rho$。体压强在 $[h,2h]$ 的割线斜率至少为 $h^\rho$。周期压强的每点误差至多 $C h^4$，由大盒分割及边界键计数，常数统一于这里的各参数。由割线及凸性，(3) 左端至少为 $h^\rho-C h^3$。右端在 $\beta-b_0,K_1$ 改用 $[2h,3h]$ 的割线上估，再换回体量，得到该处体压强割线斜率至少为 $h^\rho/2$。所以对固定这个 $h$ 及其后所有充分大周期 $\Lambda'$，有
$$
       M_{\Lambda'}(\gamma,K_1,3h)\ge h^\rho/3
                       \qquad(\beta-b_0\le\gamma\le\beta).          \tag{4}
$$
这里 $\rho$ 将取小于一的固定数。只在一次中间体积截断 Taylor 次数，(4) 可以继续送周期趋于无穷。

## 两张真实表

在 $\Lambda'$ 上记 $\lambda^v_{\gamma,K}$ 为齐场 $v$ 的真实半径平方律。对 $K=K_2$ 固定，场 $0,3h$ 的表可作逐点有序耦合 $a^0\le a^1$，因为条件角场的配分比递增。耦合可按平移作平均。记 $r^l_i=\sqrt{a^l_i}$，$g_i$ 为给定高表后在同一高场下的 $X_i$ 均值。由 (4) 和[正矩转负矩 (1)](negative.md#结论)，有 $0<d<1$ 一致于此处 $\gamma$，使
$$
                  E g_i^{-d}\le 3 h^{-\rho},\qquad
                  E g_i\ge h^\rho/3 .                              \tag{5}
$$
说明在真实高场表上的用法。所引证明允许表的活动角配分含非负有界的 $X$ 场。单坐标密度界及格条件相同，活动配分对数在两处的混合导数乘配分平方后仍为非负幂级数，关于 $\sqrt{a_i}$ 的偶性用该点平移 $\pi$，同时改变形式变量 $\sqrt{a_i}$ 的符号。比较 $K_1$ 和 $K_2$ 时这个场不动，剩余的被动协方差界不改。因此可以在 $K_1$ 的真实高场表上以 $g_i^d\ge g_i$ 作下界，得到 (5)。

令 $\mathbb E$ 再包括 $\gamma$ 在 $[\beta-b_0,\beta]$ 上的均匀平均。设 $C^l_{ij}$ 为各自表、场的条件角差余弦均值。对一条最近邻键，
$$
 \begin{aligned}
     \Delta_{ij}
           &=r_i^1 r_j^1 C^1_{ij}-r_i^0 r_j^0 C^0_{ij}\ge0,\\
     \mathbb E\Delta_{ij}
           &\le C h/b_0,\qquad
       \mathbb E(r_i^1-r_i^0)\le C\sqrt{h/b_0} .                   \tag{6}
 \end{aligned}
$$
第一项来自两场每点增压对 $\gamma$ 的导数及增压至多 $3h$。第二项用 (2) 下界对 $F=X_x$ 求和并沿场积分，得到 $\mathbb E(a_i^1-a_i^0)\le C\mathbb E\Delta_{ij}$。

对任一路 $x\to y$ 用[两场比较 (5)](../thermal/segment.md#对一段的两端)，以 $U_i=C^0_{xi}/C^1_{xi}$ 沿路相加，得
$$
  g_x g_y\le r_x^0 r_y^0 C^0_{xy}
                +(r_x^1-r_x^0)+(r_y^1-r_y^0)
                 +2\sum_{ij\in\mathcal P}\sqrt{\Delta_{ij}/(g_i g_j)} .
$$
确实无场目标先带 $r^1$ 的两个因子，再换成 $r^0$ 付中间两项。步项用 $r_i^1 r_j^1 (C^1_{ij}-C^0_{ij})\le\Delta_{ij}$。无场第一项在给定 $\gamma$ 后平均，按两块单调性不超过 $\beta,\beta-q_*$ 处的真实无场二点。由 (A) 可用[无场平均 (5)](shelf.md#无场的空间平均)。

令 $x=0$，$y$ 在 $Q_N$ 均匀，$N=\lceil h^{-d/32}\rceil$，取固定坐标次序的路径。用 (5) 并按[有场路径](shelf.md#有场的路径比较)在 $g_i<h^{1/8}$ 处舍弃坏路。左边用高表格条件，送 $\Lambda'$ 趋于无穷后得
$$
               h^{2\rho}/9
                 \le C/N+C\sqrt{h/b_0}
                         +C N h^{d/8-\rho}+C N h^{3/8}/\sqrt{b_0}.
$$
$\rho=d/128$ 即矛盾。这就证明 (1) 第一行。第二行取 $h=\exp[-\epsilon b^{-1}\log(1/b)]$，$\epsilon$ 充分小，再用 $\gamma,K,h$ 的单调方向和原模型压强导数与 $m_*$ 的等式。

## 任意固定的有限程中性增项

仍假设 (A)，$0\le q<q_*$ 固定。取一份固定的活动读数
$$
          U=\left(\prod_{i\in D}r_i^{m_i}\right)\cos(p\cdot\theta),
      \qquad \operatorname{supp}p\subseteq D,\qquad\sum_i p_i=0
$$
及其全部格点平移，$D$ 是固定有限点集，$m_i$ 是非负整数。加到真实 $\beta,\beta-q$ 作用中，每份系数 $t\ge0$，记有场压强右导数为 $M^U(t,h)$。可以同时取固定有限种这样的平移族再加非负有界的固定倍数。存在固定 $A\ge1$、$c,\rho>0$，使
$$
          M^U\left(c[\log(1/h)]^{-A},h\right)\le h^\rho,
          \qquad M^U(t,0)\le \exp(-c t^{-1/A})
                                                                    \tag{7}
$$
对充分小的 $h,t$ 成立。若希望各项为自旋的连续函数，可要求 $m_i>0$ 当 $p_i\ne0$，最近邻以外的普通平面增键当然允许。

实际在 $0\le t\le1$ 时，[局部中性词 (1)](word.md#结论)的证明仍成立。只要原有真边的强度保持正下界，新增项无需下界。固定当前被测 $U$，先将 $D$ 放进固定的最近邻连通盒。该证明在局部截断时另把与盒相交的所有新增项放入 $S$，这些项的数量和幂次有界，半径积分费用仍至多为次数的固定幂。在角与号的处理中原项全部保留，只用原来的最近邻树去支付被测 $U$。因此按该页最后一节，对任意次数截断 $n\ge2$ 有
$$
     \partial_t M^U_\Lambda
                \le C n^A (-\partial_K M^U_\Lambda)
                         + C |\Lambda|e^{-n\log n+C n}.
$$
这里 $K$ 初值为 $\beta-q$。给定表后的主动配分有非负系数的角作用，每项前因子为非降逐点乘积，故被动边比较仍适用。在 (3) 的中间周期上计费，将 $t$ 降到零，代价为 $K$ 降低固定小量。用同一组压强割线传回体量，应用已经证明的 (1) 第一行即可得到 (7)，指数 $\rho$ 可略减。这个论证不适用于单轴易轴，它的非恒定角项有总荷二。
