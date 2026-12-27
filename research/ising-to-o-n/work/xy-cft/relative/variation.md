# 驻定弧的势转移与整格插入公式

**研究推导，待复核。** 使用[驻定根方程](formal.md)、[正式标记](lift.md)、[分离乘积](product.md)、[整格势实谱](../modulus/packet.md)、[位移生成元和多点上盖](../weakform/digit.md)。固定共形磁聚点，内部及空间群 $B$ 取两色带符号置换与立方群。每个势系数都在 $\mathcal S_\infty^B$ 中，即具有[全部有限实矩的多项式层尾](graded.md#按阶的空间)并保持这些对称。下文只对已给的**驻定**弧证明响应公式，尚不构造产生弧的邻域解析坐标。

## 记号与结论

$\mathscr L$ 为正式反向预测，$\nu$ 为归一不变泛函。定义
$$
       \mathscr P H=\sum_{e\in J_b}\mathscr L\tau_e H,\qquad
       (\partial_c H)(A)=\sum_{x\in\mathbb Z^3}
                 \big((\tau_x H)(A^{0=c})-(\tau_x H)(A^{0=a})\big).
$$
$a$ 是固定参考字母，$\partial H$ 取全部 $c$。对半宽 $r$ 的柱项只须 $O((1+r)^3)$ 个平移，每次单点代入在各 $L^p$ 中有界，故根梯度 $\partial$ 在 $\mathcal S_\infty$ 上连续。$D_V\mathscr L$ 只微分后验中的势，方向为 $V$；可以另添一个平方为零的参数来定义。$\mathscr J_\lambda=J_\lambda\mathscr P_\lambda$ 表**局部测试**的正式能量读数，$\mathscr P_\lambda$ 在此是 $\mathscr L$ 的圈投影，与整格势算子 $\mathscr P$ 不同。

在任一驻定有限代数上有以下结论。

* $\partial r=0$ 蕴含 $D_r\mathscr L=0$ 及 $\partial\mathscr P r=0$。零根梯度无需转写成逐项的局部散度。
* $\mathscr P$ 在 $\mathcal S_\infty^B$ 中有围绕一的正式投影 $P_{\rm c}$，保持 $\ker\partial$。记 $\mathcal E_3=E_3^B$。有
$$
     \boxed{\quad
        \mathscr J_3:\operatorname{im}P_{\rm c}
                       \simeq\mathcal E_3\otimes\mathcal A,\qquad
        \mathscr J_3\mathscr P H=U_3\mathscr J_3 H
                                 \quad(H\in\operatorname{im}P_{\rm c}).
          \quad}                                                   \tag{1}
$$
  $U_3$ 是[局部标记 (7)](lift.md#驻定有限代数的标记)的幂零修正倍率。所有低于三的正式读数在这一像上为零。
* 取 $\mathcal A_+=\mathbb k[t]/(t^{m+1})$，$m\ge1$，$\mathbb k=\mathbb R$ 或 $\mathbb C$。设一份模 $t$ 为实基场的势 $h(t)$ 在这份代数上满足[驻定根方程 (3)](formal.md#输入的精确意义)。将右端对象降到 $\mathcal A=\mathbb k[t]/(t^m)$，置 $V=h'(t)$、$V_0=P_{\rm c}V$。则 $\partial V_0=\partial V$，并且
$$
        \boxed{\quad
           \frac{d}{dt}\nu_+(F(t))
                =\nu(F'(t))+\sum_{x\in\mathbb Z^3}
                                  \nu\big(F(t)\tau_x V_0\big).
               \quad}                                              \tag{2}
$$
  对每份固定 $F$，和在每个系数上绝对收敛。$V_0$ 可换成同一中心像中根梯度相同的任意代表。它在 $\nu$ 下的均值为零，故 (2) 中不再减去平均。这里 $d/dt$ 是参数微分，$\partial$ 始终是根改字差。

## 整格势在所有有限矩的谱尾

先加强[整格势的二阶展开 (1)](../modulus/packet.md#结论)。记实部为 $\mathcal P$，$G$ 为[真实格胞核变分](../modulus/label.md#在真磁场上实现固定字母)的一步。对等变的零和局部核 $V$，记 $|V|=\sum_c |V_c|$，$\|V\|_{p,1}=\||V|\|_p$。已有 $\|GV\|_{2,1}\le\rho\|V\|_{2,1}$，$\rho<1$。逐位置概率变化还给
$$
           |GV|\le \kappa\sum_{e\in J_b}|V_e|,
                     \qquad \kappa=C b^{h_0-3}.                   \tag{3}
$$
$V_e$ 为同一份核在子格胞中的相应实场读数，总和中可保留没有读到的子格胞。常数在选 $b$ 前固定。把格胞用固定 $l$ 色分开，使同色任意两枚的磁支撑可用两个正距的球包住。固定 $b$ 取足够大，$l\kappa b^{3/2}<1/4$。

对任意整数 $p\ge2$，在一种颜色上展开右边的 $p$ 次方。全落在同一位置的项之和至多 $b^3\|V\|_{p,1}^p$。任一混合项按最大因子上盖为有限个 $|V_e|^{p-1}|V_{e'}|$，$e\ne e'$。给定 $\epsilon>0$，
$$
       E[|V_e|^{p-1}|V_{e'}|]
           \le \epsilon\|V\|_{p,1}^p+
                  C_{\epsilon,p,b}\|V\|_{p,1}^{p-1}\|V\|_{2,1}.
$$
确实，两球的条件期望由正隙的径向传递分解成有界的条件平均和一次紧二阶传播，见[球面芽及紧性](../multiplication/uniform.md#结论)；也可直接用该文任意正隙的二阶紧性。两球较近时在同色中一开始加大固定间隔即可。将**输出**用有限分箱投影逼近，在二阶算子范数可任意准，在无穷范数损失至多二，插值得各指定 $L^p$ 算子小量。有限分箱的部分从 $L^2$ 到 $L^p$ 有界。最后用 Hölder。这里没有断言两球间核从 $L^2$ 到 $L^p$ 本身有界。

先取 $p$ 次根，再对各色作三角不等式。混合项数虽依赖 $p,b$，但两者均已固定，可取 $\epsilon$ 充分小，再对混合范数用 Young，得到
$$
           \|GV\|_{p,1}
                    \le \tfrac12\|V\|_{p,1}+C_{p,b}\|V\|_{2,1}.
$$
联用二阶收缩和对称性保持，有某个 $\rho'<1$ 与 $p$ 无关，使
$$
                     \|G^n V\|_{p,1}\le C_{p,b}(\rho')^n
                                                   \|V\|_{p,1}.   \tag{4}
$$

因此[整格势实谱的 (1)](../modulus/packet.md#结论)在 $\mathcal S_\infty^B$ 上保留同样的有限秩项及一个对全部有限矩通用的指数尾。具体地，在该文[传播的 (5)、(6)](../modulus/packet.md#先取一只局部输入)中，用[球面传播的 $L^p$ 版](../weakform/digit.md#实段的空格)估计 $H'_{k,i}$，在高于三的首层以前固定 $3<\alpha$，得 $C_p(R/(b^k\delta))^\alpha\|F\|_p$。其余条件平均均为 $L^p$ 收缩，$\|I(V)\|_p\le C_\kappa\|V\|_{p,1}$。把 $V_{k+1}=G V_k+W_k$ 代入 (4) 求和，得所有低投影消失的半宽 $r$ 柱函数满足
$$
             \|\mathcal P^k F\|_p
                    \le C_p(1+r)^C e^{-\epsilon_0 k}\|F\|_p
$$
于整数 $p\ge2$，$\epsilon_0>0$ 可独立于 $p$。将位置求和的每一项 $\mathcal L^k\tau_i F$ 在第 $C_p((1+r)^3+k)$ 层以后用[匹配空间尾](reverse.md#固定输入的空间层尾)，使尾小于 $b^{-3k}e^{-\epsilon_0 k}$ 乘输入范数及可和的空间指数。门槛以前用上式，逐层求和只付固定幂。用[逐层消低投影](../modulus/packet.md#全部层权与右特征映射)完成推广，所需柱右逆在每个实矩中都有界。其它有限矩可用更大的整数矩。柱右逆的非衰减提升级数也因而在 $\mathcal S_\infty^B$ 收敛，实部与原二阶版本相同。

## 正式中心和局部标记的比较

实部的非衰减谱是有限组 $\gamma_\lambda=b^{3-\lambda}$，$\lambda\le3$，实投影记为 $P_\lambda^{\rm pot}$。余项指数降。故在某个 $r_*<1$ 以外，除这些点外有连续预解式。依[正式圈投影](lift.md#驻定有限代数的标记)的有限次乘法证明，$\mathscr P$ 也有相同实点的形式投影及余项。其在 $\gamma_\lambda$ 的像是相应实空间的同秩自由模，作用等于 $\gamma_\lambda$ 乘一份幺幂矩阵。把 $\gamma_3=1$ 处的投影记为 $P_{\rm c}$。若实层空，取该投影为零。对每个 $H$，$\mathscr P^nH$ 是这些有限像上的指数乘多项式之和，加上在 $\mathcal S_\infty^B$ 指数趋零的余项。可由将幂的预解式积分圆移到 $r_*<r<1$ 得到，或对每次正阶插入前后的实部幂逐段展开。

设 $\mathscr J_{\le3}$ 为局部测试的正式低能读数，先不限制标签对称性。由[有限截止的平移生成元 (1)](../weakform/digit.md#平移在低能量商上的作用)，
$$
        \mathscr J_{\le3}(\mathscr P H)=
             \bigoplus_{\lambda\le3} b^{-\lambda} U_\lambda
                       \sum_{e\in J_b}\exp(e\cdot P)\,
                                      \mathscr J_{\le3}(H).        \tag{5}
$$
$P$ 在此是该文的三个平移生成元，右边的直和表示对求和后各能层分别乘对应矩阵。等式按能量为上升三角，对角块为 $b^{3-\lambda} U_\lambda$。因小于三的层对角实值均不为一，$\mathscr P$ 的一处广义特征空间在这些层的读数必全为零。故中心上 $\mathscr J_3\mathscr P=U_3\mathscr J_3$。模极大理想，这个 $\mathscr J_3$ 恰为[实部整格右代表](../modulus/packet.md#全部层权与右特征映射)的逆。两边都是同秩有限自由模，故可逐阶求逆，得 (1)。

## 势的条件协方差

记
$$
         C(F,G)=\mathscr L(FG)-\mathscr L F\,\mathscr L G .
$$
另有省去根输出的 $C_-$，用 $\mathscr L_{-0}$ 代替 $\mathscr L$。则
$$
 \begin{aligned}
         D_V\mathscr L F&=\sum_x C(F,\tau_x V),\\
         D_V\mathscr L_{-0} F&=\sum_x C_-(F,\tau_x V).
 \end{aligned}                                                     \tag{6}
$$
两级数均在全部有限矩的层范数中绝对收敛。若保留 $V$ 的单个指定平移作另一次独立插入，仍是[有界位置项的逐阶微分](graded.md#有限阶混合算子)。在有限盒先作这一求导，商法则给条件协方差。放开盒传到极限时，指定平移的有限盒项求和等于整格方向的导数。以下说明没有远处漏项。

以 $C_n$ 记取输出 $B_n$、势中心取 $\bigcup_{w\in B_n}I_w$ 的有限近似，允许省去根。对 $x$ 在这些势中心内，$C_n(F,\tau_x V)$ 在任一固定输出范数中对 $(1+|x|)$ 有**一致于 $n$** 的任意负幂上盖，所需输入范数可依赖该幂。这是[分离乘积 (1)](product.md#一次后验的分离乘积)的同一证明。先以 $s=(1+|x|)^{1/6}$ 截断所有局部项，按[截断算子的共同上盖 (5)](graded.md#有限阶混合算子)控制误差。若 $n>C(1+|x|)^3$，已可先到极限，指数尾一致。若 $n$ 在该门槛以内，直接按分拆求和，体积费用只是 $|x|$ 的多项式。两标记间以根为心的中间固定比例环带在 $B_n$ 内，因为 $|x|_\infty\le b n+(b-1)/2$。在此环带仍可于有限个插入间取宽度至少 $c|x|_\infty$ 的空档，按[匹配分隔](matched.md#结果)处理。省根时它在内端，不影响条件。因此有可和的共同上盖，得 (6)。

对任意固定位置 $x$，用[单点 Bayes 公式 (5)](formal.md#条件算子与两种消去)，有
$$
 \frac{ C_-(K_0(c\mid A),\tau_x V)}
          {\mathscr L_{-0}K_0(c\mid A)}
       =(\mathscr L\tau_x V)(Y^{0=c})
                           -\mathscr L_{-0}\tau_xV .
$$
归一分母实部至少是固定正数，其逆按[形式条件算子](formal.md#条件算子与两种消去)的实乘子及有限幂零展开使用。以 $c$ 和 $a$ 相减，再对位置求和，$x=bj+e$ 的项按[一步平移 (2)](formal.md#输入的精确意义)分组，得到
$$
          D_V \log\frac{\mathscr L_{-0}K_0(c\mid A)}
                           {\mathscr L_{-0}K_0(a\mid A)}
                                    =\partial_c\mathscr P V .     \tag{7}
$$
在 (7) 中微分的是给定势定义的后验。并不要求沿 $V$ 移动后仍满足驻定根条件。

## 零根梯度的整格方向

给 $r\in\mathcal S_\infty$ 且 $\partial r=0$，可逐个有限代数系数处理。令
$$
           R_D(A)=\sum_{x\in B_D}(\tau_x r)(A),\qquad
           R_D^{\rm out}=E_q[R_D\mid A_{B_{\lfloor D/2\rfloor}^c}] .
$$
对于每个固定 $p,N$，
$$
                    \|R_D-R_D^{\rm out}\|_p
                                \le C_{p,N}(1+D)^{-N}.            \tag{8}
$$
给定所列外部，独立重抽内部得到 $A'$。两份完整表同律且只相差有限处。[单点改写求和](../modulus/letter.md#商上的作用)给全部平移之差的和为零。事实上单点可用的满测集对有限改写仍是满测，只因每位条件概率有正下界。对可数个有限步骤取交后可逐个改写，整个路径至多付有限次加法。对两个**真实端点**，$x\notin B_D$ 的差在第 $l$ 层必须有 $l\ge D/2$ 才非零，且至多 $C(D+1+l)^3$ 个平移，按实矩的快速层尾求和。给定 $A$ 后再对 $A'$ 取平均得 (8)。参见[内部重抽](../multiplication/null.md#内部重抽不必逐步估计概率比)。没有对改写中间状态的密度比取定量上盖。

断言 $D_r\mathscr L F=D_r\mathscr L_{-0}F=0$。由 (6) 只须对固定有界柱 $F$ 证 $C(F,R_D)\to0$，省根亦同。先取 $n=\lceil C(1+D)^3\rceil$ 做有限盒近似，误差按 (6) 证明中的空间尾趋零。为明确此步，$x\in B_D$ 的每一项先在 $(1+D)^{1/6}$ 截断 $r$ 和势，截断代价可取任意负幂，再对截后的 $O((1+D)^3)$ 项用高层指数尾。

在有限盒中把 $R_D$ 换成 $R_D^{\rm out}$，由 (8)、Hölder 和分拆公式，误差即使乘上 $n$ 的任何固定幂仍趋零。这里有限阶插入项的真实矩足够，$R_D^{\rm out}$ 不要求有界或是局部函数。随后将有限多个势插入都截在 $(1+D)^{1/6}$，保留的余项仍是任意负幂。在根和 $B_{D/2}^c$ 之间对每个分拆后的混合累积量取空档。内外两组各自的测试可以有任意固定高阶矩。条件联合律与条件积之差对这种乘积的费用仍指数小。确切地，用两测度的和控制其差的全变差测度，先以 Cauchy 取出条件总变差的平方根，再以 Hölder 在真实输出下平均。两组的剩余平方矩在条件积下也是各自条件矩的乘积，按条件 Jensen 和 Hölder 上盖。$R_D^{\rm out}$ 的各阶范数至多 $C_p(1+D)^3$，位置数也仅为多项式。按 (1) 证明中的内外独立相消，余量趋零。这证明断言，连续性再放开 $F$。由 (7) 得
$$
            \partial r=0\quad\Longrightarrow\quad
                    D_r\mathscr L=0,\qquad
                    \partial\mathscr P r=0 .                     \tag{9}
$$

由此所有非衰减投影都保持 $\ker\partial$。确实对 $r$ 在这个核中，每个 $\partial\mathscr P^n r$ 都为零。其有限指数多项式展开中，逐次从最大实指数和最高次数取极限，各系数都必须为零。故每个投影项及它的整条幺幂链都在核中。去掉中心以后，$(\mathscr P-1)^{-1}$ 也保持核。在大于一的各个有限像中直接取有限幺幂多项式，在衰减余项上用负的 Neumann 和。根梯度连续，故可以取极限。

## 由势的一次微分得到体积和

在所给驻定弧上取参数微分，从 $\mathcal A_+$ 降至 $\mathcal A$。由 (7)，同一根条件比的两种读法给
$$
                \partial(\mathscr P-1)V=0,\qquad V=h'(t).
$$
由 (9) 后的逆保持核，$\partial(V-P_{\rm c}V)=0$。故 $D_V\mathscr L=D_{V_0}\mathscr L$。这里 $V_0$ 可以再加上任意属于 $\ker\partial$ 的中心项。

给任一中心势 $H$，由 (5) 低层全零，特别是 $\nu H=0$。定义
$$
                         D_H(F)=\sum_x\nu(F\tau_x H).
$$
可将 $F$ 换成 $F-\nu F$。由[任意整数位置的两点上盖 (5)](../weakform/digit.md#任意整数位置的乘积和差分)，对某个 $\epsilon>0$ 有
$$
            |\nu(F\tau_x H)|
                \le C(1+\log(2+|x|))^C (1+|x|)^{-3-\epsilon}
                                          |F|_{p,m}|H|_{p,m} .    \tag{10}
$$
因去掉真空后的 $F$ 有正能量下界，$H$ 的下界是三。有限个近项用连续乘法。因而 $D_H$ 连续，且 $D_H(1)=0$。用 (6) 及 $\nu\mathscr L=\nu$，直接分组得
$$
                D_H(F)-D_{\mathscr P H}(\mathscr L F)
                                      =\nu(D_H\mathscr L\,F).      \tag{11}
$$
右侧 $D_H\mathscr L$ 表势方向微分，左侧 $D_H(F)$ 才是体积和。左边第二项按 $x=bj+e$ 分组以前的级数也绝对可和，因为它是 (10) 的级数减去 (6) 中的条件协方差级数。

若同时 $\partial H=0$，则 (9)、(11) 给
$$
                 D_H(F)=D_{\mathscr P^n H}(\mathscr L^n F).
$$
中心上 $\mathscr P^n H$ 只多项式增长，而 $\mathscr L^n F-\nu F$ 按[正式反向迭代](formal.md#单点条件缺陷沿祖先上推)在所需范数中指数趋零。因此 $D_H=0$。特别，$\mathscr P V_0-V_0$ 在中心及梯度核中，故 (11) 给
$$
               D_{V_0}(1-\mathscr L)=\nu(D_V\mathscr L).
$$
另一方面对 $\nu_+\mathscr L_+=\nu_+$ 求导，令 $\dot\nu$ 表只对泛函微分再按 $\mathcal A$ 线性延伸，得到完全相同的方程。两份在常数上都为零。[中心化逆](reverse.md#驻定有限代数)或直接用 (6) 的上游正式迭代可知它们相同。最后加上被测函数自己的微分，得 (2)。

若需代表 $V_0$ 在正式中心上严格固定，仅由根梯度相等还不能把 $\mathscr P V_0-V_0$ 直接置零。[维三中心中的取补](../multiplication/quotient.md)给使用已知低阶配对的单独步骤。把 (2) 用于正在缩小的物理标记时，仍须计算格和与连续积分的差及插入靠近各腿时的有限部。本页的绝对收敛先对固定字母测试取，不声称碰撞后一致可和。
