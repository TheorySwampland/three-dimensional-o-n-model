# 平稳双臂线的有号驻留与真实单端角流

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。用[和方向双臂线](../../embedding/association/sum-line.md) $L_n$，$n\in\mathbb Z,\ L_0=0$。$\mathbb P$ 先抽两份独立的同根物理单端流 $\mathcal Q_0$，再对和方向作均匀入出配对，给两枚带号正腿。两臂均向外，倒读第一臂再正读第二臂得到 $L$。在 $v$ 处不计外腿的普通副本合计半度为 $d_v$。置
$$
   b=E(1+d_0),\qquad
   d\mathbb P^\circ=(1+d_0)d\mathbb P/b,\qquad
   w_n=(1+d_{L_n})^{-1}.
$$
$\mathbb P^\circ$ 为沿步移根平稳律。$w_n$ 在非根处等于[标记](palm.md)分给一次实际到达的条件平均份额。下文也在根处用同一公式。

## 一步和后续位置

取单位坐标向量 $e$，写 $\xi_n=L_n-L_{n-1}$。对 $0\le t\le1$ 定义
$$
  J_t(z)= E\sum_{n\ge1} t^{n-1}
      \left(\mathbf1_{(L_{n-1},L_n)=(z-e,z)}
                    -\mathbf1_{(L_{n-1},L_n)=(z,z-e)}\right).
$$
每个 $z$ 的绝对次数有有限均值，见[平稳线的一访上界](../separated/stationary.md#一次和两次访问)。有
$$
 \boxed{\quad
 J_t(z)=b E^\circ\sum_{n\ge1}t^{n-1} w_n
   \left(\mathbf1_{\xi_1=e,L_n=z}
                      -\mathbf1_{\xi_1=-e,L_n=z-e}\right).
       \quad}                                                       \tag{1}
$$
事实上固定 $n$，将原点移至第 $n$ 步，交换两条臂，再作空间反号。平稳性和对称性说明这保 $\mathbb P^\circ$。新路径为 $L_n-L_{n-j}$，新 $w_n$ 是原 $w_0$，两项逐步给出 (1)。对 $z\ne0$，还可写为
$$
 J_t(z)= b E^\circ \mathbf1_{L_1=e}
      \sum_{n\ge1}w_n t^{n-1}\mathbf1_{L_n=z}
        - b E^\circ\mathbf1_{L_1=e}
      \sum_{n\ge1}w_{-n}t^{n}\mathbf1_{L_{-n}=z}.
                                                                    \tag{2}
$$
第二项先移根一步再交换两臂。原 $n=1$ 的负项在 $z\ne0$ 时为零。这里两项的幂相差一步。

## 不截时的识别

写 $n_{v\to u}$ 为一份物理流相应箭头重数，$a_P$ 为[一荷系数](../../embedding/association/alpha-prefix.md#有向流的记号)。则
$$
 \boxed{\quad J_1(z)=E_{\mathcal Q_0}(n_{z-e\to z}-n_{z\to z-e})
          =\tfrac{\beta_\chi}{2}(a_{0+z-(z-e)}-a_{0+(z-e)-z}).
          \quad}                                                   \tag{3}
$$
式中括号 $z-e$ 是一个格点。由[严格上幂](../../large-charge/magneticpower.md)有 $\sum_{Q_r}G^2=o(r)$，故除了两条根臂，和方向只含有限圈。将任一有限圈在和方向反向而保留差方向，是保权操作，可按有编号的无向圈逐项作。它对两份物理流只改有限多个箭头且保留各自散度，权重比由[降阶乘公式](../../embedding/association/alpha-prefix.md#有向流的记号)给出。圈的期望净流因此为零。两臂对称，而全图的期望和流是单份的两倍，得到 (3)。最后一步再次用降阶乘公式。

有两个直接后果，
$$
 \begin{aligned}
   &(2z\cdot e-1) J_1(z)\ge0,\\
   &\sum_{z\cdot e=k} J_1(z)=1/2\qquad(k\ge1).                      \tag{4}
 \end{aligned}
$$
为证符号，设 $k=z\cdot e\ge1$，关于 $k-1/2$ 的坐标面反射，取两点 $u=z-e,0$ 在同侧。取另一点 $p$ 在此侧趋于无穷，反射像为 $p'$。在 (3) 的两个 $a$ 上先补 $-p$ 或 $-p'$，分母用 $G(0,p)$，二者的固定平移比趋一。因而只须
$$
  \left\langle \sin(\theta_u-\theta_z)
    \big[\sin(\theta_0-\theta_p)+\sin(\theta_0-\theta_{p'})\big]
    \right\rangle\ge0 .
$$
采用[同侧折叠](../../infrared/reflection.md#折叠) $\theta_i=h_i+\phi_i,\theta_{i'}=h_i-\phi_i$。对 $\phi$ 同时反号取偶部，插入成为
$2\cos(h_0-h_p)\sin(2\phi_u)\sin\phi_0\cos\phi_p$。将 $\sin(2\phi_u)$ 写成 $2\cos\phi_u\sin\phi_u$。各边的 $h$ 积分用 Fourier 展开，各 $\phi$ 因子用正弦、余弦两个实坐标展开，跨面边按 $\exp(2\beta_\chi\cos^2\phi_i-\beta_\chi)$ 展开，每项均非负。反向半区由空间反号得。

单端流的散度为 $\delta_0$。对 $|z\cdot e|<k$、两横坐标绝对值不超过 $M$ 的棱柱求和。由一访上界及 (3) 左边的射线表示，单位边净流绝对值至多 $C(1+M)^{-1-\eta}$ 于侧壁，某个 $\eta>0$，仍用严格上幂。固定 $k$，四个侧壁贡献趋零。两端通量相同，即得 (4)。注意这里是**先按边求净流，后求整层和**，未使用未截时的整层绝对穿越次数可积性。

## 几何时间的无损换根

独立几何变量 $T_m$ 取正整数值，均值 $m\ge1$，写 $t=1-1/m$。逐路沿同一层的正反通过相消，得
$$
 \sum_{z\cdot e=k}J_t(z)=\mathbb P\{L_{T_m}\cdot e\ge k\}
                        \qquad(k\ge1).                              \tag{5}
$$
在 $t<1$ 时可将整层和移入期望。存在仅依赖模型的 $c,C>0$，一致于 $m,k$，使得
$$
 \boxed{\quad
 \mathbb P^\circ\{L_{T_m}\cdot e\ge 2k\}
       \le C\mathbb P\{L_{T_m}\cdot e\ge k\}+C e^{-ck}.
       \quad}                                                       \tag{6}
$$
反向比较 $\mathbb P\le b\,\mathbb P^\circ$ 不需放大尺度。因而[平稳位移尾判据](../separated/stationary.md#只检验单个时间的尾)中的平稳线可以直接换成**两份独立物理单端律**取和方向、指定一条臂，不带根权。只需在 (5) 的总通量上检验，无须控制横向点态符号。

为证 (6)，先有
$$
               \mathbb P^\circ\left\{\sum_{j=0}^{k-1}w_j<c k\right\}
                                \le C e^{-ck}.                      \tag{7}
$$
对固定连通点集 $D\ni0$，两份单端流合计在触及 $D$ 的边上有 $N_D$ 枚副本。由[单端的降阶乘矩](../../embedding/association/alpha-prefix.md#有向流的记号)，对任意指定总数 $l$ 的阶乘选择，其均值至多 $C(1+l)^2(\beta_\chi/2)^l$。这里在各份中先把远负腿接向一枚正腿，其余荷矩上盖为一，送远得至多 $1+l$。对固定指数展开求和，故
$$
                  E^\circ e^{N_D}\le C e^{C |D|}.
$$
根权可用 $1+N_D$ 支付。连通点集的个数按大小有指数界，用一棵生成树的来回遍历即可。于是除去 $C e^{-ck}$ 概率，所有含零点、大小至多 $k$ 的连通点集均有 $N_D\le C' k$。取 $D=\{L_0,\ldots,L_{k-1}\}$，并把阈值再分一遍。因为前 $k$ 个走出的箭头互异，$N_D\ge k$，所以
$$
 \mathbb P^\circ\{|D|\le c' k\}\le C e^{-ck}
$$
由按 $N_D\ge k$ 对全部这类小连通集取并界即得。剩余事件上
$\sum_{j<k} w_j\ge \sum_{v\in D}(1+d_v)^{-1}
 \ge |D|^2/(|D|+N_D)$，得 (7)。

现在左边事件迫使 $T_m\ge2k$，且每个 $0\le j<k$ 都有
$(L_{T_m}-L_j)\cdot e\ge k$。利用 (7)，左边至多是
$$
 C e^{-ck}+\frac C k\sum_{j=0}^{k-1}
 E^\circ\left[w_j\,\mathbf1_{\{T_m>j,\ (L_{T_m}-L_j)\cdot e\ge k\}}\right].
$$
移根平稳性及几何无记忆性将每项化为
$t^j\,\mathbb P\{L_{T_m}\cdot e\ge k\}/b$。这给 (6)。

## 步速的谱量

写 $U_n=\xi_n\cdot e$。以下两个量各自给出精确二阶矩，
$$
 \begin{aligned}
  E(L_{T_m}\cdot e)^2
       &=2\sum_{k\ge1}(2k-1)\sum_{z\cdot e=k}J_t(z),\\
  E^\circ(L_{T_m}\cdot e)^2
       &=m S(t),\qquad
        S(t)=\sum_{l\in\mathbb Z}t^{|l|}E^\circ[U_1 U_{1+l}] .
 \end{aligned}                                                      \tag{8}
$$
第一行由 (5) 和对称性，第二行展开平方后按两步之差求和。由 (6) 二者在所有 $m\ge1$ 上一致可比，常数余项可由 $\Pr(T_m=1)$ 在有界 $m$ 时吸收。在大 $m$ 时由[一访上界](../separated/stationary.md#一次和两次访问)得 $\Pr(L_{T_m}=0)\le C/m$，用坐标对称即可吸收。

记 $\mu$ 为 $\mathbb P^\circ$ 上单步 $U_1$ 沿移根变换的圆周谱测度，则 $S(t)$ 为其 Poisson 积分。令 $m=X_r=\sum_{v\in Q_r}G(v)$，$r$ 取二进整数。若有
$$
              S(1-1/X_r)\lesssim r^2/X_r                           \tag{9}
$$
则有严格超一次相对增长 $X_l/X_R\lesssim(l/R)^{1+\delta}$。这只用 Markov 二阶界和所引位移尾判据。同样，若用移根记号 $\mathcal T$，则 (9) 等价于存在实平方可积函数 $h_r$，在 $X_r\ge2$ 时
$$
    \|h_r\|_2\lesssim r,\qquad
    \|\,U_1+h_r\circ\mathcal T-h_r\,\|_2\lesssim r/X_r .             \tag{10}
$$
确实在谱变量 $\zeta$ 上对每一频率完成平方，令 $s=(1-t)^2/t$，可得
$$
   \inf_h\big(\|U_1+h\circ\mathcal T-h\|_2^2+s\|h\|_2^2\big)
     =\int \frac{s}{s+|1-\zeta|^2}\,d\mu(\zeta)
     =\frac{1-t}{1+t}S(t).
$$
零频外的乘子也按同一公式取，正 $s$ 时极小点存在且可取实函数。未截时的 (3)–(4) 给出的只是射线的静态净流。尚未证明 (9) 或 (10)，也未把未截时的逐边符号推广到 $0<t<1$。
