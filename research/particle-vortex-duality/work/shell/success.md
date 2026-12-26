# 成功率趋一的单个带荷收缩

**条件定理，研究推导待复核。** 在[确定整数荷的通道](integer.md)的同一假设下，取任意空间边长 $W>0$ 和时间半宽 $s>0$ 的时空方盒 $O$。当整数 $|q|\to\infty$ 时，在原磁代数 $\mathcal M(O)$ 中可取单个收缩 $A_q$，使
$$
 \boxed{\quad
   \beta_\theta(A_q)=e^{\mathrm i q\theta}A_q,\qquad
   \|A_q\Omega\|\longrightarrow1,\qquad
   \limsup\frac{W\|H^{1/2}A_q\Omega\|^2}{|q|^{3/2}}\le a_* .
   \quad}                                                          \tag{1}
$$
还可令每枚 $A_q$ 对平面时间作用按范数光滑。允许时间半宽充分慢地趋零。目标是把可数个成功结果合成一份几乎必成的局部读数，未把极限范数替代成逐个荷的等距性。

## 分离插入的一份可和展开

先用伸缩把全部支撑缩入[局部共形图](channel.md#紧化与原磁代数)。取 $\mathcal A=\mathcal M(O_1)$，$O_1$ 严格含于 $O$。再取 $\mathcal B=\mathcal M(O_0)$，$\overline O_0\subset O_1$。设 $X\in\mathcal B$，$Y\in\mathcal A'$，$D$ 为单位球径向能量，已搬回平面。存在固定 $d>0$，使 $|\tau|<d$ 时 $e^{-\mathrm i\tau D}X e^{\mathrm i\tau D}$ 仍与 $Y$ 交换。取 $D$ 的正能量单位本征基 $\xi_n$，能量 $\lambda_n>0$。有一列与 $X,Y$ 无关的绝对可和系数 $f_n$，使
$$
 \begin{aligned}
  \omega(XY)=&\ \omega(X)\omega(Y)\\
     &+\sum_n f_n\big[
        (\Omega,X\xi_n)(\xi_n,Y\Omega)
                  +(\Omega,Y\xi_n)(\xi_n,X\Omega)\big].
 \end{aligned}                                                     \tag{2}
$$
取实偶 Gevrey 函数 $g$，阶数在一与 $3/2$ 之间，支在 $(-d,d)$ 内，$g(0)>0$。用 $\widehat g(u)=\int e^{\mathrm i tu}g(t)\,dt$，置
$$
         f_n=\frac{\int_{\lambda_n}^\infty\widehat g(u)\,du}
                        {2\int_0^\infty\widehat g(u)\,du}.
$$
由 [径向热迹 (1)](../../../ising-to-o-n/work/xy-cft/screen/trace.md)和 Gevrey 的 Fourier 衰减，重数计入后仍绝对可和。具体地，分部积分 $k$ 次给 $C^{k+1}k!^\sigma |u|^{-k}$，取 $k$ 为 $|u|^{1/\sigma}$ 的小倍数即可。

验证 (2)。在该实区间内，
$$
      \omega(X e^{\mathrm i tD}Y)=\omega(Y e^{-\mathrm i tD}X).
$$
左、右的正谱系数分别记为 $a_n,b_n$，按 Cauchy 绝对可和。取零时有 $\sum a_n=\sum b_n$。用奇核 $g(t)/(\mathrm i t)$ 积分，先对称切掉原点，后取极限。对每个 $e^{\mathrm i t\lambda}$ 的积分一致有界，由正弦积分的有界性即得，极限是 $\int_0^\lambda\widehat g(u)\,du$。因此 $\sum_n(1-2f_n)(a_n+b_n)=0$，得 (2)。

## 辅助区域里的酉

在 $O_0$ 内取较小的主盒和另一只辅助双锥，两者闭包严格类空分离。给每个正整数 $N$，可在辅助双锥中取 $N$ 枚中性酉 $U_i$，各有有界的平面时间导数，且
$$
       |\omega(U_i^*U_k X)|\le 1/N
           \quad(i\ne k,\ X\text{ 在主盒内},\ \|X\|\le1).          \tag{3}
$$
它们可仅依赖几何及 $N$。

先取任一小双锥内的中性酉 $U$，有有界时间导数且 $|\omega(U)|<1$。说明存在性。在两枚互离小片上用非零的有界荷一收缩 $C_1,C_2$，可用[单位荷操作 (3)](../insertion/tail.md#局域单位荷算子)。$C_1 C_2^*$ 中性、非零且非标量。确实可令小片尺度对距离比充分小，由[类空估计 (2)](integer.md#类空处分离的有界测试)，其均值趋零，真空二阶范数趋于两份二阶范数的乘积，后者严格正。两小片可选为内部反射对称的同型操作，两种荷的真空范数均非零，或直接取 $C_1$ 升一、$C_2^*$ 降一。取一枚非标量自伴实或虚部，指数化后选充分小的非零参数，真空分离性给所需严格不等式。

将 $U$ 的 $k$ 份同向缩小副本置于不同中心的小双锥中，令 $k$ 使 $|\omega(U)|^k<1/(4N)$。每个 $U_i$ 取一组 $k$ 份乘积，各组的全部中心互异。由同一类空估计，逐次抽出任一组的每个小酉，其与所有其余因子乘积的配对和分开配对相差趋零，一致于主盒的单位球。非自伴因子拆成实虚部。所有尺度取得充分小即得 (3)。固定 $N$ 时这些酉的能量费用只需有限。

## 对全部标签同时随机化

在主盒放一份确定荷 $q$ 的保幺表 $V_a$，记平均能量为 $E$。取
$$
           W_{ia}=N^{-1/2}U_i V_a,\qquad
           T=\sum_\alpha \zeta_\alpha W_\alpha,\quad \alpha=(i,a),
$$
其中 $\zeta_\alpha$ 为独立均匀圆周相位。先在有限截断上用 $T$，全列只取 $\psi=T\Omega$ 的均方极限。由列等距，
$$
           \mathbb E\|\psi\|^2=1,\qquad
           \mathbb E\|H^{1/2}\psi\|^2
                  = E+\frac1N\sum_i\|H^{1/2}U_i\Omega\|^2.           \tag{4}
$$
第二式由[分离能量相加](../lattice/kraus.md)，也给型域中的均方收敛。

对任意单位向量 $v$，令 $L_v$ 以 $W_\alpha v$ 为列。其 Hilbert–Schmidt 范数为一，而且
$$
                        \|L_\Omega\|^2\le 2/N .                      \tag{5}
$$
确实对 $L_\Omega^*L_\Omega$ 按 $i,k$ 分块，每个对角块的范数至多 $1/N$。任一非对角块的范数至多 $1/N^2$，将 (3) 用于
$X=(\sum x_a V_a)^*(\sum y_a V_a)$ 即得，两个系数列的二范数均为一，故 $X$ 为收缩。取块行和即得 (5)，对截断亦同。

对有限截断令 $X=T^*T-\mathbb E T^*T$。于是
$$
       \mathbb E|(\Omega,Xv)|^2
              \le\|L_\Omega^*L_v\|_{\rm HS}^2\le 2/N
$$
由相位正交即得。将 (2) 中所有 $X$ 的矩阵元分别这样估计。因 $T$ 与 $\mathcal A'$ 交换，得到
$$
    \mathbb E\big\|\omega_\psi|_{\mathcal A'}
                     -\omega|_{\mathcal A'}\big\|
                        \le C N^{-1/2}.                             \tag{6}
$$
这里 $\omega_\psi(Y)=(\psi,Y\psi)$，不作归一。具体在截断上先减去截断后的平均泛函，按绝对可和系数对 $\|Y\|\le1$ 一致估计。撤截断时向量的均方收敛给向量泛函的平均范数收敛，平均泛函由保幺性趋向真空。此步不要求在所有标签上构成有界的随机算子。

## 回到单一局部收缩

令 $L=|q|^{3/2}$。固定主盒宽度 $W'<W$，各盒留足类空余量，按[精确整数荷 (1)](integer.md#确定整数荷的局部保幺通道)选 $E/L\le a_*/W'+o(1)$。令 $N$ 充分慢地趋于无穷，使 (4) 中辅助代价为 $o(L)$。选一份相位，使
$$
     L^{-1}\|H^{1/2}\psi\|^2+
          N^{1/4}\|\omega_\psi|_{\mathcal A'}-\omega|_{\mathcal A'}\|
               \le a_*/W'+o(1) .
$$
按 (4)–(6) 对和取平均即可。故第二个范数 $e=o(1)$，$\|\psi\|\to1$。

下面直接给局部收缩，不假定外代数有某种因子分解。以 $\nu$ 表 $\omega_\psi-\omega$ 在 $\mathcal A'$ 上的 Jordan 正部，$\|\nu\|\le e$。取它的一份向量实现 $(\pi,\zeta)$，则
$$
           (Y\Omega,\pi(Y)\zeta)\longmapsto Y\psi,
                                  \qquad Y\in\mathcal A'
$$
为收缩。延到闭包并在正交补取零，仍交织 $\mathcal A'$，因所用闭包为约化子空间。限制到第一直和分量，得到 $C\in\mathcal A$，$\|C\|\le1$ 且 $\|C\Omega-\psi\|\le\sqrt e$。取 $C$ 的荷 $q$ Fourier 系数，保持收缩且误差只减，因为 $\psi$ 自身在荷 $q$ 上。

最后以平面实时间非负光滑概率核涂抹 $C$，核宽 $u=\epsilon/L$，取 $\epsilon\downarrow0$ 且 $e/\epsilon\to0$，使支撑仍在 $O$ 内。所得 $A_q$ 在真空上为 $\widehat h(uH) C\Omega$，$h$ 为固定核。其与 $\psi$ 的差至多
$$
            \sqrt e+C\sqrt u\,\|H^{1/2}\psi\|=o(1).
$$
能量平方根至多 $\|H^{1/2}\psi\|+C\sqrt{e/u}$，误差为 $o(\sqrt L)$。故 (1) 只须再令 $W'\uparrow W$。时间范围的对角选择同理。
