# 镜面荷的和差矩阵与一荷能隙的局部响应

研究推导，待复核。以下把[固定无向重数下的温度响应](../../../ising-to-o-n/work/infrared/sharpness/cylinder.md)压到一个镜面。所用矩阵和[普通、带荷两份半图的首达割](../erosion/pairkernel.md)只差指标重排，但正性和降阶条件不同。目标是给出三维 XY 假设中间温带的一个算子限制。

## 边界 Fourier 表

取有限零场铁磁 XY 图，由两份镜像半图沿点割 $D$ 粘合而成，割内键每侧计一半。指定 $x$ 在左侧面外，$x^*$ 为其镜像。记左半图在割上固定角 $w=(e^{\mathrm i\theta_i})_{i\in D}$ 后的配分为 $Z(w)$，插入 $e^{\mathrm i\theta_x}$ 的未归一配分为 $U(w)$。假设 $x$ 与 $D$ 连通。记 $u,\Omega$ 为 $U,Z$ 在 Haar 概率下的 Fourier 系数表，各除以自身二范数。它们均非负，$\Omega(-m)=\Omega(m)$。取 $E_k=\{n\in\mathbb Z^D:\sum_i n_i=k\}$，则 $u$ 在 $E_1$，$\Omega$ 在 $E_0$。

在 $\ell^2(E_1)$ 上，定义
$$
  X_{sr}=\begin{cases}
    u((s+r)/2)\Omega((s-r)/2),&s\equiv r\bmod2,\\
    0,&\text{其它}.
  \end{cases}
$$
有 $X=X^*\succeq0,\ \|X\|_{\rm HS}=1$。事实上在 $U(\alpha+\gamma)Z(\alpha-\gamma)$ 中将面外两角也各写成和差，按无向总重数 $k_e$ 展开各因子
$$
       e^{2J_e\cos(\nabla_e\alpha)\cos(\nabla_e\gamma)}
        =\sum_{k\ge0}\frac{(2J_e)^k}{k!}
                     \cos^k(\nabla_e\alpha)\cos^k(\nabla_e\gamma).
$$
这里 $J_e$ 是半图所取强度。插入给 $e^{\mathrm i\alpha_x}e^{\mathrm i\gamma_x}$。故 $X$ 是非负实列的自外积之和。换元 $(s,r)\leftrightarrow(n,m)$ 直接给出范数。

记 $D_i$ 为对角元 $s_i$ 的乘法算子，$A_i=X^{1/2}D_i X^{1/2}$。则
$$
 \boxed{\qquad
    \sum_i A_i=X,\qquad
    \langle A_i,A_j\rangle_{\rm HS}
              =\sum_n n_i n_j u(n)^2-\sum_m m_i m_j\Omega(m)^2 .
       \qquad}                                                       \tag{1}
$$
对右式展开 $\operatorname{tr}(D_i X D_j X)$ 即得，交叉项因 $\Omega$ 偶消失。各态的 Fourier 系数快速下降，$\sum_s |s_i| X_{ss}<\infty$，可以由有限截断后按迹范数收敛来读 $A_i$。特别令
$$
             H_D=\sum_i\|A_i\|_{\rm HS}^2 ,
$$
则 $H_D\ge1/|D|$。

## 与温度导数的关系

取 $P=x-x^*$，以 $Q_e=J_e\partial_{J_e}\log G(P)$ 计每份物理键的响应。割内平行半键视为不同的键。若每点度数及边强均有固定上界，令 $E_D$ 是左半图中碰 $D$ 的键，则对任意 $K\ge1$
$$
           H_D\le C K\sum_{e\in E_D}Q_e+C |D| e^{-K}.                \tag{2}
$$
具体说，整图有源和无源的两份独立有向 Taylor 记录中，左半图插到 $D$ 的净数表恰有 $u^2,\Omega^2$ 的律，因另一半镜像、整图在割上要配平。这两个表是相应实际净流在 $E_D$ 上取带号关联矩阵。故 (1) 的右侧来自两种实际净流的二阶矩差。

记 $k_e$ 为两图在键 $e$ 的总箭头数，按[共同无向表](../erosion/phase.md#两列定向和共同记录)，给定全部总数后，方向和与方向差两列独立同律。记其中一列在键上各支箭的条件均值为 $j_{e,l}$。则
$$
      Q_e=\mathbb E\sum_l j_{e,l}^2,\qquad
      \mathbb E[n_e^2-m_e^2]=
                             \mathbb E\left(\sum_l j_{e,l}\right)^2
$$
这里 $n_e,m_e$ 为两份实际的键净流。全体二阶矩差是半正定的，因它是上述和列的二阶矩。于是由有界度数，只须估计各对角元。$k_e\le K$ 时用 Cauchy 得 $K Q_e$ 上界。$k_e>K$ 的费用至多 $C e^{-K}$，因为 $k_e$ 的二阶指数矩一致有界。事实上把这条键的强度乘 $e^2$ 即可，真空费用有界；有源时对两种有向箭头各用[任意背景荷上加一个偶极 (1)](../xy/coin.md#只在两个点不配对)，平均箭头数比无源至多多二。沿着单边改动积分即得指数矩上界。这里不损失 $G(P)$ 的倒数。

## 无限柱推论

取[通常的自由横截面](../../../ising-to-o-n/work/lee/spectrum.md#传递算子) $D=[-4R,4R]^2\cap\mathbb Z^2$，时间无限。用电荷一和零的首本征函数作 $u,\Omega$（取归一的非负 Fourier 系数）。由先固定 $R$，两端源趋远得到上述矩阵和 (1)、(2)。确实首本征函数由正规化的核长幂得到，收敛在 $L^2$ 且再作用一次算子后在任意固定 $C^k$ 中成立。局部流的均值及二阶矩亦由同一传递极限或上述指数矩得到。$E_D$ 的总 $Q_e$ 等于每层热响应 $-\partial_{\log\beta}E_R$，因为两条平行半键的导数各贡献一半。

若 $\beta_\chi<a<b<\beta_c$，对每个 $R\ge2$ 有
$$
         \boxed{\qquad
        \int_a^b H_D\,d\log\beta\le C_{a,b}\frac{\log^2 R}{R}.
              \qquad}                                               \tag{3}
$$
这是取 $K=10\log(2R)$ 并用[能隙的温区积分](../../../ising-to-o-n/work/infrared/sharpness/cylinder.md#温区积分)。尤其沿二进 $R$，几乎处处
$$
       R^{1-\delta} H_D\longrightarrow0\quad(\delta>0),\qquad
                    \|G_{DD}\|_{2\to2}H_D\longrightarrow0 .
$$
$G_{DD}$ 是真空柱中同层自旋点积核，最后一步用[严格幂](../xy/endpoint.md)和自由增边给 $\|G_{DD}\|\le C R^{2-p}$，$p>1$。本页还没有给出与 (3) 矛盾的下界。
