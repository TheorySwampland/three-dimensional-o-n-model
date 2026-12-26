# 同一光面上的凸切口与全部相切楔的交

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的一个[强局域磁场极限](../modular/local.md)，使用[楔形的几何模作用](pair.md)。以下只需这些楔的性质及磁窗的图界，不要求共形或时间片。与[锥上取并](../energy/horizon.md)不同，这里固定一张**光面**，从楔形代数的交出发。这一选择保留了极大代数和几何内部的区别。

## 定义

取 $u=t+x,\ v=t-x,\ y=x_2$，$W=\{u>0,\ v<0\}$。对实仿射函数 $l(y)=a+b y$，记
$$
     W_l=\{u>0,\ v<-l(y)-b^2u/4\},\qquad \mathcal A_l=M(W_l).
$$
这是 $W$ 经[零向旋转](../coboundary/order.md#稳定截锥的变换) $N_{-b/2}$ 再经 $T_v(-a)$ 后所得。记 $P_v,B$ 为两种酉群 $T_v,N$ 对应的生成元，酉参数用正号。因此
$$
        U_l(s)=e^{-is(aP_v+bB/2)},\qquad
                 \mathcal A_l=U_l(1)\mathcal A_0 U_l(-1).
$$
对全实轴上有限的凸函数 $f$，记
$$
    \widehat{\mathcal A}_f
               =\bigcap_{\text{仿射 }l\le f}\mathcal A_l .          \tag{1}
$$
用帽号表这里按外楔定义的代数。对仿射 $f$ 恰为 $\mathcal A_f$，因为不平行的两条直线不能在全轴上有序。

若 $f$ 是任意一族仿射函数 $l_i$ 的逐点上确界且处处有限，则
$$
           \boxed{\qquad
                 \widehat{\mathcal A}_f=\bigcap_i \mathcal A_{l_i}.
                   \qquad}                                         \tag{2}
$$
特别地，任意两凸函数的上确界给出两个代数的交。对 $|f(y)|\le C(1+y^2)$ 的凸函数，$\Omega$ 在 (1) 上循环分离。分离由任意一个外楔得到。对循环性，因 $f$ 在一个 $a+c y^2$ 下方，$c>0$，全部外楔都包含
$$
         \{0<u<1/c,\quad v<-a-y^2/(1/c-u)\}.
$$
对所有斜率取最小值即可验证。用一个紧内小双锥即可。

## 一次实空间逐横坐标比较

对任意实分量，用[一次楔的实对偶](../equality/box.md#一次空间中的支持)。在该分量的一次空间，使用正频表示 $e^{iqu+ipv+iky}$，
$q=(m^2+k^2)/(4p)$，测度为 $dp\,dk\,d\nu(m)/p$，把正常数吸收到质量测度。可有零质量壳，$p=0$ 为零测集。对 $k$ 作 Fourier 变换，核为 $e^{-iky}$。此时 $U_l(1)$ 乘 $e^{-ipl(y)}$。楔 $W$ 的模群只伸缩 $p$，模共轭为逐点复共轭。后者在 $k$ 表示中是 $k\mapsto-k$ 加复共轭，由楔边反射得到。

所以 $E_1(W)$ 对任意横向 Borel 集的示性乘子不变。事实上该实乘子与两个模对象交换，故保持 Tomita 算子的不动点。$E_1(W_l)$ 为 $E_1(W)$ 乘 $e^{-ipl(y)}$，故同样。乘 $e^{-ipc}$，$c\ge0$，把 $E_1(W)$ 送进自身，因对应向负 $v$ 平移。因此在任意给定的横向 Borel 集上，若 $l\ge l'$，则该集内 $E_1(W_l)$ 的向量均在 $E_1(W_{l'})$ 内。这里可将 $l-l'$ 在该集上用非负简单函数逐点逼近，再用强收敛。

对有限个 $l_i$ 及任一 $l\le\max_i l_i$，逐横坐标选取一条达到最大值的线，按上述 Borel 集分割即得
$$
                  \bigcap_i E_1(W_{l_i})\subset E_1(W_l).           \tag{3}
$$
这是一次实空间的交，未把它直接当成代数交的真空图。

## 从真空一腿到代数

先取有限个 $l_i=a_i+b_i y$，$l\le\max_i l_i$。记 $\mathcal N=\bigcap_i \mathcal A_{l_i}$。每个自伴 $X\in\mathcal N$ 的 $X\Omega$ 在任一分量一次空间上的投影属于 (3) 左侧，因为它与各反楔内的一次实向量辛正交。于是对 $W_l'$ 中任意实 Gevrey 磁窗 $\phi(\psi)$ 有
$$
         \langle\Omega,X\phi(\psi)\Omega\rangle
                     =\langle\phi(\psi)\Omega,X\Omega\rangle .
$$
由复线性任意 $X\in\mathcal N$ 均成立。还可同时平移所有楔及测试。

固定 $\psi$。将所用正楔同时按 $(u,v,y)=(-\epsilon,K\epsilon,0)$ 平移，记平移为 $\tau$，取 $K>1+\max_i b_i^2/4$，$\epsilon>0$ 充分小。每个 $\tau W_{l_i}$ 都包含 $W_{l_i}$，且 $\psi$ 仍在 $\tau W_l'$ 内。在 $\bigcap_i \tau W_{l_i}$ 内可选小双锥 $D$，同时在某个原来的 $W_{l_j}'$ 内。确实取 $u=-\epsilon/2,\ y=0$，令 $a_j$ 为所有 $a_i$ 中最大者，$v=-a_j+K\epsilon/2$ 即可。

对 $Z_1,Z_2\in M(D)$，$X Z_1^*Z_2$ 属于平移后的交代数，且 $Z_i$ 与 $X,\phi(\psi)$ 都交换。上式在平移后的楔上给
$$
        \langle Z_1\Omega,X\phi(\psi)Z_2\Omega\rangle
                 =\langle\phi(\psi)Z_1\Omega,X Z_2\Omega\rangle .
$$
由[旁侧小球的图核心](../equality/box.md#用旁侧小球提升)，$M(D)\Omega$ 是 $\phi(\psi)$ 的核心。故 $X$ 与全部这些场的谱投影交换，因而属于 $M(W_l')'=\mathcal A_l$。最后一步是楔对偶，由几何模共轭给出。这样得到有限族的 (2)。

对任意族，设 $l\le f$。将直线认作斜率与截距组成的向量，则 $l$ 属于所有 $l_i$ 与向下竖射线的和集的闭凸包。否则有严格分离的线性泛函，截距系数非负。此系数为正时，归一后给出某点 $l(y)>\sup_i l_i(y)$。系数为零时，$l$ 的斜率严格超过全部斜率的上确界，或严格小于下确界，而各截距在 $f(0)$ 下方，取远处点仍得矛盾。故可用有限凸组合再向下平移逼近 $l$。每份这种仿射函数都在某个有限上确界下方，有限族结论可用。由 $U_l(1)$ 对斜率和截距的强连续性及楔代数的强闭性得一般情形。

特别地，$f(y)=y^2/d$ 时，全部外楔的空间交的内部恰为 $F_d$。因而 $M(F_d)\subset\widehat{\mathcal A}_f$。没有用此几何事实断言两代数相同。
