# 矩形切分的模群不逸出有限能量

**研究推导，待复核。** 沿用[两侧矩形对偶](duality.md)中的有限物理能量闭包 $\mathcal K_{\mathrm f}$、单次压缩 $b$、$M_\pm(s),N_\pm(s)$。真空为 $\Omega=[\Omega_R]$。取任一使[小方窗中的磁酉](../action/compact.md#与磁词及模形式的衔接)及[真磁空间强嵌入](../action/transfer.md)成立的磁列，包括自由 $\beta_\chi$ 的相应非高斯复返列。以 $j\mathcal H\subset\mathcal K_{\mathrm f}$ 表磁子空间。

固定矩形中心和长宽比，改变放大系数 $s>0$。在每个格距上用实际矩形因子 $Q(s)$ 切分，内外约化密度分别为 $\rho_R,\rho_R'$，令
$$
  p_R=P_{\overline{\mathcal B(Q(s))_{\rm sa}\Omega_R}^{\mathbb R}},
       \qquad U_R(t)=\rho_R^{it}(\rho_R')^{-it} .
$$
核上的虚幂可取恒一。对除去一个至多可数集后的每个 $s$，存在一个含 $j\mathcal H$ 的闭复子空间 $\mathcal L_s\subset\mathcal K_{\mathrm f}$，其上有
$$
 \boxed{\quad [p_R]=P_{\overline{M_-(s)_{\rm sa}\Omega}^{\mathbb R}},
             \qquad [U_R(t)]=\Delta_s^{it}\quad(t\in\mathbb R).\quad} \tag{1}
$$
$\Delta_s$ 是下文所述 $M_-(s)$ 在真空循环分离部分的模算子。内外同时成立，外部换成对易代数及逆模算子。特别地，从任一磁向量出发，在此切分作有限次实投影、乘 $i$ 或模酉，所得向量都还在有限物理能量闭包中。这里没有断言磁子空间本身模不变，也没有声称模流具有指定几何作用。

## 有界实现与闭实空间

对任一冯诺依曼代数 $M$ 写
$E(M)=\overline{M_{\rm sa}\Omega}^{\mathbb R}$，$p(M)$ 为其实正交投影。格点实空间的超积记 $E^{\rm lat}$，外部同样记 $F^{\rm lat}$。有
$$
  E(M_-(s))\subset E^{\rm lat},\qquad
  E(N_+(s))\subset F^{\rm lat},\qquad
                E^{\rm lat}\perp_{\mathbb R} iF^{\rm lat}.          \tag{2}
$$
以第一式为例，$Q(s)^c$ 上全部压缩在 $N_-(s)$ 内，所以 $M_-(s)$ 的酉在任意固定有限向量表上由真实 $Q(s)$ 内的酉强实现，伴随亦然。这是[压缩对偶 (2)](duality.md#收缩和放大)中的同时纯化论证。对任一自伴收缩 $X$，实现 $X+i(1-X^2)^{1/2}$ 的酉及伴随并取实部，给出所需真空向量。第二式用 $\mathcal A(Q(s))\subset M_+(s)$。最后一式只用每一格点系统的内外交换。因而即使 $E^{\rm lat}$ 也含算子范数无界的自伴实现，仍有这两侧约束。

取 $\mathcal S$ 为含可分磁子空间且在所有正有理半径的
$p(M_\pm),p(N_\pm)$ 下不变的可分闭复子空间。可从磁子空间反复加入这些投影的像并取闭复线性包。在 $\mathcal S$ 中取可数稠密向量，考察各向量在 $p(M_-)$ 与 $p(N_+)$ 下的投影范数平方。由单调性，去掉至多可数集后这些函数在 $s$ 均连续。因 $M_-(s)\subset M_+(s)\subset M_-(u)$ 对所有 $u>s$ 成立，外侧亦有反向次序，此时在 $\mathcal S$ 上有
$$
                   p(M_-(s))=p(M_+(s)),\qquad
                   p(N_-(s))=p(N_+(s)).                             \tag{3}
$$
事实上嵌套投影之差的范数平方就是两份投影范数平方之差。沿有理半径逼近，还知这四份投影均保持 $\mathcal S$。例外集的选择与模参数 $t$ 无关。

## 只取循环分离部分

固定以上 $s$，记 $M=M_-(s)$、$N=N_-(s)=M'$。令
$$
    e=P_{\overline{M\Omega}^{\mathbb C}}\in N,\qquad
    f=P_{\overline{N\Omega}^{\mathbb C}}\in M,\qquad
    \mathcal H_0=ef\,\mathcal K_{\mathrm f}.
$$
$e,f$ 对易，且均固定真空。两侧都含一个严格位于各自内部的小开方窗上全部单次压缩，故
$j\mathcal H\subset \mathcal H_0$。具体地，在每一方窗内放一个充分小的真磁双锥，所需酉的真实强实现将它的真空向量送入相应循环部分，再用[磁局部循环性](local.md#结论)。由于外侧代数含 $N_+(s)$，两侧可各自选用小方窗。

在 $\mathcal H_0$ 上，$efMef$ 和 $efNef$ 是互为对易代数的压缩代数。先由 $e\in M'$ 压到 $e$ 的像，$M$ 的限制与 $eNe$ 对易互补；再由 $f$ 在所限 $M$ 内作第二次压缩即得。真空对两者都循环，故也都分离。压缩后的闭实空间恰是 $E(M),E(N)$ 在此部分的限制。例如对 $X\in M_{\rm sa}$，
$efX\Omega=fXf\Omega\in E(M)$；
反向包含用闭包。故 $p(M),p(N)$ 都保持 $\mathcal H_0$。由[标准实空间的对偶](https://arxiv.org/abs/0812.1511)，在 $\mathcal H_0$ 上
$$
               \xi=p(M)\xi + i\,p(N)(-i\xi)                        \tag{4}
$$
为实正交分解。

取 $\mathcal L_s=\mathcal S\cap\mathcal H_0$。对 $\xi\in\mathcal L_s$，由 (3)，(4) 第二项可改用 $p(N_+(s))$。于是 (2) 使 (4) 恰好是到 $E^{\rm lat}$ 的实正交分解，亦是到 $iF^{\rm lat}$ 的实正交分解。得到 (1) 的实投影部分，且两投影都保持 $\mathcal L_s$。此处没有假设整个有限能量闭包都是真空的循环空间。

## 模酉

令 $R_0=(p(M)-i\,p(M)i)/2$ 限制在 $\mathcal H_0$。标准实空间的投影公式给 $R_0=(1+\Delta_s)^{-1}$，因而零和一均非本征值。由上节，$R_0$ 保持 $\mathcal L_s$，且在其上等于实格点算子
$$
                       R_R=(p_R-i p_R i)/2
$$
的超积。$R_R$ 是正收缩。在 Schmidt 正支撑积的矩阵单位 $ij$ 上，$R_R$ 为 $p_j/(p_i+p_j)$，$\rho_R$ 的 Schmidt 特征值记为 $p_i$。其它分块上 $R_R$ 只有端点谱。这也可直接用[有限切分的图投影](../equality/compression.md#只嵌入一次空间)计算。因此在内部谱上
$$
                  U_R(t)=\big((1-R_R)/R_R\big)^{it}.
$$
先以连续函数截去零、一的任意小邻域，在 $\mathcal L_s$ 上用多项式逼近得到函数演算的超积等式。对其中任一向量，两个端点邻域的谱质量随邻域缩小趋零，因 $R_0$ 在其上无端点质量；控制格点余项可先用连续帽函数从上覆盖。送截止到端点便得 (1)，并保留 $\mathcal L_s$ 的不变性。此步也表明对每一向量在固定有界 $t$ 区间的比较可一致作出。结论针对矩形及同一超滤，未涉及零向变形的圆盘切分。
