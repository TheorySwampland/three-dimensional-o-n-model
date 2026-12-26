# 光面单点场在有界光向能带上的创建算子

**研究推导，待复核。** 取[楔内高斯场](weyl.md)的设定。以下的能量指 $p=P_v$，用 $F_E=\mathbf1_{[0,E]}(p)$ 表有限能带。所有能带和极限都在整个磁空间上使用。记 $T(t)=e^{itp}$，$\alpha_t=\operatorname{Ad}T(t)$，$\mathcal K=\Pi\mathcal H$ 为单点能量空间。

## 两边的族

用 $W_L(\eta)=W(\eta)$ 表原楔的 Weyl 算子，$\eta\in E_*$。用
$$
          W_R(\eta)=J_W W_L(-J_W\eta) J_W,\qquad
                         \eta\in J_W E_*
$$
表反楔的算子。下标 $L,R$ 只标两类，每类都可作任意实 $v$ 平移。分别有同样的 Weyl 关系、真空高斯律、$\Phi_L(\eta)\Omega=\eta$ 或 $\Phi_R(\eta)\Omega=\eta$，其中 $\Phi$ 是相应自伴生成元。两边之间只先用原楔与反楔对易。

对任意 $0<\delta<D$ 及 $h\in\mathbf1_{[\delta,D]}(p)\mathcal K$，每边各有一份创建算子 $a^*(h)$ 和伴随方向的 $a(h)$，共同定义在 $\mathcal H_{\rm fin}=\bigcup_E F_E\mathcal H$ 上。在各自的一边有
$$
 \boxed{\begin{aligned}
     a(h)\Omega&=0,\qquad a^*(h)\Omega=h,\\
     [a(h),a^*(k)]&=\langle h,k\rangle,\qquad
     [a^*(h),a^*(k)]=0,\\
     \|a^*(h)F_E\|&\le (1+E/\delta)^{1/2}\|h\| .
 \end{aligned}}                                                     \tag{1}
$$
创建算子的 $p$ 转移在 $[\delta,D]$，湮灭算子在 $[-D,-\delta]$。若 $h$ 支在横坐标 $Y\in I$，则在 $\mu(I)$ 上有完全相同的转移，在 $\mu(I^c)$ 上转移为零。未假设 $\mathcal K$ 非零。

## 用真空以外的向量求导

固定任一边的一枚允许实向量 $\eta$。取 $g$ 为 Schwartz 函数，$\widehat g(\lambda)=\int g(t)e^{it\lambda}\,dt$。从有界算子
$$
      B_s(g)=\int g(t)\alpha_t\left(\frac{W(s\eta)-1}{is}\right)dt,
                                     \qquad s\in\mathbb R\setminus\{0\}
$$
出发。积分用强拓扑。先设 $\widehat g$ 支在 $[\delta,D]$。则 $B_s$ 的能量转移在此段，由两端插入谱截断并用 Fourier 支撑直接得到。由同一边任意两个平移时刻的 Weyl 关系，
$$
          \|[B_s^*,B_s]\|\le 2\|g\|_1^2\|\eta\|^2 .
$$
故 $\|B_s F_E\|^2\le2\|g\|_1^2\|\eta\|^2+\|B_s F_{E-\delta}\|^2$，因为 $B_s^*$ 把 $F_E$ 内向量送到 $F_{E-\delta}$。负端点的投影算为零。由递推，对上述 $g$ 及其负频版本均有
$$
       \|B_s(g) F_E\|
                    \le\sqrt{2(1+E/\delta)}\,\|g\|_1\|\eta\| .        \tag{2}
$$

需要强收敛，单凭交换子强趋于零不能递推算子范数的收敛。先把 (2) 延至任意 $\int g=0$ 的 Schwartz 函数，得到
$$
           \|B_s(g)(1+p)^{-1}\|\le c(g)\|\eta\|,                      \tag{3}
$$
$c(g)$ 由固定的有限个 Schwartz 半范数控制。事实上对频率正负半轴各用光滑二进分割到 $|\lambda|\asymp 2^j$，设对应函数为 $g_j^\pm$。将频带缩回固定段，由 $\widehat g(0)=0$ 和两次分部积分，有
$$
          \|g_j^\pm\|_1\le c(g)\min(2^j,2^{-2j}).
$$
套用 (2) 后可求和，得 $F_E$ 上 $c'(g)\sqrt{1+E}\|\eta\|$ 的界。最后按 $1+p$ 的二进段求和得 (3)。

若 $g$ 还在时域紧支，所有被积 Weyl 算子都在同一张平移楔代数 $\mathcal B$ 中。取 $Z\in\mathcal B'$，在 $Z\Omega$ 上可将 $Z$ 移至左侧，于是 $s\to0$ 时 $B_s(g)Z\Omega$ 强收敛到 $Z\widehat g(p)\eta$，用真空上的导数及范数界即可。这些向量中属于 $\operatorname{Dom}p$ 的部分在该图域稠密。确实对 $Z\Omega$ 沿使 $\mathcal B'$ 内移的 $v$ 方向用紧支光滑核作平均，仍取自该代数。作为向量，这给快速下降的 $p$ 乘子，故将任意真空稠密逼近送为图域逼近。最后让核趋向恒等。由 (3) 得 $B_s(g)$ 在 $\operatorname{Dom}p$ 上强收敛。一般零均值 Schwartz 函数用同为零均值的光滑紧支函数在 Schwartz 拓扑逼近，可先截断再用一个固定函数调整积分。这就证明正频带的所需收敛。伴随方向也用同一证明。

## 同侧交换子和数目界

对正频段的 $g$，记 $B_s(g)$ 在 $\mathcal H_{\rm fin}$ 的极限为 $a^*(h)$，$h=\widehat g(p)\eta$，伴随的极限为 $a(h)$。先把这个记法理解成依赖于 $(g,\eta)$。对任两份，同侧差商的交换子逐时刻强收敛至
$$
         2i\Im\langle T(t)\eta,T(t')\zeta\rangle
                 =\langle T(t)\eta,T(t')\zeta\rangle
                    -\langle T(t')\zeta,T(t)\eta\rangle
$$
乘恒等算子，由 Weyl 关系直接得到，模至多 $2\|\eta\|\|\zeta\|$。用两枚正频测试相乘积分时结果为零。将第一枚换成其复共轭则只留第一项，给出 (1) 的交换子。各乘积可在 $\mathcal H_{\rm fin}$ 上传极限，因为有 (2) 及能量转移界。真空向量由差商定义直接得到。

取有限复线性组合，把上述交换子再用于 (2) 前的能带递推，得 (1) 的范数界。于是只依赖于 $h$。这些标签在 $\mathbf1_{[\delta,D]}(p)\mathcal K$ 稠密，由实空间的复张成稠密、光滑频率截断及 $p>0$ 上无谱原子得到。因此可延至所有标签，保持共同能带上的范数收敛和全部公式。不同频带的定义相容，由放大共同频带即可。若 $h$ 支于 $Y\in I$，逼近时对最初 $\eta$ 先乘相应实投影。此时 Weyl 算子与 $e^{it\mu(I^c)}$ 交换，故在 $\mu(I)$ 上的转移就是 $p$ 转移。

对任一同频带内有限正交规范族 $(h_j)$ 和 $\xi\in F_E\mathcal H$ 有
$$
       \sum_j\|a(h_j)\xi\|^2\le \lfloor E/\delta\rfloor\|\xi\|^2 .    \tag{4}
$$
事实上在共同不变域上取 $N=\sum_j a^*(h_j)a(h_j)$，其下降阶乘 $N(N-1)\cdots(N-k+1)$ 等于全部长度 $k$ 的湮灭积各自左乘其伴随后相加，由 (1) 归纳得到。$k=\lfloor E/\delta\rfloor+1$ 时在 $\xi$ 上为零。故 $N$ 在 $\xi$ 的多项式循环子空间上给有限维对称算子，谱限在 $0,\ldots,k-1$，得 (4)。特别同一正频带中的 $h_j$ 弱趋零时，$a(h_j)\xi$ 强趋零，因为 (4) 给 Hilbert–Schmidt 界。对 $\xi\in\operatorname{Dom}p$ 也保持该结论，按 $1+p$ 作二进分组用 (4) 求和即可。

## 回到一枚楔中标签

对 $h\in\mathcal K$ 记
$$
         d(h)=\|h\|+
             \sum_{j<0}2^{-j/2}
                         \|\mathbf1_{[2^j,2^{j+1})}(p)h\|.
$$
在 $\operatorname{Dom}p$ 上，若 $d(h)<\infty$，可将 $a(h),a^*(h)$ 按频带相加。低端由 (1) 及 $1+p$ 的二进分组给出，高端在 $p\ge1$ 的标签上直接用 (1) 及完备性。因此对允许实标签 $\eta$ 若 $d(\eta)<\infty$，有
$$
      \Phi(\eta)\xi=a^*(\eta)\xi+a(\eta)\xi
                              \qquad(\xi\in\operatorname{Dom}p).      \tag{5}
$$
为说明与原生成元的认同，取实 $g$ 光滑紧支、积分为零、支在把相应楔内移的时间半轴。由 (3) 的二进频率论证，$B_s(g)$ 在 $\operatorname{Dom}p$ 上的极限恰为 (5) 右侧将 $\eta$ 换成 $\widehat g(p)\eta$。对 $Z$ 在该楔的对易代数，$B_s(g)Z\Omega\to Z\widehat g(p)\eta$，无需 $Z\Omega$ 有有限能量。取一列这样的 $g$，使 $\widehat g$ 一致有界且在正轴逐点趋一。可取同一单侧光滑概率核作趋零宽度与趋无穷宽度的两次伸缩相减。由 $d$ 范数收敛，上述两个极限相互配对即给 (5)，因为 $Z\Omega$ 是原生成元的核心。

特别若 $\eta\in\operatorname{Dom}S$，$S$ 为该侧在单点空间的 Tomita 算子，且 $d(\eta)+d(S\eta)<\infty$，则在 $\operatorname{Dom}p$ 内的对易代数向量 $Z\Omega$ 上，
$$
                 a^*(\eta)Z\Omega=Z\eta-a(S\eta) Z\Omega .            \tag{6}
$$
只须分解成两枚允许实标签，再用 $a$ 的反线性。

## 混合交换子

在 $\mathcal H_{\rm fin}$ 上记
$$
            C(h,k)=[a_L(h),a_R^*(k)] .
$$
则
$$
 \boxed{\begin{aligned}
     [a_L^*(h),a_R^*(k)]&=0,\\
       C(h,k)&=0\quad\text{若 }h,k\text{ 在 }(p,Y)\text{ 的支撑互不相交},\\
       \|C(h,k)\|&\le\|h\|\,\|k\|,\qquad
       C(h,k)\Omega=\langle h,k\rangle\Omega .
 \end{aligned}}                                                     \tag{7}
$$
这里最后一行给整个磁空间的有界延拓。先证横向不交时任意两侧的创建与湮灭都对易。在 $I,J$ 内部分别支撑且内部不交的最初实标签上，任取两个实 $v$ 位移 $t,t'$，可将两份 Weyl 同时用 $e^{it\mu(I)+it'\mu(J)}$ 共轭，因为各自与另区的能量对易。故仍彼此对易。使用两份有界差商及有限带强收敛，证得这一结论。

若两份创建与湮灭的净转移严格为正，离零至少 $\epsilon>0$，将两份标签在 $Y$ 上切为同一有限分割的各段 $h_I,k_I$。只留同段的交换子 $C_I$。对 $\xi\in F_E\mathcal H$，各 $C_I\xi$ 支在
$$
                 \mu(I)\ge\epsilon,\qquad p\le E+2D .
$$
于是各支撑投影之和至多 $(E+2D)/\epsilon$，得
$$
        \left\|\sum_I C_I\xi\right\|^2
             \le\frac{E+2D}{\epsilon}\sum_I\|C_I\xi\|^2
             \le c_{\epsilon,E,\delta,D}
                    \|\xi\|^2\max_I\|h_I\|^2\cdot\|k\|^2 .
$$
取分割使最大值趋零，因 $Y$ 无原子即可。负转移取伴随。故双创建交换子为零，$C(h,k)$ 在不相交且有正隙的两频带上也为零。

即使转移相交，仍可沿横向作同样分割。由 (4)，
$$
        \sum_I\|a(h_I)\xi\|^2
                \le (E/\delta)\|\xi\|^2\max_I\|h_I\|^2\to0
$$
在两侧都成立。而相应创建算子的平方和由 (1) 趋于 $\|h\|^2\|\xi\|^2$。对交换子的两端作 Cauchy 不等式即给 (7) 的范数界。两轴分别对不交区间的消失性，按这个界延至不交 Borel 集，再按乘法投影的单调类延至联合变量。真空向量由负转移消去真空，并用同侧 Weyl 真空向量在两边的单点空间上相同得到。具体地，$a_R^*(k)\Omega=k=a_L^*(k)\Omega$，再用 (1)。

最后 $C(h,k)$ 与 $e^{itp}$ 对易，因为同时平移两标签，再用 (7) 的频率对角性即可。它在 $\mathcal H_{\rm fin}$ 上与两侧的全部创建湮灭算子都对易。对任意第三枚有限频带标签 $w$，在三重交换子中作上述横向分割。只有三枚标签在同段时才可能非零，由 (1)、(7)，总范数在固定能带上至多为
$$
              c_{E,\delta,D}\sum_I\|h_I\|\|k_I\|\|w_I\|
                    \le c_{E,\delta,D}\|h\|\|k\|\max_I\|w_I\| .
$$
故必为零。这里仍未从 $C(h,k)$ 的真空作用推出它在全空间是标量。
