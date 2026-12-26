# 可接触矩形族与远端的忠实正规乘积

**条件定理，研究推导待复核。** 取三维零场自由 XY 的 $\beta_\chi$，假定沿所取格距超滤[带权压强](../action/direct.md#几何与参数)有界。在[真空生成空间](../modular/reset.md#真空生成的部分) $\mathcal K_0$ 上，以 $H$ 表物理能量，以 $b$ 表一列原格量子算子到此空间的单次压缩，令
$$
       M(G)=\{b(Y):\ Y\text{ 为 }G\text{ 上一致有界算子列}\}'' .
$$
取固定有限个有界坐标矩形 $O_i$ 和任一有界区域 $Z$，只要求 $\operatorname{dist}(O_i,Z)>0$。矩形之间允许相交、相接。令
$$
             N=\bigvee_i M(O_i),\qquad B=M(Z).
$$
则
$$
  \boxed{\qquad
       N\ \bar\otimes\ B\ \longrightarrow\ N\vee B,\qquad
             n\otimes b\longmapsto n b
       \quad\text{是忠实正规同构。}
       \qquad}                                                       \tag{1}
$$
特别在该张量积上，真空乘积态和真空联合态均正规忠实。没有用阶梯信息上界，也无须 $N$ 是因子。这里的 $N$ 是各矩形压缩代数的并生成代数，未假定它包含并集上任意联合读数的压缩。

## 短时间与核分解

将所有矩形略作固定扩大为 $O_i^+$，保证距 $Z$ 仍有余量，记 $N^+=\bigvee_i M(O_i^+)$。由[矩形的短时传播](../modular/duality.md#全部有限能量)，对某个 $a>0$，
$$
      \alpha_t(N)\subset N^+,\qquad
      [\alpha_t(N^+),B]=0\qquad(|t|<2a),\qquad
                       \alpha_t=\operatorname{Ad}e^{itH}.             \tag{2}
$$
每个矩形可分别取余量，再取最短时间。$\Omega$ 在 $N^+\vee B$ 分离，因为它们都落在一枚有界大矩形代数内，而[远处的制备](../equality/physical.md#保持同一循环空间的局部制备)与该代数对易并从真空给出稠密向量。

记 $\Pi_L=\mathbf1_{[0,L]}(H)$。由[大矩形的单位球估计 (3)](../modular/transport.md#从单次压缩到单位球)，对 $x\in N^+$，映射
$$
                          x\longmapsto\Pi_L x\Omega
$$
可写成正规泛函乘向量的和，核范数至多 $C\exp(C(1+L)^\delta)$，其中 $\delta=(2+\alpha)/(3+\alpha)<1$。这里 $\alpha$ 为带权压强指数。在全部有限能量空间先对包住所有矩形的一张大矩形使用该估计，限制到真空生成空间时去掉正规表示之核的中心投影，再压缩两端即可。

取 $\delta<\nu<1$，选一实偶 Gevrey 阶 $1/\nu$ 函数 $h$，支在 $(-a,a)$ 且 $h(0)=1$。令
$$
     \widehat h(\lambda)=(2\pi)^{-1}\int e^{it\lambda}h(t)\,dt,\qquad
     g(E)=\int_E^\infty\widehat h(\lambda)\,d\lambda .
$$
有 $g(E)+g(-E)=1$，正半轴上 $|g(E)|\le C e^{-cE^\nu}$。对 $x\in N^+,y\in B$，
$$
        \omega(xy)=
         \langle x^*\Omega,g(H)y\Omega\rangle+
         \langle y^*\Omega,g(H)x\Omega\rangle .                        \tag{3}
$$
确实，$g(E)=1/2-(2\pi)^{-1}\int h(t)\sin(tE)/t\,dt$，积分在零点取对称极限，删去 $|t|<\epsilon$ 后的乘子一致有界。后一事实由 $\int_0^b\sin u/u\,du$ 一致有界和 $h(t)-h(0)=O(|t|)$ 得到。按 (2)，支撑内有
$\langle x^*\Omega,e^{itH} y\Omega\rangle=\langle y^*\Omega,e^{-itH}x\Omega\rangle$。故两项的正弦部分相消，常数部分给 (3)。

由逐个单位能量带上的核估计，$x\mapsto g(H)x\Omega$ 的正规核范数至多
$$
       \sum_{j\ge0} C\exp(C(2+j)^\delta-cj^\nu)<\infty .
$$
因此 (3) 是乘积正规泛函的范数收敛和，在 $N^+\bar\otimes B$ 上正规。它的正性由代数张量的正平方及有界强星稠密性得到。

由 $\Omega$ 分离，$(N^+\vee B)'\Omega$ 稠密。该对易代数中的 $u$ 给出的向量 $u\Omega$，其在代数张量上的正泛函受上述真空泛函乘 $\|u\|^2$ 支配，因而也正规延拓。具体可在真空泛函的 GNS 表示上将它写成一个与表示对易的有界正算子的二次型。极化并取稠密极限，全部矩阵元得到正规延拓。范数控制在正泛函上由单位元的值决定，故可以取这些极限。由分开正规性逐项延拓乘法，得满的正规星同态
$$
              \pi:N^+\bar\otimes B\longrightarrow N^+\vee B.
$$

## 不作因子分解的中心支撑

取 $\pi$ 的中心支撑投影 $K$，即 $\ker\pi=(1-K)(N^+\bar\otimes B)$。设 $\pi$ 限于 $N\bar\otimes B$ 的核的单位投影为 $P$。则 $P K=0$，并由 (2) 有
$$
        [\beta_t(P),K]=0\qquad(|t|<2a),\qquad
                        \beta_t=\operatorname{Ad}e^{it(H\otimes1)} .
$$
这是在 $\mathcal K_0\otimes\mathcal K_0$ 中的结论。

对任一单位向量 $v$，$\zeta=\Omega\otimes v$ 在 $H\otimes1$ 的零能空间中。按[中心支撑的多重零点法](../modular/capacity.md#中心支撑)有
$$
               \langle\zeta,\beta_t(P)K\zeta\rangle=0
                                  \qquad(t\in\mathbb R).
$$
简言之，取 $n$ 个不同的 $s_j\to0$，以 $\prod_j\beta_{s_j}(K)$ 代替 $K$。得到的矩阵元因正能量和短时交换，在半径 $a$ 的圆盘内有模至多一的全纯延拓，在各 $s_j$ 为零。除去这些零因子后用最大模原理，再令 $s_j$ 同趋零。由 $K^n=K$ 得原延拓在原点至少有 $n$ 阶零点。$n$ 任意即得结论。

对 $t$ 取 Cesàro 平均。由[物理零能唯一性](../modular/reset.md#真空生成的部分)，$H\otimes1$ 的零能投影为 $|\Omega\rangle\langle\Omega|\otimes1$。所以
$$
             (\omega\otimes\mathrm{id})(P)
                    (\omega\otimes\mathrm{id})(K)=0 .                \tag{4}
$$
第二个因子的支撑为一。确实若其核投影为 $e\in B$，则由第一侧真空的忠实性，
$(1\otimes e)K(1\otimes e)=0$，故 $\pi(1\otimes e)=0$，即 $e=0$。于是 (4) 第一个因子为零。再用第一侧真空的忠实性，$P=0$。这证明 (1)。真空联合态忠实仍由分离性得到。

## 远端只作一次压缩

若使用[原格超积代数](raw.md) $R_Z=\mathfrak M_Z$，记 $c:R_Z\to B$ 为到 $\mathcal K_0$ 的压缩。它是正规保单位完全正映射。于是 $N\bar\otimes R_Z$ 上有两个正规态
$$
       \rho=\omega\circ\pi\circ(\mathrm{id}\otimes c),\qquad
       \sigma=(\omega|_N\bar\otimes\omega|_B)
                                       \circ(\mathrm{id}\otimes c).
$$
由 (1)，对任一正收缩 $T$，
$$
              \rho(T)=0 \quad\Longleftrightarrow\quad
              (\mathrm{id}\otimes c)(T)=0 \quad\Longleftrightarrow\quad
              \sigma(T)=0 .
$$
故两方向的绝对连续均在正收缩上统一。否则取一列反例的超弱聚点即与上述等价矛盾。这一步没有把 $c$ 当作星同态，也未要求原格的真空边缘忠实。
