# 有场单表上保留大部分点的共同条件

研究推导，待复核。使用[真实齐次场](../enhancement/spar.md#结论)、[有场端因子](../enhancement/pier.md#结论)及其中已列的三、四分量条件。三分量同样须有零场的相应输入。四分量采用[普通相对幂](../enhancement/board.md#传到全格距)、[二荷严格相对幂](../enhancement/valve.md)、[二荷端因子](../enhancement/fork.md#结论)。用 $E$ 记实际有场半径表律 $\lambda_h$ 的期望，$m,U,s,a_j=\sqrt{g_j},b_j,d_j$ 均如真实齐次场，选定
$$
     1<p<3/2,\qquad
       \frac{g_t}{g_s}+\frac{b_t}{b_s}\lesssim(s/t)^p,
       \qquad \frac{g_s}{g_t}+\frac{d_s}{d_t}\lesssim(t/s)^\delta
                         \quad(1\le t\le s)
$$
其中普通比值第一项实际上有 $g_s/g_t\lesssim t/s$。本组稿只处理 $\lambda=hm,\ \lambda s^3\le1$。有 $m\asymp a_s,\ U\asymp b_s$，$s$ 在 $1/h$ 的两个严格正固定幂之间。写
$$
                    T_*=U/\lambda,\qquad \Gamma_s=s^3 U .
$$
这里 $\lambda$ 是一个数。取边长 $\lceil h^{-10}\rceil$ 的格盒 $\Lambda$，体积 $V$。在真实整格表上截取此盒，**只截角图，按当前表作自由有限图并保留 $h$**。常数可读所需的有限阶数和允许舍去的体积分数。下文的结论是单表确定性结论，例外点由体积均值控制。

记 $P_i=X_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i},\ S_i=2X_iY_i$。用 $C$ 写给定表的带符号角词，含每枚半径，必要时在共同场点 $\star$ 补齐净荷。普通腿记 $i$，二荷记 $2i$，负号表共轭。记
$$
 \begin{gathered}
 m_i=\langle X_i\rangle,\quad U_i=C(2i),\quad
 G_{ij}=C(i-j),\quad H_{ij}=C(i+j),\quad K_{ij}=\langle Y_iY_j\rangle,\\
 P_i(j)=\langle S_iY_j\rangle,\qquad L_{ij}=\langle S_i S_j\rangle,
 \quad d(i,j)=s\wedge(1\vee|i-j|_\infty),\qquad W_{ij}=L_{ij}/b_{d(i,j)}^2 .
 \end{gathered}
$$
$P_i(j)$ 专指混合核。加上标 $0$ 表**同一有限盒、同一张表**撤场。常用的固定表关系是
$$
   0\le 2K\le G^0,\quad G=2K+H\le G^0+m_i m_j,\quad
           G_{ij}\ge m_i m_j,\quad
       0\le C(2i-2j)\le U_i U_j+2L_{ij} .                      \tag{1}
$$
见[实色路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md)、[同号次乘](../../../ising-to-o-n/work/switch/visit/bridge.md#软二矩)，及角 Ginibre。$K,P_i(j),L$ 均非负。

## 点集和少量例外位置组

给定任意 $\varepsilon>0$ 和任意充分大固定 $P_*<\infty$，可取 $A_0\subset F\subset\Lambda$，均只读当前表，且
$$
         E|\Lambda\setminus A_0|\le\varepsilon V .
$$
每个 $F$ 点距外界至少 $h^{-2}$。下列结论有固定常数，任取有限个常数倍的尺度端点仍可使用。可在极小概率的整表上取空集。各点的符号或位置次序可任取。

1. 在 $F$ 上 $m_i\asymp m,\ U_i\lesssim U$。取 $p<3\sigma<3/2$ 并置 $P_0=1/\sigma>2$。每个 $i\in F$ 满足
$$
 \begin{split}
   \sum_{j\in F}\{\mathbf1_{\{D_{ij}>0\}}+D_{ij}^{P_0}+W_{ij}D_{ij}\}&\lesssim s^3,
             \qquad D_{ij}=(G^0_{ij}/m^2-1)_+,\\
   \sum_{j\in F:\,|i-j|\le100s} W_{ij}^{P_*}&\lesssim s^3 .
 \end{split}                                                       \tag{2}
$$
下文的格距均用最大范数。对每个 $y\in A_0$、每个 $s^{1-\kappa}\le t\le s$ 的二进环带 $t\le|v-y|\le2t$，$F$ 占至少九成。取 $\kappa>0$ 充分小。

2. 有坏对及坏三元组，每个 $F$ 点所在的坏对数及坏三元组数分别至多 $s^{3-c}$ 和 $s^{6-c}$，每个非坏对所在的坏三元组数至多 $s^{3-c}$，$c>0$ 固定。可取 $10\kappa<c$。对各处在 $F$、间距至少 $s^{1-2\kappa}$ 的好对，有
$$
   G_{ij}\asymp g_{d(i,j)},\qquad C(2i-j)\lesssim a_l b_l
               \quad(l\le d(i,j)).                                \tag{3}
$$
给定小常数 $\eta_0>0$，在 $|i-j|\asymp\eta_0 s$ 的好对上还可用 $H_{ij}\lesssim m^2 \eta_0^\delta+o(m^2)$，前一常数不读 $\eta_0$。对三点本身及成员对均好的位置，最小间距至少 $l\in[s^{1-2\kappa},s]$ 时，
$$
                     C(2x-y-z)\lesssim b_l g_l .                    \tag{4}
$$
特别是 (3)–(4) 允许盒中两个点相距 $h$ 的任意所需固定逆幂。没有给出所有好对上的常数倍二荷二点上盖。

3. 对任意**预定**的固定总标签数上限，$F$ 上所有异址荷 $\pm1,\pm2$、异址最小距离至少 $1\le l\le s$ 的词有
$$
                  C(B)\le s^{o(1)} a_l^e b_l^f .                  \tag{5}
$$
$e,f$ 是普通、二荷位置数。此处 $s^{o(1)}$ 可先理解为任意预定小正幂，例外整表概率任意幂小。上述坏组的幂 $c,\kappa$ 不依赖这里的标签数上限及 $P_*$。

## 选点

由[有限盒撤场矩 (3)](../enhancement/rig.md#普通端的倾斜)有
$\|G^0_{ij}\|_u\lesssim_u g_{1\vee|i-j|}$，任意固定 $u$。由[条件词 (2)](../enhancement/pier.md#结论)及补满角图，$\|W_{ij}\|_u\lesssim_u1$。在 $|i-j|\le s$ 用 $p P_0<3$，较远处 $D_{ij}>0$ 允许用 $G^0_{ij}/m^2$ 任意更高次，故 (2) 各个和的期望至多 $C s^3$。第一行的乘积用 Hölder 即可。由 Markov 只损任意小的平均体积分数，(5) 用大阶矩和多项式次并界。

先在[有序耦合 (1)](../enhancement/pier.md#结论)上工作。低表的普通和二荷端因子写 $l_i,j_i$。预选的点要求处于深处，$l_i,m_i/m$ 在固定正紧区间，$j_i,U_i/U$ 有固定上界。按端因子结论，失去的期望体积分数可先取任意小。[有场图截断 (3)](../passage/local.md#磁词对边的响应)保证上述深处单点以及下文任意固定个深处标签的误差小于任意 $h$ 幂。为使足够多的辅助点同时具有这些要求，可把预选点再减去补集的立方极大函数大于固定小常数的位置。由弱 $(1,1)$，损失仍可任意小。对涉及盒外的环带，先去掉所需宽度的边缘。末后从 $F$ 再作一次同样操作得到 $A_0$，这次只需半径 $O(s)$。

取固定小 $\xi>0$，先只看直径不超过 $4s^{1+\xi}$ 的两点或三点。在这些预选点上应用有场端因子 (1) 和[真实磁词 (1)–(2)](../enhancement/spar.md#结论)，最小距离取实际最小距与 $s$ 的较小者。由 Markov，除去概率至多 $C s^{-c_1}$ 的位置组，(3)、(4) 和 $H_{ij}$ 的上盖均成立，$H$ 只需对所用固定比例的距离付 $o(m^2)$ 误差。在 $G_{ij}$ 下界中使用 $l_i,l_j$ 的固定正下界。$c_1$ 可先用 $s^{1/2}$ 的最小间距取得。故先取 $\xi$ 足够小，坏对、坏三元组的总数期望至多 $V s^{3-c_2},V s^{6-c_2}$。把参与超过 $s^{3-c_2/2}$ 个坏三元组的对也列作坏对。再去掉参与坏对、坏三元组数过多的点，就得到所述 $c$，缩小 $\kappa$ 后全部有效。

为去掉低表的辅助随机性，实际可将初选直接改取 $m_i/m$ 的上下界及 $U_i/U$ 的上界。对不满足 $|m_i/m-l_i|+|U_i/U-j_i|\le1$ 或第一项大于所取下界一半的点，为避免将一个点误差扩大至全部配对数，在上段的概率估计中只把本位置组计作潜在失败。这仍是负幂概率。好对与好三元组直接用 (3)–(4) 及所需 $H$ 的实测门槛选择。下面的额外要求同样都可用当前表的实测值选取。

## 远处只需一根普通腿

补证在大直径位置组上不用再增加坏组。令 $R=\lfloor s^{1+\xi/2}\rfloor$。对所有保留的 $x$，要求在 $R$ 环带有足量的 $v$ 使 $G^0_{xv}\gtrsim g_R$。例如可要求超过环带体积的一半。这只损任意小的平均体积分数。确实在低表全格上按[普通端因子](../enhancement/factor.md#结论)或[负矩](../enhancement/unit.md#在一端上恢复逆矩)取低阈值，用[等比例自由删图 (3)](../enhancement/mirror.md#放大固定倍数)从低表全格退回当前大盒，再用表序和 Markov。这里 $R\ll h^{-2}$，因为 $s^3hm\le1$ 和 $m\gtrsim h$。盒深处可再去掉固定倍 $h^{-2}$ 的边缘。

在同张表撤场后，任一最小间距至少 $d$ 的三点满足
$$
                 C^0(2x-y-z)\le s^{o(1)} b_d g_d
                         \quad(s^{1/2}\le d\lesssim R).
$$
这是[零场高荷正矩](../enhancement/tangle.md#结论)在 $d$ 的相邻二进尺度使用，所有档现均合格。移到 $\lambda_h$ 用[真场表夹逼](../passage/field.md#结论)和[有限窗普通矩 (3)](../enhancement/rig.md#普通端的倾斜)的同一论证。对各个二进 $d$ 取直径至多 $2\,\mathrm{diam}(\Lambda)$ 的最小间距 $d/2$ 的三点的零场高矩最大值，用截断对数的短段变差，截断下界可取 $h$ 的充分高次。单位角读数可补满全格，去掉显式半径也有该估计。大阶矩再取并集，和普通二点的 $G^0_{xz}\le s^{o(1)}g_{|x-z|}$ 一起，例外整表概率任意幂小。

设 $D=|z-x|\gtrsim s^{1+\xi}$，$|x-y|\ge l$，$s^{1-2\kappa}\le l\le s$。选上述 $v$ 还满足 $|v-y|\ge c R$。以 $v$ 为中间端作[两腿三角](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#通过一个中间端换位)的撤场版，得到
$$
   C^0(2x-y-z)
        \lesssim s^{o(1)}
           \left(\frac{g_l}{g_R} b_R g_R
                         +\frac{g_D}{g_R} b_l g_l\right)
                  \lesssim b_l g_l .                               \tag{6}
$$
两项各有固定负幂余量。这允许 $y,z$ 很近。对远普通对，(3) 的 $G$ 由 (1) 及 $G^0_{xz}=o(g_s)$ 直接给出。

记 $B_x(f,g)$ 为[实色指定直配](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一枚访问点)，含所有实际振幅。保留点 $x$ 可取距它 $\asymp c_3s$ 的一个预选点 $w$，使 $K_{xw}\gtrsim g_s,\ C(2x-w)\lesssim m b_s$。事实上该环中预选点比例高，已排除坏对过多的行，取足够小的固定 $c_3$，用 $2K=G-H$ 和 $H\le m_xm_w$。由[中间端 (3)–(4)](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#通过一个中间端换位)，
$$
 \begin{split}
  B_x(h,z)&\lesssim
        g_s^{-1}\{m_x B_x(w,z)+K_{xz}B_x(h,w)\}
                    \lesssim m b_s,\\
  C(2x-z)&\le4 B_x(h,z)+U_x m_z\lesssim m b_s .
 \end{split}
$$
这里 $B_x(w,z)$ 逐路撤场后由 (6) 支付，$l$ 取 $c_3s$ 的小固定倍，$h$ 作标签意为以真实场强求和。最后对三点在带场实配对中分两条、单条、没有直配三种，得
$$
 C(2x-y-z)\lesssim
 C^0(2x-y-z)+m_y C(2x-z)+m_z C(2x-y)+U_x m_y m_z .
$$
用 (6) 和上面已经取得的好对上界，得 (4)。这一步只需已有的 $x,y$ 和 $x,z$ 两对好。故无需对多项式大盒内的全部远三元组同时取有场端因子的逐点误差。
