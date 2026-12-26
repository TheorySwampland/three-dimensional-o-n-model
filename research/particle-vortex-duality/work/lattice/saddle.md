# 四个独立方圈的小片与两段振幅的积分

**研究推导，待复核。** 本页给[物理质量改变](physical.md)的局部机制。所用标量仍只有一份，四次系数在小片内外相同。通过有限个点的二次势选择，在尺度 $a$ 上把一次 $a^2\tau$ 的统一平移变为一个非零的连续响应。先独立于大格模型计算，下一页再控制许多小片的联合积分。

## 九点图和参数

在三维格的一个平面内取 $3\times3$ 个顶点及全部近邻链，共 $N=9$ 点、十二链、四个基本方格。记图为 $C$。每个小方格给单位磁通 $y_j\in\mathbb R/\mathbb Z$，实际扭转 $2\pi y_j$。由生成树可在线性规范中选链角 $b(y)$，令
$$
     \langle\varphi,L(y)\varphi\rangle
         =\frac12\sum_{ij\in C}|\varphi_i-e^{i b_{ij}(y)}\varphi_j|^2.
$$
链只数一次。$b$ 的改变若不改变四个方格扭转，仅为规范变换。令 $a\downarrow0$ 为细步长，$c\downarrow0$ 为 Maxwell 参数，先只要求
$$
   h=\sqrt c/a\to\infty,\qquad
   B=2\log h+\tfrac12\log(2\log h),\qquad
   \lambda=N B a^4,\qquad m=(-2B+\tau)a^2 .                          \tag{1}
$$
$\tau$ 限于固定实紧集。设
$$
    W_{a,\tau}(y)=\int_{\mathbb C^N}
       \exp\left(-\langle\varphi,L(y)\varphi\rangle
                -m\|\varphi\|^2-\lambda\sum_i|\varphi_i|^4\right)d\varphi.
                                                                    \tag{2}
$$
$d\varphi$ 为实部和虚部的 Lebesgue 测度。$W$ 实偶、周期一、严格正且 Fourier 系数非负。最后一点可先在固定半径下如[孤立方圈](plaquette.md#单个四边形)展开跳跃积分，每个保留下的闭整数流由四个小方格的整数线性组合唯一给出，各权非负。

$L(0)$ 有唯一复常数零模，归一化为 $N^{-1/2}\mathbf1$。记其余特征值乘积为 $\det' L(0)$。$L(y)$ 在原点附近的最低特征值为
$$
       \ell(y)=y^\mathsf T K y+O(|y|^4),\qquad K\succ0 .              \tag{3}
$$
确实，简单本征值和归一化本征向量在原点附近可取实解析参数化，复共轭排除奇次项。将常数模按一阶扰动代入二次型，模长的一阶变化在最小值中可取零，留下
$$
      y^\mathsf T K y
            =\frac{1}{2N}\min_{f\in\mathbb R^N}
                     \|b(y)+D f\|^2 .
$$
四个独立扭转都为零才允许此最小值为零。离开整数点后 $L(y)$ 正定，因为零能量要求所有链逐条平行传输，沿每个小圈的扭转均须为整数。

## 高斯平均后的两项

对任意固定正定紧集中的 $4\times4$ 实协方差 $\Gamma$，令 $Z\sim\mathcal N(x,\Gamma)$，$x\in\mathbb R^4$。定义
$$
\begin{aligned}
     H_\Gamma(x)&=\exp(-x^\mathsf T\Gamma^{-1}x/2),\qquad
     D_\Gamma=\frac{1}{4\sqrt{\det(\Gamma K)}},\\
     L_\Gamma(x)&=E\left[(Z^\mathsf T K Z)^{-1}\right],\qquad
     \Psi_{\tau,\Gamma}(x)=L_\Gamma(x)+\sqrt\pi D_\Gamma e^{-\tau}H_\Gamma(x).
\end{aligned}
$$
$L_\Gamma$ 的积分在零点可积，四维在这里很重要。对 $x$ 在任意固定紧集，有
$$
   \boxed{\quad
   \frac{c\,\det' L(0)}{\pi^N} E W_{a,\tau}(\sqrt c Z)
           =\Psi_{\tau,\Gamma}(x)
                   +O(\sqrt c+B^{-1/2}) .\quad}                     \tag{4}
$$
相应的归一比例极限为
$$
               \rho_{\tau,\Gamma}(x)=
                 \Psi_{\tau,\Gamma}(x)/\Psi_{\tau,\Gamma}(0).
                                                                    \tag{5}
$$
只要 $x\ne0$，
$$
    0<H_\Gamma(x)<\rho_{\tau,\Gamma}(x)<1,\qquad
                 \partial_\tau\rho_{\tau,\Gamma}(x)>0 .             \tag{6}
$$
确实，平移高斯密度后对称化得
$$
 L_\Gamma(x)= H_\Gamma(x)
     E_{Z\sim\mathcal N(0,\Gamma)}
       \frac{\cosh(x^\mathsf T\Gamma^{-1} Z)}{Z^\mathsf T K Z}
                     > H_\Gamma(x)L_\Gamma(0) .
$$
而用 $1/v=\int_0^\infty e^{-u v}du$，每个被积高斯平移到非零均值时严格减小，所以 $L_\Gamma(x)<L_\Gamma(0)$。微分 (5) 即得 (6)。

## 先积掉其余八个复方向

以下证明 (4)。写 $s$ 为常数模延拓的复坐标模长平方。低阶计算归结为
$$
  I=\int_0^\infty
       e^{(2B-\tau)u/h^2-B u^2/h^4} F_\Gamma(u,x)\,du,
           \qquad F_\Gamma(u,x)=E e^{-u Z^\mathsf T K Z}.           \tag{7}
$$
这里 $u=cs$。先给出误差控制，下一节计算这个一维积分。

对固定充分小的 $|y|$，按 $L(y)$ 的归一最低模 $\psi(y)$ 写 $\varphi=\alpha\psi(y)+w$，$w\perp\psi(y)$，$s=|\alpha|^2$。有
$$
     0\le N\sum_i |\varphi_i|^4-s^2
         \le C(s^2|y|^2+s\|w\|^2+\|w\|^4).
                                                                    \tag{8}
$$
左式由 Cauchy–Schwarz。右式用
$N\sum_i|\varphi_i|^4-\|\varphi\|^4
 =N\sum_i(|\varphi_i|^2-\|\varphi\|^2/N)^2$
及 $\psi(y)-N^{-1/2}\mathbf1=O(|y|)$。$L(y)$ 在正交补上的谱有一致正下界，因 $B a^2\to0$，加 $mI$ 后也一样。故补空间的高斯积分为
$$
     \frac{\pi^{N-1}}{\det' L(0)}\big(1+O(|y|+B a^2)\big)
$$
且所有固定阶的 $w$ 矩均有界。用 $1-e^{-u}\le u$ 对 (8) 的余项估计，留下 $\exp(-B a^4 s^2)$。改用 (3) 的二次项时，指数差绝对值至多 $C s|y|^4 e^{-b s |y|^2}$，$b>0$。在 $y=\sqrt c Z$ 上，
$$
         E|y|^j e^{-b s |y|^2}
             \le C_j c^{j/2}(1+c s)^{-2-j/2} .
$$
因此在 $s\le4a^{-2}$ 的部分，相对于 $e^{(2B-\tau)a^2s-Ba^4s^2}(1+cs)^{-2}$ 的逐项加法误差至多
$$
 C\left(\sqrt c+B a^2+
             B a^4\big(s^2 c/(1+cs)+s+1\big)
                       +s c^2/(1+cs)^2\right)
                   \le C'(\sqrt c+B a^2).
$$
$s>4a^{-2}$ 时，直接由 (8) 下界及 $s$ 的负二次项控制。乘上总体系数 $c$ 的尾积分至多
$$
   C h^2\int_4^\infty e^{-B v^2/3}(1+h^2 v)^{-2}\,dv .
$$
相位积分为 $d^2\alpha=\pi\,ds$（先积掉相角）。下面的 (7) 估计对把 $F_\Gamma$ 替换成 $(1+u)^{-2}$ 也给 $O(1)$ 上界，所以上述加法误差在 (4) 内仍为 $O(\sqrt c+B a^2)$。

**避开其它整数像。** 在基本域离整数点有固定距离时，$L(y)$ 的正下界直接给 $W_{a,\tau}(y)\le C$，高斯取到该处的概率指数小。在整数点的小邻域，不能用随 $a$ 发散的 $W_{a,\tau}(0)$ 直接估计其余平移像。改用周期化高斯密度。对 $y$ 在原点充分小的固定邻域，所有非零平移像之和至多
$$
            C e^{-b'/c} c^{-2}e^{-b'|y|^2/c}
$$
由紧 $x$、紧协方差和格点求和得到。对后一高斯仍按上面的正交分解及 (8) 下界积分，乘 $c$ 后只需付 $O(e^{-b'/c})$。把主像中的二次近似积分扩到整个 $\mathbb R^4$，同样用一个方差稍大的高斯控制截断尾部。这就将 (4) 化为 (7)。

## 一维积分的两段

直接高斯积分给
$$
   0<F_\Gamma(u,x)\le C(1+u)^{-2},\qquad
   F_\Gamma(u,x)=D_\Gamma H_\Gamma(x)\,u^{-2}(1+O(1/u))
                  \quad(u\ge1).
$$
例如后一式将积分变量变为 $\sqrt u Z$，原点的高斯密度乘 $\pi^2/\sqrt{\det K}$ 即为首系数，奇项积分为零。

在 $0\le u\le h^2/B^2$，额外的指数为 $1+O(1/B)$。补齐 $u$ 的上尾再用 Tonelli，得到 $L_\Gamma(x)+O(B^{-1}+B^2/h^2)$。这是模长 $s^{1/2}$ 在 $c^{-1/2}$ 量级附近的一项。

余下部分令 $v=u/h^2$。代入 $F_\Gamma$ 的大参数式，得到
$$
   D_\Gamma H_\Gamma(x)\,
     \frac{e^B}{h^2}\left(1+O(B^2/h^2)\right)
       \int_{1/B^2}^\infty v^{-2} e^{-B(v-1)^2-\tau v}\,dv .
$$
在 $|v-1|\le1/2$ 中用有界的一阶导数估计缓变因子，得到 $e^{-\tau}\sqrt{\pi/B}(1+O(B^{-1/2}))$。外面左段至多 $C B^2 e^{-B/4}$，右段也指数小。按 (1)，$e^B/(h^2\sqrt B)=1+O((\log B)/B)$。故此部分为 $\sqrt\pi D_\Gamma e^{-\tau}H_\Gamma(x)+O(B^{-1/2})$。它来自 $s\sim a^{-2}$，正是一次 $a^2\tau$ 的变化能给有限因子的原因。相加即证 (4)。所有估计在给定紧参数集上一致。

## 与原格质量的关系

小片中顶点 $i$ 在片内的度数记 $d_i$。原格上六条跳跃都保留 $-(r_i^2+r_j^2)/2$，通往片外的 $r_i r_j\cos b$ 在局部近似中被消去。因此要精确得到 (2)，原顶点的二次系数取
$$
                  d_i/2-3-2B a^2 + a^2\tau .
$$
$\tau$ 只以同一个 $a^2\tau$ 增量出现，标准动能和单位电荷均不变。固定 $\tau$ 的大小可直接按物理质量平方系数读出。若将质量项写成 $\delta m\,r_i^2/2$，对应的 $\delta m$ 增量为 $2 a^2\tau$。这仍是裸参数的单位换算，未标识原 GG 的重整化质量。

## 单片高斯预卷积的解析界

对实正定紧集内的 $\Gamma$（包括[分离后的小片协方差](patch.md#布置和协方差) $\Gamma_i'$），置
$$
    U_{a,\tau,\Gamma}(x)=\frac{c\,\det' L(0)}{\pi^N}
             \int_{\mathbb R^4} W_{a,\tau}(\sqrt c y)
                                         p_\Gamma(y-x)\,dy ,
$$
$p_\Gamma$ 为中心高斯密度，在复自变量上指数用双线性延拓。对固定 $a,c$ 此函数在 $(\tau,x)\in\mathbb C\times\mathbb C^4$ 上整。对任意实紧区间 $I$、任意 $M<\infty$ 有
$$
     \sup_{\Re\tau\in I,\ |\Im x|\le M}
                      |U_{a,\tau,\Gamma}(x)|\le C_{I,M} .             \tag{9}
$$
这不限制 $\Re x$。另有 $\eta,b>0$ 只依赖 $I$ 和协方差紧集，使 $\operatorname{dist}(\tau,I)\le\eta$ 时 $|U_{a,\tau,\Gamma}(0)|\ge b$。若只需 $|\Re x|\le M$，还可缩小 $\eta$，对同一 $\tau$ 邻域和 $|\Im x|\le\eta$ 给 $|U_{a,\tau,\Gamma}(x)|\ge b_M>0$。以上对 (1) 中足够小的参数一致。因此归一可用 $U_{a,\tau,\Gamma}(0)$，也可以用邻近固定实参数的零点值。

事实上，四次势在固定 $a$ 控制所有标量积分，$x$ 的延拓只需高斯核。取绝对值后
$$
  |U_{a,\tau,\Gamma}(x)|
    \le e^{(\Im x)^\mathsf T\Gamma^{-1}\Im x/2}
              U_{a,\Re\tau,\Gamma}(\Re x)
    \le e^{C|\Im x|^2} U_{a,\Re\tau,\Gamma}(0).
$$
末步由实参数下的非负 Fourier 系数。再用 (4) 即得 (9)。实轴零点值由 (4) 一致离零，有限实位移因平移高斯核并对称化有
$U_{a,t,\Gamma}(x)\ge e^{-x^\mathsf T\Gamma^{-1}x/2}U_{a,t,\Gamma}(0)$。
在稍大紧集和条带用 Cauchy 公式即可推出所述复下界。

(4) 的加法误差 $O(\sqrt c+B^{-1/2})$ 对 $\tau,x$ 的任意固定复紧集仍成立，亦可作任意固定阶联合导数。只需把极限 $L_\Gamma(x)$ 也用高斯核平移来延拓。原推导估计积分余项时，将质量取实部，高斯核取绝对值只多 $e^{C|\Im x|^2}$。补空间上的 $m$ 仍一致趋零，高斯积分通过复参数解析延拓；大 $u$ 展开按加法误差 $O(u^{-3})$ 读取。一维鞍点积分中 $e^{-\tau v}$ 和在 $v=1$ 邻域的导数在复紧参数上一致有界，远端用实部作估计。由此在稍大紧集取 Cauchy 公式即得导数版本。
