# 移心经过赤道的部分在普通零频中消失

**固定共形聚点上的推导，待复核。** 用[改变中心的相对投影](../rayleigh/motion.md#三形式的相对投影)及[四阶中心元的零频记号](quartic.md#记号)。把一枚相对四形式缩到很小，再将真场读数和所有输入槽一起按圆三球面转动平均。将读数送入保球临界项，中心在赤道附近、支撑可能横跨两侧的部分有强零频小量。关键是转动投影中的三槽组合，以及赤道平图的切向角平均。结论先对一份给定的光滑输入，不要求它闭合。

## 结论及范围

取[圆球坐标](../rayleigh/cartan.md#球外点态的记号) $y=(y_0,y')\in S^3$，北点 $o=(1,0)$。$\mathcal K=SO(4)$，$K=SO(3)$ 为其固定北点的子群。对四形式写
$$
       T_a\gamma(X)=V_a\gamma(\operatorname{Ad}_{a^{-1}}X),
$$
$X$ 代表全部输入。令 $\mathcal P_4$ 为[去掉旋转方向](../rayleigh/motion.md#三形式的相对投影)的投影，含 $K$ 平均。记 $g$ 为[保球三次输入](../rayleigh/direction.md#外微分的两个来源)，$[F]$ 代表 $P^2F$ 在普通零频中的类，$P=L_0+L_3$ 为赤道平图中的法向平移。置
$$
                  \mathcal Q(A)=[g(\mathcal P_4 A)] .
$$
令 $\gamma$ 为 $K$ 相对四形式，各系数为居中、内部共同反号不变的真场读数，支在原欧氏球 $B_{1/4}$。假设系数和所需有限次共形微分均有[小帽界](../screening/boost.md#小帽代价)，用二阶矩记，取上界 $M$。例如每份固定光滑有限表都适用。下文只需固定紧参数下连续求导至四阶后仍有零频上盖，可在输入上多留固定阶数。

固定 $A_0>0$，$\sigma$ 趋零。对每个支在 $|t|\le A_0\sigma$、绝对值至多一的可测实权 $\chi$ 有
$$
 \boxed{\quad
       \left\|\mathcal Q\left(
          \int_{\mathcal K}\chi((ko)_0)T_{kD_\sigma}\gamma\,dk
                               \right)\right\|
                            \le C_{A_0} M\sigma .
        \quad}                                                      \tag{1}
$$
$dk$ 取概率，$D_\sigma$ 在原球图为 $x\mapsto\sigma x$。尤其可把完全平均分成中心在两侧且整支撑也在相应侧的两项，再加按 (1) 消失的误差。若原形式在空间反射下变号，这两项在零频中由 $\Theta$ 互换，$\Theta$ 为赤道反射。确实组成保向运动的反射对可取 $\Theta$ 及一枚空间反射；后者给原形式负号，前者对 $B_i,M_i$ 不变、对每个 $L_a$ 反号。$g$ 只读含一枚 $L_a$ 的槽，因此两负号相消。

## 先把全部运动导数移出

取[绝对链 (4)](../operator/dual.md#三维绝对链)中的
$$
  S=B_1\wedge B_2\wedge B_3
                    -\sum_{\rm cyc}B_i\wedge M_j\wedge M_k .
$$
$M_i$ 为轴转动。对任意四形式 $A$，有
$$
      \mathcal Q(A)=
       \left[-\int_K (T_k A)(S,L_0-3L_3)\,dk\right].                \tag{2}
$$
确实先对 $K$ 平均。将 $\mathcal P_4$ 作用在 $B_1,B_2,B_3,L_a$ 上，Killing 的三形式项为零，因它在三枚推进上及两枚推进一枚横向上都为零。垂直逆后外微分的修正来自 $[B_j,B_k]=-M_i$，恰将前三槽换成 $S$。这是[三形式投影式 (2)](../rayleigh/motion.md#三形式的相对投影)同一计算，保留最后一枚横向槽。
最后对 $g=f_0-\sum B_i f_i$ 用[向量收缩 (3)](../rayleigh/direction.md#外微分的两个来源)，即得 (2)。这里的 $g$ 先按全微分定义，只有取零频后才可作上述替换。

把 $k\in\mathcal K$ 写成 $k_1 R_\theta k_2$，$k_1,k_2\in K$，$R_\theta=\exp(\theta L_3)$，$0\le\theta\le\pi$，并记
$$
           t=\cos\theta,\quad r=\sin\theta,\quad
                   p=k_1^{-1}e_3,\quad a=1-rp_3 .
$$
条件于 $t$ 时 $k_1,k_2$ 可独立取 Haar 概率，$t$ 的密度为 $2r/\pi$。因 $K$ 相对性及 $D_\sigma$ 与 $K$ 交换，右面的 $k_2$ 可略去。$S$ 是 $K$ 不变的。计算 $\operatorname{Ad}_{R_\theta^{-1}}$ 后，所有槽只需模去转动。直接由球面转动或[保球生成元的括号](../screening/green.md#约定与输入)，得到
$$
 \begin{aligned}
  S&\longmapsto
     (tB_3+rL_0)\wedge(B_1\wedge B_2-r^2 L_1\wedge L_2),\\
  L_0-3\sum_i p_i L_i&\longmapsto
               tL_0-rB_3-3p_3 L_3-3t(p_1 L_1+p_2 L_2).
 \end{aligned}                                                       \tag{3}
$$
首行中 $M_3$ 不变故可丢弃，$M_1,M_2$ 变成 $-r L_2,r L_1$，$B_1,B_2$ 不变。第二行已经计入 $k_1^{-1}$ 的作用。

写 $P_j,K_j$ 表原图平移和特殊共形。再作 $D_\sigma^{-1}$ 共轭，(3) 首行两因子成为
$$
 \begin{aligned}
 U&=\tfrac{t}{2\sigma}P_3+rL_0-\tfrac{\sigma t}{2}K_3,\\
 A&=\tfrac14\left\{
       \tfrac{t^2}{\sigma^2} P_1\wedge P_2
      -(1+r^2)(P_1\wedge K_2+K_1\wedge P_2)
      +\sigma^2 t^2 K_1\wedge K_2\right\}.
 \end{aligned}
$$
它们在所取带内有界且在绕第三轴转动下不变。最后一槽变成
$$
     -\tfrac{r+3p_3}{2\sigma}P_3
           -\tfrac{3t}{2\sigma}(p_1P_1+p_2P_2)+O_{A_0}(\sigma).
$$
所以 (2) 中待平均的读数是
$$
            V_{k_1R_\theta D_\sigma}
           \left\{\tfrac{r+3p_3}{2\sigma}Y+
                            \sum_{i=1}^2 p_iY_i+Y_{\rm rem}\right\},
                                                                    \tag{4}
$$
其中 $Y=\gamma(U,A,P_3)$ 为轴对称标量，$Y_i=\tfrac{3t}{2\sigma}\gamma(U,A,P_i)$ 为同一轴下的平面向量。二者都与 $k_1$ 无关，上盖 $C_{A_0}M$；余项上盖 $C_{A_0}\sigma M$。特别是首项只有 $\sigma^{-1}$，而非分别估计四枚槽时的幂次。

## 平图上保持小帽为单位大小

记 $\mathcal C(y)=(z,\eta)=(y_1,y_2,y_0)/(1-y_3)$ 为赤道平图。令 $h=k_1 R_\theta$。当 $a>0$ 时，直接有
$$
   \mathcal C\, h D_\sigma
       =\tau_{z_0} D_{2\sigma/a}\tau_{(t/(2\sigma))e_3}\,O\,k_q ,
   \qquad
   q=\tfrac{\sigma}{a}(p_1,p_2,tp_3),\qquad
            O^{\mathsf t}e_3=-r e_3+\tfrac{t}{a}(p_1,p_2,tp_3).
                                                                    \tag{5}
$$
$z_0$ 是 $\mathcal C(ho)$ 的切向分量，右边的平图伸缩及平移在平直坐标作，$O\in SO(3)$，$k_q x=(x-|x|^2 q)/(1-2q\cdot x+|q|^2|x|^2)$。左边的源坐标是原欧氏图。核对时，$(1+\sigma^2|x|^2)(1-y_3)$ 变为
$$
          a-2\sigma(p_1x_1+p_2x_2+tp_3x_3)
                              +\sigma^2(1+rp_3)|x|^2 .
$$
除以 $a$ 就给 $k_q$ 的分母。零点的微分有长度比例 $2\sigma/a$，读 $\eta$ 的微分即得 $O$ 最后一行。其余由固定原点与一阶标架的共形变换为特殊共形得到，亦可直接展开分子。

切向平移在零频中消失，伸缩在 $[\,\cdot\,]$ 中乘 $a/(2\sigma)$，见[零频的换元 (3)](../screening/zero.md#正平方)。若 $a\ge C_0\sigma^2$，取 $C_0$ 充分大，则
$$
      |q|+|O^{\mathsf t}e_3+e_3|\le C_{A_0}\sigma/\sqrt a ,
                         \qquad |q_3|\le C_{A_0}\sigma^2/a .
$$

最后的结果在平面绕轴转动下不变，因为原输入按左 $K$ 平均。故可先在平图中对绕轴转动取平均，记这枚投影为 $P_{\rm ax}$。固定一个 $O_0\in SO(3)$ 使 $O_0 e_3=-e_3$。有
$$
 \begin{aligned}
   P_{\rm ax} V_{O k_q}Y
           &= V_{O_0}Y+O_{A_0}(M\sigma^2/a),\\
   P_{\rm ax} V_{O k_q}Y_i
           &= O_{A_0}(M\sigma/\sqrt a).
 \end{aligned}                                                       \tag{6}
$$
误差在继续作 $\tau_{(t/(2\sigma))e_3}$ 和取 $[\,\cdot\,]$ 后也成立。确实左边可以在 $O$ 左侧再乘绕轴转动，使 $O$ 写成 $O_0\exp X$，$X$ 为只混合第三轴与切面的转动且 $|X|\le C_{A_0}\sigma/\sqrt a$。第一行对 $X$ 和 $q$ 取一次展开，$X$ 及 $q_1,q_2$ 的一阶项都按平面向量变换，投影后为零。只剩 $q_3$ 项及二阶余量。第二行在 $O_0$ 的零阶项为零。所用共形参数在紧集，零频范数由[小帽界和零频积分 (2)](../screening/zero.md#定义和积分)控制，可沿有限参数线段两次积分证明这些 Taylor 上盖。

在 $a<C_0\sigma^2$ 时，直接对任意同上输入 $F$ 用
$$
                    \|[V_{hD_\sigma}F]\|
                              \le C_{A_0}\sigma M_F .               \tag{7}
$$
这里 $M_F$ 为该输入的上盖。事实上 $ho$ 距平图无穷远只有 $O(\sigma)$。
取 $h_0$ 把北点送到平图无穷远，且 $h_0^{-1}h$ 距恒等至多 $C\sigma$。则
$$
           D_\sigma\mathcal C\, hD_\sigma
              =(D_\sigma\mathcal C\, h_0D_\sigma)
                                   (D_\sigma^{-1}h_0^{-1}hD_\sigma)
$$
在紧集内。第一项是两张互为反足的平图之固定倍率反演再复合正交变换；伸缩相消。第二项取李代数对数后只在平移方向至多多付 $\sigma^{-1}$。再用平图伸缩的零频换元就得 (7)，不必把含平图无穷远的窗当作有界平直支撑。

## 角平均消去首项

在固定 $t$ 下，先对 $a\ge C_0\sigma^2$ 读 (4)。由 (5)–(6)，取 $[\,\cdot\,]$ 后与
$$
           \frac{(1-rp_3)(r+3p_3)}{4\sigma^2}
                   [V_{\tau_{(t/(2\sigma))e_3}O_0}Y]
                                                                    \tag{8}
$$
之差有 $C_{A_0} M$ 上盖。三项误差分别至多为
$$
      C_{A_0}M\cdot\frac a\sigma
                   \left(\frac1\sigma\frac{\sigma^2}{a}
                                  +\frac{\sigma}{\sqrt a}+\sigma\right).
$$
在 $a<C_0\sigma^2$ 的小片，用 (7) 估 (4) 本身，(8) 的系数也有界。因此差的同一上盖处处成立。$p$ 在二球上均匀，有
$$
                  \int(1-rp_3)(r+3p_3)\,dp=0 .
$$
所以每个 $t$ 的整个角平均至多为 $C_{A_0} M$。再按 $|t|\le A_0\sigma$ 的密度积分，就得 (1)。

## 允许原形式带转动槽

(1) 实际上不需 $K$ 相对性。先在右侧对 $k_2$ 平均，因 $D_\sigma$ 与 $K$ 交换，仍可令原形式 $K$ 等变，但现在允许它有转动输入。(2) 对一般四形式仍成立。在 (3) 之前不再略去转动，第一行的精确版本为
$$
 \begin{aligned}
    &(tB_3+rL_0)\wedge
       \{B_1\wedge B_2-(-rL_2+tM_1)\wedge(rL_1+tM_2)\}\\
    &\hspace{4mm}
       -B_1\wedge(rL_1+tM_2)\wedge M_3
       -B_2\wedge M_3\wedge(-rL_2+tM_1).
 \end{aligned}
$$
经 $D_\sigma^{-1}$ 共轭后这一整项仍有界。第一行比原式多出的项含 $tL_i$ 或 $t^2$，第二行用 $B_i\wedge L_i=\tfrac12P_i\wedge K_i$，同一指标下两枚平移的最高项消失。整个三槽在绕第三轴转动下不变。最后一槽在 (3) 以外只多两枚转动，其系数为 $p_1,p_2$ 的有界线性组合，给 (4) 的平面向量项。于是 (4)–(8) 的证明不变。

例如先作任一 $h$，再取 $\mathcal K$ 平均，令 $\lambda_h$ 为 $h$ 在北点的圆尺度。分解 $h=k_0 D_{\lambda_h}O k_b$，$k_0$ 为圆球转动，$O$ 为原图转动。则
$$
         k h D_\sigma=k k_0 D_{\sigma\lambda_h} O k_{\sigma b}.
$$
只要 $\sigma b$ 足够小且 $\sigma\lambda_h$ 足够小，就可把 $T_{O k_{\sigma b}}\gamma$ 当作新输入，允许固定支撑略放宽。按新的中心 $kho$ 取宽 $A_0\sigma\lambda_h$ 的赤道带，结论为 $C M\sigma\lambda_h$。特别是先固定一个圆球转动 $k_*$，使 $k_*o$ 离南北两点有固定正距，再取 $h=D_s k_*$，全 $s>0$ 均可这样使用。事实上若 $k_*o$ 在原图位置 $x_*$，则
$$
            \lambda_h=\frac{s(1+|x_*|^2)}{1+s^2|x_*|^2}
                              \asymp\min(s,s^{-1}).
$$
$2b$ 为 $h$ 在原点的圆尺度的对数梯度，因 $k_0,O$ 保持圆尺度且 $D_{\lambda_h}$ 在北点的该梯度为零。将 $x_*$ 换成 $k_*$ 对邻近点的像，对上式微分就知 $b$ 一致有界。

(1) 没有统一控制 $M$ 随原表大小的增长。它也没有给只将群作用施于读数而保持四枚槽不动的同一结论。后者不具 (3) 的交错消去。
