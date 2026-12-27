# 整锥角算子的一个扇区与磁高斯的小半径幂

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。沿用[全部标准类时方向](matrix.md)的
$$
         Z=c j_*e^{\pi B_\infty},\qquad Z^*e=se,\qquad
         \chi(z)=e^{\pi(z+id)},\qquad d=\Delta-1/2,\quad \nu=1-d.
$$
$e$ 为磁一次质量方向，$s$ 是外整过去锥的标准投影。$Z$ 的输入是 $\mathcal W_s$ 上的指数图域，输出在 $\mathcal W$。设 $\mathfrak u(z)$ 为磁方向的[上半平面嵌入](../atlas/causal.md#有方向的嵌入)。在实际质量空间记 $H=\mathsf M^2/4,\ Q=R^2$，$g(r)=c_d e^{-r^2}$ 为按 $r^{2d-1}dr$ 归一的标量一次高斯，$v=Jg$。

## 一枚向量的扇区条件

给出 $\alpha>0$，只要求以下关于 $e$ 的图方程。在 $-\alpha<\Im z<0$ 有 $\operatorname{Dom}Z$ 图范数值全纯函数 $w(z)$，连续至实轴，且
$$
     (1-\chi(z)Z)w(z)=(1-\chi(z))e .                               \tag{1}
$$
每个 $0<\beta<\alpha$ 允许自己的 $C_\beta<\infty$ 和 $a_\beta<\pi/4$，使
$$
      \|w(z)\|+\|Zw(z)\|\le C_\beta e^{a_\beta|\Re z|}
                             \qquad(-\beta\le\Im z\le0).           \tag{2}
$$
$1$ 在 (1) 左侧表示 $\mathcal W_s\subset\mathcal W$ 的包含。特别对 $\alpha=d$，只涉及 $0<\arg\chi\le\pi d$。若 $\mathcal W_s=\mathcal W$，$Z$ 在每个非零 $\zeta$、$-\pi d\le\arg\zeta<0$ 有预解且每个闭子扇区上 $\|(\zeta-Z)^{-1}\|\le C/|\zeta|$，还须控制 $\zeta\to0$ 一端的输入。一个足够的附加条件是 $e\in\operatorname{ran}Z$。事实上取
$w=(\zeta-1)(\zeta-Z)^{-1}e,\ \zeta=\chi^{-1}$，小 $\zeta$ 时对 $e=Zf$ 用 $(\zeta-Z)^{-1} Z f=\zeta(\zeta-Z)^{-1}f-f$，大 $\zeta$ 时 (2) 的 $Zw$ 项还需 $e\in\operatorname{Dom} Z$，由 $ce=e,\ Z^{-1}=cZc$ 与已有值域条件即得。此例只是 (1)–(2) 的一个来源。

若 (1)–(2) 在 $\alpha=d$ 成立，则
$$
 \boxed{\quad
        \|R^{-\beta}v\|<\infty\quad(0<\beta<d),\qquad
        \lim_{x\to\infty}-x^{-1}\log\|e^{-e^{2x}Q}v\|=d .
         \quad}                                                     \tag{3}
$$
因此再有[任意一段的分数次热步损耗](../copy/lossrate.md#结论)
$$
             1-\|F_b(T)v\|^2=O(b^\theta)\quad(b\downarrow0)
                      \qquad(T>0,\ \theta>d)
$$
即给全阶磁共形。这里 $F_b$ 是[正向热步](../weakform/outward.md)。以下另给一个延拓略过临界线后**不用热损耗**的角能量条件。没有从 W 证明图方程的解、热损耗或该角能量条件。

## 下半带延拓

由 (1)–(2) 在实轴 $z\to-\infty$ 上取极限，$w(z)\to e$，因 $\chi(z)Zw(z)\to0$。所以 $se=e$。由 $Z^*e=se$，在 $\chi(z)\ne1$ 上有 $\langle e,w(z)\rangle=1$，从而处处成立。

记 $v_w(z)$ 为[反向乘子](matrix.md#两条平行线上精确的-gram)。按该处的 Gram 等式，实轴几乎处处有
$$
       v_{w(t)}(t)=U(t)e=\mathfrak u(t),\qquad
                        \|\mathfrak u(t)\|=1 .
$$
特别 $J$ 的零半径分量为零。下半带内令
$$
                 \mathfrak u(z)=v_{w(z)}(z) .                      \tag{4}
$$
它全纯并满足 (2) 的同一增长阶。实边可先对可数稠密方向取共同边值，再由一致的图范数界和 $w$ 连续性得到。上下两侧局部有界且具有几乎处处相同的边值，故拼成全纯函数。例如先切掉实轴上下两条宽 $\epsilon$ 的窄带，在两侧分别检验弱 Cauchy–Riemann 方程；由支配收敛两边界项相消，得到跨轴全纯性。

在 $x=\log r$ 坐标，$Jg$ 的 Fourier 变换为
$$
             \mathfrak u(t)\,\frac{c_d}{2\sqrt{2\pi}}
                                  \Gamma((d-it)/2).
$$
当 $0<\beta<\min(d,\alpha)$ 时可把反演线下移到 $\Im z=-\beta$。由 Gamma 积分将半轴变量转动任意固定小于 $\pi/2$ 的角，可对 $\Gamma((d-iz)/2)$ 取得任意小于 $\pi/4$ 的实频率指数衰减；跨过实部零时先用一次 Gamma 递推。结合 (2)，移线的两侧竖段消失，且所得新乘子在 $L^1\cap L^2$。下移给 $e^{\beta x}$ 因子，因此 $R^{-\beta}v$ 有限。由
$$
       \|e^{-L Q}v\|\le C_\beta L^{-\beta/2}\|R^{-\beta}v\|,
              \qquad
       \|e^{-L Q}v\|\ge(1+L)^{-d/2}
$$
得 (3)，下界用一次谱序，取 $L=e^{2x}$ 并送 $\beta\uparrow d$ 即可。

## 越过临界线

若 (1)–(2) 对某个 $\alpha>d$ 成立，置
$$
          w_*=w(-id),\qquad a=v_{w_*}(-id)=\mathfrak u(-id).
$$
则 $Zw_*=w_*$，$\langle e,w_*\rangle=1$。用 $R^{2d-1}dR$ 读正半径表示，任取 $0<\epsilon<\min(2,\alpha-d)$，
$$
      v(R)=c_d a+O_\epsilon(R^\epsilon)\quad(R\downarrow0),\qquad
         \lim_{L\to\infty}(1+L)^d\|e^{-LQ}v\|^2=\|a\|^2 .         \tag{5}
$$
确实将同一反演线移到 $\Im z=-d-\epsilon$，仅跨过 $\Gamma((d-iz)/2)$ 在 $-id$ 的简单极点，常数可与 $\mathfrak u\equiv1$ 比较。再将正半径乘回 $R^{-d}$ 即得首式。积分时先截在小半径，此段按高斯换元，余段由总范数和指数衰减控制。由[反向乘子配对 (4)](matrix.md#两条平行线上精确的-gram) 有
$$
                 \langle\mathfrak u(id),a\rangle=1,\qquad
                             \|a\|\ge1 .
$$
因而此时已有[临界幂的一致上界](../copy/lossrate.md#结论)，正向热损耗只需 $o(b^d)$。

还有不使用热损耗的推论。取[正半径算子笔](../atlas/pencil.md) $\mathfrak a_z=z^2+z B_{\rm a}+C$。必有
$$
   \boxed{\qquad
        a\in\mathcal D,\qquad
        \mathfrak a_{i\nu}(\xi,a)=0\quad(\xi\in\mathcal D).
          \qquad}                                                   \tag{6}
$$
因此只要 $B_{\rm a}(\xi,a)=0$ 对所有 $\xi\in\mathcal D$，便有全阶磁共形。特别若 $C\ge\nu^2$ 在包含 $a$ 且对该算子笔约化的角子空间成立，也已足够。该条件不要求在所有角方向取等。

## 零端的真实边界条件

因为 $Zw_*=w_*$，$V_{w_*}=J_{w_*}$，所以此算子既反向保持半径支撑，又与 $H_N,H$ 交织。若一次的标量测试 $f$ 在零附近恒为一，正无穷截断光滑，则 $J_{w_*} f$ 在同一零邻域的正半径坐标为常向量 $a$，且没有零半径分量。事实上在对数坐标其输入在左侧是 $e^{dx}$，反向半轴公式给出输出 $e^{dx}v_{w_*}(-id)$。又 $H_N f$ 在该邻域为零，故 $H J_{w_*} f$ 也在该邻域为零。取支在此邻域且离开零端的紧支截断，按[质量方程的局部测试](../atlas/pencil.md#用实际起始向量取得弱等式)，得到 (6)，因为在对数坐标中除去 $e^x$ 后局部函数为 $e^{-\nu x}a$。

以下设 $B_{\rm a}(\cdot,a)=0$，于是 $C(\cdot,a)=\nu^2\langle\cdot,a\rangle$。若给的是局部约化子空间下界，先在 (6) 代 $\xi=a$，由实部得 $C[a]=\nu^2\|a\|^2$，在约化子空间的正差上用 Cauchy 也给同一 $C$ 等式，再由 (6) 得 $B_{\rm a}(\cdot,a)=0$。

令 $I_a$ 在正半径上把标量函数乘 $a$，在零端补零。断言 $I_a H_N=H I_a$ 在 $H_N$ 的算子域上成立。对支在离零开段的光滑紧支测试 $f$，由 $\mathfrak a_z$ 的形式、$B_{\rm a}(\cdot,a)=0$ 和 $C(\cdot,a)=\nu^2\langle\cdot,a\rangle$，在[闭形式的紧支表达](../modular/pencil.md#结论)中直接得到
$$
                 H(\eta,I_a f)=\langle\eta,I_a H_N f\rangle
                                \quad(\eta\in\operatorname{Dom}\sqrt H).
$$
可先把第一槽截在 $f$ 支撑的稍大邻域，按局域性不改变式子。对零附近恒为一的光滑截断 $f$，$I_a f$ 在零邻域与 $J_{w_*} f$ 相同，后者在 $H$ 算子域且作用结果在该处为零。取一枚光滑分割，把 $I_a f$ 写成该真实输入的零邻域截断加一份离零测试，便知在能量域。再把 $\eta$ 分成支在共同零邻域与离零的两份测试，局域性及离零公式给出同一等式。此处未默认算子域在任意截断下不变。

零附近恒定的光滑紧支测试构成 $H_N$ 的算子图核心。确实[Bessel 边界的高斯核心](bessel.md#两个扩张)中的每个高斯，在 $r<\epsilon$ 内换为常值，在 $r>2\epsilon$ 处保持原式。两份输入差为 $O(\epsilon^2)$，一阶导数为 $O(\epsilon)$，二阶及除以 $r$ 的一阶导数为 $O(1)$，故 $H_N$ 图误差趋零，远端截断也无代价。由闭性得断言。

因此 $I_a^*J$ 与 $H_N$ 和物理伸缩对易，是标量乘恒等。在 $g$ 上用 (5) 取零端值，这个标量为 $\|a\|^2$。但 $\|I_a^*J\|\le\|a\|$，故 $\|a\|\le1$。与 $\langle\mathfrak u(id),a\rangle=1$ 合用，得 $\|\mathfrak u(id)\|=1$。由[解析向量的内点取等](../atlas/lower.md#达到下极限)及[一次谱序](../atlas/causal.md#质量差与零半径)，得到共形。
