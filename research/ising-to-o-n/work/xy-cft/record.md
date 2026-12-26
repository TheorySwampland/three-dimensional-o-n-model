# 远处两盒的完整真角律和各荷的局部系数测度

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设有[非零全格距磁极限](normalization.md)、全部分离磁核共形、[标准柱曲率 H](../os/vector/twist.md) 一致有界和[单盒恢复 (P)](entropy/grid.md)。以下不增添与真谐波、磁应力或磁指数有关的假设。用[各荷的格点单位](harmonic.md) $u_k(n)$，$a_n=u_1(n)$，并写 $L_1=h=\Delta,\ L_2=y$。有 $2h<y<3/2$。

## 壳的两面界

对每个固定 $k\ge1$，把 $Q_r$ 和 $\partial Q_n$ 分别锁成一角，取相对角的第 $k$ 个 Fourier 系数，有
$$
       \boxed{\quad W_k(r,n)\asymp_k u_k(n)/u_k(r)
                                \qquad(1\le r<n).\quad}             \tag{1}
$$
下界用[任意内端 (2)](wire.md#两张角表的共同转角)。先给定 $\partial Q_r$，再向全正外壳传播中心的 $k$ 次谐波，得 $m_k(n)\le W_k(r,n)m_k(r)$，这里 $m_k(l)$ 指全正硬壳的中心谐波。用[真荷比较](winding/crown.md)即可。

上界可设 $n\ge2048 r$，否则用一。按[各换一端 (4)](wire.md#各换一端)只须估计 $E[X\bar Y]$，其中
$$
         X=\left(\frac{\sum_{Q_{16r}}z_x}{r^3 a_r}\right)^k,\qquad
         Y=\left(\frac{\sum_{Q_{2n}\setminus Q_{\lfloor n/2\rfloor}}z_x}
                                  {n^3 a_n}\right)^k .
$$
取 $s=\lfloor n/32\rfloor$，内端换成 $\partial Q_s$ 预测，再切 $Q_{4s}$ 的穿界边。按[分离删边](stress/volume.md#一张切口的代价)，
$$
      |E[X\bar Y]|\le C m_s(X) \le C' u_k(n)/u_k(r).
$$
第一步用外端在删后自由图的绝对矩有界，第二步用[一维近似 (1)](fused.md)及 $m_{16r}(X)\le C$。两个自由图磁窗的绝对矩都由复 Wick 及二点单调性控制。

## 局部系数

对 $Q_r$ 上任意有界复 Borel 读数 $F$，令
$$
       \Lambda_{k,r}(F)
        =\lim_{n\to\infty}\frac{E[F\bar z_{ne_1}^k]}{u_k(n)^2}.
$$
这是一份可数可加的局部复测度，随盒子扩大相容。负荷取共轭测度。记 $\pi_r$ 为全格律在 $Q_r$ 上的边缘，$\pi^f_r$ 为四倍自由盒在同一集合上的边缘。则
$$
   |d\Lambda_{k,r}|\le {C_k\over u_k(r)}\,d\pi^f_r,\qquad
   \|\Lambda_{k,r}\|_{\rm TV}\asymp_k 1/u_k(r).                      \tag{2}
$$
全变差范数对模一以下的复测试取上确界。事实上先取
$$
       F_k(z)=\int_0^{2\pi} F(e^{\mathrm i t}z)e^{-\mathrm ikt}
                                                   \frac{dt}{2\pi}.
$$
由共同转角，$\Lambda_{k,r}(F)=\lambda(F_k)$。由[一维近似](fused.md)，其模至多 $C m_r(F_k)/u_k(r)$，而 $m_r(F_k)\le\pi^f_r(|F|)$，故有上界及密度。把远点 $ne_1$ 改到任意 $x_n$，$x_n/n\to e$，$|e|_2=1$，极限不变。确实在内端扣除 $\lambda(F_k)z_0^k$，在两端各用固定小比例的壳预测，外端付 $C u_k(n)$，余项再有 $(r/n)^\eta$。主项用[谐波全列二点](harmonic.md)即可。因此局部测度在平移和格点正交变换下相容。对任意固定有限的总荷 $k$ 单项式，系数都严格正，因[有界电荷局部换位 (3)](../embedding/energy.md#有界电荷的局部换位)可沿固定路径把荷移到原点，双向只付有限常数。

给出 (2) 的统一下界。取 $Q_1$ 内互离的 $k$ 个开小球，各取一枚非负光滑窗 $f_i$，令
$$
          X_r=\prod_{i=1}^k
                \left({1\over r^3a_r}\sum_x f_i(x/r)z_x\right).
$$
四倍自由盒下 $\pi^f_r(|X_r|^2)\le C$。对固定大整数 $M$ 用[系数读法 (2)](fused.md)，
$$
       u_k(r)\Lambda_{k,r}(X_r)
           =\frac{u_k(r)^2}{u_k(Mr)^2}
             E[X_r\,\overline{O_{k,r}(Me_1)}]+O(M^{-\eta}).
$$
先送 $r\to\infty$，首项趋向 $M^{2L_k}$ 乘以对应磁窗乘积和 $\bar\Omega_k(Me_1)$ 的配对。再送 $M\to\infty$，得到与 $\bar\Omega_k(\infty)$ 的配对。可以选取上述窗使它为正。由[纯磁词达到荷底及相邻投影](pole/atom.md)，有分离纯正词在这一能级有非零投影，符号由真格正性固定。也可逐次使前 $j$ 枚正腿靠近，再用相邻三点非零。配对在互离位置连续，故可取小球。由 (2) 的上界，删去 $|X_r|>T$ 部分对左侧代价至多为 $C/T$，故一个固定有界截断就给所需下界。有限多个小半径用 $z_0^k$。

## 多盒上各固定非零荷

取固定有限个中心 $x_i$，两两最大范数距离在 $[n,Cn]$，令 $1\le r_i\le n/128$。把各个 $x_i+Q_{r_i}$ 平移回原点作为各自的记录空间。记联合律为 $\mu$，对测试函数的第 $i$ 个自变量取上述 $k_i$ 次 Fourier 投影后再积分，所得复测度为 $\mu_{\boldsymbol k}$。以下 $k_i\ne0$，$u_{-k}=u_k$，记 $z^{-k}=\bar z^k$。

设 $0<\eta_i<g_{|k_i|}$，其中 $g_j$ 是第 $j$ 荷底到余谱的距离。则
$$
  \boxed{\quad
     \left\|\mu_{\boldsymbol k}
                -E\!\left[\prod_i z_{x_i}^{k_i}\right]
                                   \bigotimes_i\Lambda_{k_i,r_i}\right\|_{\rm TV}
        \le C\left(\sum_i(r_i/n)^{\eta_i}\right)
                                  \prod_i{u_{k_i}(n)\over u_{k_i}(r_i)} .
   \quad}                                                            \tag{3}
$$
上界控制**任意联合读数**，测试无须分成乘积。主项中真格点核可按[多荷全列](harmonic.md)取极限，没有给出后一步的收敛速率。

取 $s=\lfloor n/32\rfloor$，给定各中心的 $\partial Q_s$ 真角 $\xi_i$。由分隔，投影到各荷后的条件律是下列复测度的乘积
$$
      A_i(\xi_i)(F)=E[F_{k_i}\mid\xi_i].
$$
逐个将 $A_i$ 换为 $B_i(\xi_i)=E[z_{x_i}^{k_i}\mid\xi_i]\,\Lambda_{k_i,r_i}$。由[轨道比较 (2)](wire.md)及 (1)(2)，两份的全变差都逐点不超过
$C\,d_i$，$d_i=u_{k_i}(n)/u_{k_i}(r_i)$。而对任一固定模一以下的测试 $F$ 有
$$
 E^f_{Q_{4s}}\left|(A_i-B_i)(\xi_i)(F)\right|
               \le C (r_i/n)^{\eta_i} d_i
$$
由[一维近似](fused.md)即得。

在第 $i$ 个差项取绝对值后，把壳的联合律按[同时删边](stress/volume.md#一张切口的代价)上盖为四倍自由盒边缘的独立乘积乘常数。固定其余 $\xi_j$ 后，对它们的 $A_j$ 或 $B_j$ 积掉相应盒记录。所得第 $i$ 盒的函数不依赖 $\xi_i$，上界为 $C\prod_{j\ne i} d_j$。用上一式再加总即得 (3)，没有将条件全变差与外部平均交换。

## 中性消失

对任意 $SO(2)$ 不变的局部读数 $X$，支于 $Q_r$，按全格律中心化，有
$$
       m_s(X)\le C_p(r/s)^p m_r(X)\qquad
                                (s\ge r,\ 0<p<y).                   \tag{4}
$$
这同时允许内部反射奇的读数。若否，沿反例列把 $s$ 改为区间 $[r,s]$ 上 $l^p m_l(X)$ 的最大处。因 $m_l(X)\le C m_r(X)$，必有 $s/r\to\infty$。取格距 $1/s$ 与 $Z=X/m_s(X)$，每个固定的 $0<t\le1$ 都有
$$
         \limsup m_{\lfloor ts\rfloor}(Z)\le t^{-p},\qquad m_s(Z)=1.
$$
因 $p<y<4\gamma$，由[任意变换律的有限能带识别 (4)](stress/polar.md#在镜面上降回真实次数)，任一分离子列极限在固定正距离镜面上的反射平方恰等于其能量不超过 $p$ 的磁径向向量所给的值。真空分量因中心化为零。[中性谱底](endpoint/parity.md#中性底界)至少为 $y$，故该向量为零。于是[单镜到六面 (1)](screen/crossbox.md)给 $m_s(Z)\to0$，矛盾。

若进一步要求内部反射偶，由[中性偶严格隙](pole/gap.md)可在 (4) 取某个 $p>y$，仍小于 $4\gamma$。其 $B_J>0$ 前提由[单盒恢复](stress/polar.md)给出。

## 不作荷投影的两盒

记 $\rho=\max(r_1,r_2)/n$，$D=a_n^2/(a_{r_1}a_{r_2})$。在两盒情形，有 $\epsilon>0$ 使
$$
 \boxed{\quad
    \left\|\mu-\pi_{r_1}\otimes\pi_{r_2}
       -2G(x_1-x_2)\Re\big(\Lambda_{1,r_1}\otimes
                                      \overline{\Lambda_{1,r_2}}\big)
       \right\|_{\rm TV}\le C D\rho^\epsilon.
     \quad}                                                        \tag{5}
$$
特别地，两盒联合律距独立律的全变差范数在 $\rho$ 足够小时与 $D$ 双向可比。这是完整原格记录的结论，允许半径固定或以任意不同比例增长。

只须考虑 $\rho$ 充分小。两盒总荷须为零。对 $(0,0)$，如 (3) 的证明只将较小一盒的中性条件律换成全格边缘，另一端仍用中性条件律。换完后恰是边缘乘积。固定另一端的真壳角后，在较小一盒中心化，再用 (4)，付
$$
         C_p\big(\min(r_1,r_2)/n\big)^p,\qquad 2h<p<y .
$$
由 $a_n$ 的正规变化，任意 $h'>h$ 都有
$D\ge c_{h'}(r_1 r_2/n^2)^{h'}$。取 $2h'<p$，上述代价至多为 $C D\rho^{p-2h'}$。

对 $(1,-1)$ 和共轭项用 (3)。其余项由两端各自的轨道比较上界
$$
          \|\mu_{(k,-k)}\|_{\rm TV}
             \le W_{|k|}(r_1,s) W_{|k|}(r_2,s)
             \le \big(W_1(r_1,s)W_1(r_2,s)\big)^{|k|}.
$$
末式用两硬端合并为两个点后的[两端荷对数凹](../large-charge/band.md)。由 (1) 几何和至多 $C D^2$，且 $D\le C\rho^h$。因而这些 Fourier 分量在全变差下可求和。其和确是原律，可先在连续测试上用共同转角不变性和 Fejér 平均，再由测度唯一性得到。这证明 (5)。下界只测 $(1,-1)$，该投影在全变差范数上为收缩，(2) 和 $G(x_1-x_2)\asymp a_n^2$ 给出正主项。
