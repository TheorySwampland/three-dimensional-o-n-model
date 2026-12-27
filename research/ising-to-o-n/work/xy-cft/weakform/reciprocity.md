# 驻定弧的局部响应与两点互易

**条件定理，研究推导待复核。** 采用[有中心空格的固定通道](../relative/lift.md#改动一枚输入)和[驻定根方程 (3)](../relative/formal.md#输入的精确意义)，内部保留两色带符号置换，空间保留整个立方群。零阶为三维自由 XY 的一份共形磁场，假定所引[匹配分隔](../relative/matched.md)、[球芽实谱](../multiplication/uniform.md#结论)和[镜奇混合](../smoothing/visible.md)的输入。各正阶势取[全部有限矩的多项式层空间](../relative/lift.md#实部的二阶估计)。结论只用已给的驻定势弧。

取 $\mathbb k=\mathbb R$ 或 $\mathbb C$，$A_j=\mathbb k[t]/t^{j+1}$。设 $h(t)$ 是 $A_m$ 上的一份上述驻定势，模 $t$ 是基场，$m$ 任意。将其投到各阶。令 $E$ 为能量三的上述有限群不变部分，$M$ 为最低磁层。取[正式标记](../relative/lift.md#驻定有限代数的标记)所给的 $L_\lambda=b^{-\lambda}U_\lambda$ 和[光滑联合核](smooth.md)。则在 $A_m$ 上对任意单位向量 $e$，
$$
       H(a,d)=K(0,e;a,d),\qquad
       \boxed{\quad H(a,d)=H(d,a),\qquad
                    H(U_3a,d)=H(a,U_3d) \quad(a,d\in E\otimes A_m). \quad}   \tag{1}
$$
$H$ 的零阶实部是正定的球面内积。更一般地，所有只用 $E,M$ 标签的联合核有[单轴论证](axis.md#从总倍率确定单点的局部矩阵)中的全部无穷小共形律，包含各自的幂零矩阵。这里没有要求高阶核是某个实概率模型的矩。

## 低一阶取严格驻定的代表

零阶结论由[真实点态乘积](../relative/product.md#零阶是同一份磁场的点态插入)和[标量初级性](cluster.md#两个角矩)得到，$E$ 被有限磁词分开。设已到 $j-1$ 阶，取 $A_+=A_j,\ A=A_{j-1}$，以点表示从 $A_+$ 到 $A$ 的 $t$ 微分。上标 $+$ 表第 $j$ 阶，省略上标为低一阶。以下所有算子均随截断相容。低一阶的 (1) 已成立，故可用[根梯度核的正交补 (2)](../multiplication/quotient.md#驻定根有严格驻定的中心代表)，将 $\dot h$ 换成根梯度相同的中心代表 $R$，满足
$$
        \mathscr P R=R,\qquad
        V=\mathscr J_3 R\in E\otimes A,\qquad N_3 V=0,\qquad
        \mathscr J_{<3}R=0 .
$$
末式由[正式中心及标记 (1)](../relative/variation.md#记号与结论)给出。由同文的整格响应 (2)，对每个 $A_+$ 测试 $F$ 都有
$$
                  \frac d{dt}\nu_+(F)
                       =\nu(\dot F)+\sum_z \nu(F\,\tau_z R).         \tag{2}
$$
右侧未取微分处均先截断。选 $R$ 只用了低一阶的自伴性，没有使用待证的上阶结论。

## 先固定物理孔径

取 $b$ 进有理分离配置 $X$，固定各槽的常标签 $u_i$，能量 $\delta_i=3$ 或 $\Delta$。令 $N=b^k$ 足够大，使 $N x_i$ 均为整数。把[归一乘积](smooth.md#归一读数) $F_k^+(X;u)$ 代入 (2)。左侧随 $k\to\infty$ 趋于 $\dot K^+(X;u)$。这只是固定有限个系数取极限，误差由同格位置的任意幂逼近控制。

取[径向孔函数](axis.md#一阶响应的输入) $\chi$，记 $\zeta(v)=1-\chi(|v|)$。先固定 $s$ 充分大使物理半径 $2r$ 的各孔互离，$r=b^{-s}$。对格和乘以 $\prod_i\chi(|z/N-x_i|/r)$，由[远处极限 (5)](insertion.md#远处可直接取极限)，这一部分趋于
$$
          J_r(X;u)=\int\prod_i\chi(|w-x_i|/r)\,
                                      K(X,w;u,V)\,dw .
$$
其余恰为各个单孔，权为 $\zeta((z-N x_i)/b^{k-s})$。对每孔用[近处投影 (3)](insertion.md#近处保留精确局部投影)。任给精度 $a>0$，取充分大且固定的截止 $T$，第 $i$ 孔的贡献为
$$
   \sum_{\mu\le T}
       K\big(X;u[i\gets \mathcal M^{-k}B_{\mu,\delta}(k-s)u_i]\big)
                        +O(b^{-as}),\qquad \delta=\delta_i,           \tag{3}
$$
其中 $\mathcal M(Z)=L_\mu^{-1}Z L_\delta$，$B_{\mu,\delta}$ 见[壳增量 (4)](insertion.md#近处投影的一次壳增量)。误差对 $k\ge s$ 一致。尤其允许 $z=N x_i$ 的同一点乘积，不需要把连续核延拓到重合位置。

导数落在标记上时，用[任意格位的局部展开 (6)](smooth.md#对任意分离格位的局部测试)，提高 $T$ 以吸收归一化权。与 (3) 相加需在同一槽、同一能层的矩阵加上
$$
       \mathcal M^{-k}D_{\mu,\delta}
          +\mathbf1_{\{\mu=\delta\}} L_\delta^k\,
                          \frac d{dt}(L_\delta^+)^{-k},
       \qquad D_{\mu,\delta}=\mathscr J_\mu\dot{\mathscr j}_\delta^+ .
                                                                    \tag{4}
$$
总余项只另有 $o_k(1)$。第二项在 $\mu=\delta$ 时是 $k$ 的多项式，常数为零。确实实倍率 $b^{-\delta}$ 固定，剩余幂为有限对数的指数多项式。$\delta$ 是基场的量纲，磁倍率的正阶变化放在 $U_\Delta$ 中。

## 常数项取两次

下文逐个分析 (3)–(4) 的有限和，暂略下标 $\mu,\delta$。写 $\rho=b^{\mu-\delta}$，则 $\mathcal M$ 是 $\rho$ 乘幺幂矩阵。由[壳增量](insertion.md#近处投影的一次壳增量)
$$
           B(n)=B(0)+\sum_{l=0}^{n-1}\mathcal M^l A_0
                           +\sum_{l=0}^{n-1} E(l),
       \qquad \|E(l)\|\le C(\rho b^{-\epsilon})^l,                  \tag{5}
$$
其中 $A_0$ 为固定矩阵。先取 $n=k-s$，乘以 $\mathcal M^{-k}$，再看固定 $s$、$k\to\infty$ 的常数项。

* 若 $\rho>1$，$B(0)$、$D_{\mu,\delta}$ 及误差和经左乘后都趋零。主和为
  $$
                    (\mathcal M-1)^{-1}
                              (\mathcal M^{-s}-\mathcal M^{-k})A_0 .
  $$
  因此 $k$ 的常数项随 $s\to\infty$ 衰减。
* 若 $\rho<1$，误差和收敛到 $\sum_{l\ge0}E(l)$。替换以后的误差经左乘仍在每个固定 $s$ 趋零。主和公式同上，含 $\mathcal M^{-k}$ 的部分以及常矩阵的左乘都是 $\rho^{-k}$ 乘多项式。$k$ 的常数项只有 $(\mathcal M-1)^{-1}\mathcal M^{-s}A_0$，等于 $\rho^{-s}$ 乘多项式。
* 若 $\rho=1$，误差和同样可替换为极限。令 $P(n)=\sum_{l=0}^{n-1}\mathcal M^l A_0$，这是满足 $P(0)=0$ 的多项式。因 $\mathcal M^{-k}$ 也是多项式，$k$ 的常数项为
  $$
             B(0)+D_{\delta,\delta}
                       +\sum_{l\ge0}E(l)+P(-s) .
  $$
  $s$ 的常数项即
  $$
               \boxed{\quad
                  \Gamma_\delta=
                       B_{\delta,\delta}(0)+D_{\delta,\delta}
                               +\sum_{l\ge0}E_{\delta,\delta}(l).
                    \quad}                                        \tag{6}
  $$

说明为何在有 $O(b^{-as})$ 的未知误差时仍可如此读取。对每个固定 $s$，(2) 左侧及远处部分均收敛。全体局部项合起来是有限个正实指数乘多项式，另有 $o_k(1)+O(b^{-as})$。因此其合计的所有增长项和非常数的零指数项必为零，逐个比较最大指数和最高次数即可。余下合计的 $k$ 常数项与左侧极限减去 $J_r$ 相差至多 $C b^{-as}$。此处没有要求单个孔的增长项独立消失。接着对 $s$ 取常数项，因为[连续体积分有限部](cluster.md#体积分的有限部)存在，上述误差也消失。得到
$$
             \dot K^+(X;u)=\operatorname{fp}J_r(X;u)
                              +\sum_i K(X;u[i\gets\Gamma_{\delta_i}u_i]).
                                                                    \tag{7}
$$
$\Gamma_\delta$ 只依赖被触碰标签的种类和这一阶所选的势，不依赖其余标签、位置和总点数。它与有限对称群交换。故 (6) 在 $\delta=3$ 时把 $E$ 送入 $E$，在 $\delta=\Delta$ 时为标量。由[短簇的光滑展开](cluster.md#短簇公式)与低阶 Ward 在无穷远的上盖，$\operatorname{fp}J_r$ 在分离配置上连续，(7) 扩到全体实位置。

## 接到两点和截面

(7) 是[单轴上升 (3)](axis.md#一阶响应的输入)。该文 (1) 由[同格倍率](../relative/product.md#逐级细分点上的极限)和光滑延拓得到，(4) 已由[两个角矩](cluster.md#两个角矩)确定。故可用[磁词校准](axis.md#从总倍率确定单点的局部矩阵)升到 $j$ 阶。逐阶保留全部有限点数，或只保留该文列出的有限点数，即证 (1)。

若在[有限组复弧的共同商](jet.md#只取能被一元弧分开的商)上给定同一驻定根势及截面切向、余核的分配式，则由[送回降维截面](../multiplication/quotient.md#由轴配对送回降维截面)和 [Wf50](jet.md) 给出解析反对称项上盖。尚需从原格真实访问建立满足这些条件的共同坐标及分配，并检验峰方向常数项正性。本页没有由驻定两点互易单独推出全列唯一性。
