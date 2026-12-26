# 四模比较的多窗联合估计

**原格定理，研究推导待复核。** 用[有界角区试验的同一纯化](batch.md#一份矩阵的估计)，但把外侧读数放在 $X$。给出两种合并方式。第一种允许一个等时面的真实线性磁报告，对侧任意量子读数。第二种只看一侧的真空向量是否构成具有共同上界的试验表。这些估计直接用于每个模时间，接近零时另见[方差与条件信息](batch.md)。

## 可同时支付的分离信息

在纯态 $D A B X$ 上令 $D'\subset D$，$L_i$ 支在 $D'$，$M_i$ 支在 $X$。前者可仅指 $D$ 的一个张量因子。令
$$
 \begin{aligned}
    w_1(t)&=\rho_{DB}^{it}\rho_X^{-it}\Omega,\qquad
    w_0(t)=\rho_D^{it}\rho_{BX}^{-it}\Omega,\\
    g_1&=I_\Omega(D':A X),\qquad
    g_0=I_\Omega(D':A B X),\\
    C_{i,r}(t)&=\langle w_r(t),L_i^* M_i\,w_r(t)\rangle .
 \end{aligned}
$$
由 [Schmidt 展开](../equality/compression.md#平面系统与条件互信息)，$C_{i,1}$ 与 $C_{i,0}$ 正是
$U_{DB}(t)U_{DAB}(-t)$、$U_D(t)U_{DA}(-t)$ 在 $L_i\Omega,M_i\Omega$ 之间的矩阵元。对所有 $t$，
$$
           I_{w_r(t)}(D':X)\le g_r .                                 \tag{1}
$$
确实可把 $w_1$ 写成 $\rho_X^{-it}\rho_{AX}^{it}\Omega$，把 $w_0$ 写成 $\rho_{BX}^{-it}\rho_{ABX}^{it}\Omega$，于是 (1) 为数据处理。更具体地两侧的单独边缘始终与真空相同，左侧由这次改写看出，右侧由 $w_r$ 原定义看出。$g_r$ 可用每一格距上的完整外部，不随试验窗的个数另付。若 $D'$ 为严格留白的坐标矩形，见[完整远端](../action/direct.md#低能向量的正乘积支配)。

## 同一真角面的线性报告

设 $L_i$ 为 $D'$ 内真实时间零角自旋的实线性组合
$$
 L_i=\sum_{z,c} b_{i,z,c} s_z^c,\quad
   w_{i,z}=\sum_c|b_{i,z,c}|,\qquad
   H_{ij}=\sum_{z,z'} w_{i,z}w_{j,z'}
                             \frac{G(z-z')}{2}.
$$
$G$ 为复二点。若 $\|M_i\|\le1$，则
$$
 \boxed{\qquad
  \sum_i |C_{i,r}(t)|^2\le 2\|H\|\,g_r,\qquad
  \sum_i |C_{i,1}(t)-C_{i,0}(t)|^2\le 4\|H\|(g_1+g_0).
       \qquad}                                                       \tag{2}
$$
这里 $H$ 为取系数绝对值后的 Gram 上盖。$M_i$ 彼此可以不交换，可在每个 $t$ 独立选择。也可将 (2) 第一式左侧各项分别取上确界。

取 $r,t$ 固定，将 $M_i$ 乘适当相位再取实部得自伴收缩 $N_i$，令非负实数 $a_i$ 任意，
$Y=\sum_i a_i L_i\otimes N_i$，$\mu=\omega_{D'}\otimes\omega_X$。由[分量配对上界](../../os/cluster.md#分量不等式)及反号对称，
$$
            \mu(e^{\lambda Y})
                     \le \exp(\lambda^2 a^{\mathsf T}H a/2)
                           \qquad(\lambda\in\mathbb R).
$$
具体地等时奇数阶全消失，偶数阶的每个有序积在 $X$ 上取绝对值至多一，其余用 $w_{i,z}$ 配对，第 $2k$ 阶至多 $(2k-1)!!(a^{\mathsf T}Ha)^k$。相对熵变分及 Golden–Thompson 不等式给
$$
        \lambda\sum_i a_i |C_{i,r}(t)|
                  \le g_r+\lambda^2 a^{\mathsf T}H a/2 .
$$
无限维可向两侧的有限秩角落外加余项标号作局部保迹压缩。先对 $Y$ 的固定压缩用有限维不等式和数据处理，再由原态迹范数逼近及一致有界指数的强收敛送回。取 $\lambda>0$ 优化，再用欧氏对偶性，即得 (2)。

若 $X$ 上只有一份共同的经典报告，$M_i$ 为其上任意复函数，另有
$$
             \sum_i\frac{|C_{i,r}(t)|^2}{\omega_X(|M_i|^2)}
                        \le 2\|H\|\,g_r                              \tag{3}
$$
且不需一致有界，零分母项取零。事实上给定报告后对 $L_i$ 的后验均值向量 $\mu_i$ 使用同样的条件相对熵变分，得
$\mathbb E\sum_i|\mu_i|^2\le 2\|H\|g_r$，逐项用 Cauchy 即得。只有共同报告时才在此证明中把上确界范数改成二次均值。

例如在 W 下由[全列严格指数](../normalization.md)，$G$ 有正则变动指数 $-2\Delta<-1$。同尺度等间距一排盒，取每盒内正磁总和为单位方差，允许各窗口系数绝对值被上述归一化的常数倍逐点控制。由二点在离开碰撞处的相对幂界，第 $i,j$ 项至多 $C(1+|i-j|)^{-b}$，$1<b<2\Delta$，近处直接用 Cauchy，故 $\|H\|\le C$。二维方阵 $n=m^2$ 个窗口同理有 $\|H\|\lesssim m^{2-b}$，于是共同分离费用有界时每窗的平均平方至多 $C m^{-b}$。

## 只给一侧的向量

现在 $L_i,M_i$ 可以是任意有界算子。同一张表有 $n$ 项，$\|M_i\|\le1$。假设目标向量 $\xi_i$ 满足
$$
          \Big\|\sum_i c_i\xi_i\Big\|^2\le C\sum_i |c_i|^2 .
$$
取任意 $\epsilon>0$，设
$$
              \|L_i\|\le K,\qquad
         \sum_i\|L_i\Omega-\xi_i\|^2\le n\epsilon^2.
$$
$K$ 可随 $\epsilon$ 变化。对 $0<\tau<1$ 且 $n\tau^2>4C$，有
$$
 \boxed{\qquad
   \frac1n\sum_i |C_{i,r}(t)|
        \le 2\epsilon+\tau
                  +K \sqrt{\frac{g_r+\log 2}
                          {\log(n\tau^2/(4C))}} .
 \qquad}                                                            \tag{4}
$$

先把每个 $M_i$ 乘使矩阵元非负的相位。以 $V$ 表 $e_i\mapsto L_i\Omega$ 的列映射，$Z$ 表目标列，令 $P=\mathbf1_{[0,4C]}(V^*V)$。则
$$
      \|V(1-P)\|_{\rm HS}\le 2\|(V-Z)(1-P)\|_{\rm HS}
                                       \le 2\sqrt n\epsilon .
$$
这是先在被删各个右奇向量上比较长度。写 $\widetilde L_i=\sum_j L_jP_{ji}$。在 $w_r$ 上换成新算子时，由共同的 $D'$ 边缘和 Cauchy，均值误差至多 $2\epsilon$。设 $T=n^{-1}\sum_i\widetilde L_i^*M_i$，用算子列的范数及 $P$ 为投影知 $\|T\|\le K$。在乘积边缘 $\mu$ 上，
$$
               \mu(TT^*)\le 4C/n .
$$
确实展开后第一张矩阵是新列的 Gram 矩阵，第二张矩阵取自 $\omega_X(M_i M_j^*)$，迹至多 $n$。这只用原向量的 Gram 界，不需伴随向量也有相同的界。

以 $P_\tau=\mathbf1_{(\tau^2,\infty)}(TT^*)$，则 $\mu(P_\tau)\le 4C/(n\tau^2)$。二值相对熵给出
$$
         \langle w_r,P_\tau w_r\rangle
              \le (g_r+\log 2)/\log(n\tau^2/(4C)).
$$
用 $(1-P_\tau)T$ 范数至多 $\tau$，$P_\tau T$ 的期望以 Cauchy 估计，即得 (4)。

若 $g_r=o(\log n)$ 且每个精度的 $K$ 与 $n$ 无关，则 (4) 给每个模时间上的平均绝对值趋零，一致于所有 $M_i$。这也适用于每张表先取格距极限。不过它在 $t=0$ 也成立。因而在该分离预算下，同一批 Gram 有界的单位向量不可能在两侧同时由一致有界读数作任意精度逼近。要比较同一批向量上的模能量可改用[真空方差与有界条件信息](batch.md)，无需控制两侧的普通互信息。
