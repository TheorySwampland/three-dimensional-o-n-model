# 任意有限分量的固定荷首态

三维最近邻单位球面铁磁，固定有序点 $m>0$，$2\le N<\infty$。取偶周期方截面面积 $A=L^2$，用[整层转移与真空](gap.md)的 $P,\pi$，[层均值方向定理](memory.md)的子列和 $b$。$E_q$ 是整体第一平面荷为 $q\in\mathbb Z$ 的首能量，$E_q^{(2)}$ 为同一扇区计重数的第二能量，都相对真空。取正 Fourier 选相的首向量比 $f_q=\psi_q/\psi_0$，令
$$
      c_q=|q|(|q|+N-2),\qquad Y_q(n)=C_q(n_1+\mathrm i n_2)^q
                              \quad(q\ge0)
$$
在单位球面均方归一，$C_q>0$，负荷取共轭，$M$ 为复原到 $\mathbb R^N$ 的层平均。以下为研究推导，待复核。

## 定理

每个固定 $q$ 都有
$$
 \boxed{\begin{aligned}
        A E_q&\longrightarrow b c_q ,\\
        \|f_q-Y_q(M/m)\|_{L^2(\pi)}&\longrightarrow0 ,\\
        \liminf_L A(E_q^{(2)}-E_q)&\ge
             \begin{cases}2b,&N=2,\\ (N-1)b,&N\ge3 .\end{cases}
 \end{aligned}}                                                     \tag{1}
$$
第二行以及 $E_q/E_1\to c_q/(N-1)$ 对完整偶宽序列成立，因为 $b$ 一致离零且每列都有[过程收敛](memory.md)的子列。

$N\ge3$ 已由[首能量证明](tower.md)和[孤立首态证明](isolation.md)给出。这里补圆周，其方向的正旋转稳定子平凡。在圆周还有
$$
             \lim_L \|f_q\|_\infty=\lim_L f_q(\mathbf0)=1 .            \tag{2}
$$
下面不要求任何热迹极限，也没有把整层平均见到的单一能量直接当作首能量。

## 一　对齐层能读出整个首向量

取圆周及 $q>0$，记 $\mathbf0$ 为全零角层。和[一荷硬端振幅](../../large-charge/lowband.md#硬端的代价)相同，
$$
             1\le\|f_q\|_\infty=f_q(\mathbf0).
$$
具体地，从固定初层出发，末层自由，读末层一个位置的 $e^{\mathrm i q\theta_x}$。其期望的模在初层全零时最大，见[任意电荷的边界比较](../../continuity/order.md#正边界的极端性与四单位电荷)。取末层只有一半层内权，期望是未归一转移反复作用于这个单项式和常数后的比值。乘 $e^{n E_q}$ 再送步数 $n\to\infty$，得 $f_q$ 乘正常数，因该 Fourier 基有严格正首向量系数。最后一步由连续核可逐点读取。

对[硬端函数](hard.md)取 $r=\lfloor TA\rfloor$，得到精确读数
$$
                \langle f_q,U_{r,q}\rangle_\pi
                       = e^{-r E_q}f_q(\mathbf0).                    \tag{3}
$$
这是把 $P^r\bar f_q$ 在全角 $a$ 的层上取值后作一次 Fourier 积分。

## 二　先隔开角频，再送时间增长

由[层均值见到的谱](tower.md#二层均值在极限中看到的能量)和圆周的[方向过程](memory.md)，$\limsup_L A E_q\le b q^2$。同时有
$$
       \limsup_L\|U_{r,0}-1\|_2\le C e^{-c(T-1)}
                                         \qquad(T>1).
$$
确实 $U_{A,0}$ 的二阶范数由[对齐层上界](end.md)一致控制，此后用[整层谱隙](gap.md)，并用 $A E_1\ge c>0$，见[面积能量界](spectrum.md)。常数不依赖 $T$。

因而由[硬端角频式 (1)](hard.md)和 (3)，每个固定 $T>1$ 都有
$$
          \limsup_L e^{bq^2 T-r E_q} f_q(\mathbf0)
                           \le 1+C e^{-c(T-1)} .                     \tag{4}
$$
若沿某子列 $A E_q\to e_q<bq^2$，左边在该列至少为 $e^{(bq^2-e_q)T}$，取充分大的固定 $T$ 即矛盾。这证明 (1) 首行。再令 (4) 中的 $T$ 增大，得到 (2)。

回到 (3)，将 $U_{r,q}$ 替成 $e^{-bq^2T}\zeta^q U_{r,0}$，其中 $\zeta$ 是复层均值的单位方向。固定 $T$ 送 $L\to\infty$，得
$$
             \limsup_L|1-\langle f_q,\zeta^q\rangle_\pi|
                    \le C e^{-c(T-1)} .
$$
两者单位归一，故 $f_q-\zeta^q$ 在二阶均方趋零。$|M|\to m$ 和有界性得 (1) 第二行。负荷取共轭即可，零荷的首向量比恒为一。

最后，[整扇区间隙 (1)](../../large-charge/gap.md#整个电荷扇区的激发能隙)给
$$
             E_q^{(2)}-E_q\ge E_{q-1}+E_{q+1}-2E_q .
$$
其傅里叶行列式证明只要层内有限图连通和正边强，对周期边同样适用。用已得首行得到 $2b$，完成圆周的 (1)。

因此[固定荷贯通密度 (1)](length.md#结论)在圆周上对每个固定 $q\ge1$ 也成立，且局部极限保留全部 $q$ 个标号。确实[同点矩阵元 (3)](length.md#三同点插入检测全部标号)中 $\langle\psi_q,z_0^{2q}\psi_{-q}\rangle$ 的极限由 (1) 第二行等于 $a_{2q}$，这里用横向平移和[层内局部平均](deletion.md#二每层的剩余平方)。故 $\Pr(K=q)=1$。该推论本身没有处理随宽度增长的圆周荷。
