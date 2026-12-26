# 低斜率随机切面的前缀重合

**研究推导，待复核。** [随机切面的接触指数矩](../solid/contact.md#切面、次序和判据)成立时，[实乘数检验](../solid/real.md#必须有的放大)和[两条轮廓的检验](../solid/contour.md#经过同一键的两个次序)仍可能同时指数增长。下述例子就在三维齐次实心自由盒上。对后一检验保留全部符号。

## 结论

固定任意 $\beta>0$，整数 $A\ge8$，取 $Q_{AR}$，$x=0,y=4Re_1$。使用[各尺度随机斜率](../solid/contact.md#一个有各尺度随机斜率的函数)及该文的排序，设其斜率确定上界为
$$
            \epsilon=c_A\sum_{j\ge0}2^{-\delta j}\le 1/(8A),
            \qquad c_A>0 .
$$
记 $\mathcal B_m$ 为实乘数检验 (1) 左侧，$m\ge2$ 为固定偶数，$\mathcal P$ 为两条轮廓检验 (2) 左侧。置
$$
        h_\beta=\log\frac{\sum_{n\in\mathbb Z} I_n(\beta)^4}
                            {\sum_{n\in\mathbb Z}(-1)^n I_n(\beta)^4}>0,
$$
其中 $I_n$ 是修正 Bessel 函数。存在绝对常数 $C$ 及仅依赖温度的 $C_\beta$，使对充分大 $R$，
$$
 \boxed{\begin{aligned}
  \mathcal B_m
       &\ge (2R)^{-m}
            \exp\!\left(4mh_\beta AR
                      -C(m-1)\epsilon\log(2/\epsilon)\,AR\right),\\
  \mathcal P
       &\ge (2R)^{-2}
            \exp\!\left(8h_\beta AR-C_\beta R
                      -C\epsilon\log(2/\epsilon)\,AR\right).
 \end{aligned}}                                                       \tag{1}
$$
因此 $A$ 充分大时，两者均有正的指数增长率。对 $\mathcal B_m$，在任意固定 $A$ 下只要 $c_A$ 取得充分小也有该结论。并不要求假设存在开温带，因而这种增长本身不能诊断阈值是否分开。

## 一个真锚的熵

取第一坐标正向键 $e$，始点 $(\lfloor 3R/2\rfloor,0,0)$。入选事件恰为 $\lfloor U\rfloor=\lfloor3R/2\rfloor$，概率 $1/R$。下文先以此为条件。记 $\zeta$ 为轮到 $e$ 前已反号的键集。$e$ 的排序参数为零。两个整数列
$$
      a_z=\lfloor f(z)\rfloor,\qquad d_z=\lfloor g(z)\rfloor,
                             \qquad -AR\le z\le AR ,
$$
连同至多一个平局位就决定 $\zeta$。确实每个深度的第一坐标穿边位置由 $a_z$ 决定，第三坐标穿边由 $a_z,a_{z+1}$ 决定。排在 $e$ 前的条件是 $b<g(z)$，这里 $z$ 为边的较小第三坐标。$z\ne0$ 时 $g(z)$ 几乎必然不是整数。$z=0$ 时除 $e$ 外至多有一条第三坐标穿边平局。

相邻整数值的变化至多一步。若某个整数列从 $z$ 到 $z+1$ 变化，则对应实值在 $z$ 处距整数至多 $\epsilon$。给定第一坐标的所有斜率后，$f(z)$ 的小数部分仍均匀。对 $g(z)$，只用最细层 $j=0$ 的独立均匀增量。给定其它各层，$g(z)$ 模一的密度在 $|z|$ 充分大后至多为二。事实上其非零 Fourier 系数绝对值为
$$
       \left|\frac{\sin(2\pi n c_A)}{2\pi n c_A}\right|^{|z|}
                                  \quad(n\ne0).
$$
对 $|z|\ge2$ 可和控制且逐项趋于零。这里进入上界所需的深度允许依赖 $c_A$。

所以对所有充分大 $R$，两列合计的变动数期望至多 $C\epsilon AR$。以至少一半的概率，变动数不超过 $2C\epsilon AR$。两列在零点已知，给定所有变化的位置和方向即可重建。用二项式计数，或在 $\epsilon$ 不小时直接用三种增量的总数，得到一个集合 $\mathcal T$ 使
$$
   |\mathcal T|\le\exp(C\epsilon\log(2/\epsilon)\,AR),\qquad
   \sum_{\zeta\in\mathcal T}p_\zeta\ge 1/(2R),
   \quad p_\zeta=\Pr(e\text{ 入选且前缀为 }\zeta).
$$
故 $m$ 份独立样本均选中 $e$ 且具有相同前缀的概率至少为
$$
                 \sum_\zeta p_\zeta^m
                      \ge (2R)^{-m}|\mathcal T|^{1-m}.                 \tag{2}
$$

## 每层的真空代价

对于每个 $z\ne0$，取第一、二坐标平面内以 $(a_z,d_z,z)$ 为小角的单位方格。其两条第一坐标边中恰有一条属于 $\zeta$，两条第二坐标边都不属于。$f,g$ 的范围保证这些方格在盒内。不同深度互不共点，均不含 $e$。由[任意相位下的逐键单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，只保留这 $2AR$ 个方圈给出
$$
 D(\zeta)\le e^{-2h_\beta AR},\qquad
 \phi_0(\pi\mathbf 1_\zeta+v\mathbf 1_e)
             \le e^{-2h_\beta AR}\qquad(0\le v\le\pi).
                                                                    \tag{3}
$$
第一式用集合表示对应的实反号表。单圈配分比即 $e^{-h_\beta}$，因为净流沿圈为一个整数。分母与分子都严格正，奇数项非零使比值严格小于一。

当偶数份前缀完全相同，实乘数检验中分子为一。结合 (2) 与 (3) 就得 (1) 首式。

## 保留两条轮廓的符号

按[相位检验的条件期望](../solid/contour.md#经过同一键的两个次序)，$\mathcal P=8\sum_f\mathbb E U_f(k)^2$。这里 $k$ 为散度 $x-y$ 和真空的两份物理流的无向合计次数，$U_f$ 是给定 $k$ 后的方向平均，已含切面与次序平均。此恒等式不要求任何尺度选择。

只留上述锚 $e$，在 $k$ 上限制事件 $\mathcal L$。即从 $x$ 到 $y$ 的直轴路上每键合计一次，其余触及该路顶点的键合计零次。则
$$
                       \Pr(\mathcal L)\ge e^{-C_\beta R}.
$$
确实在有源流中强制这条路各用一支向前箭，真空流在路上不放箭，余图两份真空自由。权为 $(\beta/2)^{4R}$ 乘余图真空配分平方。归一分母至多为原图真空配分平方，补回 $O(R)$ 条键只花 $e^{C_\beta R}$。而且给定 $\mathcal L$ 后上述路上分配和方向被迫，余部 $k'$ 恰来自两份独立真空。

直轴路上只有 $e$ 是穿边，方向在两列都确定。前缀相位为 $\pi$ 倍整数表，故条件正弦读数为 $(-1)^{\sum_{f\in\zeta}k'_f}\sin v$，若方向约定反过来则同乘一个固定负号。置
$$
   a_\zeta=\frac12\int_0^\pi
       \frac{\sin v}{\phi_0(\pi\mathbf1_\zeta+v\mathbf1_e)^2}\,dv
                             \ \ge\ e^{4h_\beta AR}.
$$
展开 $U_e$ 的平方，按余图两份真空平均，有
$$
 \mathbb E[U_e(k)^2\mid\mathcal L]
       =\sum_{\zeta,\zeta'}p_\zeta p_{\zeta'}a_\zeta a_{\zeta'}
                        D_{\rm 余}(\zeta\mathbin\triangle\zeta')^2
       \ \ge\ \sum_\zeta p_\zeta^2 a_\zeta^2 .
$$
$D_{\rm 余}$ 仅用删除直轴路所有顶点后的余图。最后一步对非对角项使用其平均后的正号，只留下相同前缀。由 (2) 得 (1) 次式。若只关心不含 $F$ 的真空比值平均，则可直接用相同前缀时 $t-u,t+u$ 都只在 $e$ 上非零模 $2\pi$，这时无需付 $\mathcal L$ 的代价。

## 只需共同穿过若干个圈

还有一个在固定宽度扰动下有效的下界。任取有限齐次图和若干个边集 $B$，令
$$
             X_B(k)=(-1)^{\sum_{e\in B}k_e}
$$
在两份普通真空的合计无向次数上取值。设存在边互不交的简单圈 $C_1,\ldots,C_N$，每个 $B$ 与每个 $C_j$ 都相交奇数条边。记 $l_j$ 为圈长。令
$$
     d_\beta=e^{-\beta^2/2}\min(1/2,\beta^2/4),\qquad
     \rho_l=\frac{1-d_\beta^{l/2}}{1+d_\beta^{l/2}}<1 .
$$
那么对任意实系数 $b_B$ 和 $m\ge2$，
$$
 \boxed{\qquad
   \left\|\sum_B b_B X_B\right\|_m
         \ \ge\ \prod_{j=1}^N \rho_{l_j}^{-2}
                  \left|\sum_B b_B D(B)^2\right| .
 \qquad}                                                            \tag{4}
$$
事实上每份真空净流 $n_e$ 的权为 $\prod_e I_{|n_e|}(\beta)$，并且 $k_e$ 的奇偶与两份净流之和相同。每个圈定一方向，给定圈外各净流和每个圈内相对首边的净数差，余下每个圈有一个可以独立改变的整数 $t$，权为
$$
                      p_t=\prod_{i=1}^l I_{|t+a_i|}(\beta).
$$
这一步也允许圈共点，因为逐圈加环流不改变散度。对每个整数 $n$ 有
$$
              I_{|n-1|} I_{|n+1|}\ge d_\beta I_{|n|}^2 .
$$
确实 $I_j(\beta)$ 与 $(\beta/2)^j/j!$ 之比在 $[1,e^{\beta^2/4}]$，直接用级数即可。故 $p_{t-1}+p_{t+1}\ge 2d_\beta^{l/2}p_t$。分别按偶数和奇数 $t$ 求和得 $|\mathbb E(-1)^t|\le\rho_l$，对条件信息一致。

两份真空都作上述条件化。此时 $\sum b_B X_B$ 为一个已知系数乘全部 $2N$ 个 $(-1)^t$ 的积。故其条件均值的模至多为其条件二阶矩的平方根乘 $\prod_j\rho_{l_j}^2$。取平均后用 Cauchy、$\|\,\cdot\,\|_2\le\|\,\cdot\,\|_m$ 和 $\mathbb E X_B=D(B)^2$，得到 (4)。

例如在实乘数检验中，给定锚 $e$，将所有入选样本分组。对组 $T$ 设满足上述共同穿圈条件，圈族可随组改变，组概率 $p_T$ 含选中锚的概率。则该键在 $\mathcal B_m$ 中的贡献至少为
$$
                \sum_T p_T^m\prod_{j\in T_{\rm 圈}}\rho_{l_j}^{-2m}.
                                                                    \tag{5}
$$
确实组内取 $b_B=\Pr(e\text{ 入选、属组 }T\text{ 且前缀为 }B)/D(B)^2$，用 (4) 后取 $m$ 次幂。展开时不同组之间的混合项也都非负，因为任意乘积的期望是对称差的配分比平方。组只须在取样空间中不交，允许不同组出现相同的前缀。

对上节的 $\mathcal P$，若共同各圈都在删除直轴路后的余图，也有
$$
           \mathcal P\ \ge\ e^{-C_\beta R}
                       \sum_T p_T^2\prod_{j\in T_{\rm 圈}}\rho_{l_j}^{-4}.
                                                                    \tag{6}
$$
此处保持穿边方向和直轴路只通过 $e$ 的条件。在余图用 (4)，系数改取相应前缀概率乘 $a_\zeta$。由删边的相位单调性 $D_{\rm 余}(\zeta)\ge D(\zeta)$，逐样本比较单键给 $\phi_0(\pi\mathbf1_\zeta+v\mathbf1_e)\le e^{2\beta}D(\zeta)$。故 $a_\zeta D_{\rm 余}(\zeta)^2\ge e^{-4\beta}$，可以并入 $C_\beta$。

## 有界的局部扰动

例如可将排序中的 $g(z)$ 换为 $g(z)+w(z)$，其中 $|w(z)|\le W$，允许逐层独立，或依赖原斜率。给定原来的两列整数 $a_z,d_z$ 后，排在中央锚 $e$ 之前的每层第二坐标门槛与 $d_z$ 相差至多 $2W+1$。取整数 $L>2W+2$，在每个 $z\ne0$ 的第一、二坐标平面取
$$
              [a_z,a_z+1]\times[d_z-L,d_z+L]
$$
的矩形周界。下面一条横边必已翻转，上面的一条必未翻转，竖边不穿面。每组就有 $2AR$ 个共同奇圈，圈长均为 $4L+2$。对固定 $W$ 取足够大 $R$，所有圈都在盒内。

以原来的整数列分组，上面的二项式估计仍给出总质量至少 $1/(2R)$、组数至多 $\exp(C\epsilon\log(2/\epsilon) AR)$ 的子族。在 (5)、(6) 中仅保留这些组，得到 (1) 右侧将 $h_\beta$ 换为 $-\log\rho_{4L+2}>0$ 的下界。于是对每个固定 $W$，当 $A$ 充分大时障碍仍在。此时逐层扰动可能已经使单个精确前缀的概率极小。仅靠此类扰动还不够。

上述结论不排除有更大横向变化的切面、不同的排序或不同的检验。特别未对全部可能的实乘数路径给出指数下界。
