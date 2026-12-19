# 检验反射二点输入的限度

下面构造一族**协方差核**。它没有单位圆单点约束，不是 XY Gibbs 态。作用是确定[反射尺度推导](reflection.md)还缺哪类信息。即使保留原始反射差分和，而不只保留由它得到的数值不等式，空间二点输入本身也不足以给 $X_n\gtrsim n^{3/2}$ 对所有 $n$ 成立，甚至不足以排除白噪声子列。

## 三维格点的质量混合

设 $\Delta$ 是最近邻离散 Laplacian，$K_R=(-\Delta+R^{-2})^{-1}$ 是格点 Yukawa 核，$R\ge1$。选整数 $L_1\ge4$，$L_{j+1}=L_j^2$，定义

$$
 a_j=2^{-L_j},\qquad R_j=2^{L_j+L_{j+1}},\qquad
 G(x)=c_0\sum_{j\ge1}a_j K_{R_j}(0,x),
 \qquad G(0)=1 .
$$

归一常数 $c_0$ 有限且正。关键关系是 $a_j R_j a_{j+1}=1$。记 $g(n)=G(ne_1)$，$X_n=\sum_{Q_n}G$。每个质量项都是正定核，同时平移不变、立方对称且在坐标点面、键面和面对角点面上反射正。比如在有限对称盒上以二次能量造高斯场，点面条件独立，键面则由 $e^{xy}$ 的非负幂级数。取热力学极限即可。独立和保留这些性质。坐标与面对角的同侧二点反射比较也成立，因为反射差正好是相应半格上的 Dirichlet 型 Green 核。也可将从同侧 $u$ 到镜点 $\vartheta v$ 的随机游走，在首次触及镜面后反射余段；键面用半格的反对称延拓，相应边界在对角增加非负杀死率。于是 $g$ 递减，$g(|x|_1)\le G(x)\le g(|x|_\infty)$，轴向谱和对数凸性均成立。

需要的初等估计是

$$
 0\le K_R(0,x)\le C/(1+|x|),\qquad
 K_R(0,x)\ge c_L/(1+|x|)\quad(|x|\le L R),\qquad
 \sum_x K_R(0,x)=R^2 .
 \tag{1}
$$

确实，写 $p_t(m)=e^{-2t}I_{|m|}(2t)$，则 $K_R(0,x)$ 是 $e^{-t/R^2}\prod_{i=1}^3p_t(x_i)$ 从零到无穷的积分。Fourier 积分直接给 $p_t(m)\le C(1+t)^{-1/2}$，而 $m^2p_t(m)\le C(1+t)^{1/2}$ 可对 $e^{-2t(1-\cos s)}$ 作两次分部积分，用 $1-\cos s\gtrsim s^2$ 和 $|\sin s|\le |s|$ 控制二阶导数的积分。对最大坐标在 $t<|x|^2$ 区间用后一式，另一段用前一式，即得上界。对固定 $D$，$p_t(m)\gtrsim_D t^{-1/2}$ 在 $t\ge1$ 且 $|m|\le D\sqrt t$ 时成立。由同一 Fourier 表示作 $s=u/\sqrt t$ 缩放，支配收敛得到对紧的 $m/\sqrt t$ 一致的正高斯极限，有限时间部分由正性补齐。在 $[(1+|x|)^2,2(1+|x|)^2]$ 积分得下界。末式用热核总质量一。

故

$$
 X_n\asymp\sum_j a_j\min(n^2,R_j^2).
 \tag{2}
$$

这立即蕴含滑动红外界。也有 $\sum_{n\ge1} g(n)<\infty$，因为对 $n\le R_j$ 每个分量的轴向和至多 $C(1+\log R_j)$，对 $n>R_j$ 用同侧压缩 $K_{R_j}(0,ne_1)\lesssim R_j^2/n^3$。而 $\sum_j a_j(1+\log R_j)<\infty$。因此连[温度和](temperature.md)对单个温度的可和性结论也不排除本例。

## 原始反射差分和仍有正下界

固定整数 $n$ 充分大，$H=\{x_1=n\}$，$\vartheta$ 为镜面反射。取 $1\le k\le n/4$、$x=(n-k,z)$，$|z|_\infty\le n/4$，并取 $y=x-e_1$。若 $R\ge n$，则由 Bessel 递推

$$
 p_t(m-1)-p_t(m+1)=\frac{m}{t}p_t(m)
$$

在 $t\in[n^2,2n^2]$ 且 $3n/4\le m\le5n/4$ 时至少为 $c/n^2$。从 $n-k$ 到 $n+k$ 按步长二望远镜，乘两个横向热核再积分，得

$$
 K_R(0,x)-K_R(0,\vartheta x)\ge c k/n^2 .
$$

其余时间的差非负。设 $R_{j-1}<n\le R_j$，只保留第 $j$ 项并对 $z$ 求和，得到

$$
 \sum_{x\in Q_{n-1},\ y\sim x}
 [G(x)-G(\vartheta x)]G(y-\vartheta y)
 \gtrsim a_j\sum_{1\le k\le n/4} k g(2k+2).
$$

由 (1)，对 $k\le R_{j-1}/4$，$g(2k+2)\gtrsim a_{j-1}/k$。因此最后一式至少是 $c a_j a_{j-1} R_{j-1}=c>0$。小半径可并入常数。这正检验[镜面折叠](../sector/fold.md)最后输出的反射和下界，未声称本核有同一个概率折叠实现。

## 下指数、白噪声与可改进的输入

令 $n_j=\lfloor R_j\sqrt{a_j/a_{j+1}}\rfloor$，则

$$
 X_{n_j}\asymp a_j R_j^2\asymp a_{j+1} n_j^2,
 \qquad \lim_{j\to\infty}\frac{\log X_{n_j}}{\log n_j}=\frac43 .
$$

前面的质量项总和由末项控制，后面的权重和由首项控制，可从 (2) 直接看出。另一方面 $\log X_{R_j}/\log R_j\to2$，所以[上下指数比较](reflection.md)中的 $p_+=2$、$p_-=4/3$ 同时达到。

再取 $m_j=\lfloor R_j (a_j/a_{j+1})^{1/4}\rfloor$。对任意固定 $t>0$，

$$
 X_{\lfloor t m_j\rfloor}=(1+o(1))c_0 a_j R_j^2 .
$$

对第 $j$ 项，质量在 $Q_{t m_j}$ 外的比例至多 $C R_j^2/(t m_j)^2$，这是由 $\sum_x |x|^2 K_R(0,x)=6R^4$ 与 Markov 得到。前面各项总质量为 $o(a_jR_j^2)$，后面各项在该盒内至多 $C_t m_j^2 a_{j+1}=o(a_jR_j^2)$。所以 $X_{\lfloor tm_j\rfloor}/X_{m_j}\to1$，任意正幂全尺度下比界失败。取具有这个协方差的平稳高斯格点场，按 $(m_j^3 X_{m_j})^{-1/2}$ 乘格点和，由二点位移测度收敛及 Wick 公式得到白噪声极限。

因此下一步必须使用温度演化的更精细结构、有限区域的删除控制、或折叠中尚未取平均丢掉的信息。仅把谱正性、MMS、滑动红外和反射和下界再组合，不足以排除上述现象。
