# 只留一条有号的窄窗积分

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$。把[窄能窗的负部积分](poisson.md)换成一次有号比较。所取能量窗的相对宽度固定，横向积分权固定，比较后直接使用真实磁场的二点 Fourier 密度。无需任何二点幂律、低能尾、全列唯一性 W 或模对数期望的前提。**尚未从原格角势取得下述一侧比较。**

## 有号试验

取[整段平静集](past.md#整段取等与纯不动场)的任意一份场 $P$。在真实磁空间中记 $E_-$ 为开过去锥 $t+|y|<0$ 的自伴磁词真空向量的实闭包，$A_-$ 为其中第一分量过去时间轴的实一次空间。$p_L$ 是到实闭空间 $L$ 的实正交投影。取 $0<\theta<1/4$，置 $a=\cos\theta,b=\sin\theta$，
$$
   x_r=\big((H-ar)^2+b^2 r^2\big)^{-1}\phi^1(0)\Omega,
   \qquad
   q_L(x)=\|x\|^2-\|p_Lx\|^2-\|p_L(ix)\|^2 .
$$
定义
$$
    Q_L(P,\theta)=\frac{16 b^3}{\theta}
                 \int_0^\infty \frac{r^4}{(1+r^2)^2}q_L(x_r)dr .
$$
每个正角时有绝对收敛，见下节。只需以下比较，
$$
          \boxed{\qquad
             \limsup_{\theta\downarrow0} Q_{E_-}(P,\theta)\ge0
                       \qquad(P\in E_\infty).
                 \qquad}                                           \tag{1}
$$
角度列可依场而选。由于 $16 b^3/\theta\sim16\theta^2$，前因子也可直接取 $\theta^2$。这里 $\theta$ 只指定能量窗，与角势中随格距选择的几何开角无关。

令 $c_0$ 为单分量接触质量，$\mu$ 为[质量谱](axis.md#只读时间轴的试验)。置
$$
      M_P(s)=c_0+\int_{[0,\infty)}
                           \frac{d\mu(\lambda)}{\lambda+e^{-2s}},
                  \qquad L_P(s)=\log M_P(s).
$$
$M_P(s)$ 正是单分量欧氏二点在动量模长 $e^{-s}$ 处的 Fourier 密度，按 Yukawa 核的标准归一。记
$$
       \mathcal L F(s)=\int_{\mathbb R}
       [F(s+v)-F(s)-vF'(s)]\frac{\cosh v}{\sinh^2v}\,dv .
$$
对**每一份磁场聚点**，无需 (1)，有
$$
   \boxed{\qquad
      \limsup_{\theta\downarrow0}Q_{E_-}(P,\theta)
       \le\limsup_{\theta\downarrow0}Q_{A_-}(P,\theta)
       \le\frac{M_P(0)}\pi\mathcal L L_P(0).
   \qquad}                                                          \tag{2}
$$
除纯白噪声或无接触且分离二点为纯幂外，末个不等式严格。于是 (1) 给[两次排除下降](order.md#选择定理)的连续严格单调量，并在取等时由同一读数给出全部分离磁矩共形。加该文的角势、端点及局部访问条件即得 W 及全场共形。

## 先对平方范数归一

写 $M=M_P(0)$，$h(r)=8\pi r/(1+r^2)^2$，$m(E)=\mu([0,E^2])/(4\pi)$。由非负积分换序，
$$
 \begin{aligned}
     M&=c_0+\int_0^\infty h(r)m(r)dr,\\
     N(t)&=c_0t^2+\int_0^\infty h(r)m(r|t|)dr
                       =t^2 M_P(-\log|t|)\qquad(t\ne0).
 \end{aligned}                                                       \tag{3}
$$
因此 $N(t)\le M\max(1,t^2)$。所用的两份实轴概率核为
$$
     P_\theta(t)=\frac{b}{\pi((t-a)^2+b^2)},\qquad
     T_\theta(t)=\frac{2b^3}{\pi((t-a)^2+b^2)^2}.
$$
第二份以 $a$ 为均值，方差 $b^2$，故二阶矩恰为一。第一份按 $v=\log|t|$ 推前为偶概率
$$
       d\kappa_\theta(v)=\frac b{2\pi}
            \left(\frac1{\cosh v-a}+\frac1{\cosh v+a}\right)dv .
$$
用轴正频率 $E=rt$ 换元，得
$$
 \begin{aligned}
     &\int_0^\infty h(r)\frac{2(br)^3}\pi\|x_r\|^2dr\ +\ c_0\\
     &\qquad=\int_{\mathbb R} T_\theta(t)N(t)dt+O(Mb^3)
                  =M+O(M\theta^2).
 \end{aligned}                                                       \tag{4}
$$
第一处误差只来自 $t<0$，$\int_{t<0}(1+t^2)T_\theta(t)dt=O(b^3)$。第二处在 $t=1$ 展至一次项。由 (3) 的谱式，$N$ 在 $[1/2,3/2]$ 上前两次导数受 $CM$ 控制，外侧仍由增长界给全局二阶余项 $CM(t-1)^2$。这部分积分及一次项的积分均为 $O(M\theta^2)$。又 $|q_L(x_r)|\le\|x_r\|^2$，故 $Q_L$ 良定义。

若 $m=0$，即纯白噪声，(2) 两边为零。若 $m\ne0$ 而 $\int_0^1[\log m]_- =\infty$，则由[单边谱的对数可积性](outer.md#只看两份实投影和窗的范数)，$A_-$ 在整个轴一次空间实稠密，从而 $q_{A_-}(x_r)=-\|x_r\|^2$。此时由 (4) 得 $Q_{A_-}\to-\infty$，已满足严格式。下文取其余情形。

## 留数公式的全尺度误差

由[轴谱外因子](outer.md#只用二点作因果分解)，$|w(E)|^2=\pi m(|E|)$，且在下半平面中 $\log |w|^2$ 是其边界的 Poisson 延拓。令
$$
         f_r(t)=\frac1{2\pi}\int_0^\infty
               \frac{e^{-itE}w(E)}{(E-ar)^2+b^2r^2}dE .
$$
由[正时间截断](poisson.md#用正时间尾取得一个-poisson-差)，
$$
        q_{A_-}(x_r)=4\|\mathbf1_{t>0}f_r\|^2-\|x_r\|^2 .
$$
在 $f_r$ 中把积分扩到全频轴，正时间上的值即为
$$
        f_r^*(t)=\frac{w(r(a-ib))}{2br}\exp(-iar t-br t).
$$
星在这里表示补频，未取复共轭。故
$$
    \frac{2(br)^3}\pi\,4\|\mathbf1_{t>0}f_r^*\|^2
       =\frac{|w(r(a-ib))|^2}{\pi}
       =\exp\int\log m(re^v)d\kappa_\theta(v).                      \tag{5}
$$

这个补频可在所有 $r$ 上同时用。事实上 $\|f_r-f_r^*\|^2$ 在正时间上至多为补入的负频率平方范数，按 $h(r)\,2(br)^3/\pi$ 积分至多为常数乘
$$
          \int_{t<0}T_\theta(t)
                   \int_0^\infty h(r)m(r|t|)dr\,dt=O(Mb^3).
$$
原 $f_r$ 的同一积分由 (4) 和 Plancherel 至多 $CM$，因此恢复原来的平方范数只付 $O(Mb^{3/2})=o(\theta)$。这样得到
$$
   \theta Q_{A_-}(P,\theta)=
       c_0+\int_0^\infty h(r)\exp\int\log m(re^v)d\kappa_\theta(v)\,dr
                              - M+o(\theta).                         \tag{6}
$$
这里没有要求 $m$ 连续，亦未假定它的增长在所有紧化尺度上有同一个严格幂界。

## 先混合能量再取几何均值

在 $(0,\infty)$ 补一个单点 $*$，用 Lebesgue 测度加该点单位质量为参考，记为 $d\tau$。若 $c_0=0$ 略去该点。定义
$$
       a_v(r)=h(r)m(re^v),\qquad a_v(*)=c_0e^{2v},
       \qquad p_v=\frac{a_v}{N(e^v)}.
$$
$p_v$ 是概率密度，$v\mapsto p_v$ 按 $L^1(d\tau)$ 连续。确实在 $v$ 的每个紧段上可用较大倍率的 $m$ 作可积上盖，且单调函数只有至多可数个跳点。按 $\kappa_\theta$ 取几何均值时，单点的值恰为 $c_0$，因为 $v$ 的均值为零。因此 (6) 的前两项之和恰为
$$
    \exp\left(\int L_P(-v)d\kappa_\theta(v)\right)
                 \int \exp\left(\int\log p_v\,d\kappa_\theta(v)\right)d\tau .
                                                                    \tag{7}
$$
归一化时 $\log N(e^v)=2v+L_P(-v)$，一次项又消失。各对数积分存在，因为 $L_P$ 为二 Lipschitz，$\log m$ 对每个固定尺度的 Poisson 核绝对可积。未要求 $N(e^v)$ 自身对 $\kappa_\theta$ 可积。

在第二因子中对 $\sqrt{p_v}$ 用几何均值不超过算术均值，有
$$
 \begin{aligned}
       \int \exp\left(\int\log p_v\,d\kappa_\theta(v)\right)d\tau
       &\le \left\|\int\sqrt{p_v}\,d\kappa_\theta(v)\right\|_2^2\\
       &=1-\frac12\iint\|\sqrt{p_v}-\sqrt{p_u}\|_2^2
                            d\kappa_\theta(v)d\kappa_\theta(u).
 \end{aligned}                                                       \tag{8}
$$
若 $p_v$ 不恒定，取一处 $v_0\ne0$ 与零处不同。由连续性，两个小邻域中的平方根距离有统一正下界。零附近概率趋于一，另一处至少为 $c\theta$。故 (8) 至多 $1-c'\theta$。若 $p_v$ 恒定，$m(re^v)$ 必为 $m(r)$ 的正倍数，先对任一固定 $v$ 在几乎处处 $r$ 得到，再以右连续传至所有 $r>0$。乘法方程和单调性迫使 $m(r)=C r^p$。由 (3)，$0\le p<2$。若 $c_0>0$，单点又强制 $p=2$，矛盾。因此只有无接触纯幂二点会在这里取等。

由谱式 $0\le L_P'\le2$，且 $|L_P''|$ 有绝对上界，直接用 $e^{-2s}/(\lambda+e^{-2s})\in[0,1]$ 即得。于是
$$
     \int L_P(-v)d\kappa_\theta(v)
                     =L_P(0)+\frac\theta\pi\mathcal L L_P(0)+o(\theta).
$$
只须对称地减去一次项，近零用二阶余项，远处用指数尾。代入 (7)、(8)、(6) 即得 (2) 和严格性。

## 伸缩轨道与同一试验的取等

令 $K(v)=\log\coth(|v|/2)$，置
$$
              D(P)=\frac{\int K(v)L_P'(v)dv}{\int K(v)dv}.
$$
由[质量谱的单点紧化](axis.md#把接触质量放回同一个读数)，$(1+\lambda)^{-1}d\mu+c_0\delta_\infty$ 对场律连续。$M_P$ 及其一阶导数所用的核乘 $1+\lambda$ 后，在无穷远的值分别为一和零，故 $D$ 在全部聚点上连续。由真实磁场换元，$L_{S_sP}(v)$ 等于 $L_P(s+v)$ 加一个与 $v$ 无关的常数。用[正核分部积分](half.md#恢复接触项和严格性)，
$$
               \frac{d}{ds} D(S_sP)=
                             \frac{\mathcal L L_P(s)}{\int K(v)dv}.
$$
(1)、(2) 给该导数在平静集上非负，除纯白或无接触纯幂二点外严格为正。

在无接触纯幂二点时，$q_{A_-}(x_r)=0$，因为谱函数实值，见[两次实投影和](half.md#同一上界给高阶取等)。于是 $q_{E_-}(x_r)$ 对每个 $r$ 非正，(1) 的同一有号积分已经给
$$
      b^2\int_1^2 [q_{E_-}(x_r)]_-dr\to0
$$
沿某列角度成立。可以直接用[正时间尾恢复相位](poisson.md#同一窄窗恢复全部相位)的配对。具体地，在 $1\le r\le2$ 上，$2br f_r$ 的正时间部分同 $w(r(a-ib))e^{-iar t-br t}$ 的 $L^2(dt)$ 误差为 $O_P(b)$。对固定正时间 $u\in L^2$，与后者配对后仍在 $L^2(1,2;dr)$ 中趋于 $w(r)\widehat u(-r)$。为核对因 $r$ 改变的衰减，积分算子的范数一致有界。用 Plancherel 把 $e^{-brt}u(t)$ 在全时间上写为 $e^{-br|t|}u(t)$，对应于 $\widehat u$ 在 $-ar$ 处与宽度 $br$ 的 Poisson 核卷积。$b\le br\le2b$ 时核至多为宽度 $b$ 的两倍，且 $a$ 离零，故由 Young 不等式得到。先对光滑紧支 $u$ 取极限，再用稠密性即可。因此该页的半轴唯一性仍适用，得到[过去锥的轴上压缩](outer.md#一枚窗已经决定全部轴向投影)，从而全词共形。$p=0$ 时也可直接用[调和性](../axis/lower.md)。

这给出[选择定理 (1)](order.md#选择定理)。和[每次只添一份单项词](poisson.md#每次只添一份单项词)一样，(1) 也可改为逐个 $A_-+\mathbb R P\Omega$ 上的有号试验，允许各词不同角度列。证明时二点用其任一份上界，高阶部分只配对该份词。

## 有限的格点读数

先取 $r$ 在任意紧正区间内，固定 $\theta$，用[正热柱和有限 Gram 表](poisson.md#只读原格的有限-gram-表)，把频率中心和宽度分别换成 $ar,br$。先在每个固定的有限表上送格距趋零，再精化实投影的表。对有号积分，两个投影各按递增上确界处理，(4) 使固定角度下可将区间穷竭至整个正半轴。最后才送角度趋零。不要求测无穷热尾的原格密度，也没有把这一余量上界从[平面试验](kernel.md)直接读出。
