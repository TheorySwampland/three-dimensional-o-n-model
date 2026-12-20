# 象限角的一阶形式与零频核

三维最近邻 XY，固定有序温度，零场取方向 $(1,1)/\sqrt2$ 的平移遍历 Gibbs 态。记 $t_i\in[0,\pi/2]$ 为[象限角](scalar-variance/field.md)，其全格律为 $\mu$。以下工作在固定的 $\mu$ 上。空间平移为 $(\tau_x t)_j=t_{x+j}$。写 $b_i$ 和 $B_{ij}$ 为条件角密度的对数一阶、二阶导数，即该页 (5) 的一阶版本和 (5)。有
$$
    |b_i|+|B_{ij}|\le C,\qquad
    B_{ij}=B_{ji}\ge0\ (i\ne j),\qquad
       \|B_{ij}\|_p\le C_p e^{-c_p|i-j|^{1/4}}\quad(p<\infty).
                                                                    \tag{1}
$$
首个上界直接用原自旋的有界局部得分及协方差。固定有限组角度时，条件密度光滑，严格为正，有上下界，常数可依赖组的大小。$\mu$ 的尾平凡，因为它是[纯态](glue.md)的逐点像。

## 结论

令 $\mathcal D$ 是光滑柱函数，在第零点的两个端面取零，允许复值。取频率 $k\in\mathbb R^3$，定义
$$
 \mathfrak h_k[u]=
       \sum_i\mu|\partial_i u|^2
          -\sum_x e^{\mathrm i k\cdot x}
                      \mu\big(\bar u B_{0x}\,u\circ\tau_x\big).
                                                                    \tag{2}
$$
其值为实。此型在 $\mathcal D$ 上非负可闭，记其闭包为 $\overline{\mathfrak h}_k$，相应非负自伴算子为 $H(k)$。则
$$
 \begin{gathered}
       \dim\ker H(0)\le 1,\quad
       \ker H(0)\ne\{0\}\ \Longrightarrow\
                   \ker H(0)=\mathbb C d,\quad d>0\ \mu\text{ 几乎处处},\\
    k_n\longrightarrow0,\quad u_n\rightharpoonup u\text{ 于 }L^2(\mu),
       \quad \overline{\mathfrak h}_{k_n}[u_n]\longrightarrow0
                     \quad\Longrightarrow\quad u\in\ker H(0).
 \end{gathered}                                                       \tag{3}
$$
尤其不要求对 $|u_n|^2$ 加权后的远处 $B_{0x}$ 有一致尾。这里只需二次型的闭包，不断言形式微分算子在光滑柱函数上的本质自伴性。

## 非负性与截断

对一阶形式 $a=(a_i)$，只取有限个光滑柱分量，要求 $a_i$ 在 $t_i$ 的两个端面为零。以 $\partial_i^*=-\partial_i-b_i$ 作两次分部积分，得到
$$
  \mu\left|\sum_i\partial_i^* a_i\right|^2
       +\tfrac12\sum_{ij}\mu|\partial_i a_j-\partial_j a_i|^2
     =\sum_{ij}\mu|\partial_i a_j|^2
                         -\sum_{ij}\mu(\bar a_i B_{ij}a_j).
$$
确实 $[\partial_i,\partial_j^*]=-B_{ij}$；若 $i\ne j$，$\partial_i a_j$ 在 $t_j$ 的端面仍为零，同点项用 $a_i$ 自身的边界条件。取 $a_i$ 为立方盒内的 $e^{\mathrm i k\cdot i}u\circ\tau_i$，盒外为零，除以体积后送极限，(1) 给 (2) 非负。可闭性也可直接由一个对称算子得到。在其余各点均用光滑 Neumann 柱函数，在零点用光滑 Dirichlet 柱函数，则
$$
       Lu=-\sum_i(\partial_i^2 u+b_i\partial_i u),\qquad
       H_{\rm alg}(k)u=Lu-\sum_x e^{\mathrm i k\cdot x} B_{0x}u\circ\tau_x
$$
均属于 $L^2$。这个较小的柱函数空间在 $\mathcal D$ 中对 (2) 的型范数稠密。固定有限坐标，在零点作奇延拓、其它坐标作偶延拓，再与相应周期上的光滑偶核卷积，函数一致收敛，梯度在二阶均方收敛，第二项用 (1) 即可。因此可用非负对称算子的 Friedrichs 形式。

保留 (2) 中 $|x|\le m$ 的项，闭包算子写作 $H_m(k)$。它的型域 $\mathscr V$ 是 $\mathcal D$ 对 $\|u\|_2^2+\sum_i\mu|\partial_i u|^2$ 的闭包，与 $m,k$ 无关。角梯度可闭由有限条件密度及分部积分即得。截断的每一项是有界算子。对于光滑柱函数有
$$
         \mathfrak h_{k,m}[u]\ge
            \mathfrak h_{0,m}[|u|]\ge\overline{\mathfrak h}_0[|u|]\ge0 .
                                                                    \tag{4}
$$
取模时梯度不增，可用 $\sqrt{|u|^2+\epsilon^2}-\epsilon$ 作光滑近似。两个比较分别来自 (1) 的异点符号和在非负函数上恢复被删项。(4) 通过弱下半连续性延至 $\mathscr V$。

## 适用于所有频率的同一截断

写 $T_{t,m}(k)=e^{-t H_m(k)}$，$t\ge0$。$H_0(k)$ 只含角梯度和有界实乘子 $-B_{00}$，与频率无关。它的半群保正，例如在预解式的极小化问题中，对非负右端可把函数换成其模。由有界扰动的 Duhamel 迭代，对 $M\ge m$ 有
$$
    |(T_{t,M}(k)-T_{t,m}(k))g|
                \le (T_{t,M}(0)-T_{t,m}(0))|g| .                    \tag{5}
$$
具体说，将每次插入写为 $e^{\mathrm i k\cdot x}B_{0x}\tau_x$，$0<|x|\le M$，两式相减只留至少一次使用 $|x|>m$ 的项。逐项去掉相位，得到右侧。固定截断时级数在算子范数中绝对收敛。

在零频处，非负输入的结果逐点不减，且二范数一致有界，故强收敛。因此每个 $k$ 下都有强极限 $T_t(k)$，对固定 $g,t$ 一致于 $k$。有限截断在 $k$ 上范数连续，所以 $T_t(k)$ 强连续依赖 $k$。它们是自伴压缩半群。对每个 $u\in\mathcal D$，
$$
        \|(1-T_t(k))u\|_2^2
           \le \langle u,(1-T_t(k))u\rangle
           \le t\,\mathfrak h_k[u].                                \tag{6}
$$
这从有限截断的谱定理取极限即得，也给出 $t\downarrow0$ 的强连续性。对 $\overline{\mathfrak h}_k$ 的型域，(6) 右侧改用闭形式仍成立。

在 $k=0$ 需要核对这是所指定的 Friedrichs 半群。给定 $g\ge0,\ \alpha>0$，用
$$
  \langle g,(\alpha+H_m(0))^{-1}g\rangle
   =\sup_{u\in\mathscr V}
       \big(2\Re\langle g,u\rangle-\alpha\|u\|_2^2-\mathfrak h_{0,m}[u]\big).
$$
换成 $|u|$ 不降，(4) 给出左端不超过相应的 $H(0)$ 读数。反向用任意固定 $u\in\mathcal D$ 作试验再取极限和上确界。因此两个预解读数的极限相同。正锥中取和再极化、半群的 Laplace 变换即给 $T_t(0)=e^{-tH(0)}$。对别的频率无需识别其整个形式域。

对 (3) 的序列，(6) 使 $(1-T_t(k_n))u_n$ 强趋零。与任意固定向量配对，利用自伴性和频率的强连续性，得 $T_t(0)u=u$，证明第二项。

## 核的单纯性

零频极限半群保正，并在非负函数上支配 $T_{t,0}(0)$。后一个半群没有非平凡的不变支撑集。为此若 $L^2(E)$ 不变，自伴性给出 $\mathbf1_E$ 与该半群交换，因而保持 $\mathscr V$，这可由有界的 $t^{-1}\langle u,(1-T_{t,0}(0))u\rangle$ 判定。取 $u=\sin(2t_0)$。函数 $u\mathbf1_E$ 在任意有限组坐标的内部有局部平方可积弱梯度，因柱逼近及条件密度的上下界。除以 $u$ 后在内部紧集上仍如此。一个只取零一值的局部 Sobolev 函数在连通开盒内为常数，可对其平方用链式法则。故每个有限盒的外部几乎必然已决定 $E$，尾平凡给出 $\mu(E)=0$ 或 $1$。

若 $0\ne w\in\ker H(0)$，保正和压缩性给
$|w|\le T_t(0)|w|$ 且二者范数相同，因此 $|w|$ 也不变。在其零集上的非负测试经 $T_{t,0}(0)$ 作用后与 $|w|$ 仍正交，故零集不变。于是 $|w|$ 几乎处处正。算子与复共轭交换。若实核维数超过一，可取与 $|w|$ 正交的实核向量。它的正部和负部均在核中且均不为零，却有不交支撑，矛盾。这证明 (3)。

最后，若另有 $u_n$ 的强迫项，(3) 仍可用于任意满足 $\overline{\mathfrak h}_{k_n}[u_n]=o(1)$ 的有界列。此处的论证不控制 $\overline{\mathfrak h}_0[u_n]$ 除以 $|k_n|^2$，也不保证由弱形式方程得到、尚未置于闭形式域的解具有同一性质。
