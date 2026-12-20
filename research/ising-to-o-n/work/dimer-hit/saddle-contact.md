# 两次半径接触与一个混合微分

沿用[半径方程](saddle-radius.md)的符号、范数和逐阶约定。本页先完成那里 (6) 的证明，再为指定边的导数准备一个带空间变化方向的估计。所有矩阵微分仍可附加任意固定个正规导数。

## 两次指定微分的迹项

按[归纳顺序](saddle-radius.md#逆矩阵与系数递推)，只须用先前次数的完整估计来处理 $\partial_i\partial_l S$。写
$$
 F_j x=M Y_j x,\qquad
 F_{l;j}x=P_l Y_j x+M Y_{lj}x,\qquad
 F_{il;j}x=P_{il}Y_j x+P_iY_{lj}x+P_lY_{ij}x+M Y_{ilj}x .
$$
$Y_{ilj}=\partial_jY_{il}$，不需要单独估计这三个指定坐标导数。由乘积法则，
$$
 \partial_{il}(Sx)_j=r_j^2\Big\{
        F_{il;j}x+2\kappa_{ij} F_{l;j}x+2\kappa_{lj}F_{i;j}x
              +(2\kappa_{il,j}+4\kappa_{ij}\kappa_{lj})F_jx\Big\}_j .
                                                                    \tag{1}
$$
在 $H,H$ 上的界，第一组四项用[迹恒等式](saddle-scale.md#对角与迹的两个用法)，其余各项可逐点直接估计。

现在令 $x\in P$，以 $z\in J_i$ 测试，可以先减常数取 $z\in I_i$。对 $F_{il;j}$ 的四项作迹估计，亦即把下标 $j$ 处的一个指定微分换成 $\partial[w]$，对所得列乘 $z$ 后估计 $H$ 范数，$w$ 取任意 $H$ 单位向量。

1. $P_{il}\partial[w]Y x\in s_i s_l E_i$，因为 $\partial[w]Y x\in B^*$，用[半径估计 (9)](saddle-radius.md#逆矩阵与系数递推)。
2. $P_i\partial[w]Y_l x\in s_i s_l E_i$，因为 $\partial[w]Y_l x\in s_l H^*$。
3. 对 $P_l\partial[w]Y_i x$，令 $z=(v-v_i)u$。交换 $v$ 和 $P_l$，用 $[v,P_l]:H^*\to s_l H$ 及 $\partial[w]Y_i x\in s_i H^*$。余项用 $(v-v_i)\partial[w]Y_i x\in s_i B^*$，再用 $P_l:B^*\to s_l H$。
4. $M\partial[w]Y_{il} x\in s_i s_l E_i$，因为 $\partial[w]Y_{il}x\in s_i s_l J_i^*$。

每项的结果均为 $O(s_i s_l)$。在 (1) 剩余各项中直接用
$$
 |(F_{l;j}x)_j|\lesssim s_l s_j/t_l(j),\qquad
                 |(F_j x)_j|\lesssim s_j.                            \tag{2}
$$
第一式是[一次接触估计 (14)](saddle-radius.md#迹项的零阶与一阶)。因 $|z_j|\lesssim\rho_{ij}$，配上相应的 $\kappa$ 权得到所需界。交换 $i,l$ 得另一个版本。

再令 $x\in C_i$，在 $H$ 上测试。$F_{il;j}$ 的第一项此时**逐点**计算，
$$
        |(P_{il}Y_j x)_j|
         \le \|P_{il}e_j\|_{E_i}\|Y_j x\|_{E_i^*}
                           \lesssim(s_i s_l/s_j)s_j.
$$
见[逆矩阵 (9)](saddle-radius.md#逆矩阵与系数递推)和[中心平方 (13)](saddle-radius.md#迹项的零阶与一阶)。第二项用迹，因为 $\partial[w]Y_l x\in s_l E_i^*$，且 $P_i:E_i^*\to s_i H$。第三项亦用迹，$\partial[w]Y_i x\in s_i B^*$ 且 $P_l:B^*\to s_l H$。末项用迹，$\partial[w]Y_{il}x\in s_i s_l H^*$。

剩下各项用
$$
 |(F_jx)_j|\lesssim s_j t_i(j),\quad
 |(F_{i;j}x)_j|\lesssim s_i s_j,\quad
 |(F_{l;j}x)_j|\lesssim s_l t_i(j).
$$
第二式见[一次接触](saddle-radius.md#迹项的零阶与一阶)的末段。末式将 $x$ 换中心到 $j$，在 $C_j$ 部分对 $P_lY_j x$ 用 $Y_j C_j\subset s_j B^*$，对 $M Y_{lj}x$ 用 $Y_{lj}C_j\subset s_l s_j H^*$，其余部分用 (2)。与 $\kappa$ 的权相乘即得 (1) 的 $O(s_i s_l)$。至此[半径表 (4)–(6)](saddle-radius.md#逐阶估计的约定)全部得证。

## 混合微分的目标

固定一个位置 $i$ 和方向 $h\in I_i$。记
$$
 \alpha=\partial[h]\log r,\qquad c_0=\alpha_i,\qquad b=\alpha-c_0.
$$
对矩阵采用下列补偿记号，
$$
 \widehat Y=\partial[h]Y-2c_0Y,\qquad
 \widehat M=\partial[h]M+2c_0M.
$$
$Y_j,Y_{jl},\mathcal Q,S$ 用与 $Y$ 相同的负号；$P_j,P_{jl}$ 用与 $M$ 相同的正号。**先取写明的坐标导数，再补偿**。例如
$\widehat Y_j=\partial[h]Y_j-2c_0Y_j$。随后另加的正规导数则微分整个表达式，包括 $c_0$。相反号使 $\widehat M=-M\widehat Y M$。

所需的主要结论是
$$
  \boxed{\quad
   \widehat Y_i:P\longrightarrow s_i B^*,\qquad
   \widehat Y\,P_i:B^*\longrightarrow s_i B^*.
         \quad}                                                      \tag{3}
$$
由 $Y_i M+Y P_i=0$，有
$$
    \big(\partial[h]Y_i\,M+\partial[h]Y\,P_i\big)y
                                    \in s_i B^* \qquad(y\in B^*).    \tag{4}
$$
此处 $y$ 属于 $B^*$ 的单位球。估计 (3) 需要以下整组相容的界。
$$
 \begin{array}{ll}
 \text{甲}& b\in I_i,\quad \widehat Y:H\to E_i^*,\quad
                   \widehat M:H^*\to J_i,\\
 \text{乙}& \|\partial[h]\kappa_i\|_H\lesssim s_i,\quad
      s_u |\partial[h]\kappa_{iu}|\lesssim s_i^2,\quad
      |\widehat Y_i(H,H)|\lesssim s_i,\quad
      |\widehat Y_i(H,P)|\lesssim s_i^2,\\
 \text{丙}& s_u|\partial[h]\kappa_{il,u}|\lesssim s_i s_l,\qquad
                              |\widehat Y_{il}(H,P)|\lesssim s_i s_l .
 \end{array}                                                         \tag{5}
$$
下文先列出这些界的代数后果和递推，再逐项处理带 $\eta$ 的余项。与[半径表的归纳](saddle-radius.md#逆矩阵与系数递推)一样，已完成的无帽估计可直接使用，带帽的表按次数递增，同次先甲、再乙和 (3)、最后丙，各行可再对正规导数总数归纳。

## 换中心与逆矩阵

在以下估计中，可把 $h$ 当作一个生成元 $(v-v_i)w$。若将帽的中心换为 $l$，就把 $h$ 换成 $(v-v_l)w$，补偿常数亦换成相应的 $\alpha_l$。两个表达式相差 $\rho_{il}$ 倍的正规导数及零阶项。对导数方向这是恒等式。对补偿常数，用 $\alpha\in J_i$ 给出 $|\alpha_i-\alpha_l|\lesssim\rho_{il}$，另加换方向的一项。甲成立后，这种换中心也容许任意正规微分。

由 (5) 甲、乙、(3) 第一式和无帽估计，
$$
 \begin{gathered}
    \|\widehat Y_l\|_{H\to H^*}+\|\widehat P_l\|_{H^*\to H}
             \lesssim t_i(l),\qquad
    \widehat Y_l P\subset s_l E_i^*,\qquad
    |\widehat Y_l(H,P)|\lesssim s_l t_i(l),\\
   |\partial_l c_0|=|\partial[h]\kappa_{li}|\lesssim t_i(l).
 \end{gathered}                                                      \tag{6}
$$
第二个包含用换中心后同点的 (3)，剩下的 $\rho_{il} Y_l P$ 属 $s_l E_i^*$。后一个断言见
$$
        (v_l-v_i)Y_l x
         =(v-v_i)Y_l x -(v-v_l)Y_l x,\qquad x\in P,
$$
右边的第一项用 $H^*$ 界，第二项用 $B^*$ 界，最后对 $v$ 取上确界。$\widehat P_i$ 用
$$
     \widehat P_i=-\widehat M Y_i M-M\widehat Y_i M-M Y_i\widehat M.
$$
它在 $H^*\to H$ 中是 $O(s_i)$，因为 $\widehat M:H^*\to J_i$。还有一种对此矩阵有用的分解，以下每个全矩阵估计和分解都包括正规导数，
$$
 \begin{aligned}
     \widehat P_i&=A+B^{\mathsf T},
           & A,B &: B^*\to s_i^2 H,\\
     \widehat P_{il}&=A'+(B')^{\mathsf T},
           & A',B' &: B^*\to s_i s_l H.                              \tag{7}
 \end{aligned}
$$
这里矩阵 $B$ 只在这个分解中作矩阵名。第一行直接把上式第三项留作转置。首项用 $Y_i P\subset s_i^2 J_i^*$ 与 $\widehat M:J_i^*\to H$，中项用 (5) 乙。

第二行从
$P_{il}=-M Y_{il} M+M Y_i M Y_l M+M Y_l M Y_i M$
逐因子加帽，每项中的正负补偿之和恰好正确。对含 $Y_{il}$ 的三项，若帽落在末端 $M$，先转置。其余分别用 $Y_{il}P\subset s_i s_l J_i^*$ 和 (5) 丙。对含两个单次导数的项，两个外端若有帽，可把帽放在左端。下列验证均以右端输入 $y\in B^*$，记 $x=M y\in P$。

* $\widehat M Y_i M Y_l x$ 及 $\widehat M Y_l M Y_i x$ 用[交叉项估计](saddle-radius.md#逆矩阵与系数递推)，其中 $Y_i M Y_l x$、$Y_l M Y_i x$ 均属 $s_i s_l J_i^*$。
* $M Y_i\widehat M Y_l x$ 用 $Y_l x\in s_l H^*$，$\widehat M:H^*\to J_i$，$Y_i J_i\subset s_i H^*$。另一种次序先转置。
* 对 $\widehat Y_i$ 的项，放在右边，用 $\widehat Y_i x\in s_i B^*$，再用 $Y_l P\subset s_l H^*$。
* 对 $\widehat Y_l$ 的项也可放在右边，$\widehat Y_l x\in s_l E_i^*$，再用 $M:E_i^*\to J_i$。

这证明 (7)。一个直接用途是 $\widehat P_i(u,u)s_u=O(s_i^2)$ 及 $\widehat P_{il}(u,u)s_u=O(s_i s_l)$，因 $s_u e_u\in B^*$ 而点值受 $H$ 控制。

## 带补偿的电导

先设甲、乙、丙中的半径项已给出，说明它们在 $\mathcal Q$ 上给出的算子估计。写 $g=ut$，$\sigma_g=\min(s_u,s_t)$，$\mu_i(g)=\min(t_i(u),t_i(t))$，沿用[边上的梯度](saddle-radius.md#电导部分) $\nabla_g$。令
$$
 B_g=b_u+b_t,\qquad
 K_{jg}=\kappa_{ju}+\kappa_{jt},\qquad
 K_{jl,g}=\kappa_{jl,u}+\kappa_{jl,t}.
$$
这些记号仅在本节使用。取帽后，$\mathcal Q$ 的边系数是 $k_g r_u r_t B_g$，另有根点项 $-2c_0 e_ae_a^{\mathsf T}$。对 $z\in E_i$，$|b_u\nabla_g z|$ 有界，因为 $b\in I_i$，先对 $b=(v-v_i)w$ 验证，用 $(v-v_i)z\in H$ 和 $s_t|z_t|\le C$。故 $\widehat{\mathcal Q}:H\to E_i^*$。根点项亦满足，因为 $s_a\gtrsim1$。

若 $z=P_i y$，$y\in B^*$，则 $z\in s_i H$ 且 $(v-v_i)z\in s_i P$，由[半径表的逆矩阵估计](saddle-radius.md#逆矩阵与系数递推)。因此
$$
 |\nabla_g z|\lesssim s_i,\qquad
 \rho_{iu}|\nabla_g z|\lesssim s_i\sigma_g,\qquad
        \rho_{iu}|(Q z)_u|\lesssim s_i s_u.                         \tag{8}
$$
前两式由乘积法则，末式用 $[v,Q]:H\to B^*$。对 $\widehat{\mathcal Q}z$ 在 $u$ 处，将 $r_u r_t B_g$ 换成 $2r_u^2 b_u$ 加差量，前者用末式；差量乘 $\sqrt{k_g}$ 为 $O(\rho_{iu}+\sigma_g)$，再用前两式。故 $\widehat{\mathcal Q}P_i:B^*\to s_i B^*$。

一次指定微分 $\widehat{\mathcal Q}_i$ 的边系数，除去 $k_g r_u r_t$ 后为
$$
                B_g K_{ig}+\partial[h]K_{ig}.                       \tag{9}
$$
这里有一个弱边细节。$B_g$ 含远端 $b_t$，若 $k_g$ 很小，不能用 $\rho_{iu}$ 单独控制。把两个端点的乘积按
$$
 B_g K_{ig}=2(b_u\kappa_{iu}+b_t\kappa_{it})
                               -(b_u-b_t)(\kappa_{iu}-\kappa_{it})
$$
拆开。顶点函数 $b\kappa_i$ 属 $s_i H$，由 $b_i=0$ 和 $\psi_i\in s_i E_i$；且 $|b_u\kappa_{iu}|s_u\lesssim s_i^2$。$\partial[h]\kappa_i$ 有同样的两个界。故两种单点和在 $H,H$ 上给 $O(s_i)$，在 $H,P$ 上给 $O(s_i^2)$，其算子亦把 $P$ 送入 $s_i B^*$，由[电导部分](saddle-radius.md#电导部分)的乘积法则。

最后的乘积差量乘 $\sqrt{k_g}$ 后是 $O(s_i)$，因为 $|\nabla_g b|\lesssim \mu_i(g)$。故对 $P\to s_i B^*$ 可逐边控制。对 $H,H$ 及 $H,P$ 的估计，若 $k_g\ge1$，$|\nabla_g b|\lesssim \mu_i(g)$ 与 $|\kappa_{iu}|+|\kappa_{it}|\lesssim\min(1,s_i^2/\mu_i(g)^2)$ 给出所需控制。若 $k_g<1$，测试的 $H$ 腿额外给 $\sqrt{k_g}$，故同样成立。

两次指定微分 $\widehat{\mathcal Q}_{il}$ 中去掉 $k_g r_u r_t$ 后为
$$
 B_g(K_{il,g}+K_{ig}K_{lg})+\partial[h]K_{il,g}
                  +(\partial[h]K_{ig})K_{lg}+K_{ig}\partial[h]K_{lg}.
                                                                    \tag{10}
$$
测试 $H,P$ 时乘 $\sigma_g\min(1,\sqrt{k_g})$ 即够。第一组用
$|B_g|\min(1,\sqrt{k_g})\lesssim\mu_i(g)$，由 $\sqrt{k_g}\rho_{ut}\lesssim\sigma_g$。第二、三组直接用 (5)。末组将 $h$ 换中心到 $l$，给出
$$
 |\partial[h]K_{lg}|\lesssim s_l+\rho_{il}
                                 \min(1,s_l/\mu_l(g)).
$$
对含 $\rho_{il}$ 的部分用 $\rho_{il}\le C(\mu_i(g)+\mu_l(g)+\rho_{ut})$，最后一项乘 $\min(1,\sqrt{k_g})$ 后至多为 $C\sigma_g$。因此 (10) 在 $H,P$ 上为 $O(s_i s_l)$。

## 补偿项中的对角求解

归纳中仍使用[半径方程 (10)](saddle-radius.md#逆矩阵与系数递推)。现详述三个层次的未知量，以明确 (5) 的半径界并非额外假设。

* 对甲，新未知量是 $\alpha$，$b=\alpha-\alpha_i$，$c_0=\alpha_i$。$\widehat{\mathcal Q}$ 中依赖新未知量的部分是
$\mathcal L_b-2c_0 e_ae_a^{\mathsf T}=\mathcal L_\alpha-2c_0 Q$，底电导用未扰动的 $k$。$\widehat M$ 中相应部分为 $-T\mathcal L_\alpha T+2c_0 T$。在等式
$$
           2b_u M_{uu}+\widehat M_{uu}=h_u/r_u^2
$$
中常数项抵消，故解 $\mathcal A\alpha$。已知核若从 $H^*$ 映入 $J_i$ 且对称，其对角列属 $J_i$。事实上先从两变量中减去 $i$ 处的行列，再把有一侧在 $I_i$ 的核用 $H$ 基分解，$I_i$ 与 $H$ 点乘仍在 $I_i$。其余项都是 $J_i$ 行。等式右端和较低阶乘积项属于 $I_i$。$\mathcal A^{-1}$ 保持 $J_i$，因为 $TZ\mathbf1=\mathbf1$，且 $[v,TZ]:H\to P$，由 $T([v,Z]-[v,Q]TZ)$ 和[交换子界](saddle-scale.md#电流估计与交换子)。解出 $\alpha\in J_i$，即 $b\in I_i$。代回后 $\widehat M:H^*\to J_i$ 来自 $\widehat M=-M\widehat Y M$。尤其 $\widehat M_{ii}=0$，故其对角列在 $I_i$，这在下面要用。
* 乙的新未知量为 $\partial[h]\kappa_i$。因 $h_i=0$，对 $\delta_{iu}/(2d_u)$ 的该方向导数为零。对 $2\psi_{iu}M_{uu}=-P_i(u,u)$ 作同一方向的微分，得到
$$
        2(\partial[h]\kappa_{iu})M_{uu}
                 =-\widehat P_i(u,u)-2\psi_{iu}\widehat M_{uu}.
$$
右边在 $s_i H$ 中，且乘 $s_u$ 后为 $O(s_i^2)$，由 (7) 和 $\psi_i\in s_i E_i,\ |\psi_{iu}|t_i(u)^2\lesssim s_i^2$。抽出未知线性部分后用 $\mathcal A^{-1}$ 解即可，该逆保持两种界。
* 丙取未知量 $\partial[h]\kappa_{il,\bullet}$。对
$$
  \kappa_{il,u}=
   -\frac{\delta_{iu}\delta_{lu}}{2d_u^2}
   -\frac{P_{il}(u,u)}{2M_{uu}}
   +\frac{P_i(u,u)P_l(u,u)}{2 M_{uu}^2}
$$
微分。分式中可逐个把分子、分母的因子换成有帽版本再按商法则相加，补偿常数全消。$\widehat P_{il}$ 的对角乘 $s_u$ 用 (7)。$P_{il}$ 的对角乘 $\widehat M_{uu}s_u$ 用[半径表 (9)](saddle-radius.md#逆矩阵与系数递推)和 $\widehat M_{uu}=O(\rho_{iu})$。乘积项中 $\widehat P_i$ 与 $P_l$ 分别用 $H$ 界 $O(s_i)$ 和对角乘 $s_u$ 后的 $O(s_l)$。对 $P_i\widehat P_l$ 换中心到 $l$，余项是 $\rho_{il}$ 乘 $P_i P_l$ 型的正规导数。因 $\rho_{il}\le \rho_{iu}+\rho_{lu}$，用各自乘 $t_i(u),t_l(u)$ 后的界即得。故仍用 $\mathcal A^{-1}$，这次只需保持 $s_u$ 乘过之后的逐项估计。

以上各步先令相应未知量的新线性部分为零，检验其余部分，再解线性方程并代回。诸逆界均见[局部空间 (9)、(10)](saddle-scale.md#鞍点对角反演)。因此只剩下检验 $S$ 的带帽版本，所用次数严格较低。

## 带补偿的迹项

$F_j=M Y_j$ 中两因子的补偿常数相消，故 $\widehat F_j=\partial[h]F_j=\widehat M Y_j+M\widehat Y_j$。$F_{l;j},F_{il;j}$ 同样逐因子加帽，结果就是 $\partial[h]$ 微分。若迹项中最里面的微分带有指标 $j$，要注意
$$
 \widehat Y_{lj}=\partial_j\widehat Y_l+2(\partial_j c_0)Y_l,
 \qquad
 \widehat Y_{ilj}=\partial_j\widehat Y_{il}+2(\partial_j c_0)Y_{il}.
                                                                    \tag{11}
$$
这里 $\partial_j c_0$ 即 (6) 中的量。后续正规微分按乘积法则，仍由 (6) 控制。

### 无指定坐标

有
$$
          (\widehat S x)_j=2b_j(S x)_j+r_j^2(\widehat F_j x)_j.
$$
当 $x\in H$ 时，$|(\widehat F_j x)_j|\lesssim t_i(j)$。第一项把 $\widehat M e_j\in J_i$ 换中心到 $j$，用 $Y_j(H,J_j)$，第二项用 (6)。因此 $\widehat S:H\to E_i^*$，因为 $t_i(j)|z_j|\lesssim1$ 对 $z\in E_i$ 成立。同一计算在 $x\in P$ 时给
$$
              |(\widehat F_j x)_j|\lesssim s_j t_i(j),              \tag{12}
$$
这次使用 $Y_j(P,J_j)$ 和 (6) 的 $H,P$ 界。

若 $z=P_i y,\ y\in B^*$，则
$$
 \|Y_j z\|_{H^*}\lesssim s_i,\qquad
              \rho_{ij}\|Y_j z\|_{H^*}\lesssim s_i s_j .
$$
第二式由
$(v_j-v_i)z=(v-v_i)z-(v-v_j)z$ 及 (8) 前的说明。第一项在 $s_i P$，第二项在 $s_i I_j$，故对 $v$ 取上确界即可。因此 $b_j(Sz)_j$ 为 $O(s_i s_j)$。对 $\widehat M e_j$ 与 $h$ 各自换中心到 $j$，前者从 $J_i$ 换成 $J_j$，后者从 $I_i$ 换成 $I_j$，便有
$|(\widehat F_j z)_j|\lesssim s_i s_j$。具体地，$Y_j$ 作用在 $J_j$ 上用 $s_j$ 界，$\widehat Y_j$ 在本中心作用于 $z$ 用 $H,H$ 的 $s_j$ 界；两处换中心误差由刚才的第二式及相应正规导数给出。故 $\widehat S P_i:B^*\to s_i B^*$。

### 一次指定坐标

按 (12) 所用的记号，
$$
 (\widehat S_i x)_j=
  2b_j(S_i x)_j +2(\partial[h]\kappa_{ij})(Sx)_j
  + r_j^2\big( 2\kappa_{ij}\widehat F_j x+
           \widehat P_i Y_j x+P_i\widehat Y_j x+
                      \widehat M Y_{ij}x+ M\widehat Y_{ij}x\big)_j,
                                                                    \tag{13}
$$
此处 $S_i=\partial_i S$。

前面三个含标量系数的项满足乙和 (3) 第一式。对 $b S_i$ 测试 $H,H$ 或 $H,P$ 时，用 $bH\subset I_i$ 和已证明的 $S_i$ 界。对 $P\to s_i B^*$ 用 (2) 及 $|\kappa_{ij}|t_i(j)\lesssim s_i$。对 $\partial[h]\kappa_{ij}$ 乘 $S$ 的项用乙中两种半径界。对 $\kappa_{ij}\widehat F_j$ 用 (12) 和它的 $H$ 版本，配上 $|\kappa_{ij}|t_i(j)^2\lesssim s_i^2$。

依次检查括号内最后四项。

1. $\widehat P_iY_j x$ 的 $H,H$ 及 $P\to s_i B^*$ 逐点适用 (6)。对 $H,P$ 用 (7) 的分解，$A$ 项用迹，因 $\partial[w]Y x\in B^*$；$B^{\mathsf T}$ 项则用 $\|B e_j\|_H\lesssim s_i^2/s_j$ 配 $\|Y_j x\|_{H^*}\lesssim s_j$。
2. $P_i\widehat Y_j x$ 在 $H,H$ 上直接配对
$\|P_i e_j\|_H\lesssim s_i/t_i(j)$ 和 $\|\widehat Y_j x\|_{H^*}\lesssim t_i(j)$。若 $x\in P$，则 $\widehat Y_j x\in s_j E_i^*$，分别配 $\|P_i e_j\|_{E_i}\lesssim s_i$ 和 $\|P_i e_j\|_{E_i}\lesssim s_i^2/s_j$。
3. $\widehat M Y_{ij}x$ 在 $H,H$ 及 $H,P$ 上用迹，因 $\widehat M:J_i^*\to H$ 且 $Y_i H\subset s_i J_i^*$、$Y_i P\subset s_i^2 J_i^*$。对 $P\to s_i B^*$ 用 $Y_{ij}(J_i,P)$。
4. $M\widehat Y_{ij}x$ 在 $H,H$ 及 $H,P$ 上用 (11) 和迹。迹中的 $\partial[w]\widehat Y_i$ 分别有 $s_i$ 和 $s_i^2$ 的界。额外项用 $|\partial_j c_0|\lesssim t_i(j)$，因为 $M Y_i H\subset s_i E_i$、$M Y_i P\subset s_i^2 E_i$。对 $P\to s_i B^*$ 直接用 (5) 丙。

于是 (13) 具有全部所需估计。

### 两次指定坐标

只需 $x\in P$ 且测试腿在 $H$ 的情形。写 $a_j(u)=\partial[h]\kappa_{ju}$、$a_{il}(u)=\partial[h]\kappa_{il,u}$。对 (1) 加帽。
最外层贡献 $2 b_j(\partial_{il}S x)_j$ 由 $bH\subset I_i$ 直接得到 $O(s_i s_l)$。其余先处理含标量系数的各项。

* $a_i(j) F_{l;j}x$ 和 $a_l(j) F_{i;j}x$ 的 $j$ 分量用 (2)。前者由乙，后者用换中心
$$
 |a_l(j)|\lesssim s_l+\rho_{il}\min(1,s_l/t_l(j))
$$
及 $\rho_{il}\le t_i(j)+t_l(j)$。
* $\kappa_{lj}\widehat F_{i;j}x$ 和 $\kappa_{ij}\widehat F_{l;j}x$ 的 $j$ 分量，前者在 (13) 中已得 $|(\widehat F_{i;j}x)_j|\lesssim s_i s_j$。后者对 $h$ 换中心到 $l$，有
$$
      |(\widehat F_{l;j}x)_j|\lesssim
                            s_l s_j(1+\rho_{il}/t_l(j)).
$$
误差项来自 (2) 的正规导数。仍用 $\rho_{il}\le t_i(j)+t_l(j)$ 即可。
* 乘 $F_j x$ 的系数是 $2a_{il}(j)+4a_i(j)\kappa_{lj}+4\kappa_{ij}a_l(j)$。用 $|(F_jx)_j|\lesssim s_j$，从丙、乙及同一换中心式得到结果。乘 $\widehat F_j x$ 的系数是 $2\kappa_{il,j}+4\kappa_{ij}\kappa_{lj}$。用 (12) 及无帽的两次半径估计。

最后检查 $\widehat F_{il;j}$ 的八个矩阵乘积。下列逐点界指 $j$ 分量，迹界均允许乘测试函数和 $r_j^2$。

1. $\widehat P_{il}Y_j x$ 用 (7) 第二行，与 (13) 第一项的分解同理，一半取迹，一半逐点评估。
2. $P_{il}\widehat Y_j x$ 直接用
$\|P_{il}e_j\|_{E_i}\lesssim s_i s_l/s_j$ 和 $\|\widehat Y_j x\|_{E_i^*}\lesssim s_j$。
3. $\widehat P_iY_{lj}x$ 用迹，因为 $\widehat P_i:H^*\to s_i H$，$\partial[w]Y_l x\in s_l H^*$。
4. $P_i\widehat Y_{lj}x$ 用 (11)。在迹中 $\partial[w]\widehat Y_l x\in s_l E_i^*$，且 $P_i:E_i^*\to s_i H$。额外项用 $P_iY_l x\in s_i s_l E_i$ 和 (6)。
5. $\widehat P_l Y_{ij}x$ 对 $h$ 换中心到 $l$。主项用迹，与第三项相同。误差要估计 $\rho_{il}P_l\partial[w]Y_i x$ 及其正规导数。将 $\rho_{il}$ 用差 $v_l-v_i=(v_l-v)+(v-v_i)$ 测试。前者利用 $P_l$ 乘输入端的 $v_l-v$ 后从 $H^*$ 到 $H$ 有 $s_l$ 界，后者利用 $(v-v_i)\partial[w]Y_i x\in s_i B^*$。两处皆得 $O(s_i s_l)$。
6. $P_l\widehat Y_{ij}x$ 用 (11)。在迹中 $\partial[w]\widehat Y_i x\in s_i B^*$，故有 $s_i s_l$ 界。额外项用 $P_l Y_i x\in s_i s_l E_i$，这由交换 $v$ 和 $P_l$ 得到，与本页首节的第三项相同。
7. $\widehat M Y_{ilj}x$ 用迹，因为 $\widehat M:J_i^*\to H$ 且 $\partial[w]Y_{il} x\in s_i s_l J_i^*$。
8. $M\widehat Y_{ilj}x$ 用 (11)。在迹中 $\partial[w]\widehat Y_{il} x\in s_i s_l H^*$。额外项用 $M Y_{il}x\in s_i s_l E_i$。

这就完成了较低次数对整个迹项的控制。所有常数只需在固定次数、固定正规微分阶数上有界。由半径方程中的显式 $\eta$ 因子，此处的使用始终下降一个次数，因而 (3)–(5) 得证。
