# 共同的局部时间生成元

**条件定理，研究推导待复核。** 在[带权压强条件](warm.md#正时间核分解)成立的自由 XY 磁复返列上，取同一份重构磁空间 $\mathcal H$。本页在一整个开区的磁代数上得到一个共同的局部时间生成元。它是真格点局部自伴读数在能量域上的极限，允许全空间范数随逼近精度增长。无需全列极限、共形律或极限的时间片公理。尚未从自由 $\beta_\chi$ 证明带权压强条件可以在所取磁列上满足。

## 结论

记 $H\ge0$ 为物理时间生成元，$\alpha_t(X)=e^{itH}Xe^{-itH}$。$j$ 表示[真自由平面上的磁嵌入](radius.md#局部实现)。给定中心和物理半径 $r>0$，取坐标方形 $Q_r$，定义
$$
  \mathcal N_r=\{ j^*[Y_a]j:
        \sup_a\|Y_a\|<\infty,\
        Y_a\text{ 在 }Q_r\text{ 的整个格点补因子上}\}'' .
$$
其中 $[Y_a]$ 取沿磁列所有自由超滤的类，等价地用磁矩阵元的所有子列弱极限。空间坐标相对于所选中心。取
$$
   \mathcal M_r=M(\{(t,x):|t|+|x|_\infty<r/4\}),\qquad
                     G=1+rH .
$$
则存在闭对称算子 $T_r$ 从属于 $\mathcal N_r'$，满足
$$
 \boxed{\begin{split}
    &\operatorname{Dom}G^4\subset\operatorname{Dom}T_r,\qquad
                   \|T_r\xi\|\le (C_r/r)\|G^4\xi\|,\\
    & i\big(\langle T_r\xi,X\eta\rangle-
                   \langle X^*\xi,T_r\eta\rangle\big)
                      =\left.\partial_t\right|_0
                              \langle\xi,\alpha_t(X)\eta\rangle ,
                    \qquad X\in\mathcal M_r .
 \end{split}}                                                        \tag{1}
$$
两端 $\xi,\eta$ 任取于 $\operatorname{Dom}G^4$。在第二式左边把 $X$ 换成 $XY$、右边把 $\alpha_t(X)$ 换成 $\alpha_t(X)Y$，对任意 $Y\in\mathcal N_r$ 仍成立。常数 $C_r$ 在压强条件可按 $r$ 一致选取时亦一致，例如立方压强余项一致有界时。此处的从属指算子图在交换代数的各酉同时作用下不变，未主张 $T_r$ 自伴。

若 $X$ 是任一稍小磁开集的有界算子再作紧支光滑时间平均，平均支撑取得足够小，则 $X$ 保持 $\operatorname{Dom}G^4$，有
$$
                   [T_r,X]\eta=[H,X]\eta,\qquad
                               \eta\in\operatorname{Dom}G^4 .         \tag{2}
$$
因此 $T_r-H$ 对这些内算子按强等式对易。对光滑紧支实磁场测试 $\phi(f)$，支撑严格在上述内区，有
$$
     \langle T_r\xi,\phi(f)\eta\rangle-
                \langle\phi(f)\xi,T_r\eta\rangle
        =\langle H\xi,\phi(f)\eta\rangle-
                \langle\phi(f)\xi,H\eta\rangle .                     \tag{3}
$$
特别在磁场非零、中心化且聚簇时 $T_r\Omega$ 不为零。单个 $T_r$ 仍不提供把多个空间位置的作用加成全局能量的密度。

## 内区的热映射

以下把 $r$ 作为时间单位，记 $K=rH$，$\mathcal M=\mathcal M_r,\ \mathcal N=\mathcal N_r$。由[完整余因子上的单位速度](radius.md#局部实现)，
$$
                         [\alpha_{sr}(\mathcal M),\mathcal N]=0
                                      \quad (|s|<1/2).
$$
此外，对 $0<u\le1$ 有
$$
   \mathcal T_u(X)=e^{-uK}X e^{-uK}
          =\sum_l \omega_l(X) D_l,\qquad
    \sum_l\|\omega_l\|\|D_l\|\le\exp(C_r u^{-p}),\quad
                   p=2+\alpha,                                      \tag{4}
$$
其中 $X\in\mathcal M$，$\omega_l$ 只须为有界线性泛函。

说明从原格传来此式的量词。对标度半径 $R=r/a$ 用[正时间核分解](warm.md#正时间核分解)，把该文的 $n$ 先放大固定二进倍数，使 $Q_{r/2}$ 全落在允许的小方窗内。带权压强沿固定倍数的变化用[幂迹比较](tree.md#板核前提和结论)。保留其证明中的公共核估计，故在原格上有秩至多 $e^{C_r L^\delta}$ 的线性近似，单位球误差至多
$$
          e^{C_r L^\delta-c_r uL},\qquad
                    \delta=p/(1+p),\qquad L=1,2,\ldots .
$$
可将相应的像空间取超积再压到磁空间，维数对每个固定 $L$ 仍至多此数。因有统一维数上界，可在每个空间取 Auerbach 基并逐坐标取超极限。

对 $\mathcal M$ 中的每个酉，按[同时纯化](../action/recovery.md#同时搬动一组向量)在 $Q_{r/2}$ 上强实现。由时间平移的交织，$\mathcal T_u$ 的酉像均在上述同一个有限维空间的该误差邻域内。任意收缩分解为至多四份酉的线性组合，系数绝对和至多二。这里并不要求格点实现依赖 $X$ 线性。对磁空间有界算子中的这个有限维空间取线性投影，用 Auerbach 基和 Hahn–Banach 延拓，投影范数至多其维数。把它作用到 $\mathcal T_u$ 上就有线性近似，误差仍为上式改变 $C_r$ 后的形式。再按[同一求和](warm.md#正时间核分解)取差，得到 (4)。

## 正态曲线

令 $D$ 为任意有限维参考空间，$\mathcal C=\mathcal N\ \overline\otimes\ \mathcal B(D)$。在最大 $C^*$ 张量积 $\mathcal M\otimes_{\max}\mathcal C$ 上，对 $|s|<1/2$ 定义表示
$$
             \pi_s(X\otimes Y)=(\alpha_{sr}(X)\otimes1)Y .
$$
这只用两个像的逐项交换。无需预先将两个代数在实际空间上的乘积认作空间张量积。下文将 $K,G$ 也在 $D$ 上补恒等。

对 $F=\sum X_i\otimes Y_i$ 的代数有限和，先限两端物理能量 $K\le E$。在下半平面 $z=s-iu$，用左侧次序
$$
       \sum_i e^{izK} X_i e^{-izK}Y_i ,
$$
在上半平面用 $Y_i$ 在左的次序。实轴开区的算子值相同，在带截止的矩阵元中连续到边，故由 Morera 定理穿过实轴。对 $0<|\operatorname{Im}z|=u\le1$，范数上界为
$$
                         e^{2uE+C_r u^{-p}}\|F\|_{\max}.             \tag{5}
$$
事实上，在左侧次序向左提出 $e^{isK}e^{2uK}$，使用 (4)，其中每个外侧算子成为 $\sum_i\omega_l(X_i)Y_i$，范数至多 $\|\omega_l\|\|F\|_{\max}$。用最小张量积的切片已足够，因其范数至多最大范数。另一种次序用伴随。

对实轴小段按[压住实轴两端](warm.md#压住实轴两端)乘以 $\exp(-(b^2-z^2)^{-q})$，$b<1/2,\ q>p$ 为整数，在窄菱形中取最大模。端点处对每个代数有限和可先用两侧的平凡界 $e^{2E}\sum\|X_i\|\|Y_i\|$，乘子在端点补零。遂在一个固定圆盘上有 $e^{C_r(1+E)}\|F\|_{\max}$ 的界。实轴界始终为 $\|F\|_{\max}$。用上下半圆盘中圆弧的调和测度，如[对数代价的证明](local.md#矩阵大小只付对数)，在稍小实段上各点的 $c_r/(1+E)$ 邻域有 $C_r\|F\|_{\max}$ 的界。因此
$$
  \left\|\mathbf1_{K\le E}\,\partial_s^j\pi_s(F)\,
                         \mathbf1_{K\le E}\right\|
                   \le C_{r,j}(1+E)^j \|F\|_{\max} .                 \tag{6}
$$
这里先理解为压缩后的导数。按完备化传至全部 $F$，常数与参考空间无关。

在 $G$ 的二进带 $[2^n,2^{n+1})$ 分块，(6) 给每一对 $(m,n)$ 的上界 $C_{r,j}(2^m+2^n)^j$ 乘测试范数。两侧乘 $G^{-4}$ 后对 $0\le j\le3$ 可按范数绝对求和。故对任一向量 $\psi\in\operatorname{Dom}G^4$，有正泛函曲线
$$
       \ell_s(F)=\langle\psi,\pi_s(F)\psi\rangle,\qquad
              L_\psi(F)=\partial_s\ell_s(F)|_{s=0}
$$
且在固定小实段上
$$
                 \sum_{j=0}^3\|\partial_s^j\ell_s\|
                                      \le C_r\|G^4\psi\|^2 .          \tag{7}
$$
$\ell_s(1\otimes Y)$ 恒定。

## 从联合态导数到局部作用

固定 $F=F^*$。由 (7) 和[标量谱表](tangent.md#标量谱表)的正曲线证明，
$$
       |L_\psi(F)|\le C_r\|G^4\psi\|\,\|\pi_0(F)\psi\|.                \tag{8}
$$
在 $C^*$ 代数中可直接取 $F$ 的连续函数演算，在其谱上作非负连续单位分解 $\sum e_i=1$，每片直径趋零。用 $p_i(s)=\ell_s(e_i(F))$，则 $\sum_i\sup_s|p_i''|\le C_r\|G^4\psi\|^2$，没有负部。取每片一个谱值 $x_i$，$\sum x_i^2p_i(0)$ 趋于 $\|\pi_0(F)\psi\|^2$。这给出 (8)。

由于 $L_\psi(1\otimes Y)=0$，可以把 (8) 最后一项换成到 $\overline{\mathcal C_{\rm sa}\psi}$ 的实距离。先令 $p_0$ 为 $\psi$ 在 $\mathcal C$ 中的支撑，它也是 $\overline{\mathcal C'\psi}$ 的投影。将 $F$ 两侧都乘 $1\otimes p_0$ 不改 $\ell_s(F)$，由正性和固定边缘即得。于是只需在 $p_0(\mathcal H\otimes D)$ 内取上述距离，使用 $p_0\mathcal C p_0$ 的自伴部分。

在此空间有实正交关系
$$
        \left(i\overline{\mathcal C'_{\rm sa}\psi}\right)^\perp
                       =\overline{(p_0\mathcal C p_0)_{\rm sa}\psi}.
                                                                        \tag{9}
$$
一向由交换性。反向，若 $v$ 在左边，则 $S(X\psi)=Xv$ 对 $X\in\mathcal C'$ 定义了稠密对称算子。确实对任一 $X$ 有
$\langle v,X\psi\rangle=\langle X^*\psi,v\rangle$，再用 $X^*Y$ 便得对称性和良定义。其闭包从属于 $p_0\mathcal C p_0$，因为每个 $\mathcal C'$ 中的酉保持原图。用同一字母表示闭包，取 $P_n=\mathbf1_{\{|S|\le n\}}$。有界自伴部分 $(S P_n+(S P_n)^*)/2$ 作用在 $\psi$ 上趋于 $v$，因 $\psi$ 既在 $S$ 也在 $S^*$ 的定义域内，且二者在此同值。即得 (9)。

对压缩后的 $F$，(8) 右侧遂可用 $\pi_0(F)\psi$ 到 $i\overline{\mathcal C'_{\rm sa}\psi}$ 的投影范数。此投影不受上述压缩影响。按实 Riesz 表示，存在
$$
   v_\psi\in\overline{\mathcal C'_{\rm sa}\psi},\qquad
   \|v_\psi\|\le C_r\|G^4\psi\|,\qquad
   L_\psi(F)=-2\Re\langle i v_\psi,\pi_0(F)\psi\rangle                 \tag{10}
$$
对每个自伴 $F$ 同时成立。由于 $\mathcal C'=\mathcal N'\otimes1_D$，可用 $T\psi$ 逼近 $v_\psi$，其中 $T\in\mathcal N'_{\rm sa}$ 补上参考空间恒等。相应的 $i\langle\psi,[T,\pi_0(F)]\psi\rangle$ 对单位球上自伴 $F$ 一致逼近 (10)，误差至多 $2\|T\psi-v_\psi\|\|\psi\|$。

## 同一算子

令 $J=G^{-4}$。固定 $\mathcal H$ 的一份有限维子空间 $V$，对其每个密度矩阵 $\rho$ 取纯化 $\xi_\rho\in V\otimes D$，令 $\psi=J\xi_\rho$。将上段的误差对自伴单位球取上确界，记为 $e_\rho(T)$。与[有限表的论证](tangent.md#同一个生成元与有限输入表)一样，此量对 $T$ 凸连续，对 $\rho$ 凹连续。具体地，因有限参考的矩阵放大与最大张量积相容，可等距增大参考，反向压缩仍为收缩，故与纯化的选取无关。凸组合的各份纯化可放入参考的正交块中，用分块对角测试得凹性。在固定维数用 $\sqrt\rho$ 选纯化，由 (7) 极化得连续性。

对每个 $\rho$，(10) 给出
$$
   \inf_{T\in\mathcal N'_{\rm sa}}
     \{ e_\rho(T)+\epsilon\|TJ\xi_\rho\|^2 \}
      \le C_r^2\epsilon ,\qquad \epsilon>0 .
$$
第二项对 $\rho$ 线性。用紧凸的密度矩阵集合作极小极大交换，可选同一个 $T$ 使得
$$
     \|TJ|_V\|\le C_r+1,\qquad
            \sup_\rho e_\rho(T)\le (C_r+1)^2\epsilon .
$$
令 $V$ 按包含递增遍及各有限维子空间，$\epsilon\downarrow0$，沿包含各条尾集的超滤取 $TJ$ 在每个向量上的弱极限。这是范数至多 $C_r+1$ 的线性算子 $B$。在 $\mathcal D=\operatorname{Dom}G^4$ 上设 $S\xi=B G^4\xi$。它是对称算子，因在每个固定向量上 $T\xi$ 弱收敛至 $S\xi$。由极化及联合测试的误差趋零，$S/r$ 满足 (1) 的等式及其含 $Y$ 的版本。

对 $Y\in\mathcal N$，有
$$
                  \langle S\xi,Y\eta\rangle
                         =\langle\xi,YS\eta\rangle
                                 \quad(\xi,\eta\in\mathcal D).
$$
故可把 $S$ 延至 $\mathcal N\mathcal D$ 的线性包，规定 $S(Y\eta)=YS\eta$。与稠密的 $\mathcal D$ 配对即见良定义，把 $Y$ 换成 $Y_1^*Y_2$ 即见对称。取此延拓的闭包再除以 $r$，得从属于 $\mathcal N'$ 的 $T_r$。

## 时间平均和磁场

有界内算子在稍小开集取紧支光滑时间平均后，对时间平移任意阶范数可微。逐次作用 $H$ 得 (2)。在 (1) 中取 $X=e^{i\tau\phi(f)}$，先对 Gevrey 测试使用[强局域磁代数](../modular/local.md)，从 $\tau=0$ 处求导，得到 (3)。两边的 $H,T_r$ 都落在外端，不需要先说明 $\phi(f)$ 保持 $\operatorname{Dom}T_r$。由同一能带估计，$f$ 在紧支光滑拓扑逼近即得一般实测试。

取远处小方形内的严格双锥，它的整个磁代数包含在 $\mathcal N$ 中，因为其酉在该方形内有[真格点强实现](radius.md#局部实现)。由真空的局部循环性，$\mathcal N\Omega$ 稠密。若 $T_r\Omega=0$，则由从属性和闭性 $T_r=0$。而 (3) 取 $\eta=\Omega$ 将给出内区每个磁场向量都属 $\ker H$，与聚簇及非零的中心化磁二点矛盾。这里用谱条件使零能量也有零动量。

## 真实格点逼近

给定 $\mathcal D$ 中任何有限向量表及误差要求，上述 $T/r$ 在该表上的向量值取凸组合后，可按范数逼近 $T_r$ 的作用。因为在有限直和中弱闭包和强闭包对凸集一致。对取得的有界自伴算子，写成一个 $\mathcal N'$ 中酉的实部乘正常数。按[同时纯化](../action/recovery.md#同时搬动一组向量)，该酉和伴随均可在 $Q_r$ 内由真实局部酉及其伴随强实现。此处对任一格点补因子上的有界序列，任一弱极限均与该酉交换，正是使用 $\mathcal N$ 的原因。

因此任取可数输入表和各输入的固定强代表，存在同一列支在 $Q_r$ 中的有界自伴格点算子，在表上强收敛到 $T_r$ 的作用。按前若干项和递减误差逐级选择即可。此结论允许格点算子范数增长，不对强代表的变化作一致断言。
