# 用相反平移同时拼接任意多条槽路

**研究推导，待复核。** 有限铁磁球面图，固定整数 $N\ge2$，零外场，非负窗 $f$。用[多桥中心标记](score.md)的 $X=\sqrt2s^1$，$\langle X_f^2\rangle=1$，$m_j=\langle X_f^{2j}\rangle/(2j-1)!!$，$d=1-m_2$。按 $f\to f$ 普通桥的概率 $\Pi_1$ 读完，记 $q$ 为扣除实际时间后的剩余平方半径，$Y$ 为余图上仍用原窗的 $X_f$，$V(q)=\langle Y^2\rangle_q$。以下常数可取绝对常数。

## 平方差

记 $L=\log(e/d)$，则
$$
       \boxed{\qquad
         \int (V(q)-1)^2\,d\Pi_1
                   \le C d L .
       \qquad}                                                       \tag{1}
$$
因而对每个 $\epsilon>0$ 右端可取 $C_\epsilon d^{1-\epsilon}$。若 $d=0$，取零。对有限图的非零有界磁窗，$d$ 实际严格正，由[负根乘积](../traceaxis/tilt.md#与普通源相同的交错)可知 $d=0$ 将给出标准高斯配分。

与[任意弱腿的定量比较](../unmarked/extra/weak.md)相比，本页先只处理同窗，因而磁矩误差由 $\sqrt d$ 改为 $d$。另一处改进是在同一双线性型中直接检验**两个反向平移**。这里保留所有阶的交替路，避免了该文反向配方时的平方根损失。

## 磁量与目标比较

对整数 $r\ge0$，令 $\Pi_r$ 为同一图开 $r$ 条同窗桥的测度，仍只除一次真空配分，$q$ 为全部扣完的半径平方。记
$$
 \begin{aligned}
   M_q(t,\delta)&=\langle\exp(tY+\delta Y^2/2)\rangle_q,\qquad
   J_r(t,\delta)=\int M_q(t,\delta)\,d\Pi_r,\\
   v&=(1-\delta)^{-1},\qquad b=vt,\qquad
   Z(t,\delta)=\sqrt v\,e^{v t^2/2}.
 \end{aligned}
$$
当 $r=0$ 时 $J_0$ 是原图的磁配分比。给定 $r$ 条桥后再加 $j$ 条，其质量用余图磁矩读，故
$$
      \int\langle Y^{2j}\rangle_q\,d\Pi_r=(2j-1)!!m_{r+j}.
$$
用[多桥比值 (1)](score.md#有限图不等式)或抽根重复概率，有 $0\le1-m_l\le\binom l2 d$。将指数级数的高斯矩作比较，在 $|t|\le2$，$0\le\delta\le1/4$ 上，
$$
           0\le Z(t,\delta)-J_r(t,\delta)\le C(1+r)^2 d .            \tag{2}
$$
常数只需在高斯级数里多付次数平方。对任意固定阶的 $t$ 微分也有相同绝对误差界，常数可随微分阶数变。

取固定 $\delta=1/32$ 或 $1/16$。令 $t=h=c/\sqrt L$，下文证明，
$$
 \boxed{\quad
    \int\left(
       \sqrt{e^{-bh}M_q(t+h,\delta)}
            -\sqrt{e^{bh}M_q(t-h,\delta)}
          \right)^2 d\Pi_1 \le C t^2 d .
      \quad}                                                        \tag{3}
$$
其中 $c>0$ 为充分小的绝对常数。以下先解释槽路上的交叉项，最后从 (3) 读出 (1)。

## 同一份槽路泛函

使用[一根单色长边的槽路拼接 (3)–(9)](../unmarked/extra/join.md#半径正则化和一根单色长边)，在正则化图上加 $\delta X_f^2/2+tX_f$。为明确所用结论，这里重述记号。每个点用 $m$ 个槽，全体为 $I$，$m$ 先在固定图上趋于无穷。令
$$
 C=(mI_{\rm site}-J/2)^{-1},\quad u=Cf,\quad
 d_0=1-\delta f^\top C f,\quad \eta=\delta/d_0,\quad
 V=C+\eta uu^\top ,
$$
其中 $J$ 是原来的耦合矩阵。矩阵 $V$ 在本节与余图方差 $V(q)$ 分开。用 $e$ 表第一轴。向量高斯核是 $C\otimes I_N+\eta uu^\top\otimes ee^\top$，高斯协方差是核的一半，平移是 $t(Vf)e/\sqrt2$，外部指数 $E(t)=t^2 f^\top V f/2$。对剩余槽集 $T\subset I$，$H_T(t)$ 为所引文的高斯平方范数乘积期望，$H=H_I(t)$。

对整图在当前 $t,\delta$ 只选一次该文的自适应泛函 $\lambda$ 和逐槽交换不变的双线性收缩 $B$。记
$$
       P_T(h)=\lambda(\mathcal W p_T(t+h)),\qquad
       \mathbb E_\lambda\|P_T(h)\|^2=H_T(t+h)\quad(h\text{ 实}).
$$
等距性对每一个平移成立，所选 $\lambda,B$ **不随 $h$ 改变**。$P_T(h)$ 是 $T$ 上两两匹配的张量和，未配槽的向量是原来的未配向量加 $h(Vf)_i e/\sqrt2$，配对张量不变，见[两份张量匹配](../../dimer-hit/color-wick.md#两份张量匹配)。

一条有向互异槽路 $\sigma$ 至少用一个槽，端因子为 $(Vf)_i$，每条边分辨成基础边 $C_{ij}$ 或拼接边 $\eta u_i u_j$，乘积记为 $w(\sigma)$。分辨边后按上述匹配规则读两份交替张量 $L_\sigma,R_\sigma$，已除去相应的标量因子，端点使用 $e$。两者范数均至多一。每条拼接边对应的归一张量都是 $z\, e\otimes e$，其中 $|2z-1|\le1$，全路同一个 $z$。写 $\epsilon_\sigma=(-1)^{|\sigma|}$，$|\sigma|$ 为槽数，令
$$
 B_\sigma(A,D)=
        \epsilon_\sigma B(L_\sigma\otimes A,R_\sigma\otimes D),\qquad
 D_\sigma=\|P_{I\setminus\sigma}(0)\|^2-
  \operatorname{Re}B_\sigma(P_{I\setminus\sigma}(0),P_{I\setminus\sigma}(0)).
$$
各张量放回原来槽序，$B_\sigma$ 在剩余槽上仍可逐槽交换，$D_\sigma\ge0$。取 $c_m$ 为[槽积分 (4)](../unmarked/extra/join.md#槽路的物理读法)的磁源无关常数除以未改原图配分，置 $a_m=c_m e^{E(t)}$，则 $a_m H\to J_0$。按路中拼接边数 $j$ 分组，定义
$$
    U_{j,m}=a_m\mathbb E_\lambda
        \sum_{\sigma:\,j\text{ 枚拼接边}}w(\sigma)D_\sigma .
$$
由[一条槽路的饱和](../unmarked/extra/join.md#一条槽路的饱和)的有限图等式和 (2)，
$$
 \lim_{m\to\infty}\sum_j U_{j,m}
     =J_0\left(\frac{\partial_t\log J_0}{t}-\partial_t^2\log J_0\right)
                  \le C t^2 d .                                    \tag{4}
$$
确实左边是整条第一色路的质量减去第一色方差，乘回磁配分。$\partial_t\log J_0-vt$ 是奇函数，三阶导数 $O(d)$，一次项在括号内相消。

还有统一的指数尾。写
$$
    A_{j,m}=a_m
        \sum_{\sigma:\,j\text{ 枚拼接边}}w(\sigma)H_{I\setminus\sigma}(t),
      \qquad 0\le U_{j,m}\le2 A_{j,m}.
$$
在 $\delta\le 1/8$ 时，
$$
     A_{j,m}\longrightarrow\delta^j J_{j+1}(t,\delta),\qquad
           \limsup_{m\to\infty}\sum_{j\ge0}2^j A_{j,m}\le C .          \tag{5}
$$
第一式将拼接边全部切开，每段端因子改用 $u$，全路另乘 $d_0^{-2}\eta^j$，然后用所引槽积分。第二式在每项将 $\delta$ 换成 $2\delta$，$\eta$ 至少翻倍，$Vf$、高斯核的逐项系数、平移和 $H_T(t)$ 都不减。$a_m$ 也不减，因为高斯行列式因子中随 $\delta$ 变化的部分恰为 $d_0^{-1/2}$，$E(t)$ 不减。该比较后的总和按整条路的质量趋于 $\partial_t J_0(t,2\delta)/t$，由 (2) 的高斯矩支配一致有界。这里无槽的直项在固定图送 $m\to\infty$ 后为零。

## 两份反向平移的交替路

现在 $\gamma$ 只走基础边，两端改用 $u$，其权记为 $w^0(\gamma)$。记 $T=I\setminus\gamma$，定义
$$
       K_m(h)= a_m\mathbb E_\lambda\sum_\gamma w^0(\gamma)
                    \operatorname{Re}B_\gamma(P_T(h),P_T(-h)).
$$
由收缩性和等距性，
$$
 \begin{aligned}
  &a_m\sum_\gamma w^0(\gamma)\!
          \left(\sqrt{e^{-bh}H_T(t+h)}
                       -\sqrt{e^{bh}H_T(t-h)}\right)^2\\
  &\qquad\le
    a_m\sum_\gamma w^0(\gamma)
             \left(e^{-bh}H_T(t+h)+e^{bh}H_T(t-h)\right)-2K_m(h).
 \end{aligned}                                                      \tag{6}
$$
上式右侧的范数和趋于 $e^{-bh}J_1(t+h,\delta)+e^{bh}J_1(t-h,\delta)$，因为 $E(t\pm h)-E(t)\to0$。

求 $K_m(h)$。在两份匹配的未配点上，选出所有使用 $\pm h$ 那一项的端点。任一叠加分量若恰有一个这类端点，则交换该分量中全部槽，张量双线性型不变，符号反转，故该项消去。可以按槽序挑第一份这样的分量。余下端点两两连成互不交的交替路，单槽在两份中都用平移也算一路。若共有 $r$ 条，按**有序的有向路表** $\sigma_1,\ldots,\sigma_r$ 求和时，公共系数为
$$
                           \frac{(h^2/2)^r}{r!}.
$$
确实每个端点给 $1/\sqrt2$，一条非单槽路的两种交替分配在逐槽交换下取值相同，正好对应两种定向。单槽仅有一种分配和一种定向。每路另有符号 $(-1)^{|\sigma_l|}$，因为奇数条边的两端在同一份匹配使用平移，偶数条边时在不同份。其余部分求和给两份未平移的张量。每路的权是 $w(\sigma_l)$，仍可使用拼接边。

把 $\gamma,\sigma_1,\ldots,\sigma_r$ 按序用 $r$ 条新的拼接边连成长路 $\sigma$。按[拼接时的逐段交换](../unmarked/extra/join.md#两次拼接)，长路的双线性型值是上述分段值乘 $z^r$，符号相同。路权之比恰为
$$
       \frac{w^0(\gamma)\prod_l w(\sigma_l)}{w(\sigma)}
                         =d_0^{\,2-2r}\eta^{-r} .
$$
若长路共有 $j$ 枚拼接边，$r\ge1$ 时第一枚一定是新拼接边，因为 $\gamma$ 只走基础边。其余从 $j-1$ 枚中选 $r-1$ 枚，故对每条长路恰有 $\binom{j-1}{r-1}$ 种切法。$r=0$ 只用 $j=0$，重数为一。

给定一张分段表，将其实部换成剩余张量的范数平方时，误差非负且至多 $2^r D_\sigma$。这是因为对 $|b_*|\le a_*$，写 $z=(1+\omega)/2$，$|\omega|\le1$，有
$$
          a_*-\operatorname{Re} b_*
              \le 2^r(a_*-\operatorname{Re}(z^r b_*)).
$$
右端展开后常数次项正好是左侧，其余误差都非负。于是 $K_m(h)$ 与把每个分段值都换成范数平方的 $K_m^+(h)$ 满足
$$
   0\le K_m^+(h)-K_m(h)
     \le\sum_{j\ge0}U_{j,m}
            \sum_{r=0}^j\binom jr
                  \frac{(C h^2/\delta)^r}{r!}
     \le\sum_{j\ge0}U_{j,m}\exp(C'|h|\sqrt{j/\delta}).
                                                                    \tag{7}
$$
最后一步用 $\binom jr\le j^r/r!$ 及两个指数级数相乘。取 $m$ 足够大使 $d_0\ge1/2$。对 $h=t=c/\sqrt L$，在 $j\le C_0 L$ 上指数有界，(4) 控制其和。其余 $j$ 用 (5)，因 $\exp(C'|h|\sqrt{j/\delta})\le C2^{j/2}$，选足够大的绝对常数 $C_0$ 得 (7) 上极限至多 $C t^2 d$。

由同一估计可以用 (5) 逐项传极限，得到
$$
    \lim_{m\to\infty}K_m^+(h)
     = J_1+\sum_{r\ge1}\frac{(h^2/2)^r}{r!}
               \sum_{j\ge r}\binom{j-1}{r-1}\delta^{j-r}J_{j+1}
     = J_1(\sqrt{t^2+h^2},\delta).                                  \tag{8}
$$
首个等号右侧所有 $J$ 都取 $(t,\delta)$。末个等号是精确恒等式。写
$$
          \sum_{l\ge0}c_l(t,\delta)x^l
          =(1-\delta x)^{-1/2}\exp\!\left(\frac{t^2 x}{2(1-\delta x)}\right).
$$
这是方差为 $x$ 的中心高斯磁配分，所以 $J_{j+1}(t,\delta)=\sum_l m_{1+j+l} c_l(t,\delta)$。而 (8) 中所有 $J_{j+1}$ 的系数以 $x^j$ 为变量求和，给 $\exp(h^2 x/(2(1-\delta x)))$，恰好将原生成函数的 $t^2$ 替换为 $t^2+h^2$。这里各项非负。

在 (6) 右边用 (7)、(8)，除去 $O(t^2d)$ 后，极限为
$$
      e^{-vt^2}J_1(2t,\delta)+e^{vt^2}J_1(0,\delta)
                        -2J_1(\sqrt2t,\delta).
$$
把 $J_1$ 换成 $Z$ 时完全抵消。剩余量在 $t=0$ 的常数项为零，是偶函数，二阶导数在小固定区间由 (2) 控制为 $O(d)$。这就把 (6) 左边的上极限压到 $C t^2 d$。

## 从剩余槽数到真实余图

(6) 中的平方根不需通过非线性槽极限。给任意连续正函数 $a(q)$，在固定图的 $[0,1]^{\mathcal V}$ 上取值，写 $q^{(m)}_i$ 为点 $i$ 的剩余槽数除以 $m$。在左边用
$$
     (\sqrt A-\sqrt B)^2\ \ge\
          A+B-a(q^{(m)})A-B/a(q^{(m)}) .
$$
于是四项都可按[槽数读出实际余量](../unmarked/extra/weak.md#槽数读出实际余量)在固定图传极限，得到分别用 $A=e^{-bh}M_q(t+h,\delta)$、$B=e^{bh}M_q(t-h,\delta)$ 和 $a(q)$ 的积分上界为 $C t^2 d$。在这张固定图上 $M_q$ 是连续正函数，含零半径时用实际半径消去相应的边和磁腿。取 $a(q)=\sqrt{B/A}$ 即得 (3)。本步没有要求随图的一致连续性。

## 用两个固定平方源取出方差

固定一份余图，以 $\langle\cdot\rangle_\delta$ 表在该余图上乘 $e^{\delta Y^2/2}$ 并归一。写
$$
 \begin{aligned}
     V_\delta &=\langle Y^2\rangle_\delta,\qquad
     D_\delta=V_\delta^2-\langle Y^4\rangle_\delta/3,\\
     y&=2t^2,\qquad
     p_\delta=\frac1y\log\frac{M_q(2t,\delta)}{M_q(0,\delta)},\qquad
     v_\delta=(1-\delta)^{-1}.
 \end{aligned}
$$
由 (3) 直接有
$$
         \int M_q(0,\delta)|p_\delta-v_\delta|^2\,d\Pi_1
                                      \le C d/t^2
                      \qquad(\delta=1/32,1/16).                      \tag{9}
$$
确实左侧平方根之差提出 $\sqrt{M_q(0,\delta)}e^{v_\delta t^2/2}$ 后，剩下 $e^{(p_\delta-v_\delta)t^2}-1$。因 $p_\delta\ge0$，此差的绝对值至少为 $c' t^2 |p_\delta-v_\delta|$。

对 $0\le\delta\le1/16$，归一生成式有负根乘积
$$
        \frac{M_q(\sqrt{2x},\delta)}{M_q(0,\delta)}
                   =e^{a x}\prod_j(1+\lambda_j x),\qquad
               a,\lambda_j\ge0,\qquad a+\sum_j\lambda_j=V_\delta .
$$
$\delta=0$ 是[实源乘积](../traceaxis/tilt.md#与普通源相同的交错)。一般情形对 $M_q(\mathrm i u,0)$ 作用 $\exp(-\delta\partial_u^2/2)$。可先将零场的乘积截断，若有指数项就用二项式幂逼近。每个多项式实根，作用 $(1-\delta\partial_u^2/(2n))^n$ 仍实根，因每个一阶因子 $1\pm\sqrt{\delta/(2n)}\partial_u$ 都保实根，由对数导数的极点即知。先送 $n$ 再送多项式次数。绝对系数由原生成式支配，在固定图 $Y$ 有界，故微分指数级数也在复紧集有支配。归一后用一次项控制全部负根倒数之和，取各降序根的极限即得所写乘积，趋零根的总和并入 $a$。

因此 $D_\delta=\sum_j\lambda_j^2\ge0$，且
$$
     \frac{\log(1+yV_\delta)}{y}\le p_\delta\le V_\delta,\qquad
      0\le V_\delta-p_\delta\le \frac y2 D_\delta .                  \tag{10}
$$
再对平方源求导，记 $T_\delta=\sum_j\lambda_j^3$，
$$
  V_\delta'=V_\delta^2-\tfrac32D_\delta,\qquad
       D_\delta'=4V_\delta D_\delta-5T_\delta,\qquad
             0\le T_\delta\le V_\delta D_\delta .
$$
第二式直接用六次矩 $\langle Y^6\rangle_\delta/15
=V_\delta^3-3V_\delta D_\delta+2T_\delta$。另有 $V_\delta'\ge0$，因其为 $Y^2$ 方差的一半。

现在令 $\delta_1=1/32,\delta_2=1/16$。逐份有
$$
        (V_0-1)^2\le C\sum_{i=1}^2
             M_q(0,\delta_i)|p_{\delta_i}-v_{\delta_i}|^2 .        \tag{11}
$$
若任一个偏差至少 $1/4$，用 $M_q(0,\delta_i)\ge\exp(\delta_i V_0/2)$ 即得。否则由 (10) 和 $y$ 充分小，$V_{\delta_i}\in[1/2,2]$。在 $[0,\delta_2]$ 上用 $0\le V'_\delta\le V_\delta^2$ 得 $V_\delta\asymp1$，再由 $|D_\delta'|\le4V_\delta D_\delta$ 得 $D_\delta\asymp D_0$，包括全零情形。置 $u_\delta=1/V_\delta+\delta$，则
$$
        u_\delta'=\frac{3D_\delta}{2V_\delta^2}\asymp D_0 .
$$
令 $e_*=\max_i |p_{\delta_i}-v_{\delta_i}|$，由 (10) 有 $|u_{\delta_i}-1|\lesssim e_*+yD_0$。对两个固定点作差，得 $D_0\lesssim e_*+yD_0$。一开始将 $c$ 取充分小就能吸收末项。再从 $\delta_1$ 积回零，得 $|V_0-1|\lesssim e_*$，即 (11)。用 (9) 求积，$t^2=c^2/L$，完成 (1)。

## 接触下界的代价

在[中心标记的三维应用](score.md#只需一条旧桥的似然二阶矩)的条件下，$A\gtrsim R$ 和 $Rg_R$ 有正下界给
$$
             d\,\log(e/d)\gtrsim 1/\log(2R).
$$
这一步只取该文的 $k=1$，先在有限图应用 (1)，再用中心标记的 Cauchy 界送热力学极限。该下界本身仍允许 $d$ 在二进尺度上平方可和。
