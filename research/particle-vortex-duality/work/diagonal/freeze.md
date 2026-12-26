# 固定反项后的全环面极限

**研究推导，待复核。** 在[联合气体估计](local.md)的同一窗口，先固定 $N\ge1$。取 $d_N$ 为共同反项 $\delta m(N,n)$ 沿充分大容许边长的任一聚值，存在性来自[反项界](../gauge/family.md#共同结论)。下文的 $d_N$ 是质量反项值，与[无根盘半径](tilt.md#一次缩小气体的参数)分开。环面边长均用格步计。

## 结论

取此层任意充分大正整数边长 $n$ 的正方环面，把质量反项改为一个实数 $d$。写 $\mu_{N,n;d}$ 为局部变量 $(F,\rho,V)$ 的周期延拓律。存在平移、立方对称的概率律 $\mu_{N;d_N}$，使对每个固定有限读数盒 $K$，有

$$
 \boxed{\quad
 \|(\mu_{N,n;d})_K-(\mu_{N;d_N})_K\|_{\rm TV}
       \le C_{N,K}\sqrt{\frac{\log n}{n}+|d-d_N|}.\quad}             \tag{1}
$$

总变差取有界 Borel 单位球上的差的上确界。结论对所有 $d$ 成立，右端大时用平凡界。限制 $K$ 只读全部顶点在盒内的胞。对于每个原曲率层极限，可以令原边长列再抽使反项收敛，取其 $d_N$，则原层极限正是这里的曲率边际。反过来每个 $d_N$ 都给一个原层极限。因而可先冻结每层的 $d_N$，之后无需限制环面边长倍数，仍有[共同的连续极限结论](spectrum.md)。这里未主张不同 $d_N$ 等价，也未处理任意外边界状态或去格距极限的唯一性。

## 局部倾斜压强

取 $K$ 上实有界 Borel 读数 $O$，$|O|\le1$。先关于坐标反号群对称化。对称化不影响下文各环面的原均值。角变量用归一化 Haar，单点模长用 $dy/2$，$y=\rho^2$。在配分中乘 $\exp(t\sum_x O_x)$，$|t|\le1$。记 $p_n(t,d)$ 为周期配分除以体积之前先取对数所得的压强。另记 $q_l(t,d)$ 为自由立方盒 $\{0,\ldots,l-1\}^3$ 上的压强，归一化用 $l^3$。盒内所有完整胞都取原权重和闭性，只保留中心离边界大于固定读数范围的倾斜项。下文常数对 $d$ 在固定紧区间、$O$ 在给定单位球内一致。

由[体积指数矩](cover.md#压强的形状比较)的同一证明，两种压强都有与边长无关的绝对值上界。闭性约束不影响 $m=0$ 的配分下界，删掉闭性可给上界。还得到 $\mathbb E\sum y_x^2\le C|\Lambda|$，从而对这两种压强都有

$$
         |\partial_d p_n|,\ |\partial_d q_l|\le C .
$$

实际上导数就是 $-\sum_x\mathbb E y_x/(2|\Lambda|)$。实倾斜有界，求导用四次势控尾。

**开盒极限。** 将大盒分割为互不重叠的 $l$ 站点小盒及余条带。删跨盒键、跨盒面及跨盒闭性，余条带内也可删掉全部跳跃和闭性。跨盒键的积分为一，每张删去的面先用 $\sum_{k\in\mathbb Z}\sup_{|a|\le4\pi}\exp(-(a+2\pi k)^2/(2e_f^2))<\infty$ 控制。余条带的站点和面至多付每体积固定常数。倾斜的增减只影响边界层及余条带。对任意充分大固定 $l$ 得

$$
               \limsup_{L\to\infty}q_L\le q_l+C/l .
$$

令 $l$ 沿下极限的列趋于无穷，得到极限 $p(t,d)$，且 $p\le q_l+C/l$。直接从周期盒删去跨绕回层的同一批项，亦得 $p_n\le q_n+C/n$。

**下界与误差。** 反射铺分用含端点的 $[0,l-1]^3$ 盒。将所有 $y,|m|$ 截于 $l^2$，由体积指数矩至多损失一半盒配分。取[边界表格](cover.md#压强的形状比较)中最大一类，把所有盒按奇偶反射铺满边长 $2k(l-1)$ 的周期立方体。每盒的表格损失至多 $C l^2\log l$，共享变量的识别、低维重计的去除、恢复倾斜项各至多再付同阶对数误差。每个变量重复次数不超过八，常数对 $k$ 一致。于是

$$
 p_{2k(l-1)}\ \ge\
       \frac{l^3}{(l-1)^3} q_l-C\frac{\log l}{l} .
$$

先取 $k\to\infty$ 和上一段的周期上界，得 $p\ge q_l-C'\log l/l$。再取 $k=1$ 得全部偶边长 $|p_n-p|\le C''\log n/n$。

**奇边长。** 在周期长方体一个坐标方向增加一层。其余两轴及原轴长度都在 $[n-1,n]$。保留原层，把原层的正法向出边及其邻接的跨层面和三胞改从复制层出发。复制层的切向整数面数与原层严格相同，夹层法向面数置零。夹层每个三胞于是闭合，移走的跨层三胞也仍闭合。原层仍保留一整份切向变量。新参数由旧参数和额外连续变量给定，删去复制层即可唯一还原。

由[同一矩估计](cover.md#压强的形状比较)及环面平移不变性，可在原倾斜配分中只取所有变量 $y,|m|\le n^2$、该层切向 $y^2,m^2$ 和至多 $C n^2$，仍至少保留一半配分。新切向角及 $y$ 在原值 $n^{-16}$ 内取值，均用原区间一侧或两侧的实邻域，不在主支端点跨界。体积成本至多 $e^{C n^2\log n}$。夹层法向键角任取。移走的旧作用因连续变量的扰动只付有界损失。新增切向项及夹层跳跃和面项按该层平方和控制，对数损失 $O(n^2)$。允许所有受影响的局部倾斜项各付 $2$。故逐轴增加一层都只损失 $O((\log n)/n)$ 压强。由偶数 $n-1$ 到奇数 $n$ 用三次此构造即得下界。结合开盒上界，

$$
             |p_n(t,d)-p(t,d)|\le C\frac{\log n}{n}.                 \tag{2}
$$

## 选定反项处的导数

沿允许的 $n_j\to\infty$ 使 $\delta m(N,n_j)\to d_N$。对于每个给定 $O$，沿子列令其均值趋于 $a$。Jensen 下界与[集中上界](local.md#结论)同取极限，使用 (2) 和压强关于 $d$ 的一致 Lipschitz 界得

$$
       0\le p(t,d_N)-p(0,d_N)-ta\le C_{N,K} t^2
                  \qquad(|t|\le c_{N,K}).
$$

因而 $a=\partial_t p(0,d_N)$ 唯一。再在任意整数边长、反项 $d$ 上用 Jensen 下界，取正负 $t$，得

$$
 \big|\mathbb E_{N,n;d}O-a\big|
     \le C_{N,K}\left(|t|+\frac{(\log n)/n+|d-d_N|}{|t|}\right).
$$

取 $|t|$ 为根号尺度，超出允许区间时放大常数即可。此式对原未经对称化的均值也成立。令 $d=d_N$，各有限盒局部律在总变差下 Cauchy。完备性和有限边际相容性给联合律，再带回估计即得 (1)。原有限格的局部几乎必然性质均传递，包括 $\rho_x>0$、实面通量与局部键相位的相容性和整数闭性。[联合隙和反射](local.md#结论)从原容许子列传给它。

## 与较早构造的量词相接

在 [GGOS 的系数](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Infra/Coeffs.lean)和[格距](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/Eps.lean)记法中，依次取

$$
      a_0=\delta_0,\qquad
      (\gamma,\lambda_0,\rho_{0,0},\kappa_{\rm hop},\delta m_B)
            =(e_f,\lambda_f,\rho_f,1,d_N).
$$

这里 $\kappa_{\rm hop}$ 代表[跳跃系数](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/Hop.lean)，与后来的四次耦合比 $\kappa$ 不同。将站点改写为 $\widetilde\rho=\rho-\rho_f$，面变量取 $\mathfrak f=F/e_f$。由[单点因子](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/SiteFactor.lean)、[面变量](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/Curv.lean)及[闭整数求和](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/TorusMeasure.lean)，环面联合律恰是上面的相应边际。Haar 换 Lebesgue 只差归一化常数。

每层 $N\ge1$ 可对[所有正偶边长](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Infra/Side.lean)取此冻结系数。于是满足[原层极限点的定义](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/IsLimitPoint.lean)，且有界局部 Borel 读数也收敛。若计入 $N=0$，这一单层可另选任一固定系数的极限点，平移和上面的体积矩界给局部紧性。这里新得到的量词桥梁，是把依赖环面边长的后版共同反项替换为每层一个常数，同时保持其热力学层族和后续结论。单纯把 $\delta m(N,n)$ 写成层常数并不提供这个桥梁。

## 一种允许同时增大环面的尺度

固定 $\ell,\delta_0,\kappa$。给任意 $R,\eta>0$，令 $K_N$ 为格步半径 $\lceil R5^N\rceil$ 的盒。在冻结系数下，如果

$$
                   n_N\ge \exp(5^{(4+\eta)N}),
$$

则 $(\mu_{N,n_N;d_N})_{K_N}$ 与 $(\mu_{N;d_N})_{K_N}$ 的总变差趋零。此处的体积要求很大，目的是给一条明确的允许序列。它适用于所有有界函数，包括固定物理支撑上的联合字符。

为核实常数，置 $L=5^N$。[整数轨道](tilt.md#一条边的整数轨道)的 $-\log p_*=O(L)$，每个探针盒的块数 $O_R(L^3)$，着色所需颜色数 $O_R(L^3)$。因此[无根半径和二次压强界](tilt.md#由根到集中)中的 $1/c_{N,K_N}, C_{N,K_N}$ 至多 $\exp(C_R L^4)$。在开盒比较中 $e_f^{-2},\lambda_f^{-1}=O(L)$，$|d_N|,\rho_f^2$ 有界。限制 $m=0,1\le y\le2$ 的对数损失至多 $O(L)$ 每体积。平方和的指数系数可取 $c/L$，其期望上界至多 $O(L^2)$ 每体积。边界层宽 $O_R(L)$，每次连续扰动的代价只附加多项式因子，边界表格数估计不变。故 (2) 的常数及截断所需边长门槛至多为 $L$ 的某个固定多项式。整合以上估计可在 (1) 取 $C_{N,K_N}\le \exp(C'_R L^4)$，足证断言。未取冻结系数时还须按 (1) 控制实际反项与 $d_N$ 的差。
