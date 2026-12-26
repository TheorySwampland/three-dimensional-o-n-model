# 真实得分在指定磁点的导数

**研究推导，待复核。** 沿用[真实白噪声得分](fisher.md)的 W、单位盒、矩阵系数 $\tau A$、可选正交投影、特殊共形参数 $v$ 及记号 $\mu_v=p_v\gamma$。记 $L=2+\tau$。对盒内任意磁点 $x$，
$$
     m_v(x)=E_v[\Phi_v(x)\mid Y],\qquad
     T(x)=\left.\partial_v m_v(x)\right|_{v=0}.
$$
根和所有信号一同变形，求导时固定报告值。点值表示体窗的条件预测极限，允许 $A$ 在该点附近消失。下面的界在真实报告律下进行，不把盒内的剂量视为小参数。

对每个 $0<\alpha<3/4-\Delta$ 及固定整数 $k\ge0$，
$$
 \boxed{\quad
   \|\nabla^k T(x)\|_{L^2(\mu_0;{\rm HS})}\le C L^C,\qquad
   \|\nabla^k(T(x)-T(y))\|_{L^2(\mu_0;{\rm HS})}
                    \le C L^C |x-y|^\alpha .
 \quad}                                                            \tag{1}
$$
$\nabla$ 是数据导数，全部指标同时求 Hilbert 范数。常数不付投影维数。没有预设共形或标准柱曲率。与[逐点磁预测的高矩](../concentration/pointwise.md)不同，(1) 对形变导数只取真实二次矩。

## 在小概率事件上比较两个参数

任选 $\alpha<\beta<\eta<3/4-\Delta$。令 $m_v$ 暂表一枚根或两枚根之差，前者取 $d=1$，后者取 $d=|x-y|\le1$，只须考虑正距离。$Q_v=p_v m_v$。在固定小实区间上，
$$
 \begin{aligned}
      \|m_v\|_{L^r(\mu_v)}&\le C(L+r)^C d^\eta,\qquad r\ge2,\\
      \|\partial_v^j Q_v\|_{L^1(\gamma)}&\le C_j L^{C_j},
                                    \qquad j=0,1,2,\ldots ,\\
      \|(\partial_v Q_v)/p_v\|_{L^4(\mu_v)}&\le \exp(C L^C).
 \end{aligned}                                                      \tag{2}
$$
第一行用[逐点高矩](../concentration/pointwise.md)。实变形按整个盒换元，噪声作半密度搬运，振幅上界仅放大固定倍。矩阵乘子及投影都可从一个稍大盒上的双色等强报告降级，根的位置和权重有统一的 Lipschitz 控制，故同一估计适用。

后两行可把[密度的高阶粗界](fisher.md#形变参数的高阶粗界)直接用于 $Q_v$。逐阶的磁核多留一根，核的严格阶乘由[实单根比较](../concentration/anchor.md#实磁矩的严格阶乘)给出。最小间距分层包括根到各自由腿的距离，坏层体积仍至多 $C^n(n+1)^2 2^{-3j'}$，其中 $j'$ 是距离层数。同步相对位移的复盘和 Taylor 截断将腿数从 $n$ 换成 $n+1$，故在纯噪声的二阶范数中，$l$ 阶参数导数至多为 $\exp(C L^C)(C(1+l))^{Cl}$。对任意固定高斯矩阶，用超收缩只须将振幅放大固定倍。逆密度有[任意固定负矩](../concentration/score.md#任意固定阶的界)，费用也至多 $\exp(C L^C)$，得末行。根核的混沌展开与实际点预测一致，先涂抹后按[一根缩点收敛](../isolation/dipole.md#点裂和全部报告方向)即可。

为得第二行，注意 $\|Q_v\|_{L^1(\gamma)}\le C L^C$。如同[从密度到 Fisher](fisher.md#从密度总质量到-fisher-信息)，在长度 $c l^{-B}$ 的实区间上截断至 $l-1$ 阶，取 $B$ 充分大及 $l\asymp L^{C'}$ 足够大，使余项范数小于一。实多项式 Markov 界给每个固定阶的第二行。这里尚未用 $d^\eta$。

取事件 $A$，$\mu_0(A)=a>0$。由真实 Fisher 的一致多项式界，$v\mapsto\sqrt{\mu_v(A)}$ 有 $C L^C$ 的 Lipschitz 上盖。直接对 $\mu_v(A)$ 求导用 Cauchy 即得，零值可先在根号内加一个小常数。故在 $|v|\le c\sqrt a$ 上，$\mu_v(A)\le C L^C a$。取 $r=2+\log(1/a)$，由 (2) 有
$$
         \int_A |Q_v|\,d\gamma
                     \le C L^C d^\eta a(1+\log(1/a))^C.            \tag{3}
$$
要保留空间的幂次，取整数 $l$ 使 $l(\eta-\beta)\ge\beta$，步长 $h=c_l\sqrt a\,d^{\eta-\beta}$。用 $0,h,\ldots,l h$ 上次数 $l$ 的插值估计一次导数。主项按 (3) 除以 $h$，余项在整张表的 $L^1(\gamma)$ 中由 (2) 至多 $C_l L^{C_l}h^l$。因此
$$
     \int_A |Q'_0/p_0|\,d\mu_0
               \le C L^C d^\beta\sqrt a(1+\log(1/a))^C .           \tag{4}
$$
这一小事件上的增益来自**各自真实律**下的根预测，仅用全表的二阶 Fisher 信息比较事件。

## 回到二次矩

令 $Z=Q'_0/p_0$。由 (4) 和 (2)，$|Z|$ 在 $\mu_0$ 下的递减重排满足
$$
      Z^*(t)\le
       \min\{C L^C d^\beta t^{-1/2}(1+\log(1/t))^C,\
                                      e^{C L^C} t^{-1/4}\}.
$$
在 $0<t<e^{-C' L^{C'}}d^8$ 用后者，余下用前者，平方积分即得
$$
        \|Z\|_2\le C L^C d^\beta (1+\log(1/d))^C
                    \le C_\alpha L^{C_\alpha}d^\alpha .
$$
另一项 $S m_0$，$S=p'_0/p_0$，有同样界。确实 $S$ 的真实二阶范数至多 $C L^C$，四阶至多 $e^{C L^C}$，故对充分大的 $r=C' L^{C'}$，其 $2r/(r-1)$ 阶范数至多 $C L^C$。将 $m_0$ 按 (2) 取 $2r$ 阶即可。这证明 (1) 的 $k=0$，可先对任一严格小于 $\beta$ 的指数取得。

## 同时对所有数据方向求导

在有限表上按[两份噪声](fisher.md#两份高斯噪声)取 $Y'$ 为强一倍精度的报告，$Y$ 为由其产生的当前报告。强表上的量加星号。令 $\mathcal P B=E[B(Y')\mid Y]$，条件律取 $v=0$。由于降级核与 $v$ 无关，
$$
    m_0=\mathcal P m_0^*,\qquad
    S=\mathcal P S^*,\qquad
    \dot m_0=\mathcal P(\dot m_0^*+S^*m_0^*)-S m_0.                \tag{5}
$$
这里先对 $Q_v$ 的有限维边缘求导即可。由同一两份噪声证明，任一 $B$ 满足
$$
        \|\nabla^k\mathcal P B\|_{\rm HS}
                  \le D_k(Y)(\mathcal P |B|^2)^{1/2},
              \qquad \|D_k\|_r\le C_k(L+r)^{C_k}\quad (r\ge2),
$$
只需 $B$ 有固定四阶矩。所用估计对分子的 $B$ 只作一次条件 Cauchy。取上节所用的 $r=C' L^{C'}$。对 $\dot m_0^*+S^*m_0^*$，已有二阶范数上盖 $C L^C d^{\alpha'}$，其中 $\alpha<\alpha'<\beta$，及 (2) 的四阶粗界。因此 $2r/(r-1)$ 阶范数至多 $C L^C d^\alpha$，增大 $C'$ 可保留所取指数。对 (5) 最后一项用乘积法则，两份 $D_j$ 及 $(\mathcal P|m_0^*|^2)^{1/2}$ 均可取 $6r$ 阶，$(\mathcal P|S^*|^2)^{1/2}$ 取 $2r/(r-1)$ 阶即可。由 Hölder 得 (1)。取递增投影，混沌展开及所有固定阶的数据导数先在纯噪声下收敛，逆密度用 Jensen，故同样得到全报告上的结论。

## 固定移动界面

在[有限柱的创新公式 (4)](innovation.md#有限柱的特殊共形得分)中，$G_s(u)$ 正是前缀实验中 $T(s,u)$ 的两分量。先取一枚自由根再积分即为得分的高斯方向导数，前缀投影则只保留前缀中的其它报告腿。由根核展开及 Fubini，所得系数与该公式中的版本对几乎所有 $(s,u)$ 一致。现在可以按前缀实验本身对每个指定位置定义它。对任意直径至多 $M\ge1$、精度一的有限柱，改成单位盒乘 $\tau=M^{3/2-\Delta}$，点磁腿带 $M^{-\Delta}$，生成元带 $M$。所以
$$
       \|G_s(u)\|_2+
       \frac{\|G_s(u)-G_s(u')\|_2}{|u-u'|^\alpha}
                         \le C M^C,\qquad u\ne u' .
$$
这里无需平均柱长或根在截面的位置。估计允许任意先前观测形状，但没有给出忽略远处报告的误差。
