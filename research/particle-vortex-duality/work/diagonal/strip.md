# 小质量磁通谱控制整条单极尾部

**研究推导，待复核。** 采用[真实点单极联合连续律](../current/unique.md#结论)，固定任一实质量的单侧真空。仍用 $S_b(x)$ 表单枚整数点荷 $b\ne0$ 及其反荷的两点，正轴上简记为 $S(R)$。以
$$
              H(s)=\int_{[0,\infty)}e^{-s M}\,d\rho_t(M)
$$
表[动能单位单流质量谱](../gauge/spectrum.md#从法向读数取零横动量)的 Laplace 变换。这个量只涉及正间隙，没有二阶接触项。

## 结论

存在常数 $C,c>0$，使充分大的 $R$ 和 $0<\delta\le c,\ \delta R\ge C$ 满足，写 $s=c\delta R$，
$$
 \boxed{\quad
    S(R)\le C\sqrt R\left[
          (S(s)H(s))^{1/2}
      +\delta\, S(s)^{1-\theta/2} H(s)^{\theta/2}
                     \right],\qquad 1-C\delta\le\theta\le1 .
        \quad}                                                       \tag{1}
$$
这里 $\theta$ 只依赖 $\delta$ 及谱锥，$\delta$ 上限可减小到使 $\theta\ge1/2$。特别对任意 $P>0$，
$$
   \boxed{\quad
       S(R)^2\le C_P R S(s)\big(H(s)+R^{-P}\big),\qquad
                        s=c R/\log R .
       \quad}                                                       \tag{2}
$$
常数允许依赖模型、质量与荷，未假设真空有隙或无平台。对每个 $p>1$ 得到

* 若 $\rho_t([0,M])=O(M^p)$ 在原点成立，则
  $S_b(x)=O(|x|^{1-p}\log^{2p-1}|x|)$。
* 若 $\int M^{-p}d\rho_t(M)<\infty$，则[单点能量测度](../gauge/escape.md) $d\nu_b(E)$ 无零原子且
$$
               \int_{(0,1/2]}
               \frac{E^{-(p-1)}}{(1+\log(1/E))^{2p-1}}\,
                                         d\nu_b(E)<\infty .
                                                                    \tag{3}
$$
* 若 $\rho_t([0,M])\le C\exp(-a M^{-\beta})$，$\beta>0$，则
  $S_b(x)\le C'\exp(-a'|x|^{\beta/(1+\beta)})$ 在充分大距离成立，且
  $\nu_b([0,E])\le C''\exp(-a'' E^{-\beta})$ 在原点成立。

这里关心低能尾的速度。在仅有有限横向系数时，[弱磁通尺度的严格幂次](power.md#结论)更强。若单流本身有隙，[两倍阈值上界](../mass/flux.md#结论)另给更精确的指数常数。

## 两片反射的成本

设点荷位于 $0,R e_1$，记 $\mathcal M[J(v)]$ 为这对点荷带一次实际磁通插入的读数，已乘点定标、除真空配分，未除 $S(R)$。用真实 Ward 式拆分成六片。令 $\chi$ 在 $[-1/8,1/8]$ 为一，支在 $(-1/4,1/4)$，取
$$
     \xi(z)=\chi(z_1/R)
             \chi(z_2/(\delta R))\chi(z_3/(\delta R)).
$$
把 $d\xi$ 按三个坐标偏导及各自的正负坐标侧分成六个实窗 $v_j$。由[点单极 Ward 式 (3)](../current/puncture.md#结论)，
$$
       \left|\sum_j \mathcal M[J(v_j)]\right|=|b| S(R).
$$
全部片的二范数至多 $C\sqrt R$，第一轴的片至多 $C\delta\sqrt R$。其中第一轴正向一片记为 $v_*$，它位于两点之间。其余五片都可用坐标面与两点分开。


若一片源 $v$ 与两点分居上述坐标镜面的两侧，且距面至少 $d$，则该源反射范数至多
$$
                    c_e\|v\|_2 H(2d)^{1/2}.                         \tag{4}
$$
确实在每个质量 $M$ 上，谱乘子 $|p|^2\Pi_T(p)/(|p|^2+M^2)$ 给轴向量的正反射型，正时间一粒子能量为 $\sqrt{M^2+|p_\perp|^2}$。具体对[固定质量核](spectrum.md#谱测度)作时间逆变换，写 $q=p_\perp,\ \omega=\sqrt{|q|^2+M^2}$。在正时间 $u$ 把反射符号乘在左边后，去掉 $e^{-\omega u}/(2\omega)$ 的矩阵为
$
             \begin{pmatrix}
                |q|^2 & -i\omega q^{\mathsf T}\\
                i\omega q & M^2I+q q^{\mathsf T}
             \end{pmatrix}
$
或其共轭，按时间差方向选取。分解横向平面为沿 $q$ 和垂直 $q$ 两方向，前者与法向的二阶块行列式为零，后者给 $M^2$，故非负。撤去间隔后的反射平方至多 $\|v\|_2^2$，再放回两段 $d$，每个质量付出 $e^{-2dM}$，给 (4)。

取镜面离近点 $0$ 的距离为 $\delta R/32$，方向选向该片。两点侧的反射平方是一个四荷配对，有
$$
     \|\text{两个点的反射向量}\|^2\le C S(c\delta R).               \tag{5}
$$
若反射方向平行于两点连线，则四点在该线上的投影互异，间隙至少 $\delta R/16$。若垂直，则成边长 $R,\delta R/16$ 的矩形，在长短轴和方向上的投影间距至少 $c'\delta R$。沿相应的坐标或面对角方向作正时间转移，首末两个标号各留 $c''\delta R$ 的传播。其反射平方都是一对 $b,-b$，若沿面对角，用任一投影差达固定比例的坐标方向作中间面 Cauchy–Schwarz，上界为 $S(c\delta R)$。其余两个标号仅需固定正传播余量，用[坐标板](../bound/sandwich.md#一个格板的反复拼接)或[面对角的板](slab.md#有余地的插入)给共同常数。这里只用纯点配对，故可在格距极限前用不乘不变相位的普通角表示；允许从偶子格逼近所有位置。实质量不在正半轴时，面对角板的轴棋盘上界可直接按[质量序](../lattice/pressure.md#两个物质参数的符号)以更大非负质量的棋盘上界替换。将所得纯四点的比较传给连续律即可。于是五片各自至多付
$$
                  C\sqrt R \sqrt{S(c\delta R) H(c\delta R)} .       \tag{6}
$$

## 夹在两点之间的片

把 $v_*$ 沿第二轴平移 $uR$，记三点为 $F(u)$。对所有实 $|u|\ge\delta$，该片与两点仍可用前节的横向镜面分开，故
$$
              |F(u)|\le C\delta\sqrt R
                                \sqrt{S(c\delta R) H(c\delta R)} .
                                                                    \tag{7}
$$
另一方面，$F$ 在固定宽度条带 $|\Im u|\le a$ 上全纯且
$$
              |F(u)|\le C\delta\sqrt R\, S(cR).                    \tag{8}
$$
确实以第一轴为时间，测试的时间投影全在 $[R/8,R/4]$。开板一次实际流插入按[带荷板的范数导数](../lattice/sector.md#原格的板范数)至多 $C\|v_*\|_2$。两侧各留固定比例的 $R$，把横向平移及其逆分别放在两段中，按[联合谱锥](../lattice/sector.md#平移和能量)允许 $|\Im u|\le a$。剩余两端各留一段传播，其范数由点反射平方控制，乘积至多 $S(cR)$。无需关于带荷点函数的全旋转。

给出从 (7)–(8) 传到 $F(0)$ 的精度。取
$$
           u=\delta\sin z,\qquad
           |\Re z|<\pi/2,\quad |\Im z|<T,\quad
                      T=\operatorname{arsinh}(a/(2\delta)).
$$
两竖边像是实数且模至少 $\delta$，两横边像在 (8) 的条带内。以零为起点，横边的调和测度至多 $C e^{-T}$。例如以横边值一、竖边值零解矩形上的 Dirichlet 问题，零点值为
$$
          \frac4\pi\sum_{k=0}^\infty
                   \frac{(-1)^k}{(2k+1)\cosh((2k+1)T)} .
$$
这是将常数一在 $(-\pi/2,\pi/2)$ 作奇频余弦展开后逐项分离变量。取对数模用次调和最大值原理，(7) 的指数为 $\theta\ge 1-C\delta$，(8) 的指数为 $1-\theta$。用 $S(cR)\le S(c\delta R)$ 并加回 (6)，即为 (1)。

## 递推和积分

在 (1) 中取 $\delta=1/\log R$，将 $H(s)$ 增大到 $H_*(s)=H(s)+R^{-P}$。此时
$$
        \big(S(s)/H_*(s)\big)^{(1-\theta)/2}\le C_P ,
$$
因为 $S$ 在 $s\ge1$ 有界，$(1-\theta)\log R$ 有上界。这就给 (2)。

若近零谱质量至多 $C M^p$，分部积分得 $H(s)\le C's^{-p}$。取 $P>p$，记 $q=p-1,\ k=2p-1$，在 (2) 中代入
$B(R)=R^q S(R)/(\log R)^k$，得 $B(R)^2\le C B(c R/\log R)$，因为
$q+p=k$。取下端足够大，越过固定初始区间后以较小尺度的上确界控制，即得 $B$ 有界。全方向上界只需以最大坐标作中间面反射 Cauchy–Schwarz，两镜距相同，$S_b(x)\le S(|x|_\infty)$。

若给定逆矩，按正测度换序
$\int_1^\infty s^p H(s)\,ds/s<\infty$。同一代入给
$$
      B(R)\le C B(s)^{1/2}
                  [s^p(H(s)+R^{-P})]^{1/2},\qquad s=c R/\log R .
$$
在固定下端到任意 $X$ 按 $dR/R$ 积分，$ds/s$ 与之可比，$s<R$。用 Cauchy–Schwarz 得左端积分至多为常数乘它加固定常数之和的平方根，故有统一上界。于是
$$
                   \int_2^\infty
                       \frac{R^{p-1} S(R)}{(\log R)^{2p-1}}
                                                   \frac{dR}{R}<\infty .
$$
将 $S(R)=\int e^{-R E}\,d\nu_b(E)$ 代入，每个小正 $E$ 仅保留 $R$ 从 $1/E$ 到 $2/E$，便得 (3)，零原子也被排除。

最后若谱质量有指数型上界，在 $M=s^{-1/(1+\beta)}$ 处分开，得到 $H(s)\le C\exp(-a' s^{\beta/(1+\beta)})$。这次用固定小 $\delta$ 的 (1)，$S(s)$ 只用固定上界，立刻得到所称单极估计。由 $\nu_b([0,E])\le e^{R E} S(R)$，选 $R=c' E^{-1-\beta}$，常数 $c'$ 充分小，即得能量尾。
