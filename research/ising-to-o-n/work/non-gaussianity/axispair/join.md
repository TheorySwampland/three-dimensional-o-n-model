# 一条互配的余项被五条真路径的时间排除

**研究推导，待复核。** 取[真实三臂时间](clock.md#结论)的三维最近邻零场、固定有限 $N\ge3$、偶周期磁化率端点同温周期热力学极限、W、共同纪录及进一步子列，记号相同。这里先给时间不等式，再列出排除双中心余项所需的两个普通磁读数。方法来自[五条路径](../replica/threeclock.md)与[四臂取等](../replica/fourarm.md)，无须牛顿核或可积二荷纪录。

## 真路径下界

设 $A,B$ 为两座互离小盒，$U$ 为与两盒由同一张坐标面严格隔开的非零非负光滑体积磁窗。记 $x=i/R\in A,\ y=j/R\in B$。在[共表实际时间](../traceaxis/active.md#普通链的绝对时间)下记
$$
     \mathcal J_R(F)=\frac1{R^6 k_R}
          \sum_{x\in A,\,y\in B}\int F\,d\Pi(ij,iU,iU,jU,jU).
$$
总质量有界。取[三臂时间 (1)](clock.md#结论)以 $x$ 为心的壳表 $W_n^x$，按 $p$ 遍历上述五条路径，则
$$
        \boxed{\qquad
          \lim_{n\to\infty}\limsup_R
            \mathcal J_R\left(\left(3-\sum_p L_p(W_n^x)\right)_+\right)
                                     =0 .
              \qquad}                                              \tag{1}
$$
先固定 $n$，每个格距先送体积。也可交换两座盒。

确实，读普通桥 $U\to U$，末图对两根不同实色各开一份实际符号簇。用 $T_i$ 表这条桥上的时间，$Y_i^{(l)}$ 为第 $l$ 色的绝对值乘其所在开块的同色绝对值窗和，均用含余量的 $\mathbf S$。置
$$
          H_A=\frac1{R^3\sqrt{k_R}}
                        \sum_{x\in A} T_i Y_i^{(1)},\qquad
          H_B=\frac1{R^3\sqrt{k_R}}
                        \sum_{y\in B} T_j Y_j^{(2)} .
$$
由[一切口的内档高矩 (5)](../rise/transit.md#先让桥的一端留在远处)与[共用内档](../rise/range.md#任意固定阶数共用一张表)，各自在桥和开块的未归一测度下有全部固定阶矩上界。这里两份端窗同取 $U$，分格证明只用开块奇偶、窗侧严格间隙及普通磁矩。因两实色不同，按[余图的两次切口](../replica/vanishing.md#一条普通桥上的非负读数)，$H_A H_B$ 只保留第一次切口先于第二次的一部分，给出 $\mathcal J_R(1)$。主桥被切成 $Ui,ij,jU$，余图指定另两条 $iU,jU$。两次时间的取序在对主桥开块以前或以后均可。

对固定 $\epsilon>0$，在 $H_A$ 中只计时刻 $t$ 满足
$$
    |L_{<t}(W_n^x)-1|+|L_{>t}(W_n^x)-1|>\epsilon
$$
的停留份额，得 $\widetilde H_A$。由单次切口与[三臂时间集中](clock.md#结论)，$\mathbb E_*\widetilde H_A\to0$，其中 $\mathbb E_*$ 指未归一积分。因 $\widetilde H_A\le H_A$，由高矩也得 $\mathbb E_*[\widetilde H_A H_B]\to0$。按刚才的顺序在两处切开，$L_{iU}(W_n^x)$ 和 $L_{ij}(W_n^x)+L_{jU}(W_n^x)$ 均趋一于 $\mathcal J_R$ 的测度意义。指定 $iU$、$jU$ 可各自换编号，故这给两根 $iU$ 各一份、$ij$ 与其中一根 $jU$ 合计一份。余下的一根非负，所求正部又至多三，故得 (1)。

## 只读三色的两份磁矩

取颜色方向
$$
   u=(e_1+\mathrm i e_2)/\sqrt2,\quad v=\bar u,\quad
   h=(e_1+\mathrm i e_3)/\sqrt2,\qquad
   S=\operatorname{diag}(1,1,-2,0,\ldots,0).
$$
写 $Q_i=(u\cdot\mathbf S_i)^3/\sqrt{k_R}$，
$V=h\cdot\mathbf S_U$，$D(w)=(2R^3b_R)^{-1}\sum_l w(l/R)\mathbf S_l^\top S\mathbf S_l$。两份读数为
$$
      F_R(x,y)=\pi[Q_i\bar Q_j V^4],\qquad
      F_R(x,y;w)=\pi[Q_i\bar Q_j V^4 D(w)] .
$$
因为 $u,v,h$ 各自为零向量，第一份只可能是上面的五条路径，系数为 $C_3=9\cdot4!/16$。确实 $ij$ 选一条有九种，其余外臂与四个窗标号作双射，每根窗臂付 $1/2$。第二份中标记落在这些路径上时，沿路径插入 $S$，缩并不变。其它接法非负，因为 $u^\top S u=v^\top S v=0$，$h^\top S h=3/2$，迹为零。故对 $w\ge0$，
$$
 \begin{aligned}
   R^{-6}\sum_{x,y}F_R(x,y)&=C_3\mathcal J_R(1),\\
   R^{-6}\sum_{x,y}F_R(x,y;W_n^x)
                    &\ge C_3\mathcal J_R\left(\sum_p L_p(W_n^x)\right).
 \end{aligned}
$$
用 (1) 得
$$
       \liminf_n\liminf_R R^{-6}\sum_{x,y}
             [F_R(x,y;W_n^x)-3F_R(x,y)]\ge0 .                     \tag{2}
$$
这里只用一枚真二荷标记，没有含平方奇性的同窗误差。

## 若两枚三荷只余一根互配

假定上述两矩在 $R\to\infty$ 时可用以下代换，允许 $x,y$ 在任意两座互离小盒，壳表先固定 $n$。只需对盒平均成立。设 $X=u\cdot\mathcal X(x),\ Y=v\cdot\mathcal X(y)$，在[一处三荷](projection.md#结论)的高斯参考中，
$$
    Q_i\bar Q_j\mapsto
             a^2 X^3Y^3+\lambda(x,y)X^2Y^2,\qquad
    V\mapsto h\cdot\mathcal X_U,\qquad
    D(w)\mapsto\frac\alpha2\int w(z)\mathcal X(z)^\top S\mathcal X(z)\,dz .
                                                                    \tag{3}
$$
其中 $\lambda$ 连续，普通磁窗在参考中直接用母窗，标记不自配。这正是[只剩一根互配](../harmonic/nativeboth.md#结论)的形状，(3) 要求在原图加上第三实色与真标记。有此输入则
$$
                              \lambda(x,y)\le0 .                  \tag{4}
$$

令 $p=G U$。不带标记时两项分别为
$$
      F_3=C_3 a^2 G(x-y)p(x)^2p(y)^2,\qquad
      F_2=\frac{4!}{16}\lambda(x,y)p(x)^2p(y)^2 .
$$
加标记以后，在 $W_n^x$ 的各壳，若标记在一条从 $x$ 发出的线上，相应的 $p(x)$ 或 $G(x-y)$ 被替为 $\alpha\int w_{l,x}(z)G(x-z)p(z)\,dz$ 或将 $p(z)$ 换为 $G(z-y)$。矩阵缩并不变，故趋于原值。没有从 $x$ 出发的线经过标记时，费用随壳的总质量趋零，这包括一条从 $U$ 经标记到 $U$ 的连线。$x$ 自连为零。各估计在两盒一致，所以先取格距极限再送 $n$，带标记的极限为 $3 F_3+2 F_2$ 的盒积分。代入 (2) 得 $\int_{A\times B} F_2\le0$。因 $p$ 严格正且可用任意小盒，得 (4)。

## 真面取等

假定 (3) 还给出去掉所有磁窗及标记的双三荷矩极限。则在任一坐标反射对应的镜像点 $x,y$，
$$
      \lim_R \pi[Q_i\bar Q_j]
           =6a^2 G(x-y)^3+2\lambda(x,y)G(x-y)^2
           \ \ge\ 6a^2G(x-y)^3 .
$$
最后一项是对真面的反射 Cauchy。具体用三枚同号互离普通近点的积乘 $a$ 逼近三荷，先送格距再令三点趋于 $x$。按[单中心分离公式](projection.md#结论)，交叉项与替代项的反射平方都趋于 $6a^2G(x-y)^3$。因而有 (4) 时这些点必取等，且
$$
          \boxed{\quad a=1/\sqrt6,\qquad
           \left\|\Pi Q_i-a(\Pi[z_i/\sqrt{g_R}])^3\right\|_2
                              \longrightarrow0 .\quad}             \tag{5}
$$
首项取 $x=0,y=e_1$，此时原三荷二点和磁核都为一。第二项再用[普通磁词真面预测](../frame/rigid.md#真面预测)，组内同号没有缩并，移动三点的磁预测在各固定阶范数连续。任意两枚分离中心可用某坐标面隔开，故由 (5) 及真面条件独立，两三荷矩在所有异点上均趋于 $G(x-y)^3$。于是 (3) 的 $\lambda$ 处处为零。这一步没有假定互配余项的符号。
