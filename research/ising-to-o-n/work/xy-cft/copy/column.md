# 有界局部生成元及其在变化场上的强星收敛

**研究推导，待复核。** 取[完整物理点场](covariant.md)及[实时间强图极限](continuous.md)。以下给出只以一枚任意能级涂抹场为输入的局部收缩。关键是把它在一份平移伸缩参数域中作成一列，使列算子及其伴随均有显式核心。没有要求原涂抹场本质自伴。

## 列和收缩

取实际物理单位双锥 $O=\{(t,y):|t|+|y|<1\}$，代数为 $M$。其余双锥可由相似运动或 Poincaré 运动得到。对任意有限径向带态 $v$ 及 $f\in C_c^\infty(O)$，令 $A=\phi_v(f)$ 先作用在 $\mathscr D_H=\bigcap_m\operatorname{Dom}(1+H)^m$。记 $A^\sharp$ 为[形式伴随](covariant.md#共同域和局部代数)。固定 $0<\rho<1$，可任意小，令
$$
        \Lambda=\{a=(t,\lambda):0<\lambda,\quad |t|+\lambda<\rho\},
               \qquad da=dt\,d\lambda,\qquad
        U(a)=e^{itH}L_\lambda .
$$
$L_\lambda$ 将长度乘以 $\lambda$。记 $\mathcal Z=L^2(\Lambda,da;\mathcal K)$，
$$
           (F_0\xi)(a)=A(a)\xi=U(a)A U(a)^*\xi,
                    \qquad \xi\in\mathscr D_H .                    \tag{1}
$$
则 $F_0:\mathcal K\to\mathcal Z$ 稠密定义可闭，闭包记 $F$。令 $h\in L^2(\Lambda)$，$\|h\|\le1$，以 $P_h$ 表对第一变量取 $h$ 内积。对每个 $s>0$，下列均为 $M$ 内收缩，
$$
     \boxed{\qquad
          R_s=(1+s^2 F^*F)^{-1},\qquad
          Z_{s,h}=P_h\,s F(1+s^2 F^*F)^{-1}.
           \qquad}                                                  \tag{2}
$$
把一切这些收缩连同单位双锥的实模群共轭加入，生成的冯诺伊曼代数恰为 $M$。若 $P_i\to P$ 为不动磁聚点，标签在固定有界带内按[完整物理带](physical.md#结论)传递，窗和其余参数收敛，则 (2) 与其伴随、固定模时间的共轭及任意固定有限乘积，均在[共同物理嵌入](../cofinal/family.md#一个共同的嵌入)中强星收敛。

## 伴随的核心

由[时间单位带估计 (7)](../fixed/board.md#实时间光滑窗)，有 $m<\infty$ 使
$$
              \|A(a)\xi\|+\|A^\sharp(a)\xi\|
              \le C\|(1+\lambda H)^m\xi\|
              \le C\|(1+H)^m\xi\| .
                                                                    \tag{3}
$$
使用了 $U(a)HU(a)^*=\lambda H$。因此 (1) 落在 $\mathcal Z$。取稠密测试域
$$
          \mathcal B=C_c^\infty(\Lambda)\otimes_{\rm alg}\mathscr V,
           \qquad \mathscr V=\bigcup_L E_{\le L}(D)\mathcal K .
$$
在此域定义 $G_0\eta=\int_\Lambda A^\sharp(a)\eta(a)\,da$。显然 $G_0\subset F_0^*$。下面证明
$$
              \boxed{\qquad F=G_0^*,\qquad F^*=\overline{G_0} .
                      \qquad}                                     \tag{4}
$$
即最大弱作用无额外向量。$\mathscr V$ 是 $F$ 的核心，由 (3) 与[有限径向带的图稠密性](covariant.md#生成元和共同域)可知。

给定 $\xi\in\operatorname{Dom}G_0^*$，写 $\eta=G_0^*\xi$。等价地，对于任一 $w\in\mathscr V$，
$$
              \langle w,\eta(a)\rangle=\langle A^\sharp(a)w,\xi\rangle
                                  \qquad\text{几乎处处}.
$$
由可分性、(3) 和图稠密性，可在一个共同满测集上同时允许所有 $w\in\mathscr D_H$。若 $b=(s,L)$，$L>1$，$|s|<\rho(L-1)$，则
$$
          b^{-1}(t,\lambda)=((t-s)/L,\lambda/L),\qquad
                                      b^{-1}\Lambda\subset\Lambda .
$$
用相似群乘法，$U(b)\xi\in\operatorname{Dom}G_0^*$，像是
$$
            (\mathcal U(b)\eta)(a)=U(b)\eta(b^{-1}a).
$$
变元给 $\|\mathcal U(b)\|\le L$，且 $L\downarrow1$ 时在上述 $s$ 范围内强趋恒等。可先用紧内连续简单张量，再用统一界。

现在取 $L>1$，把 $U(s,L)\xi$ 按 $s$ 作支在 $|s|<\rho(L-1)$ 的非负质量一光滑平均。所得向量在 $\mathscr D_H$，因为最左因子为实时间酉。相应弱像恰为 $\mathcal U(s,L)\eta$ 的同一平均，由闭图或测试积分直接得到。令 $L\downarrow1$，两槽都强收敛，因此 $\xi$ 在 $F_0$ 的图闭包中。证毕。这里伸缩略大于一专为在实时间平均时不离开已知的参数域，未将有限时间窗延拓为整轴。

## 局域和生成

若 $X$ 在 $M'$，用宽度小于 $(1-\rho)/2$ 的近恒等时间窗涂抹得 $X_\epsilon$。它保持 $\mathscr D_H$ 且同所有 $A(a)$ 在该域上对易，因为各 $aO$ 都在半径 $\rho$ 的小双锥内。于是有 $F X_\epsilon=(1\otimes X_\epsilon)F$ 在 $\operatorname{Dom}F$ 上成立，先在核心验证再闭图。令 $\epsilon\downarrow0$ 对 $X,X^*$ 都成立。对酉 $X$ 这也给伴随列的对易，故 (2) 确实在 $M$ 中。范数上界直接来自 $s x/(1+s^2 x^2)\le1/2$，$x\ge0$。

令 $N\subset M$ 为 (2) 及其模群共轭所生成的代数。因为 $\Omega\in\operatorname{Dom}F$，有
$$
                 s^{-1}Z_{s,h}\Omega\longrightarrow P_h F\Omega
                                          \qquad(s\downarrow0).
$$
右边的被积向量在 $\Lambda$ 内连续。对 $h$ 作紧内近恒等函数并允许线性倍乘，得到 $U(0,\lambda)A\Omega$ 在 $\overline{N\Omega}$ 中，任意固定 $0<\lambda<\rho$ 均可。取遍 $v,f$，由[单枚点场真空像的局部循环](covariant.md#共同域和局部代数)，$N\Omega$ 稠密。它在 $M$ 的模群下不变，按同页末段的 Gaussian 实模时间平均，$N$ 与 $M$ 的 Tomita 闭图相同，故 $N=M$。

可以只取一份固定 $0<\rho<1$，$s$ 取正有理数，$h$ 和 $f$ 分别取各自单位球或窗空间的稠密可数表，模时间取有理数。对 $v$ 只需在各有界径向带选一组基，因在上述真空像的极限上 $v$ 的作用线性。还允许用任意逐带稠密张成表，包括[平滑截带再补零](../cofinal/slot.md#每个槽的有限读数仍可逐级补全)所用的集合。

## 跨场和有限矩阵

在 $\mathcal K\oplus\mathcal Z$ 上取自伴块
$$
                      T=\begin{pmatrix}0&F^*\\ F&0\end{pmatrix}.
$$
任意闭稠密列的该块自伴，用两槽的伴随定义即可。由 (4)，$\mathscr V\oplus\mathcal B$ 是其一份核心。取变化不动场 $P_i\to P$ 的物理空间嵌入，$\mathcal Z$ 的相应嵌入先对简单张量作，再按范数延拓。每枚固定核心向量可用相同的有限参数表及离端的有限径向带实现。在这两槽上 $T_i$ 的作用传递到 $T$。理由如下。

* 对 $a$ 落在紧内子集，$U_i(a)^*$ 保持一切 $H$ 图界，群和输入按[跨场真极限](continuous.md#局部算子先留一段真时间热隙)传递，故 $A_i(a)$ 和 $A_i^\sharp(a)$ 的输出向量均有正确极限，允许 $a_i\to a$。这给紧内参数的共同 Riemann 逼近。若无共同连续模，可取两列参数在紧集趋于同一点而输出距离不趋零，与移动参数的结论矛盾。
* 在列的第一槽要覆盖整份 $\Lambda$，余区的范数由 (3) 和余下测度的平方根控制。第二槽测试本来紧支。

在 $T\pm i$ 的上述核心像上用预解式，因预解范数至多一，得到预解的强极限，再用连续函数演算得到 $(1+s^2T_i^2)^{-1}$ 和 $s T_i(1+s^2 T_i^2)^{-1}$ 的强极限。$P_h$ 及其伴随按简单张量传递，故得 (2) 全部强星结论。实模群的传递见[两个图核心](../cofinal/family.md#两个图核心)。

具体的有限矩阵逼近如下。取 $q_N$ 为[连续径向截断](../cofinal/slot.md#每个槽的有限读数仍可逐级补全)，在 $[0,N]$ 为一，$[N+1,\infty)$ 为零。取 $p_N$ 为 $L^2(\Lambda)$ 中递增的有限秩正交投影，取自一组紧内光滑正交基。令
$$
           F_N=(p_N\otimes q_N(D))\, F\, q_N(D),\qquad
           T_N=\begin{pmatrix}0&F_N^*\\F_N&0\end{pmatrix}.          \tag{5}
$$
基可由任一稠密可数表 Gram 正交化。取 $\mathcal B$ 的参数端只用这组基的有限包仍为核心，因 (3) 在固定带上给参数 $L^2$ 界。故 (5) 在两份核心上逐项趋到 $T$，仍有预解和 (2) 的强星极限。即使 $P_i\to P$ 和 $N_i\to\infty$ 同时发生，证明也一样。事实上核心输入最终原样保留，而左端截断对已强收敛的像可先用固定带及固定参数有限表逼近。注意 (5) 只作为计算法，截断后的算子不声称在局部代数中。

## 只用有限能带内的三点矩阵

式 (5) 的每个矩阵元只用固定有限带上的下列资料，

* 径向能量 $D$、球面转动、原点稳定子的三角标签作用；
* 同带两端的 $\langle w,\phi_v(0)u\rangle$。按[球面原点换图 (3)](cylinder.md#球面和正半径)这是径向两端与一枚单位球面插入的三点矩阵。

具体地，(1) 内的被积点场为
$$
                   \phi_{\lambda^D v}(te_0+\lambda x)
$$
对原窗 $f(x)\,dx$ 积分。对任一有限实时间点 $z$ 存在从原点到 $z$ 的共形运动 $k_z$，其酉是 $e^{iuD}$ 与球面转动的积，故**保持所有径向带**。确实对 $z=(t,y)$，$r=|y|$，取
$$
       u=\arctan(t+r)+\arctan(t-r),\qquad
       \theta=\arctan(t+r)-\arctan(t-r) .
$$
先从 $-e_0$ 在 $y$ 方向转动 $\theta$，按[平面球面图 (2)](euclidean.md#球面方向是同一实时间图上的类空点)到达时零半径 $\tan(\theta/2)$。再作径向时间 $u$，因为径向时间速度使 $\arctan(t\pm r)$ 各以 $1/2$ 运动，正好抵达 $z$。中间都留在正则图，$r=0$ 时无需转动。这些参数在固定紧集上可按连续局部图选取。因此[共形点场律 (2)](covariant.md#结论)给
$$
      \langle w,\phi_v(z)u'\rangle
            =\big\langle U(k_z)^*w,\,
                   \phi_{R(k_z,0)^{-1}v}(0)\,U(k_z)^*u'\big\rangle .
                                                                    \tag{6}
$$
右边全在原带内。式 (5) 的积分只对 $x,a$ 的已知光滑系数进行。固定 $N$ 所涉的参数基紧支，故避开 $\lambda=0$。固定各带矩阵大小和截断位置后，以上公式除去事先指定的截断函数，对所输入的有限矩阵只有实解析运算，可直接作矩阵指数与有限参数积分。

若另有一份固定几何运动 $g$，例如双锥模流或从单位双锥搬到小双锥的相似运动，先把整列共轭为 $(1\otimes U(g)) F U(g)^*$。其每个被积点只需再用一次 (2) 的几何变换，仍按 (6) 计算。该共轭列的核心可等价地取 $\mathscr D_D$ 及 $C_c^\infty(\Lambda)\otimes_{\rm alg}\mathscr D_D$。这两份域在群下不变，原核心在其中，(3) 给出从其上按全部图范数逼近的连续性。由有限带在 $\mathscr D_D$ 中稠密，仍可用 (5) 截断共轭列。跨场时，作用于有限带的 $U_i(g)^*$ 仍有每阶 $D_i$ 图界，由群共轭将每个 $D_i$ 写成同一组生成元的线性组合即可，故上述传递证明不变。

于是局部收缩的一切固定有限词、矩阵指数及其真空矩，都能用这些有限带数据取共同极限。在固定窗、有限组操作和共同标签能量上界下，矩阵元的逼近对全部不动场和单位球标签一致。若不然，取反例子列使场收敛，标签的超积按[完整物理带](physical.md#结论)都是真实有限带向量，违背同时变化的上段强星结论。这里对截止的逼近仍为定性，没有给出 $N$ 与误差的幂次关系。
