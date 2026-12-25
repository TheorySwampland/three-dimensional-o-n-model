# 逐阶磁矩的线性方程与裁剪条件

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 的标度协变磁场极限，协方差 $\delta_{ij}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触项。以下只加一项有限矩阵条件。若对每个固定偶数 $K\ge4$ 成立，则全部分离磁矩及场律共形协变。检验 $K$ 只用至 $2K$ 阶的真实磁矩和若干确定窗的一阶变分。这里的裁剪估计在 XY 尚待证明。

思路是只测试一个有限次数多项式的响应，直接在这个次数以内解线性方程。对解按每个单项式涉及的格点分摊，局部项用[分区单色](color.md)和[两镜面估计](../concentration/point.md)处理。立方盒固定，采样只有一个尺度。无须真场 Markov、接缝紧性、正边界、扭转曲率、错配输入或全似然得分。

## 一张实数表

固定坐标方向 $e$。在 $Q_1=[-1,1)^3$ 以边长 $r=1/N$ 的小立方体中心组成表 $D$，$N$ 为二幂。对一个固定有限的坐标长方体分区，在每区取一个颜色 $a(z)\in\{1,2\}$。分区、颜色不随 $N$ 改变。用逐坐标偶、紧支光滑、再生仿射函数的[采样窗](../separated/laplace.md#一张有限的观测表) $\psi$，写 $\psi_z(x)=r^{-3}\psi((x-z)/r)$。只读一列实变量
$$
  X_z(h)=r^\Delta\Phi_h^{a(z)}(\psi_z),\qquad
  Y_z(h)=X_z(h)+\xi_z ,
$$
其中 $\xi_z$ 为相互独立且与磁场独立的标准实高斯，$X_z,Y_z$ 指 $h=0$。$\Phi_h$ 是沿 $e$ 的特殊共形拉回，单腿导数是 $r^\Delta\Phi^{a(z)}(\dot\psi_z)$，这里
$$
  \dot\psi_z=-\operatorname{div}((2(e\cdot x)x-|x|^2 e)\psi_z)
                           +2\Delta(e\cdot x)\psi_z .
$$
这仅是对测试的操作。缩至某个坐标子表 $J\subset D$ 时直接丢掉其它格。

对非负整数多重指标 $\alpha$，$|\alpha|=\sum_z\alpha_z$，$\alpha!=\prod_z\alpha_z!$。用有限阶 Appell 多项式
$$
   A_\alpha(y)=\sqrt{\alpha!}\,[t^\alpha]\,
          \frac{\exp(t\cdot y)}{\mathbb E\exp(t\cdot Y)}.
$$
若 $\alpha$ 支在 $J$，改在 $J$ 上定义得到同一个多项式。方程只取 $2\le |\alpha|\le K$ 的偶数总次指标，且支撑含于给定的 $J$。定义
$$
 \begin{aligned}
  G_J(\alpha,\beta)&=\mathbb E[A_\alpha(Y)A_\beta(Y)],\\
  w_J(\alpha)&=\left.\partial_h\mathbb E A_\alpha(Y(h))\right|_0
    =\sqrt{\alpha!}\,[t^\alpha]\left.\partial_h
                     \log\mathbb E e^{t\cdot X(h)}\right|_0,\\
  c_J&=G_J^{-1} w_J .
 \end{aligned}                                                       \tag{1}
$$
等式按形式幂级数即可。$G_J,w_J$ 都是全表的限制，$c_J$ 在表外补零记作同一个符号。

## 只需检查一个差

记
$$
  J(z,M)=\{x\in D:|x-z|_\infty\le Mr\},\qquad
  \lambda_z(\alpha)=\alpha_z/|\alpha|,\qquad
  b_{z,J}(\alpha)=\lambda_z(\alpha)c_J(\alpha).
$$
取固定二幂 $C_0$ 充分大，只依赖采样窗的支撑。一个充分条件为存在 $\epsilon(M)\to0$，对每个 $z$ 及每个二幂 $1\le M\le N/C_0$，
$$
    \boxed{\qquad
    \|b_{z,D}-b_{z,J(z,M)}\|_{\ell^1}
           \le r M^{-(2-q)}\epsilon(M).
    \qquad}                                                        \tag{2}
$$
允许 $\epsilon$ 依赖固定分区、颜色和 $K$。只在一列 $N\to\infty$ 上成立即可。还可对每个 $M$ 在内区及沿界面厚度 $O(Mr)$ 的带中分别按中心取平均，需在证明中逐个宽度对两相邻尺度的差取相同分区的平均。文末给出更弱的一项加权和。

## 线性方程的性质

给定噪声 $\xi$ 对磁场取平均，有
$$
     \mathbb E[A_\alpha(Y)\mid\xi]
          =\sqrt{\alpha!}\,[t^\alpha] e^{t\cdot\xi-|t|^2/2}.
$$
右侧是归一 Hermite 多项式，故 $G_J\ge I$。偶次 Appell 多项式连同常数恰张成全部次数不超过 $K$ 的反号偶多项式，因为最高项为 $y^\alpha/\sqrt{\alpha!}$，且每个非恒定项均值为零。由 (1)，对所有这些测试 $P$ 有
$$
 \left.\partial_h\mathbb E P(Y(h)|_J)\right|_0
    =\mathbb E[P(Y|_J) S_J(Y)],\qquad
       S_J(Y)=\sum_\alpha c_J(\alpha) A_\alpha(Y).
                                                                         \tag{3}
$$
每个单项式的所有固定阶矩一致有界，用磁窗的 Wick 界及独立噪声即可。$S_J$ 的定义只涉及 (1)。

若 $J=J(z,M)$，在坐标 $x=z+r u$ 中以 $u$ 的原点代替特殊共形速度的中心。两速度之差为平移、旋转、共同伸缩的一阶和，对整个表的联合律导数为零。故 $w_J$ 恰为格心坐标中相应导数的 $r$ 倍，见[窗口标尺](../separated/laplace.md#窗口的准确标尺)。特别是 $M=1$ 时 $\|b_{z,J}\|_1\le C_K r$，由 $G_J\ge I$ 及有限个窗的导数矩得到。

若整个 $J$ 同色且过 $z$、法向为 $e$ 的空间反射 $\sigma_z$ 保持此表，$G_J$ 在同时反射两指标下不变，$w_J$ 在反射下反号。于是 $b_{z,J}(\sigma_z\alpha)=-b_{z,J}(\alpha)$。这里 $\sigma_z$ 只置换格子，$\lambda_z$ 对此置换不变。

## 对一个探针逐项计价

取至多 $K$ 个两两分离的光滑实测试 $f_j$，数目为偶数，支在 $Q_{1/2}$ 中各自所需颜色的区域内部。定义
$$
      P_N(Y)=\prod_j\left(\sum_{x\in D}
                         r^{3-\Delta} f_j(x)Y_x\right).
$$
每个格子最多出现在一个因子中，所以 $\mathbb E P_N(Y(h))$ 正是经 $f_{j,N}=\sum_x r^3 f_j(x)\psi_x$ 测试的分量磁矩。仿射再生保证 $f_{j,N}\to f_j$ 于 $C^1$，故其导数也给所求连续响应。以下常数允许依赖 $K,\psi$ 及这些固定测试。

任意指标以及第二行所述同色局部指标分别有
$$
 \begin{aligned}
 |\mathbb E[A_\alpha(Y)P_N(Y)]|&\le C r^q,\\
 |\mathbb E[(A_\alpha(Y)-A_{\sigma_z\alpha}(Y))P_N(Y)]|
       &\le C r^q M r\qquad
   (\operatorname{supp}\alpha\subset J(z,M)\text{ 且镜像也在同色表内}).
 \end{aligned}                                                        \tag{4}
$$
第二行要求原表这两个指标的所有格均为同一颜色。重要的是常数中没有额外的 $M$ 次幂。

先把 $A_\alpha(Y)$ 按生成函数分为磁 Appell 多项式和噪声 Hermite 多项式的乘积之和。所有低阶磁系数一致有界。噪声次数为零的一项是非恒定的磁 Appell 多项式，均值为零。对其中各普通单项式用[跨组配对](../../os/cluster.md)，无论位置如何，每根跨入探针的磁腿至多付 $C r^\Delta$，至少两根跨腿，表内配对只付常数。得第一行。第二行的对应多项式相差一次空间反射。用[两张平行镜面 (2)](../concentration/point.md#双镜不等式)，将小端各腿折到同侧，用第二张镜面离第一张距离 $s=(M+C_\psi)r$，$C_\psi$ 上盖 $\psi$ 的支撑半径。把两次平移差移到探针的大指标上盖后，有一枚探针腿留在厚度 $O(s)$ 的薄片。由[薄片积分 (3)](color.md#把刚性平移移到探针的切口)，无论它与何腿配对都多得 $O(s)$。小端每条窗折后仍是固定倍个半径 $O(r)$ 窗的部分之和，故同组配对仍付常数，跨组每腿仍付 $C r^\Delta$。这一论证保留了各小窗实际的半径 $r$。

噪声次数为 $l\ge1$ 时，Hermite 正交和探针格子的不重复要求至少出现 $l$ 个指定的探针噪声系数，付 $C r^{(3-\Delta)l}$，剩余噪声平均后只剩磁窗。$l=1$ 时两端磁次数均奇，至少还有一根磁腿穿过两组，另付 $C r^\Delta$。$l\ge2$ 时平凡矩足够。这些项都是 $O(r^3)$，因 $q<2$，也满足第二行。此步允许局部表和探针使用同一份噪声。

## 合计

令 $M_*=N/C_0$。由 $\sum_z\lambda_z(\alpha)=1$，
$$
 c_D=\sum_z\left[
 b_{z,J(z,1)}
 +\sum_{M=2,4,\ldots,M_*}
       (b_{z,J(z,M)}-b_{z,J(z,M/2)})
 +(b_{z,D}-b_{z,J(z,M_*)})\right].
$$
前两种项在尺度 $M$ 记作 $v_{z,M}$，首项取 $M=1$。由 (2)
$$
    \|v_{z,M}\|_1\le r M^{-(2-q)} d_M,\qquad
    d_1=C_K,\qquad d_M=\epsilon(M)+2^{2-q}\epsilon(M/2)
                  \quad(M\ge2).
$$
除去 $O(MN^2)$ 个靠近分区界面或外盒边界的中心，$v_{z,M}$ 在 $\sigma_z$ 下反号，所以配对时可以先取 (4) 第二行的一半。例外中心只用第一行。由 (3)、(4)，该尺度全体项对探针响应的贡献绝对值至多
$$
     C r^{q+1} M^{-(2-q)} d_M
           \big[N^3 M r+M N^2\big]
             \le C d_M (M/N)^{q-1}.
$$
因为 $q>1$，此二倍和趋于零。残差项不用镜奇性，由 (2) 及 (4) 第一行给
$$
       C N^3 r^{q+1} M_*^{-(2-q)}\epsilon(M_*)=o(1).
$$
故分离测试的特殊共形响应为零。任意互异点构形可平移伸缩进 $Q_{1/2}$，并取固定小立方体分区在各点附近给出所需颜色。得到所有分离磁矩的一阶恒等式。旋转给其它方向，沿流积分，再由无对角质量和磁指数矩传给场律，同[一阶响应到共形](../separated/ward.md#合计)。$K=2$ 的响应已由二点律给出。

## 可只测一张全表

对固定 $N,K$ 也可只解一次 $c_D$。对每个 $z$，将含 $z$ 的指标分为两类。若原指标及其镜像所有格均在 $D$ 中，且全取同一颜色，并有
$$
           R_{z,\alpha}=1+N\max_{x\in\operatorname{supp}\alpha}|x-z|_\infty
                              \le N/C_0 ,
$$
记为好，其余为坏。好类在该反射下封闭。写 $b_z=b_{z,D}$。以下单项非负和也是充分条件，
$$
 \boxed{\quad
 \sum_z\left[
   \sum_{\alpha\text{ 坏}} |b_z(\alpha)|
    +\sum_{\alpha\text{ 好}}
       \left(\frac{R_{z,\alpha}}N|b_z(\alpha)|
                    +|b_z(\alpha)+b_z(\sigma_z\alpha)|\right)
       \right]=o(N^q).
 \quad}                                                              \tag{5}
$$
坏项和好项的镜偶系数用 (4) 第一行。好项在配对中再减去镜像，用 (4) 第二行。于是探针响应由左边乘 $C N^{-q}$ 上盖。这里对跨色界面的小簇直接付全值，对单色小簇只测相对半径及镜偶余项。也可直接在前节采用加权和 $\sum_{M,z} w_{z,M}\|v_{z,M}\|_1+\sum_z\|b_{z,D}-b_{z,J(z,M_*)}\|_1=o(N^q)$，其中同色对称窗口取 $w_{z,M}=M/N$，其余取一。

在原格上，所有 (1) 的项都只需读通常的磁窗和一阶变分窗。先固定有限表再送格距，由已有磁矩收敛和 $G_J\ge I$，上面两个裁剪检验中的每个有限数均收敛。条件中取极限后再送 $N\to\infty$ 即可，未要求两种尺度同时变化。
