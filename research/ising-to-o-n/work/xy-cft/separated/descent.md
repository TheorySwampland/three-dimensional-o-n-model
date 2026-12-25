# 真实报告上得分导数的伸缩与转动

**条件推导，待复核。** 在三维临界自由 XY 的尺度协变磁极限上，取 $1/2<\Delta<1$。假设[完整场的两种幂界](../mirror/transfer.md#结论)与[真实报告的梯度局域化](../coboundary/gradient.md#局域化结论)。这里只用满空间的等距网格，在任意共同平移、转角和尺度下取同一个噪声模型。目标是绕开[沿直线填入报告](laplace.md#屏蔽只测一个梯度)造成的错配。以下直接计算平移真场时，局部得分的梯度与磁窗速度配对的渐近式。**三阶留下一个纯迹项，尚未证明它为零。**

## 记号与结论

用[平滑窗 $\psi$ 和独立 Laplace 型噪声](laplace.md#一张有限的观测表)。令 $r=e^t>0$，$O\in O(3)$，$x\in\mathbb R^3$。下标 $i=(h,a)$ 由 $h\in\mathbb Z^3$ 和内部坐标 $a\in\{1,2\}$ 组成，写 $u_i=Oh$。置
$$
 X_i=r^{\Delta-3}\int \Phi^a(y)\psi(O^{-1}(y-x)/r-h)\,dy,\qquad
 Y_i=X_i+\xi_i .
$$
这里 $X$ 取决于 $x,r,O$。每个有限集合 $D$ 用**单位网格**上的特殊共形得分 $S_{D,O^{-1}e}$，方向为固定物理向量 $e$ 在网格上的坐标。实际尺度、位置和朝向的得分是 $r S_{D,O^{-1}e}$，因为改变变形中心只差无穷小相似。用
$$
 H_{i_1\ldots i_p}(e)=\lim_{D\uparrow\mathbb Z^3}
 E_\xi\,[\partial_{y_{i_1}}\cdots\partial_{y_{i_p}} S_{D,O^{-1}e}(Y)]
                       \qquad(p\ge1)                                  \tag{1}
$$
表示对噪声积分后的极限，$D$ 取立方盒。这里没有定义全空间的得分本身。

若 $W$ 是 $p$ 形式，约定 $(\iota_{v_1\wedge\cdots\wedge v_{p-1}}W)(v)=W(v_1,\ldots,v_{p-1},v)$。以下 $d$ 只对 $x$ 微分。令 $I=(i_1,\ldots,i_p)$，$V_I=u_{i_2}\wedge\cdots\wedge u_{i_p}$，星号限制第一点的格号为零，其内部坐标仍求和。定义
$$
 A_p(e,v)=r^p\sum_I^* H_I(e)
           (\iota_{V_I}(dX_{i_1}\wedge\cdots\wedge dX_{i_p}))(v),
           \qquad p=1,2,3,\qquad A_4=0 .                          \tag{2}
$$
特别地 $A_1(e,v)=r\sum_{a=1}^2 H_{(0,a)}(e)\partial_v X_{(0,a)}$，正是网格求和中每个格的真场平移导数项。

对 $w\in C_c^\infty(\mathbb R^3)$、$F=\cos\Phi(f)$、$f\in C_c^\infty(\mathbb R^3;\mathbb R^2)$，写
$$
 \langle U\rangle = \int_{O(3)}\int_{\mathbb R^3}
             w(x)\operatorname{Cov}(U(x,r,O),F)\,dx\,dO ,
 \qquad M_p(e,v)=\langle A_p(e,v)\rangle ,
$$
其中 $dO$ 为 Haar 概率。将 $M_p$ 看作矩阵，第一坐标为 $e$。取 $0<\eta<\min(2\Delta-1,1-\Delta)$。则存在标量 $c(w,F)$，使得
$$
 \boxed{\quad M_1=r^3 c(w,F)\,\mathrm{Id}+O_{w,F}(r^{3+\eta}),
 \quad M_2=-4r^3 c(w,F)\,\mathrm{Id}+O_{w,F}(r^{3+\eta}),
 \quad M_3=12r^3 c(w,F)\,\mathrm{Id}+O_{w,F}(r^{3+\eta}).\quad}      \tag{3}
$$
因此在每单位体积 $r^{-3}$ 个格的求和中，全部无迹项消失。此处只论局部体积项，有限域的边界另需处理。

## 极限及链式法则

给出对局域化前提的确切要求。在单位网格真实输入上，两个中心相同或相距 $O(M)$ 的边长 $\asymp M$ 盒，只要都包含以 $i$ 为心的半径 $cM$ 盒，其 $\partial_{y_i}S$ 之差在任意固定 $L^s$ 中为 $O_{k,s}(M^{-k})$，每个 $k>0$。这里及以下 $c>0$ 固定。该版本由[梯度估计的证明](../coboundary/gradient.md#局域化结论)直接给出，对两盒都先比到同一小内盒即可。所用单小块条件总变差只在等距完整内环上要求。

同一结论可再取任意固定次数据微分，指标可以在大盒内任取，约定缺失的坐标给零。事实上[数据界 (1)](laplace.md#得分及其单格梯度有一致数据界)对任意固定阶导数仍是 $C_p M^8$。似然对数的所有正阶数据导数有界，反复微分后每项只有一个速度槽。用步长 $M^{-B}$ 的有限差分逼近附加微分，误差 $O_p(M^{8-B})$。实际报告任意有限个坐标平移向量 $v_j$ 后，密度比至多 $\exp(\sum_j|v_j|)$，故差分中每一项仍有任意幂的误差。先选 $B$，再选局域化幂次。对噪声积分是收缩。

逐二幂取盒，得到 (1) 在所有有限 $L^s$ 中收敛，极限对下标完全对称，与锚点选择无关。更具体地，若第一点为零，从固定小盒开始按半径 $m=1,2,4,\ldots$ 作差，则半径 $m$ 的项支在 $B_{Cmr}(x)$，只含所有 $|u_{i_j}|\le C m$ 的下标，逐项 $L^s$ 范数至多 $C_{k,s,p}m^{-k}$。这同时给出 (2) 的绝对可和性。确实，$r\nabla X_i$ 的 $L^s$ 范数一致有界，$\partial_t X_i$ 和关于 $O$ 的一阶导数的范数至多 $C_s(1+|u_i|)$，由固定光滑窗的磁矩界即可。

当方向在网格坐标中固定时，对 $x,t,O$ 的任一微分 $D$ 有
$$
                        D H_I=\sum_j H_{I,j}D X_j .                  \tag{4}
$$
可在有限盒用链式法则，逐二幂对差项的导数用刚才的高阶数据界。每层多出 $O(m^3)$ 项和至多 $O(m)$ 的因子，在 $r$ 的每个正紧区间绝对可和。若物理方向 $e$ 固定、$O$ 按 $O'=B O$ 变化，$B$ 反对称，则 (4) 另加 $-H_I(Be)$。换锚点时的平移关系也成立。若第一点从 $0$ 改到 $h$，所有格号减 $h$、$x$ 加 $rOh$，实际磁窗保持不变；有限得分按格号平移不变，因为换中心差相似，故 (1) 也不变。

## 配对误差的量级

以下各式以 $r\downarrow0$ 考虑。若一个关于 $x$ 局部的 $O(2)$ 不变量 $U$ 有上述二幂展开，每层含多项式多个读数、逐项范数任意幂快降，则
$$
   |\langle U\rangle|\le C_{w,F}r^{1+\eta}.
$$
若 $U$ 还在绕 $x$ 空间中心反演时变号，则右侧可取 $C_{w,F}r^{2+\eta}$。这正是[磁窗配对 (6)](laplace.md#证明共形律)在有界区域、无测试噪声时的形式，逐层用支撑半径 $Cmr$，再求和。中心反演奇可以分解为对三张正交坐标镜面有指定奇偶性的有限个分量，每个非零分量至少对一张镜面为奇。即使展开项本身没有奇偶性，也可对展开逐项取所需投影。两种界同样适用于 $w$ 的导数，或逐下标平移 $w$ 后对剩余项取绝对值，此时只用 $L^1$ 权重和普通界。

例如 $A_p$ 中 $H_I$ 提供方向的一个负号，$p$ 个 $dX$ 和 $p-1$ 个偏移各贡献负号，故 $A_p$ 中心反演偶。这里反演磁场后把网格号同时换为相反数，$O$ 保持不变。对真实场绕 $x$ 施加任意正交变换，再对方向 $O$ 积分，所得 $\int A_p\,dO$ 按秩二张量变换。因此它的非对角元关于相应坐标镜面为奇，给出
$$
               |(M_p)_{ij}|\le C_{w,F}r^{2+\eta}\qquad(i\ne j).       \tag{5}
$$

## 伸缩递降

置 $\widetilde d=d_{x,t}$，$W_I=\widetilde dX_{i_1}\wedge\cdots\wedge\widetilde dX_{i_p}$，收缩后只读空间切向量。由 Cartan 公式和 (4)，
$$
 (\partial_t-p)A_p=
 r^p\sum_I^*\iota_{V_I} d\big(H_I\iota_{\partial_t}W_I\big)
 +r^p\sum_{I,j}^* H_{I,j}\iota_{V_I}\iota_{\partial_t}
                     (\widetilde dX_j\wedge W_I).                    \tag{6}
$$
第一项对 $x$ 分部积分，微分移到 $w$，留下 $r$ 乘一个中心反演奇的局部读数。其奇性来自 $H_I$、$p-1$ 个空间微分、$p-1$ 个偏移，而伸缩导数为偶。故配对后是 $O(r^{3+\eta})$。

详算第二项。对 $p+1$ 个点 $i_0,\ldots,i_p$，令 $u_a=u_{i_a}$，现在以 $i_0$ 为锚，$u_0=0$。对 $a=0,\ldots,p$ 令
$$
 b(a)=\min\{j:0\le j\le p,\ j\ne a\},\qquad
 V_{\widehat a}=\bigwedge_{j\ne a,b(a)} (u_j-u_{b(a)})
$$
按递增顺序取楔积。将原式中附加的 $j$ 依次指定为 $i_a$，其余按序填入 $I$，平均这 $p+1$ 个相等的求和。移动微分 $\widetilde dX_{i_a}$ 至原序产生 $(-1)^a$，$H$ 保持不变。原锚点的位置为 $x'=x+ru_{b(a)}$。故 $dx'=dx$ 在固定 $t$ 时成立，原来保持 $x'$ 不动的时间速度在新坐标为
$$
                    \partial_t-r u_{b(a)}\cdot\nabla_x .
$$
权重 $w(x+ru_{b(a)})$ 可换回 $w(x)$，总误差在配对后为 $O(r^{3+\eta})$。确实，乘权前的项中心反演偶，权重的一阶 Taylor 项多乘 $r u_{b(a)}$，其求和变成奇读数，故费用 $O(r\,r^{2+\eta})$。二阶积分余项用普通界，费用 $O(r^2r^{1+\eta})$。偏移的固定幂次都由二幂快降吸收。重编号后第一点若改变，仍可直接把 $H$ 按新锚点作二幂展开。

由单纯形边界恒等式
$$
        \sum_{a=0}^p(-1)^a V_{\widehat a}=0
$$
（展开 $V_{\widehat0}$ 即得），共同的 $\partial_t$ 部分消失。余项只有 $a=0$，且 $u_1\wedge V_{\widehat0}=u_1\wedge\cdots\wedge u_p$。因此
$$
       (\partial_t-p)M_p=-\frac{M_{p+1}}{p+1}+O(r^{3+\eta}),
                        \qquad p=1,2,3 .                            \tag{7}
$$
这里 $p=3$ 的四个空间微分在三维为零。

## 转动排除二阶及三阶的无迹部分

令 $e_j$ 为坐标基，$B$ 为实反对称矩阵，$O(s)=\exp(sB)O$。只需对 $A_1$ 重复 (6)。定义
$$
 T_{e i;jk}=\left\langle r^2
     \sum_{a=1}^2\sum_l H_{(0,a),l}(e)(u_l)_i
               (dX_{(0,a)}\wedge dX_l)(e_j,e_k)\right\rangle .
$$
$T$ 关于最后两个指标反对称，$M_2(e,e_k)=\sum_i T_{e i;ik}$。由 Haar 不变，$\partial_s A_1$ 在零点的配对为零。方向微分给 $-M_1(Be,e_k)$。在其余项中把 (6) 的 $\partial_t$ 换为 $\partial_s$，没有外因子 $r$ 的微分。$\partial_s X$ 与 $\partial_t X$ 同为中心反演偶，故分部积分与权重余项估计相同。换锚点给出的速度修正现在为 $-r Bu_l$。因此
$$
       M_1(Be,e_k)=-\tfrac12\sum_{i,j} B_{ji}T_{e i;jk}
                                   +O_B(r^{3+\eta}).
$$
取 $B=e_j\otimes e_i-e_i\otimes e_j$，再令 $k=i$ 对 $i$ 求和。右边用 $T_{e j;ii}=0$ 和 $T_{e i;ji}=-T_{e i;ij}$，得到
$$
           M_2=2(M_1^{\mathsf T}-\operatorname{tr}(M_1)\,\mathrm{Id})
                         +O(r^{3+\eta}).                            \tag{8}
$$

从 $p=3$ 向下依次积分 (7)，得固定矩阵 $C_j$ 使
$$
 \begin{aligned}
 M_3&=r^3 C_3+O(r^{3+\eta}),\\
 M_2&=r^2 C_2-\tfrac13r^3 C_3+O(r^{3+\eta}),\\
 M_1&=r C_1-\tfrac12 r^2 C_2+\tfrac1{12}r^3 C_3+O(r^{3+\eta}).
 \end{aligned}
$$
各步只需把方程除以 $r^p$，剩余误差对 $dt=dr/r$ 在零点可积。普通界 $M_1=O(r^{1+\eta})$ 给 $C_1=0$。(8) 的二阶项给 $C_2+C_2^{\mathsf T}=\operatorname{tr}(C_2)\,\mathrm{Id}$，取迹知 $C_2$ 反对称，再由 (5) 知它为零。三阶项给
$$
                   2 C_3+C_3^{\mathsf T}
                              =\operatorname{tr}(C_3)\,\mathrm{Id}.
$$
其反对称部及对称无迹部都为零。这就证明 (3)。

## 剩余标量

从 (2) 可显式写成
$$
 c(w,F)=\lim_{r\downarrow0}\frac1{36}
    \sum_{b=1}^3\sum_{i,j,k}^*
       \left\langle H_{i,j,k}(e_b)
         \det(u_j,u_k,e_b)\,
         \det(\nabla X_i,\nabla X_j,\nabla X_k)\right\rangle .
$$
$H$ 的对称性不能直接消掉此式，交换 $j,k$ 会同时改变两个行列式的符号。对任意固定测试，(7) 给出了该极限存在及 $O(r^\eta)$ 的收敛速度。它没有给出极限值；特别地，单以普通偶界控制三阶项仍不足以推出共形。
