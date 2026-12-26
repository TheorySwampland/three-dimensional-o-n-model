# 用同一份随机符号提升多个外端的有号比较

**研究推导，待复核。** [整块滑动](slide.md)在有标准柱曲率界时可保留幂次误差。更一般地，若单面上已有伸缩指数精度，在一段指数范围内，利用已有次线性曲率界就可保留多个外端的一切联合测试。

## 一次开方

设有限实有号测度 $\sigma$ 在两个空间上相对某一对概率的乘积 $q_A\otimes q_B$ 有核 $k$，它作为 $L^2(q_B)\to L^2(q_A)$ 算子是迹类。记
$$
       T=\|k\|_{S_1},\qquad
       e=\sup_{|f|,|g|\le1}
                 \left|\int f(a)g(b)\,d\sigma(a,b)\right| .
$$
则以 $\|\sigma\|_1$ 为全变差质量，有
$$
                    \boxed{\quad
                      \|\sigma\|_1\le \sqrt{\pi T e/2}.
                    \quad}                                         \tag{1}
$$
写奇异分解 $k=\sum_j s_j \phi_j\otimes\psi_j$，
$u(a)=(\sqrt{s_j}\phi_j(a))_j$，
$v(b)=(\sqrt{s_j}\psi_j(b))_j$。于是 $k=\langle u,v\rangle$ 几乎处处，
$\int|u|^2dq_A=\int|v|^2dq_B=T$。

取同一列独立标准实高斯 $Z_j$，在两侧同时使用
$$
                  f_Z(a)=\operatorname{sgn}\sum Z_j u_j(a),
            \qquad g_Z(b)=\operatorname{sgn}\sum Z_j v_j(b).
$$
级数在相应乘积二阶平均下收敛，零向量取零。非零时令 $r=k/(|u||v|)$。按两向量所张平面上的均匀方向，符号相反的概率为 $\arccos(r)/\pi$。故
$$
        e\ge \int \mathbb E_Z[f_Z g_Z]\, k\,dq_A dq_B
                  =\frac2\pi\int k\arcsin r\,dq_A dq_B
                  \ge\frac2\pi\int\frac{k^2}{|u||v|}\,dq_A dq_B .
$$
分母为零时取零。由 $\int |u||v|\,dq_A dq_B\le T$ 和 Cauchy 即得 (1)。此论证不要求真实边缘密度有负矩，亦不需要截断奇异向量或给它们分箱。复测度可在实虚两部分各用一次。

## 多个分离端

有记录 $X_0,X_1,\ldots,X_m,Z$，$U$ 只读 $X_0$，模至多一。设对每个 $1\le i\le m$，$X_i$ 同其它所有记录的联合律相对于某对概率乘积有迹范数至多 $T$ 的核。参考可随 $i$ 改变。$Z$ 可以空，也可是一整张其余表。记
$$
    e=\sup_{|h|,|f_i|\le1}
               |\mathbb E[U h(Z)\prod_{i=1}^m f_i(X_i)]| .
$$
若 $U$ 为实数，则
$$
  \boxed{\quad
       \mathbb E|\mathbb E[U\mid X_1,\ldots,X_m,Z]|
         \le (\pi T/2)^{\,1-2^{-m}} e^{\,2^{-m}} .
    \quad}                                                         \tag{2}
$$
先固定除 $f_1$ 以外的单端因子，$h$ 留作测试。将 $X_1$ 的对侧记录乘上 $U\prod_{i\ge2} f_i(X_i)$，再只保留 $Z$，所得有号核的迹范数仍至多为 $T$。事实上乘子模至多一，推前后的参考取原参考的像，测试的拉回是二阶等距。于是 (1) 允许将 $f_1,h$ 换成任意一个关于 $(X_1,Z)$ 的联合测试，误差换为 $\sqrt{\pi Te/2}$。照此依次把每个 $X_i$ 并入 $Z$ 即得 (2)。若 $Z$ 空且 $m\ge1$，可以一开始就把 $X_m$ 作为 $Z$，少一次开方。$U$ 也可读 $Z$ 中的部分资料，此时同一证明仍然成立。

对[整块滑动](slide.md#结论)的外端取 $X_i=A_i$，$X_0=A_0$，$Z$ 为可选的一个完整半空间。按[一次中间壳的迹范数](../../ising-ii/compact.md#不同参考律之间的分解)及[标准柱的有限分片](../risk/layer.md#次线性熵)，有
$$
                    T\le \exp(C\mathcal T_{\lfloor cR\rfloor})
                     \le \exp(C R^{1-\delta}) ,                    \tag{3}
$$
$\delta>0$ 来自[次线性曲率](../intersect/stiff.md)。确实对每个有界盒，在它与其余全体的正比例间隙中放一张分隔壳，中间壳同两端分别作一次自由子图乘积比较。每个比较中把有界一端及其邻接截面均切成固定数目的小片，每片都可选同一个小比例半径，再用标准柱比较。若另有标准柱曲率一致有界，则 $T=O(1)$。

同一结论允许 $Z$ 加入 $X_0$ 上的任意随机报告，也允许 $U$ 同时读取它。这只是在 $X_i$ 的对侧加一个概率核，每次产生的新记录同样对两份参考和真律使用相同通道。

## 插值保留幂次

设 $f$ 在右半平面全纯、模至多一。固定紧实区间 $[a,b]\subset(0,\infty)$ 和其中有正长度的子区间 $J$。假设 $J$ 内所有 $n/R$ 网格点上 $|f|\le\epsilon$。有只依赖两个区间的 $\alpha,c,C>0$，使
$$
                    \max_{[a,b]}|f|
                       \le C(\epsilon^\alpha+e^{-cR}).              \tag{4}
$$
选一个小常数 $h>0$，使 $[a,b]$ 各点的半径 $16h$ 圆盘都在右半平面，且 $J$ 含有一段 $[x-h,x+h]$。用这段中的 $l$ 个近等距网格点作插值，$2\le l\le c_0 hR$，相邻间距至少 $h/l$。在 $[x-2h,x+2h]$ 上，Lagrange 系数绝对值之和至多
$$
           \sum_{j=1}^l\frac{(3l)^{l-1}}{(j-1)!(l-j)!}\le C_1^l .
$$
写节点多项式为 $Q$，余项是在半径 $16h$ 圆周上积分 $f(w)Q(z)/((w-z)Q(w))$ 再除以 $2\pi\mathrm i$，故模至多 $2\cdot5^{-l}$。选 $l$ 为小常数乘 $\min(R,\log(1/\epsilon))$，向下取整，有界情形增大常数即可，$\epsilon=0$ 时直接取最大 $l$。这给出该加倍区间上的结论。以有限次同样的延拓覆盖 $[a,b]$，得 (4)。

在[整组移动](slide.md#如何移动整个盒组)的每步，将 (4) 用在 $T^{Rz}$ 的有界矩阵元上。整数格位移总是加同一个整数起点；区间可取固定稍大的紧区间和固定略小的控制子段。各次操作只用固定数目的正宽间隙，扰动邻域均可预先选定。有限次后，若
$$
                 \|\mathbb E[U_R\mid\mathcal H_R]\|_2\le \epsilon_R,
                           \qquad |U_R|\le1 ,
$$
则[乘积测试 (2)](slide.md#结论)的上界可取 $C(\epsilon_R^\alpha+e^{-cR})$，可选半空间带来的一次反射开方并入 $\alpha,c$。再用 (2) 得到
$$
 \boxed{\quad
    \mathbb E|\mathbb E[U_R\mid\mathcal E_R]|
       \le C \exp(C\mathcal T_{\lfloor c'R\rfloor})
                 (\epsilon_R^{\alpha'}+e^{-c''R}) .
 \quad}                                                             \tag{5}
$$
故标准柱曲率有界时，一面上的任意幂次节省可传到多个外端的联合预测，幂次常数可依赖几何。即使无曲率假设，若 $\epsilon_R\le C e^{-c R^\rho}$，$1-\delta<\rho\le1$，(3) 仍给 (5) 同阶伸缩指数的衰减。只对有正比例缝隙的有限组外端使用此结论。
