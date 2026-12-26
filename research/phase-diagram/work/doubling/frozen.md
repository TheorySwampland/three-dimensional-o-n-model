# 真立方盒上冻结符号的变温窗口

研究推导，待复核。取[冻结热响应](pivotal.md)的任意固定 $N\ge2$、给定有序点 $\beta$ 及二次幂周期立方盒。始终先在 $\beta$ 抽取真实普通零场自旋 $s$，以 $\mu$ 记此律。对内部单位轴 $Y$，写 $a_i(Y)=|Y\cdot s_i|$。只在这张振幅表上，将条件符号 Ising 的耦合换为 $\gamma a_i a_j$，重新抽符号及 FK 表。令 $p_\gamma(a)$ 为开边图无奇时间绕数闭路的概率，
$$
                 R(\gamma)=\mu\, p_\gamma(a(Y)).
$$
由于原律旋转不变，$R$ 不依赖 $Y$。以下 $\gamma,\beta$ 在固定的正紧逆温区间内。$\gamma$ 变化时不改变原始自旋律。

## 结论

有 $R(\beta)\asymp L^{-1/2}$，并且对任意给定 $j>0$，
$$
  \boxed{\begin{aligned}
      R(\gamma)&\le C_j L^{-1/2}
                      (1+\sqrt L(\gamma-\beta))^{-j}
                                               &&(\gamma\ge\beta),\\
      R(\gamma)&\ge R(\beta)+c(\beta-\gamma)
                                               &&(\gamma\le\beta).
  \end{aligned}}                                                       \tag{1}
$$
特别地，若 $\gamma-\beta$ 有固定正下界，还可将首行右端换为 $C e^{-c' L}$。因此在边长的负二分之一次幂以外，冻结符号的同一事件能分开两个方向的变化。首行是独立重抽条件图的概率，包括全部振幅环境的平均。这个有限盒检验与[横向纯态中的临界温度](../../../ising-to-o-n/work/phase-diagram/trim.md)及[冻结场幂](../thermal/frozen.md)使用不同的观测。

## 有限图上的方向比较

给定一个正的自旋测试 $W$，假设每次只改变一个自旋时，其值的最大最小比至多为固定 $D$。对
$$
                     R_W(\gamma,Y)=\mu[W p_\gamma(a(Y))]
$$
有 $C=C(D,\beta,\text{逆温区间})$，使沿任意单位速度的转动 $Y(\theta)$，
$$
        |\partial_\theta R_W(\gamma,Y(\theta))|
                  \le C(-\gamma\partial_\gamma R_W)(\gamma,Y(\theta)).
                                                                    \tag{2}
$$
常数与盒长无关。确实单个 $a_i$ 的角导数模至多一，$p_i=\partial_{a_i}p_\gamma\le0$。在 $W\mu$ 下给定其余振幅，每点振幅的条件密度相对原先验在两个固定正数之间，按归一化后的律读取。故[单点的 Ising 两副本式 (6)](pivotal.md#固定表的导数)给
$$
           \mu[W(-p_i)]\le C'\mu[W(-a_i p_i)] .
$$
该证明中的正系数展开只用于 $\gamma$，单点条件密度界只用于 $\beta$ 与 $W$，允许两者不同。对所有点求和及 $\sum_i a_i p_i=2\gamma\partial_\gamma p_\gamma$ 即得 (2)。所以当两轴间夹角至多 $|\log(\gamma/\beta)|/C$ 时，
$$
       R_W(\gamma,Y)\le R_W(\beta,Y')\quad(\gamma\ge\beta),
        \qquad
       R_W(\gamma,Y)\ge R_W(\beta,Y')\quad(\gamma\le\beta).            \tag{3}
$$
直接沿两轴间的最短转动同时线性改变 $\log\gamma$ 可证。这里 $W$ 在整个比较中不变，允许先根据两轴及所取温差选定它。无限纯态的[角度与振幅的共同输运](../../../ising-to-o-n/work/phase-diagram/rotation.md)也有同类速度界，本式直接用于任意所示权重的有限周期。

## 加强符号相互作用

令 $\delta=c_0\log(\gamma/\beta)$。在由正交基 $Y,X_1,\ldots,X_{N-1}$ 生成的如下有限个轴中选取标签 $b$，
$$
                     Y,\qquad Y\cos\delta\ \pm X_i\sin\delta .
$$
以 $u_b$ 记各根轴。写 $M=V^{-1}\sum_i s_i$，$V=L^3$，取正的单位分解
$$
                  W_b=\frac{e^{V (M\cdot u_b)^2}}
                                  {\sum_{b'} e^{V(M\cdot u_{b'})^2}} .
$$
每个 $W_b$ 的逐点比至多 $e^8$，与 $\delta$ 无关。先取 $c_0$ 使 $\delta\le1/4$ 且 (3) 对这些权重均适用。于是
$$
                  R(\gamma)
                 \le \sum_b \mu[W_b p_\beta(a(u_b))]
                 = R(\beta)\sum_b\widehat\mu_b W_b,                  \tag{4}
$$
其中 $\widehat\mu_b$ 是[普通符号重抽律](pivotal.md)在 $u_b$ 轴上的版本。

对任意 $M$，最大投影模至少为 $c_N\delta |M|$，由两种相反号之差及原来的 $Y$ 轴得到。故当 $|M|\ge m/2$ 时，
$$
           W_b\le \mathbf1_{\{|M\cdot u_b|\ge c_N'\delta m\}}
                                       +e^{-cV\delta^2 m^2}.
$$
$\widehat\mu_b$ 下 $|M|<m/2$ 的概率至多 $Ce^{-cL}$，因为原律有[整盒集中 (2)](../thermal/round.md#固定精度的零场集中)且换律至多付 $C\sqrt L$。投影项用[任意固定阶矩 (1)](pivotal.md#结论)，就得 (1) 首行。

若 $\delta$ 有固定正下界，投影尾也指数小。说明固定精度下补方向所需的估计。普通周期中，每个时间厚 $L/4$ 的薄层均值与全图均值之差有固定精度 $Ce^{-cL}$ 的尾，由周期非零频高斯支配得到。因此每个薄层均值的模长偏离 $m$ 的概率也有此界。在反号接缝中，[不变量的半柱比较 (4)](pivotal.md#不动方向的整盒模长)将其与相邻薄层均值之差的尾同时保留到指数阶。故 $|\Pi_{u_b^\perp}M|^2$ 在 $\widehat\mu_b$ 下偏离 $m^2$ 也有此界。再用普通全盒平方模长的相同估计即得投影的指数尾。

## 减弱符号相互作用

固定 $X\perp Y$，令 $\bar X=X\cdot M,\ \bar Y=Y\cdot M$。将[整体转动式 (7)](pivotal.md#固定表的导数)用在 $p_\gamma$，不先除以 $R(\gamma)$，有
$$
       C(-\gamma\partial_\gamma R(\gamma))
            \ge \sqrt L\,\mu[p_\gamma\bar X^2
                                   \operatorname{sech}^2(\sqrt L\,\bar Y)]
                                   - R(\gamma).
$$
第一项在 $\gamma\le\beta$ 时可用 $p_\beta$ 代替作下界，因为固定表上加大符号耦合使事件概率不增。由该文 (1)、(5) 及 $R(\beta)\asymp L^{-1/2}$，代替后的第一项一致离零。因此在 $R(\gamma)$ 小于某一固定正数时，$-\partial_\gamma R(\gamma)\ge c>0$。从 $\beta$ 向左积分至首次达到该正数，此后用单调性及逆温区间有界，得 (1) 次行。

上述大于 $\beta$ 的指数界并不能在 $\gamma$ 处改抽真实振幅。譬如在任何固定的更大有序逆温度重新抽取振幅，同一事件又有 $L^{-1/2}$ 阶概率。
