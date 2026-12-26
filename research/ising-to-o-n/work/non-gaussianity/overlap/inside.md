# 任意 Yukawa 混合的半空间入口密度

**研究推导，待复核。** 采用[真首达以后的半空间入口](sweep.md)的假设、单位、真实报告 $\omega_R$ 及对应极限 $\Pi,P$。将[平方倒数核的入口密度](../../xy-cft/kelvin/spectrum.md)中的反射论证与逆核的局部估计结合，不要求定标核齐次。本页只用一份固定光滑起窗 $w$。

## 结论

$\Pi$ 在 $\Omega\times H$ 内有密度
$$
       d\Pi(\omega,z)=r(\omega,z)dP(\omega)\,dz .
$$
有 $L^2(P)$ 值的实解析版本，且对 $t=z_1>0$ 和 $n=|\gamma|$，
$$
       \boxed{\quad
          \|\partial_z^\gamma r(\cdot,z)\|_{L^2(P)}
               \le \frac{C^{n+1} n!\sqrt\alpha}
                           {t^{n+3/2}\sqrt{\Phi(t)}} .
                  \quad}                                            \tag{1}
$$
$C$ 是数值常数。对几乎每个报告另有空间实解析版本。若 $\sigma$ 的总质量无穷，则
$$
   \boxed{\qquad \Pi\sim P\otimes dz\quad\text{在 }\Omega\times H,\qquad
          \int_H r(\omega,z)p_{\theta w}(z)\,dz=1\quad(P\text{ 几乎处处}).\qquad}
                                                                      \tag{2}
$$
这里 $\sim$ 指互相绝对连续。因此即使根据完整格点前缀选择筛选事件，只要保留固定正质量，就不能在极限中剔除任何一片正体积的内部入口。这里的入口按[首次泊松观测 (2)](sweep.md#真前缀和首次观测)读取，未给出真首达点附近缩小窗口所需的增益。

## 开侧的势

记 $\eta_A(dz)=\int A(\omega)d\Pi(\omega,dz)$，$F_A=G*\eta_A$ 在全空间定义。先取 $A$ 连续实值。由[局部前缀拼接](prefix.md#有限图的标记比较)去掉第二色端腿，在首达入步只保留活动腿，反射平方恰是跨面桥上从两端所得的两份 $A$ 之积的积分。两条前缀在不同开侧扣量，两者从完整桥唯一恢复。用两份平方的算术平均及反射逆读上控。与开正侧单根磁腿配对再用反射 Cauchy，取极限即得
$$
     |M_A(h)|^2\le \|A\|_{L^2(P)}^2\, G(h,\theta h),
                \qquad h\in C_c^\infty(H).
$$
由[入口公式 (1)](sweep.md#真前缀和首次观测)，左边为 $|\langle F_A,h\rangle|^2$。用 $G(h,\theta h)\le G(h,h)$，以及 $\eta_A$ 在 $H$ 的能量闭包中，有
$$
              \|\eta_A\|_G\le\|A\|_{L^2(P)}.                        \tag{3}
$$

只在开侧取点可用更强的反射型。对 $p\in\mathbb R^2$ 记 $\ell=\sqrt{|p|^2+s}$，
$$
  d\Gamma(p,s)=\frac{d^2p}{(2\pi)^2}
                  \frac{\sigma(ds)}{2\alpha\ell},\qquad
      e_z(p,s)=e^{-\ell z_1-\mathrm i p\cdot z'}.
$$
由三维 Yukawa 核只作法向逆 Fourier 变换，
$G(h,\theta h)=\|\int h(z)e_z\,dz\|_{L^2(\Gamma)}^2$。用 Riesz 表示，$F_A$ 在 $H$ 内是 $e_z$ 与一根范数至多 $\|A\|_{L^2(P)}$ 的固定向量的配对。

置 $D_t=(\Phi(t)/(\alpha t^3))^{1/2}$，余下只需证明 $\|A\|_{L^2(P)}\le1$ 的情形。因
$$
  \|e_{t e_1/2}\|_{L^2(\Gamma)}^2
      =G(t e_1)
      =\frac{1}{4\pi\alpha t}\int e^{-t\sqrt s}\,\sigma(ds)
      \le C D_t^2 ,
$$
每次微分只多一个模至多 $\ell$ 的乘数，故
$$
       |\partial^\gamma F_A(x)|\le C^{n+1} n! t^{-n} D_t
                        \qquad(x_1\ge 3t/4).                      \tag{4}
$$

另由 (3)，对可积有界的全空间测试 $f$，
$$
  \left|\int F_A f\right|\le\|f\|_G
       \le C D_t\left(\|f\|_1+t^3\|f\|_\infty\right).              \tag{5}
$$
确实在 $|\xi|<1/t$ 用 $\widehat G(\xi)\le
 \alpha^{-1}\Phi(t)(t|\xi|)^{-2}$ 与 $\|\widehat f\|_\infty\le\|f\|_1$，其余用 $\widehat G\le\Phi(t)/\alpha$ 及 Plancherel。$f$ 可由紧支测试逼近，也可直接用非负核及绝对能量。

## 取回入口

仍用 $K_s(x)=s e^{-\sqrt s|x|}/(4\pi|x|)$。在 $H$ 内有
$$
  \eta_A=\alpha\left(\kappa F_A-b\Delta F_A+
                     \int(F_A-K_s*F_A)\rho(ds)\right).             \tag{6}
$$
按全空间 Fourier 乘子先对测试成立。为得到 (1)，关键是对每个 $z_1=t>0$ 有
$$
  |\partial^\gamma(F_A-K_s*F_A)(z)|
     \le C^{n+1}n! t^{-n}D_t\min(1,(st^2)^{-1}).                    \tag{7}
$$

固定点 $z$ 后，取 $a=t/8$，在它附近的计算中保持 $a$ 不变。把差写成
$$
 \begin{split}
   &\int_{|y|<a} K_s(y)(F_A(x)-F_A(x-y))\,dy\\
   &\quad+F_A(x)\int_{|y|>a}K_s(y)\,dy
           -\big((K_s\mathbf1_{|\cdot|>a})*F_A\big)(x).
 \end{split}
$$
对第一项用 (4)。可直接上控，也可由球对称消去一次项，用二阶 Taylor 及 $\int |y|^2 K_s(y)\,dy=6/s$ 上控。$(n+2)!$ 的额外因子并入 $C^{n+1}$。第二项用核的总量和二阶矩即可。

对最后一项，把导数全部放在截断核上。在 $|y|\ge a$ 有
$$
      |\partial^\beta K_s(y)|
         \le C^{j+1}j!t^{-j}
                         s\,e^{-c\sqrt{s}|y|}/|y|,\qquad j=|\beta|.
$$
确实在以 $y$ 为心、半径为 $c_0|y|$ 的复多圆盘上，取 $\sqrt{\sum y_i^2}$ 的正实部分支，其实部有 $c|y|$ 下界，用 Cauchy 即得。故远区普通导数核的 $\|\cdot\|_1+t^3\|\cdot\|_\infty$ 至多为
$C^{n+1}n! t^{-n}\min(1,(st^2)^{-1})$。与 $F_A$ 配对用 (5)。

逐个坐标求导时，首次微分示性函数以前若有 $j<n$ 次核导数，就留下一份带法向分量的球面元和 $j$ 次核导数。其余 $n-1-j$ 次导数移到球面附近的 $F_A$ 上。由 (4) 和上式，每一项至多为
$$
       C^{n+1}j!(n-1-j)! t^{-n}D_t\,
                                   st^2 e^{-c'\sqrt s t}.
$$
对 $0\le j<n$ 求和仍为 (7) 的上界。以上微分均可先按分布作，远区普通卷积核的平移在 $L^1$ 连续，$F_A$ 本身由 $|F_A|\le\|A\|_\infty p_w$ 有界，球面处则只用 (4)。于是各阶导数都取连续版本。

因 $\int\min(1,(st^2)^{-1})\rho(ds)\le2\psi(t^{-2})$，(6) 在内紧集可逐阶求导。局部两项由 (4) 支付，得
$$
     |\partial^\gamma\eta_A(z)|\le
         C^{n+1}n! t^{-n}\alpha D_t\psi(t^{-2}),
$$
其中左边以密度理解。恢复 $\|A\|_{L^2(P)}$ 的因子，依 Riesz 即得 (1)。

## 同时选择版本

在 $H$ 中每一点取半径为高度小固定倍数的球。(1) 给出的 Taylor 级数在球内对 $L^2(P)$ 绝对可和，且在稍小球内各系数的 $L^1(P)$ 范数乘相应半径幂的和有限。由一维线段 Taylor 余项，它给出所取的 $L^2(P)$ 值函数。在可数覆盖上取这些级数，几乎处处在每个球内绝对收敛，交集上的有理点取值一致，再由连续性拼起。所得 $r$ 按联合测度的正性，对几乎每个报告处处非负。

当 $\sigma$ 总质量无穷时，[去面公式 (3)](sweep.md#去掉面上的部分)排除所有面质量。由[入口表示 (1)](sweep.md#真前缀和首次观测)在 $h=\theta w$ 处的归一即得 (2) 的第二式。对几乎每个报告，$r$ 因而不恒为零，非零实解析函数的零集是零测集。对报告作 Fubini 即得互相绝对连续。若 $\sigma$ 总质量有限，仍有 (1)，仅能对所得内部质量为正的报告作此零集判断。

## 让前缀选择内部检验窗

继续假设谱总质量无穷。固定 $K\Subset H$ 和 $\delta>0$，令 $\mathcal F$ 为 $C_c(H)$ 中由 $[0,1]$ 值、支在 $K$ 的一族函数，按上确界范数紧，且每个函数的积分至少 $\delta$。对所有前缀事件 $E_R$ 及只按该前缀选择的 $f_R\in\mathcal F$，若在 $w\to\theta w$ 的未归一桥下 $E_R$ 质量下极限至少 $\delta$，则按[入口观测 (2)](sweep.md#真前缀和首次观测)有
$$
      \liminf_{n\to\infty}\liminf_R
        \int\mathbf1_{E_R}\mathbf1_{E_n} f_R(Z_n)
                                      d\mu_{w,\theta w}>0 .         \tag{8}
$$
这里 $E_n$ 只表示首次观测成功。下界可取与筛选和选窗规则无关的常数。

证明中须允许对每个 $n$ 分别取坏子列。令 $\Omega=\{0,1\}\times\mathcal F$，记入事件和所选函数。沿候选的 $n_j\to\infty$ 逐次取格距子列，使 $M_A$ 及相应入口 $\Pi_j$ 存在。再对 $j$ 取极限，$\Pi_j$ 的第二边缘相同故紧，任一聚点 $\Pi$ 仍有[入口表示 (1)](sweep.md#真前缀和首次观测)和反射不等式，镜像端质量 $P$ 在事件上至少为 $\delta$。因此同样满足 (2)。

在每个固定 $n$ 的格距极限中，带 $1/p_{\theta w}$ 权的首次观测联合律记为 $Q_n$。其第二边缘 $\zeta_n$ 与筛选无关，等于参考首次观测律。对整个 $K$ 上支撑的光滑 $h$，由[去掉首次观测以前的部分](sweep.md#从预解式读出联合律)，
$$
      \left|\int A(\omega)p_h(z)\,dQ_n-
                  M_A(h)\right|\le C_h\|A\|_\infty/n
$$
在 $n$ 充分大时成立，对所有子列一致。这里 $K$ 可换成任一给定内紧集。沿所取子列 $Q_{n_j}$ 的第二边缘趋于 $\eta_*$，故由[唯一性](sweep.md#从预解式读出联合律)，每个联合聚点都是 $\Pi$。左边试验的极限即 $\int \mathbf1_E f_\omega(z)p_{\theta w}(z)\,d\Pi$，由 (2) 严格为正。若无统一正下界，沿坏子列可令该值为零，矛盾。
