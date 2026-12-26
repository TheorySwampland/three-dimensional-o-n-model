# 平面外记录与条件角的相对熵首项

研究推导，待复核。固定三维最近邻单位球面的有序逆温、有限整数 $N\ge2$。采用[冻结记录后降场](budget.md)的记号。$hX$ 为真实齐次实场，$z$ 是全图在 $X,Y$ 平面外的投影，$\lambda_h$ 为其边缘，$\nu_t^z$ 是给定记录后的圆周律，场强改为 $t r_i$。$m=m_*(\beta)$，$\lambda=m/\rho$，$A=m^2/\rho$，$\omega=\sqrt{\lambda h}$，$n=N-2$。

## 结论

先在偶周期立方盒上取体极限。对每个 $0\le a\le1$，
$$
 \boxed{\begin{aligned}
   \lim_{h\downarrow0}\lim_{V\to\infty}
       \frac{\mathsf D(\lambda_h\Vert\lambda_{ah})}{V\omega^3}
                  &= n\,c(a),\\
   \lim_{h\downarrow0}\lim_{V\to\infty}
       \frac{\mathbb E_{\lambda_h}\mathsf D(\nu_h^z\Vert\nu_{ah}^z)}
            {V\omega^3}
                  &= c(a),\\
     c(a)&=\frac1{16\pi}\int_a^1 (s-a)s^{-1/2}\,ds
                    =\frac{1-3a+2a^{3/2}}{24\pi}.
 \end{aligned}}                                                     \tag{1}
$$
特别地，保留平面外整张记录、只撤去条件角图的场，花费全部相对熵首项中的 $1/(N-1)$。对 $0<a\le1$ 还有
$$
 \boxed{\qquad
  \lim_{V\to\infty}\mathbb E_{\lambda_h}\nu_{ah}^z X_0
       =m+\frac{n+\sqrt a}{8\pi}\lambda^{3/2}\sqrt h+o(\sqrt h).
     \qquad}                                                        \tag{2}
$$
(2) 在 $a$ 的正紧区间上一致。这里 $a=0$ 时不把有限体积的条件均值当作选向磁化。

下文用普通零场周期盒的一批小块均值作负二次测试。得到的相对熵下界在先放大测试的周期、再缩小每块时达到 (1) 首行的 $a=0$ 值。上界与其余 $a$ 的极限由[条件角图的纵向下界 (8)](budget.md#低频测试)恢复。

## 体极限与试验

固定 $h>0$。令 $Z_t^z$ 为条件圆周图的配分。先说明
$$
  p_h^\angle(t)=\lim_{V\to\infty}
         \frac1V \mathbb E_{\lambda_h}\log\frac{Z_t^z}{Z_0^z}
$$
在 $t\ge0$ 存在。删去格宽 $l$ 小盒的外边，每点对数误差至多 $C/l+O_l(V^{-1/3})$。固定小盒的记录有极限，因普通实场 $h$ 的局部律收敛。先取上下极限，再令 $l$ 增大即可。此论证也给各边长同时增长的周期长方盒相同极限。在 $t>0$ 可逐阶取导数，因为每份记录满足圆周 Lee–Yang 性质，$\Re t>0$ 时的对数每点实部至多 $|t|$，正实中心在零与 $t$ 之间，故有正规族。半径为零的点可直接删去。因而链式分解中条件相对熵和剩余记录相对熵的每点极限均存在，前者用 $p_h^\angle$ 及其在 $h$ 处的一阶导数得到。

以下可设 $n\ge1$。取整数 $l$ 使 $\omega l\to b>0$，用边长 $l$ 的小立方块 $C$ 铺满整个周期，记
$$
   U=\tfrac12\sum_C |Z_C|^2,\qquad
       Z_C=\frac{\omega l^{3/2}}{\sqrt A}\bar z_C ,
               \qquad \bar z_C= l^{-3}\sum_{i\in C} z_i .
$$
由相对熵变分式，
$$
      \mathsf D(\lambda_h\Vert\lambda_0)
                         \ge -\mathbb E_{\lambda_h}U
                                  -\log\mathbb E_{\lambda_0} e^{-U}.  \tag{3}
$$
令 $\chi_b=b^{-3/2}\mathbf1_{[0,b]^3}$，采用 $\widehat f(p)=\int e^{-\mathrm i p\cdot x}f(x)\,dx$。由[横向高斯极限 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)，
$$
  \lim_{h\downarrow0}\lim_{V\to\infty}
       \frac{\mathbb E_{\lambda_h}U}{V\omega^3}
       =\frac n{2 b^3} \int_{\mathbb R^3}
            \frac{|\widehat\chi_b(p)|^2}{1+|p|^2}\frac{d^3p}{(2\pi)^3}.
                                                                    \tag{4}
$$
也可只用[横向谱主项](../thermal/correction.md#结论)及 $h\widehat T_h\le M_h$，以格上的二范数逼近小块指标。

## 两个横向压缩与时间投影

固定整数 $K$，令 $L=2K l$，$T=2K b$，只用 $T\ge1$。先使大周期的两根横宽和时间长都是 $L$ 的倍数。对带 $e^{-U}$ 的未归一零场配分，将两根横轴依次压到长度 $L$。每次压缩的上界是短配分的长短比次幂。具体地，在切口处用高斯分解
$$
       e^{\beta s\cdot s'}
          = e^{-\beta}\int e^{y\cdot(s+s')}\,d\gamma_\beta(y),
          \qquad \gamma_\beta=\mathcal N(0,\beta I).
$$
每段 $L/2$ 层正好包含完整小块，段核有反射对称，偶幂迹比较即得。这也使时间转移可以在高斯切口上读，详见[切面配分](../doubling/lag.md#两张观测的配分)。

现在两根横向周期都为 $L$。令 $B(y,y')$ 是相隔 $L/2$ 的切口间含小块权的核，$F$ 是相应普通核，两者实对称且 $0\le B\le F$ 逐点成立。记 $Z_L=\operatorname{Tr}F^2$，$\Pi$ 为高斯切口上同时转动 $X,Y$ 平面的不变空间投影。因 $B$ 与此群对易，它的算子范数可在不变的非负向量上达到，故 $\|B\|^2\le\operatorname{Tr}(\Pi B^2)$。保留一次 $\operatorname{Tr}B^2$ 后对大时间的剩余幂取范数。普通零场大盒的配分至少是体压强 $p$ 的 $e^{Vp}$，由加倍周期即可。因此
$$
   \limsup_{V\to\infty}\frac1V\log\mathbb E_{\lambda_0}e^{-U}
       \le\frac1{L^3}\log\big[e^{-p L^3}
                                     \operatorname{Tr}(\Pi B^2)\big].
                                                                    \tag{5}
$$
体积取上述倍数即可，左侧也可用小块间的边界误差取一般整铺极限。

## 压缩立方体上的高斯行列式

在连续三维环面 $\mathbb T_T^3$ 上，令 $P_b$ 为每个边长 $b$ 的小块内取平均的正交投影，$G_T=(-\Delta)^\dagger$ 在常数上取零。定义有限秩算子和数
$$
          W=P_b G_T P_b,\qquad
          D_{T,b}=\det(I+W)^{-n/2}.
$$
在 $h\downarrow0,\ \omega l\to b$ 下，有
$$
    \limsup L^{n/2}\frac{\operatorname{Tr} B^2}{Z_L}
        \le C T^{-n}D_{T,b}.                                       \tag{6}
$$
常数不依赖 $b,K$。此处用全部偶宽的[立方体压强和低频](../doubling/even.md#铺砌改成整数等分)。

证明 (6)。记全盒均值为 $M$，方向为 $u=M/|M|$。按[立方体零场联合律](../doubling/lag.md#低频联合律)，$|M|\to m$，给定方向后，三维非零格频按连续坐标 $\omega i$ 读出的切向场趋于协方差 $G_T$ 的独立高斯场。具体地，若把 $u$ 旋转到固定的 $X$ 方向，平均剩余转动，那么有限组零和测试
$$
       \frac{\omega^{5/2}}{\sqrt A}\sum_i f(\omega i)\,s_i
$$
在这个标架中具有上述极限，纵向分量趋零。为从所引联合律得到此形式，先取非零 Fourier 模式。该文的 $L^{-5/2}$ 归一化乘 $T^{5/2}/\sqrt A$ 即为这里的归一化，波长用 $T$ 重标。定向场 $L^{-2-\delta}$ 下全盒方向趋于定向轴，故把标架从定向轴换为实际方向不影响有限模。方向平均再撤场后，随机转回固定方向的律等于零场给定该方向的等变条件律。对只在小块上取常数的零和测试，用[周期非零频高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)及格上 Fourier 逼近，因 $T$ 此时固定，余项的二阶矩至多为 $C_T$ 乘逼近误差的二范数平方。即使使用实际方向的转动也可先以上述向量的模放大来作逼近。

写 $u_z$ 为 $u$ 的平面外投影。小块的平方和精确分成两部分，
$$
            U=\frac{\omega^2 L^3}{2A}|M|^2 |u_z|^2
                          +\frac{\omega^2}{2A}
                                \sum_C l^3|\bar z_C-\bar z|^2.
$$
$u$ 球面均匀，$u_z$ 在 $n$ 维单位球内均匀，因为剩下的平面有两维。对于 $u_z=L^{-1/2}v$，固定 $v$，首项趋于 $T^2 m^2 |v|^2/(2A)$。第二项由上段的非零模极限趋于 $n$ 份高斯场小块投影的半平方和，负指数矩恰为 $D_{T,b}$。固定方向解读时可先把平面内投影转到 $X$，再用趋于恒等的转动将 $u$ 转到 $X$，不改变极限的平面外读数。$|M|<m/2$ 的概率至多 $C e^{-cL}$，见[零场模长](../doubling/aspect.md#几何与小场上端)。其余部分由 $e^{-cT^2|v|^2}$ 控制，对 $v$ 积分即得 (6)。

## 不丢掉行列式的时间投影

令 $d=(N-1)/2$。需要
$$
 \limsup L^d\frac{\operatorname{Tr}(\Pi B^2)}{Z_L}
              \le C D_{T,b}\sqrt{1+|\log D_{T,b}|}.                 \tag{7}
$$
这一步不能对全体角度只用一次 Cauchy 并舍去其中一个小块权。

记 $m_y$ 为切口高斯变量的层平均除以 $2\beta$。按 $F(y,y')^2/Z_L$ 的律，给定自旋时每枚高斯变量为相邻两层相应自旋之和乘 $\beta$，再加方差 $\beta$ 的独立噪声。由[层差高斯界](../doubling/aspect.md#几何与小场上端)，
$$
      \Pr(|m_y-M|>v)+\Pr(|m_y-m_{y'}|>v)\le C e^{-cLv^2}.
$$
第二个事件在全局内部旋转下不变。在 $|M|\ge m/2$ 时，先对方向积分，保留 (6) 证明里的首项，故
$$
 \begin{aligned}
   \int_{\{|m_y-m_{y'}|>v\}}\frac{B(y,y')^2}{Z_L}
                          \,d\gamma(y)d\gamma(y')
       &\le C L^{-n/2}e^{-cLv^2}+C e^{-cL},\\
   \int_{\{|(m_y)_{XY}|<m/4\}}\frac{B(y,y')^2}{Z_L}
                          \,d\gamma(y)d\gamma(y')
       &\le C e^{-cL}.
 \end{aligned}
$$
这里 $\gamma$ 是切口上的乘积参考测度。第二项因为 $|m_y-M|\le m/8$ 且 $|M|\ge m/2$ 时，小平面投影强迫 $|M_z|$ 离开零。

对 $\Pi$ 取平面旋转角 $\alpha\in[-\pi,\pi]$ 的平均。在 $|(m_y)_{XY}|\ge m/4$ 时，$m_y$ 与转后的像相距至少 $c|\alpha|$，故至少一个离 $m_{y'}$ 有 $c|\alpha|/2$。对这两个事件及小投影事件分别作 Cauchy，使用上式及变量代换，得
$$
  \int\frac{B(y,y')B(g_\alpha y,y')}{Z_L}\,d\gamma(y)d\gamma(y')
     \le C L^{-n/2} e^{-c'L\alpha^2}.
$$
另一界为 $\operatorname{Tr} B^2/Z_L$。固定 $T,b$ 后，(6) 使两界之小在充分大 $L$ 时至多
$C L^{-n/2}\min\{e^{-c'L\alpha^2},D_{T,b}\}$。对角度积分，按 $\sqrt{1+|\log D_{T,b}|}$ 切分放大后的角度，得 (7)。

## 小块的频率

由[立方体压强](../thermal/casimir.md#结论)及[全部偶宽](../doubling/even.md#铺砌改成整数等分)，$Z_L e^{-p L^3}\le C L^d$。代入 (5)、(7)，得到
$$
  \limsup_{h\downarrow0}\limsup_{V\to\infty}
         \frac{\log \mathbb E_{\lambda_0} e^{-U}}{V\omega^3}
       \le -\frac n{2 T^3}\operatorname{Tr}\log(I+W)
                 +\frac{C+\log(1+|\log D_{T,b}|)}{T^3}.
                                                                    \tag{8}
$$
记 $\mathcal B_b=[-\pi/b,\pi/b)^3$，取 $p\in\mathcal B_b$，$p_j=p+2\pi j/b$，$j\in\mathbb Z^3$。置
$$
    w_j(p)=b^{-3}|\widehat\chi_b(p_j)|^2,\qquad
       Q_b(p)=\sum_j\frac{w_j(p)}{|p_j|^2},\qquad
       Y_b(p)=\sum_j\frac{w_j(p)}{1+|p_j|^2}.
$$
常数格频的零分母项单独略去。按小块平移的 Fourier 基，$W$ 的特征值正是 $Q_b(p)$ 在步长 $2\pi/T$ 的格频上的读数。事实上每根归一化的小块平面波在频率 $p_j$ 的 Fourier 分量平方为 $w_j(p)$，其余为零，故 $\sum_j w_j(p)=1$。常数小块波是零特征值。由于 $Q_b(p)\le |p|^{-2}$，中心的对数奇性在 Riemann 和中可积，小球上的和可按二进环估计。当 $K\to\infty$ 时，(8) 的误差项趋零，主项变成
$$
                   -\frac n2\int_{\mathcal B_b}
                               \log(1+Q_b(p))\frac{d^3p}{(2\pi)^3}.
$$

现在 (3)、(4) 给出记录熵除以 $V\omega^3$ 的下极限至少为
$$
               \frac n2\int_{\mathcal B_b}
                      [\log(1+Q_b(p))-Y_b(p)]\frac{d^3p}{(2\pi)^3}.
$$
由 $x/(1+x)$ 的凹性，$Y_b\le Q_b/(1+Q_b)$，所以被积函数非负，且不超过
$Q_b-Y_b\le 1/[|p|^2(1+|p|^2)]$。最后送 $b\downarrow0$，有 $w_0(p)\to1$，积分趋于
$$
      \frac n2\int_{\mathbb R^3}
        \left[\log(1+|p|^{-2})-\frac1{1+|p|^2}\right]\frac{d^3p}{(2\pi)^3}
                 =\frac n{24\pi}.
$$
最后的积分值可将两个分子的一改为同一个参数 $s$，从 $0$ 到 $1$ 对 $s$ 积分导数 $s/(8\pi\sqrt s)$。结合[记录熵上界 (1)](budget.md#结论)，这证明了 (1) 首行在 $a=0$ 的等号。

## 整段条件场

由链式熵，(1) 次行在 $a=0$ 也成立。在 $[0,1]$ 上考虑正测度
$$
       d\eta_h(s)=\frac{h^2}{\omega^3}
                           s\,(p_h^\angle)''(s h)\,ds .
$$
其总量为上述归一化条件熵，趋于 $1/(24\pi)$。确实有限盒上由[条件熵分解 (4)](budget.md#两套场腿的独立角速度)成立，体极限后 $p_h^\angle$ 凸且一阶导数有界，分部积分得到同式，零处没有额外项。由[纵向下界 (8)](budget.md#低频测试)，任意固定 $s>0$ 处密度的下极限至少是 $\sqrt s/(16\pi)$。此下界积分恰好用尽总量，故密度在 $L^1$ 下趋于 $\sqrt s/(16\pi)$，用负部的支配收敛即可。乘以 $(1-a/s)_+$ 得 (1) 次行。实际全图的对应熵用[实际压强 (1)、(2)](../thermal/correction.md#结论)计算，扣去条件熵给 (1) 首行。最后乘 $\mathbf1_{\{s\ge a\}}/s$ 积分，得到 $(p_h^\angle)'(h)-(p_h^\angle)'(a h)$ 的首项，代入 $(p_h^\angle)'(h)=M(h)$ 即为 (2)。
