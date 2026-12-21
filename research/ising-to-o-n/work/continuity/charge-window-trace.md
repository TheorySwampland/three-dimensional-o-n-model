# 化学势增长受控的尺度上的定荷热迹

取三维最近邻铁磁球面模型，有限整数 $N\ge4$、固定 $\beta>0$。时间转移用[纵边中点](charge-wave.md#一在纵边中间作用)的 $K$，横截面为边长 $L$ 的周期正方形，$L$ 取二的幂，$A=L^2$。第一平面第 $q$ 荷的首能量为 $E_q=\log(\lambda_0/\lambda_q)$，写
$$
       g_L(u)=A^{-1}\max_{q\in\mathbb Z}(u q-E_q).
$$
用[分别定荷](charge-split.md)的 $N_{\mathbf q}(v),\mathcal H_{\mathbf q}(a)$，分别是能量在 $[E_q,E_q+v]$ 的本征值数和以 $\lambda_q$ 归一的对数热迹，$q=\|\mathbf q\|_1$。以下为研究证明，待复核。

## 结论

有绝对常数 $K_0>1$。对每个固定 $B<\infty$，取正数 $\mu$、$K_0\mu\le1$ 和整数 $1\le q\le A$，满足
$$
       g_L(\mu)=\mu x-E_q/A,\qquad
              g_L(K_0\mu)\le B\mu x,\qquad x=q/A .                    \tag{1}
$$
有仅依赖 $\beta,N,B$ 的正常数 $c,C$，使在
$$
      C/\mu\le a\le c q,\qquad
                 q-\max_i|q_i|\ge C q/a
$$
时，
$$
 \boxed{\qquad
          \mathcal H_{\mathbf q}(a)\ge c\, q/a,\qquad
          \log N_{\mathbf q}(C q/a^2)\ge c\, q/a .
 \qquad}                                                            \tag{2}
$$
这里至少指定两个平面，$a$ 可取实数。与[一般计数 (1)](charge-split.md#定理)相比，右端去掉了 $q^2/(A E_q)$，常数在 (1) 内与密度无关。关键在于用横向反射把一个块的荷偏移铺满截面，再用平滑旋转给统一上界。第二步测一个有界的正弦，不假设块荷有高斯尾。

**临界推论。** 在 $\beta_{\rm ord}$ 或 $\beta_*$，若每个方差规范自旋场极限都满足四点 Wick 公式，则对任意固定 $4/3\le\alpha<2$、任何固定 $0<\delta<1/2$，以下读数在下密度至少 $\sigma$ 的二进尺度上超出任意给定门槛，
$$
 \boxed{\quad
  L^{1-\alpha}\!
    \max_{\lceil L^\alpha\rceil\le q\le C_\beta L^{1+\alpha/2}}
      \ \min_{\substack{q_1+q_2=q\\ q_1,q_2\ge\delta q}}
              \mathcal H_{(q_1,q_2)}(L).
 \quad}                                                              \tag{3}
$$
这里的下密度针对每个固定门槛分别取，$\sigma$ 为[能量带 (1)](charge-band.md#结论)的压强超界频率。特别在 $\alpha=4/3$ 得到 $L^{1/3}$ 倍的超界检验。尚没有证明临界模型的这个读数有界。

## 一　横向块的化学势代价

令 $l\ge8$ 为二的幂，$2l\le L$，用边长 $l$ 的方块 $D$ 平铺横截面。记 $\psi$ 为 $K$ 的第一平面第 $q$ 荷单位首态，其它平面为零荷。用 $J_3(g)=\sum_i g(i)(Q_{1,i}-Q_{2,i})/2$。以下 $\langle\cdot\rangle$ 在 $\psi$ 上计算。

对 $0<u\le1$，可取各块上同一平移的实表 $0\le g_D\le1$，支在块的中央部分，在边长至少 $c_0l$ 的小方形等于一，$\sum g_D\ge c_0 l^2$，$\mathcal E(g_D)\le C$，其中 $\mathcal E$ 是横向格边差平方和，常数绝对。对任意 $\varepsilon_D\in\{0,1,-1\}$ 有
$$
 \boxed{\quad
  \log\left\langle \exp\!\left(u\sum_D\varepsilon_D J_3(g_D)\right)\right\rangle
           \le E_q+\sum_{D:\,\varepsilon_D\ne0}
                               (C_\beta+l^2 g_L(u)/2).
 \quad}                                                              \tag{4}
$$

记 $T$ 为两个平面以相反方向作单位转动之和，令 $W$ 为层内作用。先估计逐块交替符号的表，时间偏移为 $(u/2)\sum_D(-1)^{D_1+D_2}g_D T$，$D_1,D_2$ 是两个方块编号。用[平滑旋转](smooth-charge.md)的每点增压 $P_B$，这里 $B$ 作下标表示整个横截面。

在每块内取关于两条中垂线对称的函数 $\theta_0$，在中央小方形为零，块的外四分之一带为 $\pi/2$，相邻差至多 $C/l$。正号块用 $\theta=\theta_0$，负号块用 $\theta=\pi-\theta_0$。在两列复坐标上按实二阶旋转混合，转角 $\theta/2$，记这一逐点正交表为 $R$。于是 $\Omega=R T R^{-1}$。用[层内作用的插值 (4)](smooth-charge.md#三过渡的代价)，权重各取一半，得到
$$
                P_B((u/2)\Omega,W)
                         \le g_L(u)/2+C_\beta/l^2 .                 \tag{5}
$$
具体地，在原场 $uT$ 和零偏移下的 $2W_R-W$ 之间取中点。后一个作用与把所有转角加倍所得的纯换元作用之差逐边至多 $C_\beta|\Delta\theta|^2$，所有跨块边上角度相同，故代价如上。第一项用有限截面的[荷合并](charge-sum.md)。此处没有使用任何极限态或零磁化前提。

再对同时将第二平面反号的共轭用[正矩阵几何平均 (3)](smooth-charge.md#二消去混合平面项)。在复坐标 $z_1,z_2$ 的二阶块上，$e^{-\mathrm i u\Omega/2}$ 是
$$
   \cosh(u/2)I+\sinh(u/2)
        \begin{pmatrix}\cos\theta&\sin\theta\\
                        \sin\theta&-\cos\theta\end{pmatrix}.
$$
共轭只改变非对角元的符号。两个行列式一的正二阶矩阵 $A_1,A_2$ 的几何平均为 $(A_1+A_2)/\sqrt{\det(A_1+A_2)}$，将 $A_1$ 合同归一为单位阵后由二阶特征方程可得。故几何平均是对角表，两个指数为相反的
$\operatorname{artanh}(\tanh(u/2)\cos\theta)$。共轭坐标的块作逆转，故取
$$
            g_D=(2/u)\operatorname{artanh}(\tanh(u/2)\cos\theta_0)
$$
即可，前述窗的条件成立。如此得到交替符号表的上界 (5)。

对任意符号表，先取有限周期时间。对两条相对的横向半整切口作 Cauchy，切口垂直某一横轴，穿过的边无偏移，有正定核。反射复制时复共轭，时间偏移反号。每张配分严格为正，因为给定全部半径和其余分量后可在两个平面独立作角流展开。可对方块先吸收交替的负号，把块标签改成 $(-1)^{D_1+D_2}\varepsilon_D$，反射就只复制新标签，窗因对称而保持。于是每点对数配分至多为各单块全铺满后的每点对数配分的算术平均。为明示这步，可在每个方向沿方块切口反复随机选择一侧复制。指定一条任意图案的块行，反射可令相同条带宽度逐次加倍至铺满，再在另一轴对列同做。每一初始表到全同表有正概率的有限路径，有限状态下可按此法重复尝试，几乎必然停止。每个标签的占比在取两侧之一复制时为鞅，对数配分为次鞅。故上述平均成立。这里第一轴加倍的是**整行图案**的相同副本，第二轴才得到全同标签。取时间长度极限，零标签的增压为零，非零标签用 (5) 或其全反号版本。

最后写 $\psi=C^{1/2} e^{W/2}\phi/\sqrt{\lambda_q}$，$\phi$ 是原转移单位首向量。因局部荷与 $C$ 对易，(4) 左边的指数期望是对应偏移转移在 $\phi$ 上的读数除以 $\lambda_q$。按算子范数放大再代入铺满上界，便证 (4)。

## 二　荷的截尾与有界测量

取 $u=K_0\mu$，参数 $K_0$ 稍后按绝对常数一次选定。记方块数为 $k=A/l^2$，$X=x l^2=q/k$，$Z_D=J_3(g_D)$。则只要 $X\mu\ge C_\beta$，可取常数 $H=H_{\beta,N,B}\ge1$ 使每块有
$$
      \langle Z_D\rangle\ge c_0 X/2,\qquad
      \langle |Z_D|\mathbf1_{\{|Z_D|>H X\}}\rangle\le c_0 X/16 .     \tag{6}
$$
第一式由平移不变性。第二式中，置 $b=C_\beta+l^2g_L(u)/2$，对同时读出的各 $Z_D$ 逐样本在符号表上取最大值，
$$
           \sum_D(u|Z_D|-b)_+
                 =\max_\varepsilon\sum_D(u\varepsilon_D Z_D
                                       -b|\varepsilon_D|).
$$
取指数以 $3^k$ 项的和放大，按 (4) 和 Jensen 得
$$
        \langle(|Z_D|-b/u)_+\rangle
            \le(E_q/k+\log3)/u\le(\mu X+\log3)/(K_0\mu).
$$
此处利用各块同律。令 $C_\beta\ge\log3$，取 $K_0\ge64/c_0$。由 (1)，$b/u\le C_{\beta,B}X$，取 $HX\ge2b/u$ 即得 (6)。

下面要在旋转后的态中区分转角的正负。取第二轴的真实小转角 $\pm t$，$0<t\le1$，作用在整个 $g_D$ 支撑上。写 $J_b$ 为[局部生成元](charge-entropy.md#二局部荷的一阶与二阶读数)。有
$$
  \|J_1(g_D)\psi\|^2,\ \|J_2(g_D)\psi\|^2\le C_\beta X .
$$
事实上[升降和式](charge-wave.md#二两个精确的和式)给出上界 $C_\beta(X+1/(1-e^{-d_{q+1}-d_{q+2}}))$，由 (1) 最优性 $d_{q+1}\ge\mu$。同一界还适用于 $g_D$ 乘 $\cos(v g_D)$ 或 $\sin(v g_D)$，$|v|\le1$，因为新窗的模与格点能量仍有相同量级的上界。

取充分小的固定 $b_0>0$，使 $b_0 H\le1/4$。置
$$
       \lambda=b_0/(X\sin t),\qquad
       O_D=\sin(\lambda J_1(g_D)).
$$
若 $X t^2\ge C_{\beta,N,B}$，则
$$
       \boxed{\quad
         \langle O_D\rangle_+-\langle O_D\rangle_-\ge c_{\beta,N,B}>0
                    \quad}                                          \tag{7}
$$
其中第二轴方向取使第一式的移回角为正，必要时对换符号。

证明时把观测移回，记
$A_\pm=\cos t\,J_1(g_D)\pm\sin t\,Z_D$、$B_\pm=\pm\sin t\,Z_D$。则
$$
  \|(e^{\mathrm i\lambda A_\pm}-e^{\mathrm i\lambda B_\pm})\psi\|
    \le \int_0^\lambda
             \|J_1(g_D)e^{\mathrm i r B_\pm}\psi\|\,dr
    \le C_\beta\lambda\sqrt X .
$$
末步将指数移到最左，余下恰是带上述两个新窗的第一、二轴生成元之和，$|r\sin t|\le b_0/X\le1$。可先在每点有限球谐截断上微分，再用 $\psi$ 的生成元二阶矩有限取极限。另一方面在 (6) 的截断内
$|\sin(b_0 Z_D/X)-b_0 Z_D/X|\le (b_0H)^2 b_0 |Z_D|/(6X)$。可再缩小 $b_0$ 使这段误差期望小于 $c_0 b_0/8$，截断外由 (6) 至多为 $c_0 b_0/8$。所以 $\langle\sin(b_0 Z_D/X)\rangle\ge c_0 b_0/4$。因 $\lambda\sqrt X\le C b_0/\sqrt{X t^2}$，这就给出 (7)。

## 三　对数热迹

令 $X$ 在 $[D_0 a,4D_0 a]$ 中，$D_0$ 为大常数。可取上述二进 $l$ 实现这个要求，只须 $a\le c q$ 且 $c$ 充分小，因相邻选择的 $X$ 相差四倍。条件还可保证 $k$ 大于任意预选的固定常数。令 $t^2=C_*/X$，$C_*$ 先按 (7) 选定。$a\ge C/\mu$ 保证所有前提。

使用[相同倾角构造](charge-split.md#二相同倾角)，每块独立公平选择符号，方位角在该块 $g_D$ 的支撑上为零或 $\pi$，在外条带内缓变至零。整表的格边能量至多 $Ck$，相同倾角为 $t$。获得平均态 $\rho$，满足
$$
 \begin{aligned}
     S(\rho)&\ge c_1 k,\\
     \operatorname{Tr}(\rho(-\log P))&\le C_1 k/X,\qquad P=K/\lambda_q,\\
      0\le \operatorname{Tr}(\rho Q_2)&\le C_1 k,\qquad
                       \operatorname{Var}_\rho Q_2\le C_1 k .
 \end{aligned}
$$
第一式用 (7) 和[二分熵差](charge-entropy.md#三独立小转角和熵)，此时 $O_D$ 的二阶矩直接用一。第二式用[曲线旋转 (3)](charge-split.md#一沿一条曲线的旋转)。最后一行中方差由[相同倾角 (5)](charge-split.md#二相同倾角)的同一计算，具体为
$C_\beta t^2(q+k/\mu)\le C k$，因为 $X\mu\gtrsim1$。上述常数均可在选择 $D_0$ 前固定。

于是[截取荷和能量](charge-split.md#四截取荷和能量)的证明将 $ks$ 换成 $k$ 即可。具体地，先截于 $|Q_2|\le h=\min(\lfloor q/2\rfloor,q-\max_i|q_i|)$，计数时再截于 $-\log P\le C_2 k/X$。由 $h\ge C_3 k$ 及上述方差和能量界，截掉质量可小于 $c_1/10$。故保留的归一化密度矩阵在逐荷分解后，各块熵的平均仍至少为 $c_1 k/2$，只须 $k$ 充分大。这里用原秩至多 $2^k$ 和保留荷的熵至多 $C+\frac12\log(1+k)$。由[荷移动的单射](charge-split.md#三荷的移动与重数)，每块都可比较到目标 $\mathbf q$。这给能量计数。对热迹只截荷，熵下界扣除的能量项至多 $2C_1 a k/X$，取 $D_0$ 足够大即得 (2)。

## 四　有足够多的可用尺度

取临界反设下的 $g$ 及 $U_i=2^{3i}g(2^{-i})$。下面说明在要求 $U_i$ 很大时，还可以同时要求一次固定倍数的增长受控。先把 $K_0$ 选成 $2^b$，$b$ 固定。对任意 $M_0\ge1$、$D>1$，
$$
   \underline d\big\{i: U_i>M_0,\quad
             g(2^{b-i})\le Dg(2^{-i})\big\}
                       \ge \sigma-C_b/\log D .                      \tag{8}
$$
事实上 $r_i=\log\max(g(2^{-i}),2^{-3i})$ 不增且 $r_i\ge-3i\log2$。在被剔除的指标上 $r_{i-b}-r_i>\log D$，而前 $n$ 个这样的差全部求和至多 $C_b n$。

更精确地可直接在 $\ell$ 上用 $i=\lfloor(1-\alpha/2)\ell\rfloor$。对 $U_i$ 的超界频率用[线性重取样 (7)](charge-band.md#二边长和荷数的同时取整)仍有下界 $\sigma$，对增长过大的例外按每个 $i$ 的重数有界，扣去 $C_{b,\alpha}/\log D$ 即可。

取 $L=2^\ell,\ \mu=2^{-i}$。则 $\mu\asymp L^{\alpha/2-1}$、$L\mu^3\ge1$。由[横向切边 (4)](charge-band.md#一从体压强到整段边际能量)有 $|g_L-g|\le C_\beta/L$。先固定 $D$ 再使 $M_0$ 足够大，在上述好指标上 $g_L(\mu)\ge g(\mu)/2$，$g_L(K_0\mu)\le(2D+1)g_L(\mu)$。于是每个最优 $q$ 都满足
$$
        q\ge A g_L(\mu)/\mu\ge M_0 L^\alpha/2,
                 \qquad q\le C_\beta L^{1+\alpha/2} .
$$
上界用最优性 $E_q\le\mu q$ 及[单步共轭 (4)](density-energy.md#一扇区和横截面的拼接) $E_q\ge A j(q/A)$，因 $j$ 凸、零外严格正且在零点为二次量级。特别 $q\le A$ 最终成立。于是 (1) 可取 $B=2D+1$。在 (2) 取 $a=L$，其余条件对所指定的全部两荷一致成立。所得 (3) 至少为 $c_{\beta,N,D}M_0/2$。先把 $M_0$ 选到超出给定门槛，再送 $D$ 趋于无穷即得 (3)。

特别，若某个 $\alpha$ 下 (3) 的读数在上密度大于 $1-\sigma_0$ 的二进指标上一致有界，$\sigma_0$ 取能量带 (1) 给当前 $N$ 的常数，则有非高斯重构子列。这里的假设只对热迹的一个荷区间提出，仍需独立证明。
