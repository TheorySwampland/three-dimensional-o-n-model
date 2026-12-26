# 每个整数半径的一格响应在重合测试上也有幂次误差

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。本节用[所有半径的超三半下界](../growth.md)，不限制普通纪录，不预设极限场或柱曲率。取固定偶数 $n\ge4$。在前侧放一正一负两条磁腿，在镜侧放其余 $n-2$ 条，正负等数。同侧的位置可任意接近，也不要求测试在对角上消失。

## 从实际表得到的函数

用[两向试验](record.md#纪录及原格试验)的 $D$、$\vartheta$、$K$、$x_i$，将 $R$ 取为任意充分大整数。候选维数 $\delta$ 位于给定有界闭区间，$K$ 按该区间选取。记 $a^2=X_R/R^3,\ l=X_R^{1/3}$。$D$ 划成 $M^3$ 个小立方体，$M$ 用[双向逼近](shuffle.md#两种读法)在 $t=1$ 的值。每胞每色一个号，$v=M^{-3}$，$R/M\asymp l$。

令 $\Omega=D^2\times(\vartheta D)^{n-2}$，取 $\mathbf x\in\Omega$，荷号为 $\varepsilon_i\in\{1,-1\}$。对每个点取对应小胞，令 $Y_i^1,Y_i^2$ 表示该胞两位置的实际输出号，$Y_i^2$ 的上标表示第二色。取
$$
   A_{\sigma,h}(\mathbf x)
       =v^{-n/2}E_{\sigma,h}\!\left[
               \prod_{i=1}^n(Y_i^1+\mathrm i\varepsilon_iY_i^2)
                                      \right]_{\rm dis},\qquad
   K_{n,R}^\delta=\frac R2(A_{+,1/R}-A_{-,1/R}).
$$
下标表示展开乘积后只留同侧不重复使用同一枚号的项。两侧可各自独立平均一次共同内部角。$K_{n,R}^\delta$ 恰是[实际双次数矩阵 (1)](spectrum.md#直接用-walsh-系数的矩阵)的 $(2,n-2)$ 块在固定空间上收缩颜色，再乘 $\sqrt{2!(n-2)!}$，这里没有额外稀释。

设 $z_j=s_j^1+\mathrm i s_j^2$，
$$
 \begin{aligned}
   M_R(F)&=(R^3 a)^{-n}\sum_{\mathbf j}
                  F(\mathbf j/R) E\prod_i z_{j_i}^{\varepsilon_i},\\
   \mathcal L_\delta F
       &=\sum_i \left[(2(e\cdot x_i)x_i-|x_i|^2e)\cdot\nabla_i F
                      +2(3-\delta)(e\cdot x_i)F\right],\qquad e=e_2 .
 \end{aligned}
$$
则对任一 $F\in C_c^2(\Omega^\circ)$，存在固定 $\xi>0$ 使
$$
 \boxed{\qquad
       \left|\int_\Omega K_{n,R}^\delta F-M_R(\mathcal L_\delta F)\right|
             \le C_n R^{-\xi}\|F\|_{C^2},\qquad
       \|K_{n,R}^\delta\|_{L^1(\Omega)}
                      \le C_n(1+\log R)^{C_n}.
       \qquad}                                                     \tag{1}
$$
$\xi$ 对每个固定阶可取同一个数。这里保留的是一次积分和固定阶，未在任意半径声称[整表的条件二阶估计](motion.md)。

## 只用一次积分的配对权

由[两尺度界](../../infrared/scale.md#结论与临界点)及[全半径下界 (1)](../growth.md)，有固定 $\tau>0$，
$$
             c R^{1/2+\tau/3}\le l\le C R^{2/3},
              \qquad R/l^2\le C R^{-2\tau/3}.                     \tag{2}
$$
每次保留的互异标签对应的原格距离与 $l+R|x_i-x_j|$ 一致可比。对 $g(s)=G(\lfloor c_0 s\rfloor e_1)$，$c_0$ 取足够小，置
$$
           W(\mathbf x)=1+\sum_\pi\prod_{\{i,j\}\in\pi}
                          g(l+R|x_i-x_j|)/a^2 .
$$
$\pi$ 取全部完全配对。由[轴向两侧比较](../../infrared/scale.md#自由态与两个方向的反射)，每条边的行积分至多 $C X_{C R}/X_R\le C'$。的确按二幂壳求和，每壳用半径小一固定倍的格点壳质量支付。再用 $G(x)\lesssim(1+|x|)^{-1}$，若限制 $R|x_i-x_j|\le r$，行积分至多 $C r^2/X_R$，$l\le r\le R$。两项也都允许将 $l$ 换为 $1$。因此
$$
   \int_\Omega W\le C_n,\qquad
   \int_{\min_{i\ne j} R|x_i-x_j|\le r} W
                 \le C_n\big(r^2/X_R+(r/R)^3\big).                 \tag{3}
$$
后一式在所限两枚不互配时，先积掉它们各自的配偶再用体积。未乘保留概率的归一真号词，在各标签仍保持原距离的固定比例时，其均值模至多 $C_nW$，由[奇读数比较](../entropy/sign.md)及 Wick。固定附加转角后也成立。

## 整个词的一格估计

将[树边插值](branch.md)直接用于一枚**无条件**标号词。取 $m=\lceil C_n'\log R\rceil$，$C_n'$ 充分大。说明此处无需该文的相对位置幂。

* 一次投影切缝的谱插值先只用有界乘子，未归一的解析盘上界为一，除以 $a^n$ 至多为 $C_n R^{3n/2}$。所以[一次切缝](branch.md#一次切缝的归一界)及[消除异组投影重合](branch.md#只分开移动组与不动组)的 Taylor 余量乘有限个插值算子范数后，仍可小于 $R^{-10}$。在本节 $n$ 固定，所有所需间距均至少 $c l$，由 (2) 远大于 $m^{40}$。
* 以最小生成树的各边位移为坐标。直接对这个标量矩逐坐标插值，不需要取反射平方。虚边的共同平移不改变原格矩。各坐标半宽仍为本边长 $r_e$ 除以 $m^{24}$，所得多项式的总次数至多 $C_n m$。在所有实箱上最大模至多 $C_n W$，由格点上界及 Markov 不等式。对任意两个坐标的二次导数，最大模至多 $C_n m^{C_n} W/(r_e r_{e'})$，一次导数也有相应估计。

对 $0\le h\le m^{-30}$，两向的位移写入这些树坐标后，各坐标的一、二次速度模至多 $C r_e$，因为 $g_{\sigma h}$ 及其参数导数的空间一阶导数都有界。乘入保留概率并对每点保均值取整。由[取整的二阶余项](branch.md#按每个原点保均值取整)，存在 $P_{\sigma}(\mathbf x,h)$ 满足
$$
 \begin{aligned}
 |A_{\sigma,h}-P_\sigma(\cdot,h)|
                &\le C_n R^{-9}+ C_n m^{C_n} W/l^2,\\
 |\partial_h P_\sigma|+|\partial_h^2 P_\sigma|
                &\le C_n m^{C_n} W,\qquad P_+(\cdot,0)=P_-(\cdot,0).
 \end{aligned}
$$
零点用的是同一批未动的标签和插值多项式。$v^{-1/2}a$ 有界。故由 (3)，在 $1/R\le h\le m^{-30}$，
$$
             \left\|K_{n,R}^\delta-
                         \frac{A_{+,h}-A_{-,h}}{2h}\right\|_1
                      \le C_n m^{C_n}(h+R/l^2).                     \tag{4}
$$
同时有 (1) 的第二项。没有对两枚真号的逐样本差作 Taylor 展开。

## 任意小的固定幂步长

记 $\phi_R(y)=z_{\lfloor R y\rfloor}/a$，下标逐坐标取整。在 $A_{\sigma,h}$ 中将每条归一读数 $v^{-1/2}(Y_i^1+\mathrm i\varepsilon_iY_i^2)$ 换为 $\phi_R(g_{\sigma h}(x_i))$ 或其共轭，乘
$(1-Kh)\omega_{\sigma h}(x_i)^\delta$，不再要求标签互异，所得矩记为 $A_{\sigma,h}^0$。则一致于上述 $h$，
$$
                  \|A_{\sigma,h}-A_{\sigma,h}^0\|_1
                                      \le C_n R^{-1/30}.           \tag{5}
$$

取 $r=lR^{1/24}$。在 (3) 的近对区域，两份积分各至多 $C_n(r^2/X_R+(r/R)^3)$，后一份用 $l$ 换成一并用 $g_{\sigma h}$ 一致双 Lipschitz。其余区域的每对位置都相距至少 $c r$，不再有重复标签。

先将每枚真号换为 $4/\pi$ 倍的对应磁分量。由[先抽三条同号腿](grid.md#逐个去掉三个以上同号腿)和[独立集阶乘](../entropy/sign.md#在一个独立集保留阶乘)，每次差至多 $C_n W/r$。具体地，若三终点中两枚或三枚相同，根和那枚出现奇数次的终点配对，多出的两条二点各至多 $C/r$。若三终点都不同，根配其中一枚，另两枚按较远者至根的距离至多损失常数倍来配对，用的是上盖 $g$ 而非二点的反向比较。剩下一条二点至多 $C/r$。其余奇腿直接 Wick，故所有情况均由所述上盖支付。

再依次将每条主磁腿移到 $\lfloor R g_{\sigma h}(x_i)\rfloor$，移动距离至多 $C l$。对这一枚腿单独使用[异组移动](branch.md#只分开移动组与不动组)，半宽可取 $c r/m^{20}$，包含这些位移；用实箱 Markov 不等式得总代价至多 $C_n m^{C_n} W l/r+C_n R^{-9}$。保留概率改为连续位置只付 $C_n W/M$。此时两色可合回对应的复磁腿，独立转角平均后每侧总荷为零。最后 $(4/\pi)a v^{-1/2}=1+O(R^{-1/4})$。由 (2)、(3) 合并即得 (5)。

## 测试上的导数

将 $A_{\sigma,h}^0$ 配上 $F$ 并按各槽换元，得
$$
       (1-Kh)^n M_R\!\left[
           \left(\prod_i\omega_{-\sigma h}(x_i)^{3-\delta}\right)
                       F((g_{-\sigma h}(x_i))_i)\right]
                            +O_n(R^{-1}\|F\|_{C^1}).
$$
这里从格胞平均换到角点，用的是归一磁矩在有界区域的一次总质量上界，由 Wick 和行积分直接给出。取两个方向的差除以 $2h$，共同因子的一阶项消去，余项至多 $C_n(h+R^{-1}/h)\|F\|_{C^2}$。余下首项恰是 $M_R(\mathcal L_\delta F)$。取 $h=R^{-1/64}$，用 (2)、(4)、(5) 即得 (1)，例如可选 $\xi=\min(1/100,\tau/3)$。
