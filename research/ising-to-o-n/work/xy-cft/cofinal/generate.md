# 任一方片的全部量子压缩由任意小片生成

**条件定理，研究推导待复核。** 沿用[大方片的联合投影](reset.md)的三维自由 XY、$\beta_\chi$、W、U、同一格距超滤、磁空间 $\mathcal H$、物理真空生成空间 $\mathcal K_0$ 和一次压缩 $b$。保留 $\mathcal A_e(V)$ 的定义。对任一固定有界开正方形 $Q$、$Q\Subset V$，$e>0$ 任意，有
$$
    \boxed{\qquad b(Y)\in\mathcal A_e(V)
       \quad\text{对所有支在 }Q\text{ 的一致有界量子算子列 }Y .
           \qquad}                                                  \tag{1}
$$
特别地，右边可只用正方形的任意给定外余量，不要求 $e$ 同余量可比。证明不假定 $\mathcal K_0=\mathcal H$，不把 $Y$ 的格点核当成角乘子。

## 一份有间隔的角系数

以 $Z$ 表一片有界矩形环，取[正则参数](reset.md#半径的选择)使角条件投影保持磁空间。$d$ 是另一有界片 $L$ 上任意一致有界角函数，要求 $L$ 位于一张与 $Z$ 正离的有界矩形中。$w$ 是有界物理区域上的任意一致有界磁角函数，允许同时用两侧。则
$$
                   E[d\,w\mid Z]\quad\text{是磁函数}.               \tag{2}
$$
取 $d_0=P_{\rm f}[d]\Omega$，按[角投影的支撑 (1)](../hitting/support.md#主结论)在该矩形的略扩大上选一致有界磁代表，仍同 $Z$ 正离。在同一有界框内由真空分离，$b(d_0)=b(d)$。故对任一 $Z$ 上的一致有界角读数 $F$，
$$
 \begin{aligned}
       \lim_{\mathscr U} E[d\,w F]
          &=\langle\bar w,b(dF)\Omega\rangle
            =\langle\bar w,b(d)b(F)\Omega\rangle\\
          &=\langle\bar w,b(d_0)b(F)\Omega\rangle
            =\lim_{\mathscr U} E[d_0 w F].
 \end{aligned}
$$
内积两次只对 $d,F$ 或 $d_0,F$ 用[正距同层乘法](../modular/duality.md#全部有限能量)。测试本身可随格距变化，故两份给定 $Z$ 的预测在二阶超积中相等。$d_0w$ 是有界磁函数，再用 $Z$ 的正则性即得 (2)。

## 内部算子的条件矩阵元

在 $Q\Subset D\Subset E\Subset V$ 中取同心正方形，$Z=E\setminus D$，$x,z$ 为 $D,Z$ 的角，$m=p(dx\mid z)$。取满足[联合投影结论](reset.md#一次大块的条件投影)的正则半径。对任意 $E$ 内有界磁函数 $f,g$ 和 $Q$ 内的量子收缩 $Y$，置
$$
    c(z)=\langle f(\cdot,z)\sqrt m,\,
                            Y\,g(\cdot,z)\sqrt m\rangle_{L^2(D)} .
$$
这里 $Y$ 在 $D\setminus Q$ 张量恒等，密度根相对 $D$ 的 Haar 乘积。则
$$
                      \boxed{\quad c(z)\text{ 是磁函数}.\quad}      \tag{3}
$$

另取同心正方形 $Q\Subset A\Subset C\Subset D$，$B=C\setminus A$，$J=D\setminus C$，$a,b_1,j$ 为 $A,B,J$ 的角。写
$$
       v=p(db_1\,dj\,dz)\,p(da\mid b_1),\qquad
       k=\frac{p(da\mid b_1,j,z)}{p(da\mid b_1)} .
$$
取 $A,C$ 使 $B,C,E\setminus A$ 上的条件投影皆保持磁空间。按[两侧条件密度的磁性](reset.md#分离两侧条件密度的磁性)，$\sqrt k$ 在 $L^2(v)$ 中可沿超滤任意逼近为 $u(a,b_1)w(b_1,j,z)$ 的有界有限和，各因子在真律下均为磁函数。

对 $f\sqrt k,g\sqrt k$ 也有相同逼近。先在 $L^2(p)$ 逼近 $f,g$ 为两类有界磁函数的乘积有限和，乘 $\sqrt k$ 时误差在 $L^2(v)$ 中完全相同。具体地，按 $E$ 的正则性先在略小的正则方片上条件平均，使外框留有正余量；取半径递增到 $E$，由两侧投影的连续性得到二阶逼近。再用[任意小正离片生成 (1)](grid.md#结论)作用在真空上，取片小到任意一片要么含在 $C$，要么避开 $A$。将所得乘子按此分成两组，正是 $u,w$ 的形式。固定这些有限有界函数后再对 $\sqrt k$ 用上一段，得到所称逼近。

在每份 $b_1,j,z$ 上，$c$ 的内积先在 $A$ 的因子上取，再按 $p(db_1\,dj\mid z)$ 平均。两槽原向量就用
$$
                    (f\sqrt k)\sqrt{p(da\mid b_1)},\qquad
                    (g\sqrt k)\sqrt{p(da\mid b_1)} .
$$
因 $Y$ 只作用于 $Q\subset A$，代入上述两份逼近，由二阶 Cauchy 在 $z$ 的一阶中任意准确得到下述量的有限和，
$$
     E\left[d(b_1)\,\overline{w_1(b_1,j,z)}\,w_2(b_1,j,z)\mid z\right],
   \qquad d(b_1)=
     \left\langle u_1\sqrt{p(da\mid b_1)},Y u_2\sqrt{p(da\mid b_1)}\right\rangle .
$$
$d$ 一致有界，支在 $C$ 内，$C$ 同 $Z$ 有 $J$ 的正距，故 (2) 使每项均为磁函数。在实虚部上按原 $c$ 的统一界作截断，仍是磁函数，原一阶逼近提升到二阶。即证 (3)。没有要求不带 $J$ 留白的内矩阵元 $d$ 本身是磁函数。

## 在两侧同时插入有限秩收缩

仍写 $R=\Pi\setminus E$，$r$ 是其角。置
$$
           q=p(dz)\,m(dx\mid z)\,p(dr\mid z),\qquad k_D=dp/dq .
$$
任给 $\epsilon>0$，沿超滤有有界磁函数有限和
$$
             \left\|\sqrt{k_D}-\sum_{i=1}^l f_i(x,z) g_i(r,z)
                        \right\|_{L^2(q)}<\epsilon
$$
取上极限的意义下成立，仍用[分离两侧的振幅](reset.md#分离两侧条件密度的磁性)。在 $D$ 的因子内令 $W_z:\mathbb C^l\to L^2(D)$ 的第 $i$ 列为 $f_i\sqrt m$，并取
$$
         G=W_z^*W_z,\qquad L=(G+\lambda\,1)^{-1},\qquad
         P=W_z L W_z^*\qquad(\lambda>0).
$$
$P$ 是 $E$ 上以 $z$ 控制的正收缩。因 $\|(1-P)W_z\|\le\sqrt\lambda$，先固定有限和再令 $\lambda$ 充分小可得
$$
                    \lim_{\mathscr U}\|(1-P)\Omega\|\le2\epsilon .  \tag{4}
$$
确实按 $p(dz\,dr)$ 读时，真空在 $D$ 因子中的向量为 $\sqrt{k_D}\sqrt m$，目标有限和的系数列 $g_i$ 有一致二阶界。这里只用 (4)，无需整个量子收缩的核本身在迹类中有统一秩。

$G$ 的各矩阵元是 $\bar f_i f_j$ 给定 $Z$ 的条件平均，故为磁函数。$\lambda$ 固定时 $L$ 也逐项为有界磁函数。令 $C_Y=W_z^*Y W_z$，由 (3) 逐项为磁函数。在每一格距有严格的因式分解
$$
           P Y P=\sum_{i,j} f_i\,(L C_Y L)_{ij}\ T_D\,\bar f_j .
$$
所有系数都是 $E$ 内的有界磁乘子，故[在压缩中逐项乘法 (2)](reset.md#有界磁乘子可移过中间的压缩)和[大块投影 (1)](reset.md#一次大块的条件投影)给
$$
                            b(P Y P)\in\mathcal A_e(V) .
$$
由 (4)，$b(P)\to1$ 在 $\mathcal K_0$ 强成立。事实上先在真空上，再按[远端制备的稠密性](../equality/physical.md#保持同一循环空间的局部制备)用同一 $E$ 和一致收缩界即可。且
$$
       \|(1-[P])\xi\|^2\le\langle\xi,(1-b(P))\xi\rangle,
                              \qquad \xi\in\mathcal K_0 .
$$
所以原格超积中的 $[P]$ 在这些输入上趋于恒等。对每一对这样的输入，即得 $b(P Y P)\to b(Y)$ 的弱算子收敛，证明 (1)。这一步没有在 $Y$ 两侧自行插入物理能量投影。

## 任一小开盒内的物理循环

取固定非空开矩形 $O$，则 $\mathcal K_0$ 中真空对 $O$ 内的量子压缩循环。取任意生成 $\mathcal K_0$ 的局部词。各因子先装在某有界方片内，按 (1) 在其略扩大内由小到可放进 $O$ 的方片压缩所生成。用 Kaplansky 稠密性逐项强逼近，保留原来真实时间平移。每个所得有限词的真空向量属于 $O$ 内制备的闭包，由[各小片分别移动 (2)](../screening/tile.md#在开矩形内逐个制备)的谱锥延拓即可，实时间小移所需的略大方窗仍可放在 $O$ 内，按[压缩对偶](../modular/duality.md#收缩和放大)在 $O$ 内读取。

特别地，任一 $\mathcal K_0$ 上的有界算子若对 $O$ 内的所有压缩对易，杀掉真空即为零。已有正距的原格支撑可用这一结论。注意本页的生成定理以一张有界方片容纳 $Y$，并未把一份跨越多张相接方片的量子读数自动放在它们各自代数之并中。
