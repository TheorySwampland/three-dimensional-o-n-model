# 在远端记录取定后构造局部对称

**条件定理，研究推导待复核。** 在[任一磁聚点](../armmotion/subsequence.md)上取同一列格距和自由超滤。假设内框上的每份变换都可在各个局部窗内实现，但实现时允许任意依赖框外磁角。允许随框取完全不同的变换，不要求它们与平移相容。以下从中取出保持全部局部代数的紧交换群，再用[重复有限读数](orbit.md)比较条带率。[四孔特征标](../armmotion/four.md)与[环带两侧的分解](../armmotion/annular.md)给出了所需的内框变换。

## 内框的假设

记 $\mathcal K=\mathcal K_{\rm loc}$，采用[物理局部网](../armmotion/physical.md#两种读数) $\mathcal R(C)$ 及[极大交换的面乘子](../armmotion/masa.md) $\mathcal D$。令 $p=p_{\rm m}$ 为磁投影，$\Omega$ 为真空，$\omega$ 为真空态。$\mathcal D$ 的每个元素保持磁空间。对坐标方框 $B_r=(-r,r)^2$，令
$$
                   \mathcal T_r=\mathcal D\cap\mathcal R(B_r)' .
$$
它包含全部在框外有代表的磁乘子。用这个代数只需对框内量子读数有对易性。对固定有界开坐标矩形 $C$，$C^\eta$ 表最大范数的开增厚。

考虑框逐渐穷尽全平面的情形。每一框给一族 $U\in\mathcal D$ 中的酉，$U\Omega=\Omega$。要求有一列 $r\to\infty$，使每个固定有界开矩形 $C$ 和每个固定 $\eta>0$ 在充分晚的框上均有
$$
    \boxed{\qquad
       U^{\pm1}\mathcal R(C)U^{\mp1}
            \ \subset\ \mathcal R(C^\eta)\vee\mathcal T_r
                  \quad\text{对这一框的全部 }U .
        \qquad}                                                     \tag{1}
$$
取有向网也可以，亦可只对方片要求 (1)，因为[任意小片的生成](../cofinal/open.md)允许在正余量内把紧内支撑的矩形读数用小片生成。一般矩形的生成见[有限格形的外部](../cofinal/exterior.md)。给定 $C,\eta$，以有限多固定方片覆盖 $\overline C$，使这些片的稍大同心方片仍在 $C^\eta$ 内，取小片直径小于覆盖的 Lebesgue 数即可。另要求每框可从这些酉取有限凸组合，沿框弱算子收敛至 $p$。只须对每个向量的二次型作相应逼近，权重可随向量改变。

则有
$$
         \boxed{\qquad Z_{\rm p}(a)=Z(a)\quad(a>0).\qquad}         \tag{2}
$$
这里按坐标法向读两率，另一个坐标法向也可用同一结论。

对实际模型的应用是，取[四孔的群](../armmotion/four.md#由特征标得到的酉)中包含 $\overline B_{2r}$ 的方框，三只外孔可随 $r$ 选择。逐框由该文 (3) 取得磁投影的凸组合逼近，不用在不同的框之间识别标签。对任一固定小方片，只要它的 $\eta$ 增厚紧含于 $B_r$，就可在[环带分解 (2)](../armmotion/annular.md#结论)中取 $B_-=B_r$。框外磁乘子在 $\mathcal T_r$ 中，故给出 (1)。以下分开给出局部抽取及群的论证。

## 框外的记录在定窗上一致趋于独立

固定有界矩形 $C_0$。当 $r$ 充分大时，$\mathcal R(C_0)$ 与 $\mathcal T_r$ 的真空联合态在空间张量积上正规，且
$$
       \delta(C_0,r):=
       \big\|\omega_{\mathcal R(C_0),\mathcal T_r}
              -\omega_{\mathcal R(C_0)}\otimes\omega_{\mathcal T_r}
           \big\|\ \longrightarrow\ 0 .                             \tag{3}
$$
先固定 $r_0$ 在 $C_0$ 外留正余量。正规性由[物理矩形的有限逼近](../armmotion/physical.md#物理矩形中的有限逼近)中对 $\mathcal R(B_{r_0})'$ 的分解得到。取 $C_0$ 的稍大闭包作该处的内框即可。

$\bigcap_r\mathcal T_r$ 只有标量。事实上其中的 $T$ 保持磁空间，并与每份物理局部激发交换。由[任意聚点的局部磁酉](../fixed/entire.md)，每一有限支撑的实时间磁酉都可在充分大的坐标矩形上实现，且约化磁空间。因此 $T$ 在磁空间上与全体局域磁代数交换。另一方面，$\mathcal D$ 在磁空间的限制属于全局磁代数，因为每个有界窗内的磁乘子有磁楔提升，见[极大交换性 (1)](../armmotion/masa.md#结论)。所以 $T$ 的限制属于该代数的**中心**。磁时间平移 $V_t$ 的共轭作用 $\alpha_t$ 将中心送到中心，故
$$
       \langle T\Omega,V_t T\Omega\rangle
         =\omega(T^*\alpha_t(T))
         =\omega(\alpha_t(T)T^*)
         =\langle T^*\Omega,V_{-t}T^*\Omega\rangle .
$$
由能量非负，上式的谱测度只在零。真空唯一性来自[磁场聚类](../../os/cluster.md)及正谱锥，所以 $T\Omega$ 是真空的倍数。在物理空间上，$T$ 与一个小开盒的全部制备交换，而[小开盒真空循环](../cofinal/open.md)，故 $T$ 是标量。

现在 $\mathcal T_{r_0}$ 的任一正规泛函 $\psi$ 在 $\mathcal T_r$ 上与 $\psi(1)\omega$ 的范数差趋于零。否则在这些子代数的单位球中取反例的弱星聚点，必为标量，矛盾。用有限和 $\sum\phi_i\otimes\psi_i$ 在前对偶范数内逼近联合态，再将 $\psi_i$ 换成 $\psi_i(1)\omega$，便得 (3)。

## 固定一份远处的取值

先对固定一框和一个 $U$，取一张有限表的局部算子 $A$，各自指定矩形和正余量，取 $C_0$ 含所有增厚后的矩形。记
$$
             B_A^\pm=U^{\pm1}A U^{\mp1}.
$$
由 (1)，对同一张有限正交投影分割 $\sum_j e_j=1$，$e_j\in\mathcal T_r$，可取
$$
             B_A^\pm\simeq \sum_j e_j B_{A,j}^\pm,\qquad
      B_{A,j}^\pm\in\mathcal R(C^\eta),\qquad
                  \|B_{A,j}^\pm\|\le\|A\| .                        \tag{4}
$$
逼近可在任意给定的有限向量表上同时对算子及其伴随作到任意精度。先用有限个 $\mathcal T_r$ 系数，再以有限值函数在范数中逼近这些系数，同时细分。可在每块上作 $B\mapsto B\max(1,|B|/\|A\|)^{-1}$，零算子单独处理。这个连续截断与投影 $e_j$ 的限制相容，用 Kaplansky 稠密性即得所需界。对同一算子若需几种支撑，可列为几份输入。选取 (4) 时把固定长度以内的所有词及伴随都在真空上逼近，用逐个替换即可。

给 $j$ 以概率 $\omega(e_j)$。对任意固定词 $W$，把每个 $B_A^\pm$ 以 $B_{A,j}^\pm$ 代换，记为 $W_j$。还可保留未变换的固定局域算子。由 (3)，
$$
 \sum_j\left|\omega(e_j W_j)-\omega(e_j)\omega(W_j)\right|
          \le \delta(C_0,r)\,\max_j\|W_j\| .
                                                                    \tag{5}
$$
这是在空间张量积上以每项各自取适当相位的 $\sum_j W_j\otimes e_j$ 测试。把 $W_j$ 换回实际词后，若差在真空上趋零，左边第一项的总误差也趋零，因所有 $e_j$ 的任意取相位之和都是收缩。

以下三组关系因此可在同一个取值 $j$ 上同时逼近。在每个关系中用任意 $\sum z_j e_j$，$|z_j|\le1$，左乘原等式中的算子再取真空期望，等式仍成立。前两组只用 $U\Omega=\Omega$ 及 $[U,e_j]=0$。
$$
 \begin{aligned}
 \omega((B_A^\pm)^* B_B^\pm)&=\omega(A^* B),\\
 \omega(A^* B_B^+)&=\omega((B_A^-)^* B),\\
           (B_{AB}^\pm-B_A^\pm B_B^\pm)\Omega&=0 .
 \end{aligned}                                                       \tag{6}
$$
最后一组取差的模平方。表中还包括单位元。由 (5) 和相位的选择，每个等式以 $B_{A,j}^\pm$ 代入后的标量误差绝对值，其加权和趋零。对固定的一张有限表，先使框足够大，再使 (4) 足够精确即可。第三行亦即向量误差在均方下趋零。

## 从有限表取出酉

定义
$$
  \mathcal G=\{V\in\mathcal U(\mathcal K)\cap\mathcal D:
       V\Omega=\Omega,\ V\mathcal R(C)V^*=\mathcal R(C)
                    \text{ 对所有有界开坐标矩形 }C\}.
$$
先证明，给定有限个 $A,B$ 的真空向量和任意误差，充分晚的框中 (4) 所得的有限矩阵
$$
                         \omega(A^* B_{B,j}^+)
$$
在概率趋于一的取值上，能由同一枚 $V\in\mathcal G$ 的矩阵 $\langle A\Omega,V B\Omega\rangle$ 逼近。这里允许一开始就在 (4) 的表中加入有限个额外算子并要求充分高的精度。

若相反，有一批框及酉，使无论如何将表扩大、余量缩小及误差减小，离开这些群矩阵某个固定邻域的取值总质量仍有固定正下界。按有限测试及精度取网。在每张表上，可以在这批取值中选出一个满足所列 (6) 至趋零误差的 $j$，因为每个固定有限表可先使 (5) 的右端充分小。以下对该网取一个尾部超滤。包含任意有限个局域算子及有限积；同一算子可以要求任意给定的支撑及任意小的固定余量。对局部的 $\mathcal D$ 乘子及常数，始终选它们自己作 (4)。

对固定的 $A$，向量 $B_{A,j}^\pm\Omega$ 在上述超滤下**强收敛**。取容纳 $A$ 的有界矩形，及另一张有正距的有界矩形，在扩大两者后仍有正距。在第二张矩形中取 $B$ 使 $\|(A-B)\Omega\|<\epsilon$，由[小开盒循环](../cofinal/open.md)可行。两份代入后的向量仍相差至多 $\epsilon+o(1)$，范数与原向量的范数相差 $o(1)$。算子分别在两张扩后的矩形内，范数各有固定上界。取各自弱算子极限 $A',B'$。由[正距矩形的真空联合态正规性](../armmotion/physical.md#物理矩形中的有限逼近)，两向量内积收敛到 $\langle A'\Omega,B'\Omega\rangle$。确实有限和的乘积泛函有此性质，可在范数内逼近联合态。于是
$$
 \|A\Omega\|^2-\epsilon\|A\Omega\|
       \le |\langle A'\Omega,B'\Omega\rangle|
       \le \|A'\Omega\|\big(\|A\Omega\|+\epsilon\big).
$$
让 $\epsilon$ 趋于零，得真空向量范数无损，因而是强收敛。这里对 $B$ 的算子范数没有随 $\epsilon\to0$ 的一致要求。

由 (6) 的 Gram 等式，两个极限向量分别为 $V_\pm A\Omega$，给出两个等距算子。不同支撑、同一算子的选择给出同一个向量。第二行给 $V_-=V_+^*$，故 $V=V_+$ 为酉。设 $A\in\mathcal R(C)$，用一种指定的 $\eta$ 取 $B_{A,j}^+$ 的弱极限 $A'$。对任意局部 $B$，用第三行及 $B_{B,j}^+\Omega$ 的强收敛，得到
$$
                   VAB\Omega=A' VB\Omega .
$$
所以 $V A V^*=A'\in\mathcal R(C^\eta)$。先对 $C$ 的紧内矩形作此论证，再用生成性，可去掉余量；对 $V_-$ 同理。对局部磁乘子有 $A'=A$。它们生成极大交换代数 $\mathcal D$，所以 $V\in\mathcal D$。单位元给 $V\Omega=\Omega$。这就造出了 $\mathcal G$ 中的一枚酉，与留在固定邻域外的选取矛盾。

对所有 $\mathcal G$ 不动向量 $\xi$，现在有
$$
        \lim_{\text{框}}\ \sup_U
              \big|\langle\xi,U\xi\rangle-\|\xi\|^2\big|=0 .          \tag{7}
$$
先把 $\xi$ 逼近到一枚固定的 $A\Omega$。由 (3)–(5)，$\langle A\Omega,U A\Omega\rangle$ 任意接近 $\omega(A^*B_{A,j}^+)$ 按 $\omega(e_j)$ 的均值。除去任意小概率，后一个数可由一枚 $\mathcal G$ 中的酉的系数逼近。所有这些酉固定 $\xi$，而去掉的小概率上有固定的 $\|A\|^2$ 上盖。按先取 $A$、再定概率和精度、最后放大框的次序得到 (7)。

对每个 $\mathcal G$ 不动向量使用 (1) 后的凸组合条件，得到 $p\xi=\xi$。反向，$\mathcal G$ 中每枚酉与 $\mathcal D$ 对易并固定真空，故固定磁空间。这里 $\overline{\mathcal D\Omega}=p\mathcal K$，由[两孔坐标](../armmotion/product.md)立即可见，$\Omega$ 在条件积中就是 $\sqrt k$，而两端及余面乘子生成全部乘子。因此
$$
                     \mathcal K^{\mathcal G}=p\mathcal K .
                                                                    \tag{8}
$$

## 平行平移自动对易

$\mathcal G$ 在强星拓扑下是紧群。确实对其中任意网，取酉及伴随的一切局部共轭的弱算子超极限。刚才的双矩形配对证明再次给出在真空上的强收敛，两份向量极限仍互为伴随等距，得到 $\mathcal G$ 中的强星极限。这里直接取 $B_A^\pm=V^{\pm1} A V^{\mp1}$，无需 (1)。整个论证也给出 $\mathcal G$ 的任意向量轨道预紧。

群交换，故共同本征向量张成稠密空间。给出一个不需群测度的证明。若它们的正交补有单位向量 $v$，在 Hilbert–Schmidt 空间取 $\{|Vv\rangle\langle Vv|:V\in\mathcal G\}$ 的闭凸包内最小范数元。它非零，因为轨道预紧，可选一有限秩投影使每份轨道向量在其上的平方质量至少一半。它是正紧算子，与群对易且像在该补空间中。取一枚正本征值的有限维本征空间，同时对角化群即矛盾。

[物理空间平移](../action/regular.md)将矩形及局部磁乘子一并平移，故正规化 $\mathcal G$。任一共同本征向量的平移仍是共同本征向量，且小平移后与原向量内积不为零。不同特征标的向量互相正交，故特征标在小平移下不变，分段即知在所有平移下不变。因此每份 $V\in\mathcal G$ 都与空间平移对易。

最后限制 $\operatorname{Ad}V$ 到 $\mathcal N_a$。真空轨道预紧，且在任意有限个向量组成的直和中取轨道闭凸包的最小范数元，按 (8) 正是磁投影。于是满足[一侧实现的三项条件](orbit.md#一侧实现)，得到 (2)。本步无需证明物理时间平移正规化这个群。
