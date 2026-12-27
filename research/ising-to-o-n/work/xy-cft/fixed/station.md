# 最外层物理单位的驻定选取

**研究推导，待复核。** 固定[三次底荷的大盒平均 (1)–(2)](../pulse/cube.md#结论)所用的全部内层选择，包括磁聚点 $P$、制备和共同振幅 $t=8M/(\kappa a_*)$。例如可用[整轨中位数 (8)](../pairball/median.md#同一份下确界)。只在[单侧平面振幅](../pulse/lower.md#结论)最后另加的物理单位 $n\to\infty$ 上作选择。本页不要求内层各行伸缩不动，也不把未取极限的格自旋按伸缩识别。

## 结论

可以取一份非空紧空间 $\mathcal X$，每个 $\omega\in\mathcal X$ 是一份允许的最外层自由超滤，物理单位加倍给极小同胚 $\vartheta:\mathcal X\to\mathcal X$。空间上还可取 $\vartheta$ 不变概率。下文用 $s$ 表当前单位下的有理半径，记
$$
     d\mu_s=F_sG_s\,dp,\qquad
     X_s=\frac{t}{s^3G_s},\qquad
     \nu_s^\omega=\lim_\omega (X_s)_*\mu_s
                            \quad\text{于 }[0,\infty].
$$
$\lim_\omega$ 包括全部内层极限。$F_s,G_s$ 是[同一张壁的两个预测](terminal.md#确定的端值)。令 $c(\omega)$ 为该页 (1) 中的端值。$\mathcal X$ 上恰有以下一种情形。

* $c=\infty$ 处处成立。每个固定 $s$ 和每份选择都有 $\nu_s^\omega=\delta_\infty$。
* $c=0$ 处处成立。此时每个固定 $s$ 和每份选择都有 $\nu_s^\omega(\{0,\infty\})=0$。取[两壁混合 (1)](../pairball/mix.md#结论)里的谱隙指数 $\eta>0$。有常数 $C<\infty$ 使
  $$
   \boxed{\qquad
          \sup_{\omega\in\mathcal X}\nu_1^\omega([K,\infty])
                       \le C K^{-\eta/(3+\eta)}
                                                \qquad(K\ge1).
          \qquad}                                                    \tag{1}
  $$
  特别对所有二幂半径 $s$，$\mu_s$ 下 $t/G_s$ 有同一上尾界。此分支亦有[真实平面整荷分档 (5)–(6)](../pairball/reverse.md#传到真实平面的整荷)。

在第二种情形，取[平面附加参数](test.md#条件独立的多份试验)的 $\lambda_x^\omega$，$W$ 为该荷的[保球权](weight.md)。令
$$
             Y_0^\omega=W\int_{(0,1]} r^{-1}\,d\lambda_x^\omega(r),
     \qquad Y_\infty^\omega=\lim_{s\to\infty}e^{-sH}Y_0^\omega,
     \qquad \psi_s=(2s)^{-3} L_s v .
$$
在**每份** $\vartheta$ 不变概率下，几乎处处有
$$
       \boxed{\qquad
        Y_\infty^\omega=0
           \quad\text{或}\quad
            \int\psi_1 Y_\infty^\omega\,dq=\infty .
             \qquad}                                                \tag{2}
$$
若 $\int\psi_a Y_0^\omega\,dq<\infty$ 在某个 $a>0$ 成立，则这些样本中几乎处处无无限占据。特别，只为取得一份合用的极限时，余下的非零热调和投影只需处理**正底矩无穷**的情形。该选取仍然允许第一种情形，也没有消去有限时间的无标记退出。

## 加倍只移动最外层

取 $n=2^j$，$j\in\mathbb N$。先考虑全部自由超滤的空间 $\mathcal X_0=\beta\mathbb N\setminus\mathbb N$。以 $\vartheta$ 表 $j\mapsto j+1$ 的延拓，在这个空间上是同胚。每个有界标量列的超滤值是连续函数。题设的大盒、真壁和物理嵌入对每份这样的最终选择都成立。

对每个有理 $s$，$\omega\mapsto\nu_s^\omega$ 弱连续，且
$$
             \nu_s^{\vartheta\omega}=(x\mapsto8x)_*\nu_{2s}^\omega .
                                                                    \tag{3}
$$
事实上在 $n$ 下的 $F_s,G_s$ 可直接取旧单位下的 $F_{ns},G_{ns}$。内点放大为 $n^3 Z$，归一外点为 $n^{-3}Y$，分别由半径因子抵消，见[物理单位换元 (4)](../pulse/lower.md#负半空间中的小盒)。逐项比较时只需先固定 $n$ 再取缩点及远点极限。旧单位测试可在真格上原样使用，所求的 $\nu_s^\omega$ 由有界连续函数配对定义，固定 $n$ 的超滤值构成普通有界数列。两种单位在真壁处相同，$X_s$ 的额外 $s^{-3}$ 产生 (3) 中的八倍。由此 $c(\vartheta\omega)=8c(\omega)$。

取 $\mathcal X_0$ 中任一非空闭的极小不变子集 $\mathcal X$，存在性由闭集链紧性得到。有限段的轨道经验概率任一弱星聚点为不变概率。这里只用紧 Hausdorff 空间上的连续函数配对，可以用子网，或对轨道均值取一份超滤再用正泛函的测度表示。

写 $b(x)=x/(1+x)$。由[真壁上的上鞅](terminal.md#实际样本上的上鞅)，
$$
                   b(c(\omega))=\inf_{j\ge0}
                                       \int b\,d\nu_{2^j}^\omega
$$
是上半连续函数。若某处 $c>0$，则沿其正半轨道 $b(c)$ 趋一。极小性使轨道任一尾段稠密，故每个 $\epsilon>0$ 下 $\{b(c)\ge1-\epsilon\}$ 这个闭集就是整个空间。于是全体 $c=\infty$。若没有这样的点，则全体 $c=0$。

## 零端值时的统一上尾

设全体 $c=0$。由上节的单调性和紧性，连续函数 $\int b\,d\nu_{2^j}^\omega$ 在整个 $\mathcal X$ 一致趋零。由 (3) 和满射性，这也就是
$$
          \sup_{\omega\in\mathcal X}\int b(2^{-3j}x)\,d\nu_1^\omega(x)
                                         \longrightarrow0 .
$$
故 $\nu_1^\omega$ 的无穷点没有质量，其普通上尾一致趋零。换成任一固定 $s$ 同理。零点没有质量由[真实外振幅不超过临界档 (2)](../pairball/reverse.md#外振幅不超过临界档)得到。

取连续 $0\le a\le1$，支在 $[0,K_0]$，使 $\int a\,d\nu_1^\omega\ge1/2$ 对全体 $\omega$ 成立。给定 $R=2^j$ 足够大，在 $S_1$ 用 $a(X_1)$，在 $S_R$ 用 $0\le g(R^3 X_R)\le1$，$g$ 连续，支在 $[K/2,\infty]$ 且在 $[K,\infty]$ 上为一。在真实两壁联合律 $\mathbb P_{1,R}$ 上，由[上鞅式 (2)](terminal.md#实际样本上的上鞅)有
$$
    \lim_\omega \mathbb P_{1,R}(a(X_1)g(R^3 X_R))
                   \le \frac{2R^3}K\lim_\omega\mathbb P_{1,R}(a(X_1)X_R)
                   \le \frac{2R^3 K_0}K .
$$
若中间极限仅按上极限读取，同样成立，因左测试支撑有界。按[两壁混合](../pairball/mix.md#结论)，左端至少为
$\frac12\int g\,d\nu_1^{\vartheta^j\omega}-C R^{-\eta}$。再用满射性，取 $R$ 是与 $K^{1/(3+\eta)}$ 可比的二幂，即得 (1)。这一步只提供小于一次的矩。

## 真实截幅的加倍式

对每份 $\omega$ 写 $b_k^\omega(x)=\int r^k d\lambda_x^\omega(r)$。先说明
$$
   \boxed{\quad b_k^{\vartheta\omega}= L_2^* b_k^\omega L_2
                  \quad\text{作为乘子},\qquad
                  Y_0^{\vartheta\omega}=L_2^*Y_0^\omega .
                  \quad}                                            \tag{4}
$$

取一只固定的负半空间紧内盒 $A$，用[单盒的混合矩 (6)](test.md#条件独立的多份试验)。二阶测试 $f$ 可先取[两孔的有限磁表 (4)](../copy/segment.md#两孔表同时表示一枚极限向量)作强逼近。在当前最外层的每个 $n$，用按此物理单位重读的同一张表，取完内极限。这给每个超滤同一份强逼近。把单位改为 $2n$，在未改的 $n$ 单位下相应极限向量是 $L_2 f$。确实，固定相对倍数只改变同一个实际格距列的单位，严格内部小盒的平移和热参数同倍重标，磁坐标按固定场的伸缩律搬动。两份正锥及两孔坐标的内在识别一致，见[物理伸缩](scale.md)及[两孔表的同单位比较](../pairball/median.md#逐时刻的正分布与共同的比较)。对一般 $f$，让有限表误差趋零。实际代表无须在各 $n$ 单独位于所用物理荷，只要最后代表所需的 $f$。

$W_A$ 的非负强代表同样由有限表逼近后取正部，再截在 $t$。投向 $W_A$ 的误差仍至多为原二阶误差，由[单侧振幅 (1)](../pulse/lower.md#结论)给出。在加倍前的单位该代表趋向 $L_2 W_A=W_{2A}$。关键是 $t$ 不随最外层 $n$ 改变。因而切口的 $k$ 次乘积在两种单位中就是同一个原格测试。

具体地，可先令 $|f|\le B W_A$ 并把 $f$ 的实际近似按模限在 $Bt$，由同一上盖及格运算的连续性，最后二阶误差可任意小。若截在 $t$ 的两份盒代表为 $a,a'$，则
$$
       E\!\left[|f'|^2 |(a/t)^k-(a'/t)^k|\right]
                    \le k B\|f'\|_2\|a-a'\|_2 .
$$
换 $f'$ 自身的误差由 Cauchy 直接控制。于是每个 $\int |f|^2 d_A^k b_k^\omega\,dq$ 都是紧空间上连续函数，是固定有限表给出的一列连续函数的一致极限。这里 $d_A=W_A/W$，所用的逼近误差对每个 $\omega$ 有同一上界。由 $W_A>0$ 去掉 $B$ 限制。比较加倍前后实际测试即得
$$
         \int |f|^2 d_A^k b_k^{\vartheta\omega}\,dq
                    =\int |L_2 f|^2 d_{2A}^k b_k^\omega\,dq .
$$
$L_2$ 保持 $W$ 且为正格酉，故 $L_2 d_A L_2^*=d_{2A}$，按乘子读取。去掉严格正的 $d_A^k$ 得 (4) 第一式。连续测试弱配对同样可去掉 $d_A^k$，先在 $d_A>1/C$ 上，余项由 $b_k^\omega\le1$ 控制。所以对每份二阶向量，$b_k^\omega$ 乘这份向量为弱连续、有界的向量函数。

在零端值分支，$\lambda_x^\omega(\{0\})=0$ 几乎处处。用 $1/r=\sum_{j\ge0}(1-r)^j$ 逐项取 (4) 第一式，并用 $L_2 W=W$ 得第二式。按[倒数的截幅 (1)–(4)](profile.md#共同截幅的上盖)，$Y_0^\omega$ 几乎处处有限，$e^{-sH}Y_0^\omega$ 递减到物理角上的调和投影。按 $L_2 e^{-sH}L_2^*=e^{-2sH}$，故还有
$$
                    Y_\infty^{\vartheta\omega}=L_2^*Y_\infty^\omega .
                                                                    \tag{5}
$$

## 驻定律上的矩

说明下列扩充值函数可测，
$$
                        J(\omega)=\int \psi_1Y_\infty^\omega\,dq .
$$
先把 $W$ 换成一列 $W_A\uparrow W$，并把上一节的几何级数取有限项。这给一列非负二阶向量，递增至 $Y_0^\omega$，逐向量关于 $\omega$ 弱连续。物理空间可分，故作二阶范数连续的运算后仍 Borel 可测，例如作用 $e^{-mH}$ 和取与 $K v$ 的最小值。先送两项递增截断，再送整数 $m\to\infty$，所得 $Y_\infty^\omega\wedge K v$ 的各次极限均因 $K v$ 上盖而在二阶范数中成立。与 $\psi_1$ 配对再送 $K\to\infty$ 证明可测性。没有将未截断逆矩的积分直接交换到递减极限中。

由 (5)、热调和性和 $L_2\psi_1=8\psi_2$，
$$
             J(\vartheta\omega)=8\int\psi_2Y_\infty^\omega\,dq
                                             =8J(\omega) .
$$
所以任何不变概率下 $0<J<\infty$ 的概率为零，只须把这一事件按 $[8^j,8^{j+1})$ 分割，各片等概率。$\psi_1>0$，得 (2)。若某处 $\int\psi_a Y_0^\omega\,dq<\infty$，先由 $Y_\infty^\omega\le Y_0^\omega$ 得在 $\psi_a$ 处积分有限，再用热调和性回到 $\psi_1$。此时 $Y_\infty^\omega=0$ 与[无无限占据 (2)](../pairball/lifetime.md#结论)相接，因为投影自非负余量。

## 固定壁径向坐标的连续性

零端值分支给出一份连续函数 $0\le\varphi\le1$，支在 $[0,K_0]$，使
$$
       \lim_\omega\mu_{2^j}\big(\varphi(t/G_{2^j})\big)\ge1/2
                  \qquad(\omega\in\mathcal X,\ j\in\mathbb Z).
$$
这只用 (1) 和加倍式。对任意固定这样的连续阈值，更一般对任意固定支撑的非负连续阈值，用[真实壁的径向展开 (2)](../pairball/radial.md#结论)置
$$
   W_s^{\varphi}=s^{-3}F_s\varphi(t/G_s),\qquad
   b_j(\omega)=(B s)^3 x_{B s}(W_s^{\varphi}),\qquad s=2^j ,
$$
$B$ 为共同足够大的二幂。对每个固定有限径向能量上限 $E$，记 $P_E=\mathbf1_{\{D\le E\}}$。有

$$
       b_j(\omega)=b_0(\vartheta^j\omega),\qquad
       \sup_{\omega,j}\|b_j(\omega)\|<\infty,\qquad
       \omega\mapsto P_E b_j(\omega)\ \text{连续}.                  \tag{6}
$$
确实按[整面展开的同荷步骤 (4)–(5)](../pairball/mix.md#在任一子事件上只留同一物理荷)，在距离 $B s$ 的平面上预测 $W_s^\varphi$ 所得 $\eta_{B s}$ 位于同一物理荷，且 $\|(Bs)^3\eta_{Bs}\|$ 共同有界，$\|b_j\|$ 的上界由展开和壁范数给出。记 $C$ 为反演后的时间能量。则
$$
                 e^{-C} b_j=(Bs)^3 L_{2Bs}^*\eta_{Bs} .
$$
右端与固定物理向量的配对连续。仍用有限两孔表在该面上逼近这份测试向量，所得实际内层标量列的超滤值连续，误差在所有最终选择上有共同上界，由 $\eta_{Bs}$ 的界乘测试向量的逼近误差给出。固定 $s$ 时单位加倍的比较按 (3) 的同一原格壁计算，$F_s,G_s$ 不变，$s^{-3}$ 同 $(Bs)^3$ 相消，恰给 $e^{-C}b_j(\vartheta\omega)=e^{-C}b_{j+1}(\omega)$。用 $e^{-C}$ 单射得向量式，值域稠密及共同二阶上界给出 $b_j$ 弱连续。有限带维数有限，即是 (6)。

上述结论允许保留所有指定的有限壁测试和固定有限能量坐标。驻定概率只加在最终选择上，未在每格将不同单位下的角状态混合成一个状态。
