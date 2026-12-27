# 有限盒中与磁坐标近乎正交的逆平方梯度

**研究推导，待复核。** 用[精确正交的变量](hidden.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点及原温度周期热力学极限。假定 W，取 $3/2<\rho<2$ 的宽二荷纪录共同子列，普通磁核的正 Yukawa 谱至少有两种质量。这里把真面读数改成逐层平滑的有限盒函数。与[薄带复原](../onset/noisy.md#不需指定带宽速率的判据)相比，梯度平方和的尺度由 $R^{-1}$ 降至 $R^{-2}$，并保留对所有格点磁坐标的联合近正交。

## 结论

对每个充分大的固定 $M$，存在只读 $Q_{4MR}$ 内自旋、在整个欧氏空间上光滑的奇函数 $F_{R,M}$，有
$$
  \boxed{\begin{aligned}
     \limsup_R\|F_{R,M}-Z_R\|_2&\le C/\sqrt M,\\
     \sum_{k\ge1}\frac{c^k}{k!}
          \mathbb E\|\nabla^k F_{R,M}\|_{\rm HS}^2
                    &\le C R^{-2} .
  \end{aligned}}                                                    \tag{1}
$$
常数不随 $M$ 变。导数取完整欧氏坐标，若只取一阶球面切向梯度仍有上界。$Z_R$ 由[精确消元 (1)–(2)](hidden.md#结论)给出。故 $F_{R,M}$ 的方差在先送格距、再送 $M\to\infty$ 时趋于一，而对以下任一种资料的预测二阶范数上极限至多为 $C/\sqrt M$。

* 任意格点上所有自旋实坐标的**线性**预测空间，允许格距依赖的系数和任意支撑。
* 任意固定比例盒、任意固定磁精度上界下，读[跨面报告](sector.md)的**全部**资料，允许自适应试验。每个固定 $M$ 可另选精度和报告盒。

函数是 $O(R)$ 个相邻两层立方壳读数的和。不同格点若在这些壳中的层号相差至少二，则这两处的混合导数恒为零。

## 在一面以内逐层扩大

在[横向卷积 (4)](hidden.md#沿时间消元)中截到 $|u|_\infty\le MR/4$。[尾部 (6)–(7)](hidden.md#格距一致的控制)表明，这使 $Z_R$ 在二阶范数只改变 $O(M^{-2})$。仍用原来的归一常数。截断以后是
$$
             R^{-1}\sum_{|j|\le R} m_j,\qquad m_j=\Pi_j H_j .
$$
这里 $H_j$ 为一个实际磁窗，在相对第 $j$ 层的正方向距离 $2R$ 至 $6R$，横坐标在 $Q_{MR/2}$ 内。它是[未归一读数 (5)](hidden.md#沿时间消元)的各转移幂移到窗上后所得。因卷积核绝对和按横向面积单位有界，窗按 $X_{i,u}=\sqrt{2/g_R}s^1_{(i,u)}$ 的单位有一致有界的系数绝对和。并且
$$
               \|H_j\|_2\le C,\qquad
                  \|H_{j+1}-H_j\|_2\le C/R .                       \tag{2}
$$
确实单个被平移窗是固定光滑窗的有界阶格差分，每阶带对应的 $R$ 的幂，层号再移一步在原坐标系中只改 $O(1/R)$，时间平均系数同样如此。先对各被平移的窗用磁二点行和，再取三角不等式，即不付 $M$ 的体积。

令 $b=\lfloor MR\rfloor$。取中心 $-b e_1$、半径 $b+j$ 的格点立方盒 $D_j$，记 $\mathcal D_j$ 为盒内全部真实自旋，$C_j=\mathbb E[H_j\mid\mathcal D_j]$。它的前表面在第 $j$ 层，整个盒留在这一层的非正侧。因而 $C_j=\mathbb E[m_j\mid\mathcal D_j]$。我们有
$$
                       \|C_j-m_j\|_2^2\le C/M .                     \tag{3}
$$
只须把 $\mathcal D_j$ 缩小到前表面的自旋 $\mathcal S_j$。由整层反射的条件独立，
$$
   \mathbb E\operatorname{Var}(m_j\mid\mathcal S_j)
                =\mathbb E\operatorname{Cov}(H_j,H_j^\theta
                                                     \mid\mathcal S_j),
$$
$\theta$ 关于第 $j$ 层反射。右侧用[任意观测集的实场比较](../../continuity/predict-ward.md#一任意共同的观测集)，逐对磁点以绝对系数及避开前表面的普通桥质量上控。每条这样的跨面路必须到达某张距离至少 $cMR$ 的远面，包括绕过周期的情况。可取围绕第 $j$ 层中心的六张面，半径 $3b/4$ 取整。先在充分大的周期图处理，每张反射面可再并入周期对面。
按[真桥反射上界 (6)](../../continuity/real-wick.md#反射图和二阶球谐)及[轴值的尺度比较](../../continuity/prediction.md#逐点的尺度比较)，每份远面费用在热力学极限后均为 $O(g_R/M)$。固定 $R,M$ 的有限面条件预测可由有限图传到全格，例如先对有限面用一层邻域的 Gibbs 密度和分母一致正下界。还原磁单位并用系数绝对和，得到 (3)。

## 边上高斯切口与各阶导数

在 $D_j$ 的全部出边上取[高斯切口](../flux/rim.md#单层的无条件估计)
$$
        Y_{xy}=\sqrt{\beta_*}(s_x+s_y)+\xi_{xy},
                \qquad x\in D_j,\ y\notin D_j,\ x\sim y ,
$$
$\xi$ 是独立标准高斯。令
$$
     L_j=\mathbb E[H_j\mid Y],\quad
     W_j=\mathbb E[H_j\mid\mathcal D_{j+1}],\quad
     V_j(s)=\mathbb E_\xi L_j(Y(s,\xi)).
$$
给定 $Y$ 后出边的相互作用全部消去，$D_j$ 内外独立。给定 $\mathcal D_{j+1}$ 时报告只用已知信号及独立噪声。因此
$$
        \mathbb E[L_j\mid\mathcal D_j]=C_j,\quad
        \mathbb E[W_j\mid Y]=L_j,\quad
        \mathbb E[L_j\mid\mathcal D_{j+1}]=V_j.
$$
于是对 $\Delta_j=\|W_j\|_2^2-\|C_j\|_2^2$ 有
$$
     \mathbb E|L_j-V_j|^2+\mathbb E|V_j-C_j|^2
                      =\mathbb E|L_j-C_j|^2\le\Delta_j,
       \qquad
          \sum_{|j|\le R}\Delta_j\le C .                            \tag{4}
$$
最后的和式只须用 (2) 把 $\|W_j\|_2^2$ 换成 $\|C_{j+1}\|_2^2$，逐项费用 $O(1/R)$，再消去中间项。末项可直接用 $\|W_R\|_2^2\le C$。

固定 $R$ 时 $L_j$ 是有界的报告函数。设 $D$ 是由自旋表到出边信号的线性映射，$\|D\|_{\rm op}^2\le12\beta_*$。在固定 $s$ 下将 $L_j(Ds+\xi)$ 关于 $\xi$ 作 Hermite 展开。$k$ 次系数张量正是卷积后的函数对出边信号的 $k$ 阶导数，平方范数按有序指标后除以 $k!$。因此对 $0<c\le(12\beta_*)^{-1}$，
$$
      \sum_{k\ge1}\frac{c^k}{k!}
               \mathbb E\|\nabla^k V_j(s)\|_{\rm HS}^2
                    \le\mathbb E|L_j-V_j|^2 .
$$
取 $F_{R,M}=R^{-1}\sum_{|j|\le R}V_j$。任一正阶导数的给定指标表只能在至多两张相邻切口中出现。所以 (4) 直接给 (1) 的导数估计。二阶范数逼近用 (3)、(4) 及 Cauchy 得 $C(M^{-1/2}+R^{-1/2})$，另加横向截尾即可。

## 只在固定精度的带噪输入上检验

(1) 还有一份完全平滑的测度版本。令 $\mathcal O=\sqrt a\,s+Z$ 为盒内各实坐标的一次报告，$a\ge24\beta_*$ 固定，$Z$ 为标准白噪声。可将 $F_{R,M}$ 换成只读 $\mathcal O$ 的函数 $\widehat F_{R,M}$，第一行在真实联合律下成立，第二行改为对报告的欧氏导数，常数可随 $a$ 变。事实上
$$
              \|\widehat F_{R,M}-F_{R,M}\|_2\lesssim R^{-1}.
                                                                    \tag{5}
$$

在每个切口用独立高斯 $\zeta$，定义
$$
       J_j(o)=\mathbb E_\zeta L_j
        \big(a^{-1/2}D o+(I-a^{-1}DD^\top)^{1/2}\zeta\big).
$$
给定 $s$ 时有 $\mathbb E_Z J_j(\mathcal O)=V_j(s)$。在 $L_j(Ds+\xi)$ 的第 $n$ 阶噪声张量上，这一步按每个指标乘 $D^\top/\sqrt a$，故该阶的方差贡献至多为原来的 $2^{-n}$ 倍。对 $J_j(\sqrt a\,s+Z)$ 的全梯度按 Hermite 展开求和，原 $n$ 阶在全部 $k\ge1$ 的 $\|\nabla^k\cdot\|_{\rm HS}^2/k!$ 中合计乘 $2^n-1$。故
$$
     \mathbb E\operatorname{Var}(J_j(\mathcal O)\mid s)
        \le\mathbb E|L_j-V_j|^2,\qquad
      \sum_{k\ge1}\frac1{k!}\mathbb E
               \|\nabla^k J_j(\mathcal O)\|_{\rm HS}^2
                  \le\mathbb E|L_j-V_j|^2 .
$$
令 $\widehat F_{R,M}=R^{-1}\sum_{|j|\le R}J_j(\mathcal O)$，按指标重数得到导数界。给定自旋后，隔至少两层的报告函数独立，故第一项方差估计和 (4) 给出 (5)。因此 (1) 后关于两种预测的结论仍成立，附加的磁单位报告可用另一份独立噪声。对全部 $\mathcal O$ 坐标的闭线性张成也有同一上界，因为 $Z_R$ 与各 $\mathcal O_i$ 精确正交。

## 可证伪的方差条件

记 $\mathcal L$ 为读数所用盒内坐标的一次张成。取充分大的固定 $M$。在上述两种输入上，均有奇函数使得
$$
        \|(I-\mathcal L)F\|_2^2\ge 1/2,\qquad
               \sum_{k\ge1}\frac{c^k}{k!}
                 \mathbb E\|\nabla^k F\|_{\rm HS}^2\le C R^{-2}
$$
对充分大 $R$ 成立。这里 $\mathcal L$ 也表正交投影。所以只需在这些相邻壳读数的和上证明余方差常数为 $o(R^2)$，即可排除多质量。若所用子列满足 $R g_R\to0$，则两种输入的一次型协方差算子范数均为 $O_M(1+R^3 g_R)=o(R^2)$，由[磁二点行和](../twoplane/regular.md)得到。故若有上述慢变量，它在方差与梯度能量之比上会严格超出所有一次型的尺度。

目前没有得到这一余方差上界。单质量时[谱向量 (8)](hidden.md#正方差)的卷积差在极限恒为零，本页对这一分支不给矛盾。
