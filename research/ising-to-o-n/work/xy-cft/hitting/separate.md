# 第一色投影保持两只分离圆盘，远移后仍是投影

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取一份[共形不动磁聚点及其完整物理网](../fixed/group.md#结论)。使用[不连通开片的精确对偶](../cofinal/exact.md#所有边界位置的对偶)。$\mathcal K$ 为物理真空生成空间，$\mathcal H\subset\mathcal K$ 为双色磁空间，两者用同一真空 $\Omega$。记 $\mathcal H_X\subset\mathcal H$ 为第一色 $X$ 的全部词生成的空间，$\Pi$ 为 $\mathcal K$ 上到它的正交投影。由[磁点的强局域性](../modular/local.md#结论)及[球面图](../fixed/cayley.md)，这份子空间在径向坐标就是[单轴投影](axis.md#第一色空间中的投影)所用的子空间。以下不用 $\mathcal K=\mathcal H$ 或全格距收敛 W。

记 $\mathcal R(D)$ 为时间零开圆盘 $D$ 的物理代数，也就是双锥 $\operatorname{dev}D$ 的代数。令 $\mathcal A(D)$ 为其中由第一色局域指数生成的代数，使用[连通开区的提升](../fixed/lift.md#连通开区的单次压缩)及[磁网与外网相等](../fixed/equal.md#从一次空间回到原磁网)。在不同连通开区提升同一个有界局部磁算子时，限制到磁空间都相同，在一只更大的物理开区上由真空分离即相同。

## 先在一只盘及其整个外部取期望

对任意 $D$，有正规保真空条件期望
$$
       E_D:\mathcal R(D)\longrightarrow\mathcal A(D),\qquad
             E_D(B)\Omega=\Pi B\Omega .                             \tag{1}
$$
在 $\mathcal R(D)'$ 也有同一真空向量公式，值域为
$J_D\mathcal A(D)J_D$，$J_D$ 为物理模共轭。

事实上 $\mathcal A(D)$ 约化 $\mathcal H_X$ 且其真空像稠密于其中。只对一个实色使用[局部真空循环](../fixed/entire.md#估计与结论)即可。物理盘的模群及模共轭均约化 $\mathcal H_X$。模群用[几何作用](../fixed/group.md#结论)，模共轭用[时间反演乘单位圆反演](../fixed/inversion.md#磁层与完整模共轭)。两种作用限制到磁空间都保留纯 $X$ 词闭包，后者亦可在欧氏球反演图直接检验。$J_D\mathcal A(D)J_D\subset\mathcal R(D)'$ 也约化 $\mathcal H_X$。盘的模群保持 $\mathcal A(D)$，由几何变换下 $X$ 的实标量变换律、局部提升的一致性即得。

在 $\mathcal H_X$ 上，$\mathcal A(D)$ 的模对象恰是以上限制。为说明其核心，在 $\mathcal A(D)\Omega$ 的真空图上两份 Tomita 作用相同。这份稠密域在物理模群下不变，因而是限制后的 $\Delta_D^{1/2}$ 的图核心。具体用模参数的高斯平均使 $\Delta_D^{1/2}$ 乘平均算子有界，再从稠密域逼近被平均向量，最后把平均宽度送零。平均可在图范数下用有限和逼近。故两份限制代数在 $\mathcal H_X$ 恰互为对易子。任一侧的 $B$ 压到 $\mathcal H_X$ 后与另一侧的小代数对易，因而有唯一的小代数提升，限制忠实由真空分离得到。这就给出 (1) 及外部版本，保幺、完全正、双侧模性质和正规性均由压缩及忠实正规同构给出。

记 $E$ 为这些期望在有界局部算子上的共同值。在包含支撑的两只盘中取值，可用同时包含它们的第三只盘及其真空分离识别。也可对平移后的双锥使用，因 $\Pi$ 与物理平移对易。于是 $E$ 与平移相容。

## 两盘的补集

设 $D_1,D_2$ 为两只有界开圆盘，闭包正离。则
$$
       \boxed{\qquad
       E\big(\mathcal R(D_1)\vee\mathcal R(D_2)\big)
                   \subset \mathcal R(D_1)\vee\mathcal R(D_2).
                 \qquad}                                            \tag{2}
$$
取包含两盘闭包的大盘 $B$，以 $E_B$ 定义左端。对任一与两盘正离的小盘 $U$，输入算子也在 $\mathcal R(U)'$ 内，故可另用外部期望。若 $U$ 在 $B$ 外，两份值同属 $\mathcal R(U)'$ 且真空向量相同，因而相等。任一其余的 $U$ 能沿两盘补集中的路径，以相邻有开交的有限小盘链连到 $B$ 外。相邻两份外部期望值都与开交中的小盘代数对易，真空向量又相同，由[任一开盒的循环性](../cofinal/open.md#一个共同的小开盒)相同。这给出与整个两盘开外部的对易。由[精确对偶 (2)](../cofinal/exact.md#所有边界位置的对偶)即得 (2)。此证明只识别物理支撑，没有断言值就在两个 $\mathcal A(D_i)$ 的并中。

## 远移及乘积真空

以 $e$ 表固定空间单位向量，$\alpha_R$ 表沿 $Re$ 的空间平移。对固定有界开盘 $D_1,D_2$ 和充分大的 $R$，用[正距的分裂](../pulserow/annular.md#两个严格分开的边界)作同构
$$
 \begin{aligned}
   \mathcal B_{12}&=\mathcal R(D_1)\bar\otimes\mathcal R(D_2),\\
   \pi_R:\mathcal B_{12}&\longrightarrow
              \mathcal R(D_1)\vee\mathcal R(D_2+Re),\qquad
               A\otimes B\longmapsto A\,\alpha_R(B),\\
   T_R&=\pi_R^{-1}E\pi_R .
 \end{aligned}
$$
各式在改变两盘时相容。$T_R$ 是正规收缩、保伴随且幂等。它保持 $\omega_R=\omega\circ\pi_R$，后者一般不等于乘积态 $\omega_\otimes$，$\omega$ 为真空态。记 $o=\Omega\otimes\Omega$。有
$$
                       \|\omega_R-\omega_\otimes\|\longrightarrow0
                               \quad\text{在 }\mathcal B_{12}.       \tag{3}
$$
确实先从第一盘和一只略大盘的整个外部之间取正规乘积表示，把真空联合态以有限和的乘积泛函作范数逼近。任意固定的外部正规泛函在移远的第二盘上趋于其在一的值乘真空态，此处是泛函范数收敛。否则取一列见证收缩，其平移后的弱算子聚点与全部固定平面开盘对易，由[整面的不可约性](../pulserow/annular.md#从平面紧集对偶取得中间因子)为标量。与真空及这一正规泛函配对即矛盾。于是有限和的比较成立，送逼近误差得 (3)。

## 能量紧性及极限投影

用到一项局部紧性。若 $Z_n$ 是 $\mathcal B_{12}$ 的有界列，在 $o$ 上关于两槽共同时间平移一致连续，则 $Z_n o$ 强预紧。只须对弱算子收敛子列扣去极限，设 $Z_n$ 弱趋零。令 $U(x)$ 表两槽共同的时空平移。对足够远的一份开类空平移集有
$$
                       \langle Z_n o,U(x)Z_n o\rangle\to0 .
$$
确实两份双盘及各自的移位在每个槽中都可留严格间隔，取纯空间的足够远位移及一个小邻域即可。由分裂，真空配对可用有限组正规乘积泛函逼近。另一方面，上述函数是正谱锥内一份正测度的 Fourier 变换。时间平移的一致连续性使能量尾一致小，可对时间 $[-s,s]$ 上的平方增量作平均，在能量大于 $2/s$ 处其权有正下界。谱锥给全测度紧性。任一极限测度在开类空集上的 Fourier 变换为零，故由[正谱锥的开集唯一性](../equality/physical.md#保持同一循环空间的局部制备)为零。总质量趋零，即得预紧。只用一个物理盘也有同一结论。

沿任一 $R\to\infty$ 的自由超滤，存在正交投影 $P_\infty$ 于 $\mathcal K\otimes\mathcal K$，满足
$$
        \boxed{\qquad T_R(Z)o\ \longrightarrow\ P_\infty Z o
                      \quad\text{强收敛}\qquad
                              (Z\in\mathcal B_{12}) .\qquad}          \tag{4}
$$
投影对全部固定盘共用，未说在不同超滤下一定相同。先对共同实时间平移范数连续的局部 $Z$ 使用上一段。对小平移 $\tau_s$，在略大的两盘内有
$$
                        T_R(\tau_s Z)=\tau_s T_R(Z)
$$
且用相同实 $s$ 和各盘固定的时间余量即可。这来自 (2) 及 $E$ 的平移相容性。故 $T_R(Z)o$ 强预紧。任意局部 $Z$ 可在略大盘内作共同时间平滑，在 $o$ 上任意接近。由 (3) 和 $T_R$ 对 $\omega_R$ 的平方收缩性，对每份固定局部输入 $Z$，
$$
                     \limsup_R\|T_R(Z)o\|\le\|Zo\| .
$$
因此对原输入亦得强极限。用共同大盘可同时比较任意有限个输入，故给出一份定义在稠密子空间上的线性收缩，延至全空间。

在 $\omega_R$ 下 $T_R$ 在真空向量上就是 $\Pi$。由 (3)，对各有界局部 $Z,W$，有
$$
 \begin{aligned}
     \langle P_\infty W o,Z o\rangle
          &=\lim_R\omega_R(T_R(W)^*Z)
            =\lim_R\omega_R(T_R(W)^*T_R(Z))\\
          &=\langle P_\infty W o,P_\infty Z o\rangle .
 \end{aligned}
$$
由稠密性即得正交投影。末行需要两份向量都强收敛；只取算子弱极限并不能证明幂等。

## 两槽的独立共形运动

对每一对 $D_1,D_2$，$P_\infty$ 与乘积代数关于 $o$ 的模群对易。事实上 $T_R(Z)$ 及伴随分别在 $o$ 上强收敛且共同有界，$o$ 对 $\mathcal B_{12}$ 分离，故由对易代数的循环性在整个空间强星收敛。记极限为 $T(Z)$，它仍在 $\mathcal B_{12}$ 内，且 $T(Z)o=P_\infty Zo$。在 Tomita 核心 $Zo$ 上，$P_\infty$ 因此同取伴随的反线性作用对易。由闭性对整个图成立，$1-P_\infty$ 也一样，故同模群对易。乘积态的模群就是
$$
                       \Delta_{D_1}^{it}\otimes\Delta_{D_2}^{it}.
$$
这也可在代数张量积的真空图上先核对，再用有界强星逼近取图闭包。

固定第二盘及 $t$，改变第一盘，再乘回第二份的逆。由此投影与第一槽中任意同参数两盘的模群之商对易。对半径 $r$、中心 $y$ 的圆盘，用[物理共形生成元 (1)](../fixed/group.md#结论)，$-(2\pi)^{-1}\log\Delta$ 是
$$
                    (r H-r^{-1}\alpha_y(C))/2 ,
$$
$H$ 为时间平移，$C$ 为单位反演共轭的时间平移生成元。对同心三种互异半径，其两份差张成 $H,\alpha_y(C)$。这里在有限维共形李群内取闭子群的李代数，同参数群之商的切向量属于该代数，末尾才用酉表示。$y$ 可任取，共轭后的特殊共形时间向量场关于 $y$ 的一次系数给两根 Lorentz 推进。由推进与 $H,C$ 的括号给出空间平移和空间特殊共形，再由两根推进得旋转，由 $H,C$ 得伸缩。故与第一槽的保时向正共形群通用覆盖表示对易。对调两盘得到
$$
     \boxed{\qquad
          [P_\infty,U_{\rm p}(g_1)\otimes U_{\rm p}(g_2)]=0
                          \qquad(g_1,g_2\text{ 任意}).
              \qquad}                                               \tag{5}
$$
这个论证只要两盘在同一时刻时有 (2)，无须任意类空二片交的对偶。

在 $\mathcal H_X\otimes\mathcal K$ 上 $P_\infty=1\otimes\Pi$，在 $\mathcal K\otimes\mathcal H_X$ 上为 $\Pi\otimes1$。对 $\mathcal A(D_1)$ 中的第一槽与任意第二槽用 (1) 的双侧模性质即可。还用到两盘中的纯 $X$ 算子各可提升到共同大盘的第一色代数。由局部循环性即得所述子空间等式。

## 最低层上的两种可能

仅本节**另假定**物理径向能量 $h=\Delta$ 的整个本征空间正好是两枚磁腿 $X,Y$ 的张成。记 $\mathcal Y$ 为横色 $Y$ 的单场空间，亦即径向向量 $[Y(0)]$ 的共形轨道闭线性包。由点内的解析展开及平移升元，轨道含全部球内 $Y$ 点向量；反向，单场闭包由共形作用保持。则
$$
          \boxed{\qquad
               P_\infty|_{\mathcal Y\otimes\mathcal Y}
                                      =0\quad\text{或}\quad1 .
             \qquad}                                                \tag{6}
$$
由 (5)，$P_\infty$ 保持两侧分别位于能量 $h$ 的张量空间。刚才的单侧等式使 $X\otimes X$ 被固定，$X\otimes Y,Y\otimes X$ 被消去，故 $Y\otimes Y$ 是本征向量，特征值为零或一。再用 (5) 即得 (6)。

上面只用了乘积强极限的投影性。没有把物理 $h$ 层的重数假定从磁 $h$ 层的已知单重推出，也没有单由 (6) 排除零分支。
