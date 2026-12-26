# 高频磁波包在固定物理时间上的局部能量动量

**条件定理，研究推导待复核。** 三维最近邻零场 XY 的 $\beta_\chi$ 真自由态。沿一条磁场非零、伸缩协变的子列，设单分量二点为 $|x|^{-2h}$，$1/2<h<1$，另用[标准柱曲率一致有界](../../os/vector/twist.md)。无需全格距极限、球面反射或已存在应力。以[原格的内外能量动量](../energy/constant.md)测试一批高频磁态，得到沿**任意固定物理时间**的局部读数。与[分离尺度波包](../energy/kinetic.md)的差别在于，此处横向集中了角度，长时间传播仍用原来的时空单位。

## 结论

空间为二维，平移约定为 $e^{itH-i x\cdot P}$。若格点采用相反的动量号，同时反转两份动量。令 $n_\alpha=(\cos\alpha,\sin\alpha)$。单磁腿的循环空间在 Fourier 表示中为
$$
      d\mu=c_h(E^2-|p|^2)^{h-3/2}\,\mathbf1_{E>|p|}\,dE\,d^2p,
$$
见[单磁腿的谱密度](../energy/kinetic.md#磁标号的谱密度)。记 $\rho=|p|,\ p=\rho n_\alpha$，及
$$
    K=\epsilon^2(E+\rho)/2,\qquad L=(E-\rho)/2,\qquad
    d\nu= 2c_h 4^{h-3/2}(K L)^{h-3/2} dK\,dL\,d\alpha ,
                        \qquad K,L>0 .
$$
给定 $(1+K)F\in L^2(d\nu)$，定义单磁态
$$
      (\mathcal J_{\epsilon,T} F)(E,p)
             = e^{-iTE}\epsilon^{h+1/2} K^{-1/2} F(K,L,\alpha).
                                                                    \tag{1}
$$
$\epsilon\downarrow0$，$T$ 为任意固定实时间。换元得
$$
 \|\mathcal J_{\epsilon,T}F\|^2
       =\int |F|^2 (1-\epsilon^2 L/K)_+\,d\nu .
$$
$\epsilon^2(H,P)$ 的作用在 (1) 中即乘
$(K+\epsilon^2 L,(K-\epsilon^2 L)n_\alpha)$，极限乘子记为 $V=K(1,n_\alpha)$。

取有界开坐标矩形 $D$，令 $D_{-\delta}$ 缩入、$D_{+\delta}$ 放宽各边 $\delta$。以这对矩形作内外，用[双侧三分量 (1)–(4)](../energy/constant.md#结论)的格点内份 $A_\delta$，两个方向测度系数固定为 $1/2$。以下 $\widehat A_\delta$ 表它在全部物理能量带极限中的作用，$j$ 是磁空间的强嵌入。若 $T=0$，先要求原点不在 $\partial D$。则
$$
 \boxed{\quad
  \lim_{\delta\downarrow0}\limsup_{\epsilon\downarrow0}
  \left\| \epsilon^2\widehat A_\delta j\mathcal J_{\epsilon,T}F
       - j\mathcal J_{\epsilon,T}
               \big(\mathbf1_{D}(Tn_\alpha)V F\big) \right\|=0 .
 \quad}                                                             \tag{2}
$$
按三个分量分别理解。若 $Tn_\alpha$ 在 $F$ 的角支撑上都严格位于内矩形或都严格在外矩形之外，固定 $\delta$ 已有相应结论。范数包括磁空间以外的输出。

因此在这些态上，能量动量的矩阵元在时刻 $T$ 给出测度
$$
       \int_{K,L,\alpha}\overline{F_1} F_2 K(1,n_\alpha)
                              \,\delta_{Tn_\alpha}(dx)\,d\nu .        \tag{3}
$$
任意初始空间点可整体平移。特别地，方向谱可以有任意平方可积的角振幅。传播速度和方向确定，无需把壳上每一格的能量指定到某个位置。

## 内外局部作用

说明所用极限和实际支撑。先令原格 $R\to\infty$，按物理能量 $\mathsf H=R H_{\rm lat}$，取固定磁列的任意自由超滤。用 $\mathcal R$ 表全部固定物理能带的超积像之并的闭包，$\widehat H,\widehat P$ 为其上的物理平移生成元。动量有能量的常数倍界，用[原格谱锥](../../ward/flux/cone.md#联合谱的下界)。[正时间准备的嵌入](../action/transfer.md#收敛的空间与能量范数) $j$ 交织这些平移。格点实空间平移的极限可先用最邻近整步，固定能带上的误差由谱锥控制。

在标准柱曲率界下，[带权压强余项](../energy/moving.md#能量单位)有界，见[正交热迹](../../ising-iii/cone.md#正交与对角周期的热迹)及[压强倍增](../../continuity/winding.md#热迹和压强)。实际还要用内、外小双锥上有界磁酉在所属时间零因子上的强实现，见[局部实现](../energy/radius.md#局部实现)。说明所用磁列条件。在该证明的[磁极限传递 (5)–(6)](../modular/joint.md#进入同一份非高斯磁极限)中，实际使用的归一化轴向格点二点上界为
$$
                         C(R/j')^3\quad(j'\le R),\qquad
                         C(R/j')^{1+\eta}\quad(j'> R)
$$
对某 $\eta>0$。第一项由盒和单调，第二项由[有界柱曲率的两尺度严格上界](../smoothing/scale.md)取得，固定倍率的过渡由盒和上界覆盖。归一化分母平方与 $X_R/R^3$ 可比，由磁二点测度收敛。因此不需另取一条增长纪录。强实现及其伴随同时成立。

对固定 $\delta$，把格点内外份按原式分别作用于任一固定带上的向量，输出由该处 (4) 有一致能量尾，故属于 $\mathcal R$。按 (3) 连续延伸到 $\operatorname{Dom}\widehat H$，得对称算子 $\widehat A_\delta,\widehat B_\delta$，各分量满足
$$
 \begin{split}
     \widehat A_\delta+\widehat B_\delta
           &=(\widehat H+c_\delta,\widehat P),\\
     \|\widehat A_\delta u\|+\|\widehat B_\delta u\|
           &\le C_\delta\|(1+\widehat H)u\|,\\
   0\le\widehat A_\delta^0\le\widehat H+c_\delta,\qquad
       -2\widehat A_\delta^0&\le\widehat A_\delta^i
                                     \le2\widehat A_\delta^0
                                      \quad(i=1,2).
 \end{split}                                                        \tag{4}
$$
这几式和后面的结论可同时用于任一趋零的可数 $\delta$ 表。将有限能量代表换成能量图范数逼近的代表不改变作用。

记 $\widehat G=(\widehat H,\widehat P)$。若有界磁读数 $X$ 可用 $D_{-\delta}$ 内范数保持的格点读数强实现，且 $X\Omega\in\operatorname{Dom} H$，则
$$
 \big\| (\widehat A_\delta-\widehat G) jX\Omega\big\|
                              \le C_\delta\|X\| .                    \tag{5}
$$
若在 $D_{+\delta}^c$ 内实现，则左端可换为 $\|\widehat A_\delta j X\Omega\|$。事实上，将有界代表列单次压到 $\mathcal R$ 得 $\widehat X$。内侧时
$\langle\widehat B_\delta u,\widehat X v\rangle
=\langle\widehat X^*u,\widehat B_\delta v\rangle$，
先对有限带成立，由真实支撑交换及有限带输出都在 $\mathcal R$，再由 (4) 延到图域。取 $v=j\Omega$，$\widehat Xv=jX\Omega$ 在图域中，故 $\widehat B_\delta jX\Omega=\widehat X\widehat B_\delta j\Omega$。合用 (4) 得 (5)。外侧直接以 $\widehat A_\delta$ 读同一证明。这里只对有界实现用交换，没有要求其本身保持格点能带。

## 一条光线及其附近的有界插入

以 $n_\theta$ 为第一空间轴，用横轴 $n_\theta^\perp$。从标准轴到该标架的时空变换 $g_{\epsilon,\theta}$ 在光坐标中为
$$
          t+x_1\longmapsto t+x_1,\qquad
          t-x_1\longmapsto\epsilon^2(t-x_1),\qquad
          x_2\longmapsto\epsilon x_2
$$
后接旋转。它是伸缩和 Lorentz 变换的复合，记实现它的酉为 $U_{\epsilon,\theta}$。设 $f$ 支在原点任意小双锥中，实且为[强局域磁场](../modular/local.md#结论)所用的 Gevrey 测试。令
$$
             \xi=\phi(f)\Omega,\qquad
             X_\epsilon=\frac{e^{i\epsilon\phi(f)}-1}{i\epsilon}.
$$
由[联合整向量及能量范数](../modular/local.md#联合整向量)，
$$
         \|X_\epsilon\|\le 2/\epsilon,\qquad
         \|(1+H)(X_\epsilon\Omega-\xi)\|\le C_f\epsilon .           \tag{6}
$$
对复 $f$ 分开两部。将 $X_\epsilon$ 按 $g_{\epsilon,\theta}$ 变换，再平移到时刻零的空间点 $T n_\theta$。记 $\tau_y=e^{-iy\cdot P}$。若中心在内矩形中留固定正余量，可将最初的双锥取成使整个像在内侧有实现。外部有余量时同理。设
$$
               \xi_{\epsilon,\theta,T}
                         =\tau_{Tn_\theta} U_{\epsilon,\theta}\xi .
$$
在变换前的标准标架上，$\epsilon^2 U_{\epsilon,\theta}^* H U_{\epsilon,\theta}
=(H+P_1)/2+\epsilon^2(H-P_1)/2\le H$。于是 (4)–(6) 给
$$
 \begin{array}{ll}
 \|\epsilon^2(\widehat A_\delta-\widehat G)j\xi_{\epsilon,\theta,T}\|
                  \le C_{f,\delta}\epsilon
                                      &\text{在内侧},\\
 \|\epsilon^2\widehat A_\delta j\xi_{\epsilon,\theta,T}\|
                  \le C_{f,\delta}\epsilon
                                      &\text{在外侧}.
 \end{array}                                                        \tag{7}
$$
固定同一余量时常数与角度无关。保留此速率是为了作连续角叠加。

## 固定时刻的角叠加

令 $b$ 光滑并支在上节的一段角区。考察
$$
          \zeta_\epsilon=\epsilon^{-1/2}
                          \int b(\theta)\xi_{\epsilon,\theta,T}\,d\theta .
$$
由 (7) 在 (2) 的相应比较中误差为 $O_{f,b,\delta}(\sqrt\epsilon)$。要紧的是这些向量给出 (1) 的稠密表，而且最初的小双锥可以任意小。

对标准动量用坐标
$$
                k=(E+p_1)/2,\quad l=(E-p_1)/2,\quad q=p_2 .
$$
写 $\widehat f(k,l,q)$ 为相应的 Fourier 测试，取平移相位 $e^{iEt-i p\cdot x}$。在 (1) 的 $(K,L,\alpha)$ 处，$\rho=K/\epsilon^2-L$，有
$$
 \xi_{\epsilon,\theta,T}(E,p)
    =e^{-iT\rho\cos(\theta-\alpha)}\epsilon^h\,
       \widehat f\left(
         K-\epsilon^2\rho\,\frac{1-\cos(\theta-\alpha)}2,\
         L+\rho\,\frac{1-\cos(\theta-\alpha)}2,\
         -\epsilon\rho\sin(\theta-\alpha)\right).
$$
提取 (1) 的因子并换 $\theta=\alpha+\epsilon v$。于是
$$
   \big\|(1+\epsilon^2H)
              (\zeta_\epsilon-\mathcal J_{\epsilon,T}(b\,S_T f))\big\|
                             \longrightarrow0 ,
$$
其中
$$
          S_T f(K,L)=\sqrt K\int_{\mathbb R}
             e^{2iT(L+Kv^2/4)}
                   \widehat f(K,L+Kv^2/4,-Kv)\,dv .                 \tag{8}
$$
确实，取 $|\epsilon v|\le\pi$。上式变换前的前两个 Fourier 变量之和至少为 $c(K+L+Kv^2)$。当 $\rho\ge K/(2\epsilon^2)$ 时用 $1-\cos(\epsilon v)\gtrsim\epsilon^2v^2$，否则 $Kv^2\le2\pi^2 L$。所以提取因子后的模由
$$
                C_N\sqrt K\int_{\mathbb R}
                      (1+K+L+Kv^2)^{-N}dv
                       \le C'_N(1+K+L)^{-N+1/2}
$$
控制。由 $h>1/2$ 在两端零点均可积，任意固定能量图权也可加。逐点极限正是 (8)。

让 $f$ 仅在任意指定的原点小双锥内取遍这些测试。则 $S_T f$ 的复张成在
$$
     L^2\big((1+K)^2 (KL)^{h-3/2}dK\,dL\big)
$$
中稠密。若有一正交向量，与 (8) 配对即得一个在小双锥上为零的温和分布。上述衰减界也对任意 Schwartz 测试成立，故配对确实连续。Gevrey 测试可用同阶紧支近似恒等核在小双锥内逼近普通紧支测试。该分布的 Fourier 支撑在闭正能锥，因为 $k=K,l=L+Kv^2/4,q=-Kv$ 满足 $4kl-q^2=4KL>0$。故分布恒零。具体可先固定小空间窗，单时间正谱边值在开段上为零即在全轴上为零。再作紧支能量截止，剩余空间 Fourier 支撑也紧，空间解析性从小窗推广到全空间。最后所写 $(K,L,v)\mapsto(k,l,q)$ 在开锥内是可逆光滑变换，所有密度及相位非零，故正交向量为零。

由角变量的普通张量积稠密性和 (4)，固定 $\delta$ 时 (7) 的叠加结论传到角支撑严格位于内侧或外侧的任意 $F$。即使 $T$ 很大，所用的稠密表也只需任意小的原点双锥。若先在纵向截掉高频参数再要求定位，这个稠密性并不自动保留。

## 缩回矩形

余下需防止 $C_\delta$ 的增长妨碍删掉边缘角段。由[能带间的伸缩指数上界](../energy/constant.md#结论)，对每个固定 $\delta$、$M>0$ 有
$$
    \left\| \mathbf1_{\epsilon^2\widehat H>M+1}
             \epsilon^2\widehat A_\delta
                       \mathbf1_{\epsilon^2\widehat H\le M}\right\|
                             \longrightarrow0 .                     \tag{9}
$$
这是先传递固定单位带的界再按带差求和，矩阵元范数的两种行和均以固定次幂乘伸缩指数为上界。端点可用放宽一格的连续能量截止。剩余部分由 (4) 的型界取算子范数，故
$$
        \limsup_{\epsilon\downarrow0}
         \|\epsilon^2\widehat A_\delta^i
                    \mathbf1_{\epsilon^2\widehat H\le M}\|
                    \le 2(M+1)
                          \qquad(i=0,1,2).
$$
这个上界不依赖 $\delta$。分 $K$ 的二进带，$K\ge1$ 时第 $l$ 带取 $2^l\le K<2^{l+1}$，相应 $\epsilon^2 H$ 在 $[2^l,2^{l+2}]$，再用 (9) 的双向版本，故有限个带的输出可按有界重叠作平方和。小于一合为一带。先对有限表，随后固定 $\delta$ 用 (4) 去掉 $K$ 的高尾，得
$$
    \limsup_{\epsilon\downarrow0}
        \|\epsilon^2\widehat A_\delta j\mathcal J_{\epsilon,T}F\|
                       \le C\|(1+K)F\|_{L^2(d\nu)}                  \tag{10}
$$
且 $C$ 与 $\delta$ 无关。

现在将角度分成 $T n_\alpha\in D_{-2\delta}$、$T n_\alpha\notin D_{+2\delta}$ 及余下部分。前两组由固定余量的结论处理。第三组按 (10)，其右端在 $\delta\downarrow0$ 趋零，因为圆与矩形边界相交的角集合零测，$T=0$ 的情形已单独约定。即得 (2)。由内积得到 (3)。对 $T$ 的固定紧区间还可先作平滑平均，固定 $\delta$ 用 (4) 作控制，取完 $\epsilon$ 的上极限再用 (10)。

此处仅在特定高频态和依次取极限后有共同的能量动量测度。没有从中推出固定能量输入上的应力密度。即使矩形在这里有可加的极限读数，在所有低能态上拆分重叠切口仍须另证。
