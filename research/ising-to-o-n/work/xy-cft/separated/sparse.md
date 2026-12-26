# 稀疏真实报告的一个梯度判据

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的磁极限。假设有[非零全格距极限](../normalization.md)和标准柱曲率给出的[固定比例删边比较](../smoothing/visible.md)。采用实分量二点 $\delta_{ab}|x-y|^{-q}$，$q=2\Delta$。由[同号点裂消失](../endpoint/strict.md)与[严格偶通道](even.md)，有 $1<q<3/2$，反号偶部的真场单端幂至少 $q+\delta$，某个 $\delta>0$。以下也可直接假设精确伸缩律及这些幂界和[可见谱展开](spectrum.md)。

选
$$
           q<D<\min(3,q+\delta),\qquad \alpha=3-D .
$$
本页在一个随机删点的平滑观测表上，只要求**匹配数据的特殊共形得分梯度**满足下述裁剪估计 (G)。所需幂 $\rho>D$，可取略高于 $q$。则磁极限有所有初级磁矩及全场的共形律。无须另假设三阶纯迹为零，不需任何错配输入、任意端状态或其它速度的得分。作为代价，(G) 在下述特定稀疏表上提出，尚未由[满表局域化](grid.md)推出，亦未验证其在临界 XY 成立。

## 删点

$N=2^n$，$h=N^{-1}$，$\Lambda_N=\{i\in\mathbb Z^3: |i|_\infty\le N\}$，$x_i=hi$。另给独立的 Poisson 球表，球心 $u\in\mathbb R^3$、半径 $1\le t\le N$ 的强度为
$$
                         \frac{\alpha}{|B_1|}\,du\frac{dt}{t^4},
$$
$B_1$ 为欧氏单位球。被任一球覆盖的格心删除，其余指示为 $b_i$。半径、位置先按整数格坐标计算。实际只需可能遇到 $\Lambda_N$ 的有限多球。一个点的保留概率为
$$
                     p_N=\Pr(b_i=1)=N^{-\alpha},
              \qquad E\#\{i:b_i=1\}\asymp N^D .
$$
观测模型给定整张保留表，删点独立于真场。下文对给定表的期望记为 $E_b$，没有下标时也平均保留表。

## 一组固定形状与一个条件

取非负径向光滑紧支概率窗 $\psi$，例如支在 $B_{1/8}$。记 $X(x,h)=h^\Delta\Phi(\psi_{x,h})$，$\psi_{x,h}(y)=h^{-3}\psi((y-x)/h)$。每个保留点只测以下五枚二维窗，
$$
 X_i^0=X(x_i,h),\qquad X_i^a=h\partial_{x_a}X(x_i,h)
                      \ (1\le a\le3),\qquad X_i^4=h\partial_h X(x_i,h).
$$
这里 $\partial_h$ 固定 $x_i$。各窗加独立二维噪声 $\xi_i^a$，密度 $p(v)=c\exp(-\sqrt{1+|v|^2})$，得 $Y_i^a=X_i^a+\xi_i^a$。全程给一份真实磁场。额外四窗仅用于直接读平移和伸缩导数。无需微分观测表或格点位置。

固定一根单位方向 $e$，$K_e(x)=2(e\cdot x)x-|x|^2e$。以
$$
       \mathcal D_v\Phi=v\cdot\nabla\Phi+\tfrac\Delta3
                                         (\operatorname{div}v)\Phi
$$
表真场的运动，按通常测试微分解释。对任一有限子表 $J$ 用[密度得分](laplace.md#一张有限的观测表) $S_J[e]$，将全部五窗的信号用 $\mathcal D_{K_e}$ 同时变形。给定数据 $Y$ 时
$$
 S_J[e](Y)=E_b\!\left[
   \sum_{i\in J}\sum_{a=0}^4
      \frac{\xi_i^a\cdot\mathcal D_{K_e}X_i^a}{\sqrt{1+|\xi_i^a|^2}}
                                      \ \middle|\ Y_J\right] .
$$
因 $K_e$ 改中心只差相似运动，任一固定表上得分不变。在以根 $i$ 为中心的单位坐标中，得分恰为单位表得分乘 $h$，五个窗的归一化都在共同换元下不变。

对保留根 $i$ 及二幂 $1\le M\le 4N$，令
$$
      J_{i,M}=\{k\in\Lambda_N:b_k=1,\ |k-i|\le M\},\qquad
      G_{i,M}=h^{-1}\nabla_{Y_i} S_{J_{i,M}}[e](Y) .
$$
梯度为十维，分五个向量槽记 $G_{i,M}^a$。记
$$
    \|V\|_{*,p}^p=\frac1{|\Lambda_N|}
                         \sum_{i\in\Lambda_N} E[|V_i|^p\mid b_i=1].
$$
**输入 (G)。** 存在 $\rho>D$，使
$$
         \boxed{\qquad
          \| G_M-G_{M/2}\|_{*,4}\le C M^{-\rho},
                     \qquad M=2,4,\ldots,4N .
                          \qquad}                                  \tag{G}
$$
只用根位置平均，包括边界。$M=1$ 的四阶范数一致有界，因为单位窗口点数有界，固定阶速度由 Wick 控制，按[单格得分公式 (2)](laplace.md#得分及其单格梯度有一致数据界)及条件收缩即可。以下记首项为 $g_{i,1}=G_{i,1}$，其余 $g_{i,M}=G_{i,M}-G_{i,M/2}$。实际还可把右端换成 $M^{-D}a_M$，只要 $\sum_{M\text{ 二幂}} a_M<\infty$。

每个固定 $N,M$ 的 (G) 左侧都可先在原格取值再沿磁场收敛列送格距趋零。给定位置和保留表，五窗及运动导数是有限组固定光滑磁测试，得分梯度在真实数据上按[有限表传递](laplace.md#回到格点)收敛；固定表有统一任意阶矩，位置及掩膜的取值数有限。因此 (G) 是一项原格读数判据，先取固定表极限再改变 $N$。

## 运动恒等式

取偶数 $m\ge2$ 和支在 $(-1/8,1/8)^3$ 内、支撑两两正距分离的实光滑窗 $f_j$，颜色 $c_j$。令
$$
        F_N=\prod_{j=1}^m
              \left(h^{D-\Delta}\sum_{i} b_i f_j(x_i)(Y_i^0)^{c_j}\right).
$$
取 $\sigma(x)=v+\lambda x$。置
$$
 \begin{aligned}
     P_i[\sigma]&=h\mathcal D_\sigma X_i
                &&\text{对五个槽全部作用},\\
     c_i^a[\sigma]&=\sigma_a(x_i)\quad (1\le a\le3),\qquad
     c_i^4[\sigma]=h\lambda,\qquad
     &\tau_i^a&=1+\sqrt{1+|\xi_i^a|^2}.
 \end{aligned}
$$
具体地，$P_i^0=\sum_{a=1}^4 c_i^a X_i^a$。$P_i$ 的各槽在单位坐标下都是 $\sigma(x_i)$ 乘固定的平移速度测试加 $h\lambda$ 乘固定的中心伸缩速度测试，故各阶范数一致有界。对给定表用 $Z^\circ=Z-E_b Z$。有
$$
 \begin{aligned}
       \lambda E[\mathcal D_{K_e} F_N]
               &=\sum_{M=1,2,4,\ldots,4N} I_{N,M}(\sigma),\\
 I_{N,M}(\sigma)&=
    E\sum_i b_i\left[-(g_{i,M}\cdot P_i[\sigma])^\circ F_N
         +\sum_{a=1}^4 c_i^a[\sigma]\tau_i^a
                             g_{i,M}^a\cdot\nabla_{Y_i^0}F_N\right].
 \end{aligned}                                                       \tag{4}
$$
向量内积第一处合计全部五槽。

事实上，先在固定表上对全表得分 $S=S_{J_{i,4N}}[e]$ 乘 $F_N$ 作相似微分，期望为零。当表空时各项按零计。因 $E_b\mathcal D_\sigma S=0$，可对第一项逐根作给定表的中心化。其余一项是 $E_b[S\mathcal D_\sigma F_N]$。将 $P_i^0$ 中的 $X_i^a$ 换成 $Y_i^a-\xi_i^a$。含 $Y_i^a$ 的部分是数据测试与 $S$ 的配对，即对该数据测试作 $\mathcal D_{K_e}$ 后的期望。额外噪声均值为零且不出现在 $F_N$ 中，先平均这些噪声后它恰是
$$
       E_b[\mathcal D_{K_e}\mathcal D_\sigma F_N]
                    =\lambda E_b[\mathcal D_{K_e} F_N] .
$$
最后等号用[相似交换子](matched.md#一条恒等式同时校准所有单点接触)。含 $\xi_i^a$ 的部分用
$$
         E[\xi_j H(\xi)]=E[(1+\sqrt{1+|\xi|^2})\partial_j H(\xi)]
$$
分部积分。因为 $a\ne0$，微分只落在得分上。得到 (4)，其中没有另一项后验速度裁剪条件。

## 左端极限与接触校准

对任意固定数目的互离位置 $z_j$，用不交支撑上的格点逼近这些位置。联合保留概率除以 $p_N^m$ 有一致连续极限
$$
     W(\mathbf z)=
       \exp\left\{\frac{\alpha}{|B_1|}\int_0^1
         \left[m|B_t|-\left|\bigcup_j B_t(z_j)\right|\right]
                                               \frac{dt}{t^4}\right\}.
                                                                    \tag{5}
$$
这是 Poisson 无点概率，把半径乘 $h$ 即得。因点间有固定间距，小半径的被积项精确为零。特别 $W$ 严格正。设 $S(\mathbf z)$ 为相应分离磁矩，$\mathcal K_e S$ 为单个公共特殊共形微分。由互异报告点的独立噪声均值为零及 $h^D p_N=h^3$，分离核光滑给
$$
        E[\mathcal D_{K_e} F_N]\longrightarrow
          \int \mathcal K_e S(\mathbf z) W(\mathbf z)
                                      \prod_j f_j(z_j)\,d\mathbf z .  \tag{6}
$$
导数只作用于信号，故不微分 $W$。这一等式也无须任何单表求积精度。

下面使用[稀疏近端估计](sparse-contact.md)。它证明
$$
      |I_{N,M}|\le C_f M^D\|g_M\|_{*,4} ,
                                                                    \tag{7}
$$
且固定 $M$ 后存在常数 $d_M$，不依赖磁阶、测试、颜色、$v,\lambda,e$，使
$$
      \lim_{N\to\infty} I_{N,M}(\sigma)=
         d_M\int \left(\sum_{j=1}^m e\cdot\sigma(z_j)\right)
                   S(\mathbf z)W(\mathbf z)\prod_j f_j(z_j)\,d\mathbf z .
                                                                    \tag{8}
$$
(7) 与 (G) 保证求和可交换，且 $\sum_M|d_M|<\infty$，在 (8) 取两枚非负非零同分量窗及 $\sigma=e$ 即可见后者。此选择时 (4) 的左侧为零，而 (8) 的积分严格正，故 $\sum_M d_M=0$。再取 $\sigma(x)=x$ 得 (6) 为零。由于测试可以在任一组互异点附近局部化，$W$ 连续严格正，故 $\mathcal K_e S$ 在这些构形上逐点为零。平移伸缩、旋转及[分离核积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)给出全部共形律。

这条路线将未证的条件放在一个给定方向的稀疏表得分上。只需在该表中检验 (G)；未由此断言其它速度的得分在该表也局域化。若另要求从观测表同时构造应力，可用[确定满表的匹配检验](grid.md)。
