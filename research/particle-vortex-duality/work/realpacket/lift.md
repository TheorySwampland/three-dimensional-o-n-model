# 由真空图和楔压缩传递双锥中的全部有界操作

**条件定理，研究推导待复核。** 按[有界局部操作的传递](../match/packet.md#输入和强收敛的含义)取原 GG 与 XY 的同一列。取其第一项互离纯单位点匹配，保留两侧实时间场的假设。将第二项的全半径四点界减为下面的**二点**条件；并不要求 GG 的某个四点在缩小间隔时仍有共同多项式界。

写 $S(s)$ 为所取 GG 真空的单位单极二点，$s$ 为物理距离。取
$$
  \ell_R(v)=\log \frac{S(vR)}{S(R)},\quad
   \boxed{\qquad
       \lim_{\delta\downarrow0}\limsup_{R\to\infty}
               \int_0^\delta \log(1+\ell_R(v))\,dv=0 .
       \qquad}                                                      \tag{1}
$$
例如在 $1\le s\le R$ 有 $S(s)\le C (R/s)^p S(R)$ 即可，甚至 $C(R/s)^p$ 换成 $\exp(C(R/s)^p)$ 也够。见[双对数积分的例子](filter.md#结论)。固定质量上已有非零全尺度定比时，二进步即给出幂上盖。本页的弱化主要用于稀疏尺度和变质量列。

## 结论

对任意有界开集 $O$，XY 局部代数 $\mathcal M(O)$ 中的每个收缩 $X$ 都可由 GG 局部场代数 $\mathcal F_R(O)$ 的收缩 $X_R$ 逼近，在[点词确定的强收敛](../match/packet.md#输入和强收敛的含义)意义下，
$$
       X_R\psi_R\to X\psi,\qquad
               X_R^*\psi_R\to X^*\psi\qquad(\psi_R\to\psi).
                                                                    \tag{2}
$$
允许固定有限矩阵及指定的整数荷，即各矩阵元的荷为行权减列权。因而[小盒局部制备对压强的下界](../match/tile.md#单位方格中的制备)也可用上述两项输入。对 GG 场生成元只需强控制**作用真空**的图向量，所有远处输入由[有界楔元的弱压缩](compress.md#结论)处理。

## 先取得真空图

固定紧支于一只开双锥 $D\Subset O$ 的实 Gevrey 窗 $g$，时空变量都取与目标场相容的阶。取一枚 XY 实磁分量的自伴涂抹 $B$。将给出支在 $D$ 内的实窗 $g_R$，使相应归一 GG 涂抹 $B_R$ 有
$$
                           B_R\Omega_R\longrightarrow B\Omega
                                  \quad\text{强}.                  \tag{3}
$$
$B_R$ 在共同域上先用两个齐荷点场的厄米组合，再按[实分量的闭包](../match/packet.md#从实分量到矩阵)取从属于 $\mathcal F_R(D)$ 的闭对称算子。只需闭对称，容许它不自伴。

在幂比条件下可取 $g_R=g$，因为[真空能带尾](once.md#一个与小盒分离的读数)有共同的 Gevrey 下降。一般的 (1) 仍可用光滑时间的近似单位修正 $g$。沿用[逐带选择时间窗](filter.md#逐个能带设计时间窗)的点态谱测度 $\mu_R$ 和 $M_k,n_k,\nu_k$。在该段的构造中，去掉固定的 $g_0$，只取概率核
$$
                   \Lambda_R=\mathop{*}_{k\ge m_R}\nu_k^{*n_k},
                             \qquad g_R=\Lambda_R *_t g .
$$
由 (1) 和每个固定 $v>0$ 处的纯点匹配，双对数积分共同有界，大 $k$ 的支撑和一致趋零。故任取 $m_R\to\infty$ 均使卷积核的支撑半径趋零，$g_R$ 是同阶实 Gevrey 窗，最终仍支在 $D$ 内。

取 $m_R$ 增长足够慢，以使 $0\le k<m_R$ 时有 $\mu_R([0,2^{k+1}])\le C 2^{2d k}$。确实对每个固定 $k$ 可先用 $v=2^{-k-1}$ 处的 $\int e^{-v E}d\mu_R(E)$ 和相应 XY 二点幂界，再对有限组作对角选择。这里 $d<1$ 是目标二点上界的场维数。$k\ge m_R$ 时
$$
             \int_{[2^k,2^{k+1})}|\widehat\Lambda_R(E)|^2\,d\mu_R(E)
                                                         \le e^{-2(k+1)}
$$
由所引构造成立。配合 $g$ 的时间 Fourier 快降，这给 (3) 左侧在缩放能量中的一致小尾。若 $g$ 不是张量窗，先对时间取 Fourier，再把模对紧支的空间积分即可，空间平移在每带都是等距。

最后给输出添固定正时间 $h>0$。此时单点态及其时空平移强收敛，因与严格点词的内积和范数由互离核直接得到，实平移由[谱测度的传递](angle.md#一份有正余量的中间向量)得到。卷积近似单位可由正传播的均匀平移连续性撤掉，固定窗可用支配收敛。再送 $h\downarrow0$，用上述共同小尾即得 (3)。

## 只压缩图投影

令 $Q_R$ 为 $B_R$ 的图在 $\mathcal H_R\oplus\mathcal H_R$ 中的正交投影。它的四个矩阵元都属于 $\mathcal F_R(D)$。选一只包含 $D$ 的平移右楔 $W$。任意子列再抽，使四个矩阵元在纯点词上都有弱压缩。令所得二乘二矩阵为 $Q$，它是正收缩。按[有界楔元的压缩 (1)](compress.md#结论)，对每个 $Y\in\mathcal M(W')$，
$$
                         Q\,\operatorname{diag}(Y,Y)
                             =\operatorname{diag}(Y,Y)Q .           \tag{4}
$$
另一方面，$Q_R$ 固定 $(\Omega_R,B_R\Omega_R)$，消去 $(-B_R\Omega_R,\Omega_R)$，后者只需对称性。由 (3)，
$$
         Q(\Omega,B\Omega)=(\Omega,B\Omega),\qquad
                           Q(-B\Omega,\Omega)=0 .                   \tag{5}
$$
(4)、(5) 和目标场的强局域性给出
$$
         Q(Y\Omega,BY\Omega)=(Y\Omega,BY\Omega),\qquad
                      Q(-BY\Omega,Y\Omega)=0 .
$$
这里 $Y\Omega$ 在 $B$ 的图范数中稠密。事实上取对面楔内一只更小的开盒，利用[目标磁网的开集循环性](../../../ising-to-o-n/work/xy-cft/modular/local.md)先作 Hilbert 范数逼近，再在盒的预留时间余量内卷积固定的光滑时间窗，得到任意固定阶能量范数的逼近。令时间窗趋于单位，即在能量光滑域上稠密，而该域是 $B$ 的核心。

因 $B$ 自伴，上述两个图空间正交互补，故 $Q$ 必为 $B$ 的正交图投影。这也说明所有子列压缩相同。正交投影的弱压缩极限仍为投影时即有强收敛，因为对任一强收敛输入 $u_R\to u$，
$$
          \|Q_Ru_R\|^2=(u_R,Q_Ru_R)\to(u,Qu)=\|Qu\|^2 .
$$

## 回到酉群和矩阵

任一目标图向量均可用 $Q_R$ 作用于一列对应向量来强逼近。$B_R\subset B_R^*$，所以同一图逼近也适合伴随。对两份 Hilbert 空间上的
$$
                D_R=\begin{pmatrix}0&B_R^*\\ B_R&0\end{pmatrix},
                \qquad D=\begin{pmatrix}0&B\\ B&0\end{pmatrix}
$$
得到自伴图逼近。按[预解、酉群及矩阵传递](../match/packet.md#从实分量到矩阵)的末段，$e^{itD_R}$ 压到等距对角给 $e^{itB}$ 的强星收缩逼近。有限乘积、线性组合和矩阵收缩的统一函数演算给所有局部收缩，按内部圆群平均保留指定荷。由[开区内的小双锥生成](../match/packet.md#任意开区域)得到 (2)。在 (1) 下窗的修正只用于 (3)，楔上检验对易所用的窗一直是固定的。
