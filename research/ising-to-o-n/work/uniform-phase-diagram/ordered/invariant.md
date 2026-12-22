# 有序相局部不变量的协方差算子界

三维最近邻单位球面铁磁，固定任意有限整数 $N\ge2$，固定有序点 $\beta$，$m=m_*(\beta)>0$。取齐次场 $hT$，允许 $h\downarrow0$。令 $U_x$ 为支于 $Q_l(x)$ 的实函数，固定有限 $l$，各函数对支撑内自旋的**共同** $O(N)$ 作用不变，不要求彼此是平移。假设二阶连续可微范数至多一。以下为研究证明，待复核。

## 结论

在[小正场环面 (1)](depletion.md)上，对任意实表 $f$，
$$
      \boxed{\qquad
           \operatorname{Var}_\mu\sum_x f_x U_x\le C_l\sum_x f_x^2 .
             \qquad}                                                 \tag{1}
$$
常数也依赖 $N,\beta,\delta$ 和长宽比上界。在无限格、充分小正场和严格零场的定向态，对任意有限支撑实表有同一界。特别对总近邻能量不需要对数损失。零场不变测试也可在任一平移不变 Gibbs 态中读取。

关键是把分部中的位移改到附近的代表点，同时让新位置的选择不读原点振幅。这样可以用[单符号平方恒等式](../center/sign.md#三平方恒等式及方差)中不在近邻边上的混合二阶导数项。

## 一　隐去纵向符号后的源

令 $U=\sum_x f_x U_x$，$F(z)=\mu(U\mid z)$，并写
$$
   a_i=\operatorname{Cov}(U,T_i\mid z),\qquad
   b_i=m_i\partial_{z_i} F,\qquad
   v_i=\sum_x |f_x| e^{-c\,\mathrm{dist}(x,i)^\kappa}.
$$
$\kappa=\delta/2$，$c>0$ 可根据所需固定阶数取得充分小，$\sum v_i^2\le C\sum f_i^2$。有
$$
   \mu\operatorname{Var}(U\mid z)\le C\sum_x f_x^2,\qquad
           \|a_i/r_i\|_q+\|b_i/m_i\|_q\le C_q v_i                     \tag{2}
$$
对任意预给定的有限组 $q$ 成立。这里 $r_i=|T_i|$。第一式及 $a_i/r_i$ 用[两组符号的协方差界](force.md#一在一个点先求和)，局部有界函数用加减支撑内符号和的正关联估计。为说明导数界，先将 $U_x$ 在单点径向延拓到球面邻域，取有界二阶范数的光滑截断延拓。给定 $z$ 时，先对 $\sigma_i$ 用单点权 $e^{r_i\sigma_i H_i}$ 求和，其中 $H_i=h+\beta\sum_{j\sim i}r_j\sigma_j$。在这一步 $z_i$ 暂与 $r_i$ 分开。求和后的局部函数关于 $r_i$ 为偶，其导数为 $O(r_i)$，且只多读相邻符号。故代回 $r_i=\sqrt{1-|z_i|^2}$ 后所有显式一阶导数一致有界，支撑外为零。作用得分为 $\partial_{z_i}\log\cosh(r_i H_i)$，也一致有界，只读相邻符号。与局部函数的条件协方差再用同一尾界即得 (2)。

对光滑向量表 $w$ 作完整的 $\delta z_i=T_i w_i,\ \delta T_i=-z_i\cdot w_i$ 分部，记 $\mathcal R_i U$ 为该变化的 $w_i$ 系数向量。与[纵向分部 (6)](force.md#三对完整自旋和投影分别分部)一样，
$$
       \mu\sum_i b_i\cdot w_i
            =\mu\sum_i \mathcal R_i U\cdot w_i
                  +\mu\sum_i a_i g_i(w),\qquad
       g_i(w)=\operatorname{div}_i w_i+
                           \beta\sum_{j\sim i}(w_i-w_j)\cdot z_j .
                                                                    \tag{3}
$$
确实只把该处的完整测试从总纵坐标换成 $U$。在每个 $U_x$ 上有
$$
               \sum_{i\in Q_l(x)}\mathcal R_i U_x=0,                 \tag{4}
$$
逐构形成立。二阶光滑足够，亦可先用光滑化并作正交平均。

## 二　移动分部中的测试

以下取 $w_i=\partial_i\psi$，$\psi$ 光滑。由[带真实场的平方恒等式](../center/ghost.md#有实际场的单符号投影)，
$$
    \|\mathcal L\psi\|_2^2
       \ge \mu\left[\mathcal D(w)+
                        \sum_{i,j} M_{ij}\|\partial_i w_j\|_{\rm HS}^2\right],
                                                                    \tag{5}
$$
其中 $\mathcal D$ 是[点质量与边梯度](goldstone.md#一分离块常数)。选择[不读本点的代表](representative.md#结论)，在该文 (1) 取 $p_*=8$，令 $u_i=w_{p_i}$。用局部电阻及 (2)，
$$
     \left|\mu\sum_i b_i\cdot(w_i-u_i)\right|
                      \le C\|f\|_2\|\mathcal L\psi\|_2 .              \tag{6}
$$
具体地，每项用 $\||b_i|\sqrt{D_i}/m_i\|_2\le C v_i$，再对局部能量求和。

在 (3) 中以 $u$ 为测试。该等式逐点只对第 $i$ 个向量关于 $z_i$ 微分。因为 $p_i$ 不读 $z_i$，仍成立，且
$$
                        \operatorname{div}_i u_i
                               =\operatorname{tr}(\partial_i w_{p_i}).
$$
可先将 (3) 只写给第 $i$ 个分量，其它位置置零，在其余变量中乘上选择某个 $p_i$ 的有界指标。由分部中没有该指标的导数，逐点逼近或 Fubini 即可。没有要求 $u$ 本身是梯度。

对 $\mathcal R_i U$ 项，由 (4) 可逐个 $x$ 将 $u_i$ 换成 $u_i-u_x$。走固定长度的格路，使用[相邻代表之差](weighted.md#一到达壳或付出点质量)及有限重叠，绝对值上界为 $C_l\|f\|_2\|\mathcal L\psi\|_2$。$a_i g_i(u)$ 中的边项也只需相邻差，$\||a_i|\sqrt{D_i}\|_2\le C v_i$，给出相同上界。

只余散度项。由[代表和第一步的逆矩 (1)–(2)](representative.md)，
$$
       \mu\frac{a_i^2}{M_{i,p_i}}
          =\mu\left[\frac{a_i^2}{r_i^2}
                        \frac{r_i^2}{m_i}\frac{m_i}{M_{i,p_i}}\right]
                     \le C v_i^2 .
$$
例如后两个因子分别取二阶、四阶，第一项用 (2) 的八阶界。于是
$$
   \left|\mu\sum_i a_i\operatorname{div}_i u_i\right|
         \le C\|f\|_2
                \left(\mu\sum_{ij}M_{ij}\|\partial_i w_j\|_{\rm HS}^2\right)^{1/2}
         \le C\|f\|_2\|\mathcal L\psi\|_2 .
$$
把这些估计与 (6) 合用，因 $\mu(F\mathcal L\psi)=\mu\sum b_i\cdot w_i$ 且像在零均值空间稠密，得 $\operatorname{Var} F\le C\|f\|_2^2$。补回 (2) 即证 (1)。

## 三　体极限和温度的一致性

对固定支撑先取正场体极限，再沿 $T$ 撤场。由[分类](../../continuity/sphere.md)，零场不变测试的任意联合律在全部平移不变态中相同，故得到所述结论。

在有序区任一固定紧子集上，(1) 的常数可统一选取，[纵向平方根上界](goldstone.md)也一样。说明涉及极限的步骤。若有反例，取 $\beta_j\to\beta$，极限仍有序。$m_{\beta_j}\to m_\beta>0$，零场定向态按[变温选态](../../continuity/thermal-limit.md#一两个上半连续量)局部收敛。故块集中的固定正阈值可在该列上统一选择。周期经验更新、等长及体积指数集中只用极限温度的分类，局部核随 $\beta_j$ 一致收敛。单点密度、边数及固定次数转移界在正紧区间一致。在[删路距离 (5)](depletion.md#三传到对数距离)中，固定窗、固定步数的自由距离先在 $\beta_j\to\beta$ 和 $h_j\to0$ 下传至极限，截尾一致，再用极限温度的次线性。于是按同一顺序选 $J,H$，固定参数的代表和壳论证对整列有效。这里的紧集要求不可直接扩到一个 $m=0$ 的端点。
