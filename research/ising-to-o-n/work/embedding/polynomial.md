# 任意单点多项式的高斯支配

取三维最近邻单位球面自旋，$N\ge1$，$0<\beta<\infty$。设 $Q=(Q_1,\ldots,Q_k)$ 是任意固定有限个实单点多项式，限制在单位球面上。$L$ 为每条无向边只计一次的正格点 Laplace 算子。以下常数可以对 $\beta$ 的正紧区间一致选取。

## 结论

设 $\nu$ 是平移遍历 Gibbs 态，$q=\nu(Q(s_0))$。对任何有限支撑的 $\mathbb R^k$ 值函数 $f$，有
$$
 \boxed{\qquad
 \nu\exp\left(\sum_x f_x\cdot(Q(s_x)-q)\right)
 \le \exp\left(C_{Q,\beta}\sum_{a=1}^k
           \langle f^a,L^{-1} f^a\rangle\right).
 \qquad}                                                       \tag{1}
$$
这里无需 $\sum f_x=0$，也没有对 $f$ 的大小加限制。对一般平移不变 Gibbs 态，使用不变投影作随机中心。还可带任意共同的单点先验，在各点相同即可。有限偶周期格上的零和版也成立，此时用周期 $L$ 在零和空间的逆。

于是对任一标量 $Q$ 及边长 $R$ 的格点立方体 $B_R$，有
$$
 \nu\left(\left||B_R|^{-1}\sum_{x\in B_R}Q(s_x)-q\right|>u\right)
   \le 2e^{-c_{Q,\beta} u^2 R}.                                    \tag{2}
$$
特别可取 $Q(s)=|\pi_E s|^2$，投影维数任意。对零场各向同性模型，所有这些多项式的中心化场在 $R^{-5/2}$ 归一化下有全尺度联合高斯自由场极限，允许退化。末节交代从 (1) 到该结论所用的附加结果。

## 在边核的特征空间中旋转

先作一个标量多项式。对于一般的圆周卷积核，可比较[傅里叶系数上的正交扰动](../walsh/kernel.md#一个带-fourier-系数的红外界)。令 $\mathcal H_n=(\mathbb R^N)^{\otimes n}$，零阶取实数，使用完整张量积空间。置
$$
 c_n=\frac{\beta^n}{n!},\quad
 \Phi_n(s)=\sqrt{c_n}\,s^{\otimes n},\quad
 \Phi=\bigoplus_{n\ge0}\Phi_n,\quad
 K(s,t)=\langle\Phi(s),\Phi(t)\rangle=e^{\beta s\cdot t}.
$$
若 $Q(s)=\langle T,s^{\otimes d}\rangle$，$d\ge1$，对 $n\le M$ 定义从 $\mathcal H_{n+d}$ 到 $\mathcal H_n$ 的算子
$$
 B_{n,d}=\sqrt{c_n/c_{n+d}}\,(\langle T,\cdot\rangle\otimes I_{\mathcal H_n}),
$$
在其余输入层置零。把 $B_{n,d}-B_{n,d}^{*}$ 对 $0\le n\le M$ 求和，再对各个非恒定齐次项求和，记为 $A_M$。这是有限秩实反对称算子，满足
$$
 \langle A_M\Phi(s),\Phi(t)\rangle
   =(Q(s)-Q(t))\sum_{n=0}^{M}c_n (s\cdot t)^n.                      \tag{3}
$$
尽管算子范数可以增长，作用在所有自旋向量上有一致界
$$
 C_1=\sup_{M,s}\|A_M\Phi(s)\|<\infty .
$$
确实，每个固定 $d$ 的下降部分各输出层彼此正交，范数平方之和至多 $\|T\|^2\sum_n c_n$。上升部分同样正交，平方和至多
$$
 \|T\|^2\sum_n c_n^2/c_{n+d}
  =\|T\|^2\beta^{-d}\sum_n c_n(n+1)\cdots(n+d)<\infty .
$$
最后只需对有限多个 $d$ 用三角不等式。

取 $\delta>0$ 足够小使 $b=(1-\delta)e^{-\beta}-\delta e^\beta>0$。对任意实标签 $a$，令
$$
 V_a(s)=\sqrt{1-\delta}\,\Phi(s)\ \oplus             \sqrt\delta\,e^{a A_M/\delta}\Phi(s).
$$
两端分别用 $a,c$ 的核为
$$
 K_{M,a-c}(s,t)=\langle V_a(s),V_c(t)\rangle
 =(1-\delta)K(s,t)+\delta\langle e^{(a-c)A_M/\delta}\Phi(s),\Phi(t)\rangle .
$$
它对任意偏移都在 $[b,e^\beta]$ 内。同标签时正好是原边核。由反对称性，微分两次可以将一个 $A_M$ 移到另一端，所以对任意实 $u$，
$$
 |\partial_u K_{M,u}|\le C_1 e^{\beta/2},\qquad
 |\partial_u^2 K_{M,u}|\le C_1^2/\delta .
$$
因此 $|\partial_u^2\log K_{M,u}|\le C_2$ 对全部 $M,u,s,t$ 一致成立。由 (3) 及指数级数的一致收敛，对任意 $u$ 有
$$
 \log K_{M,u}(s,t)-\log K(s,t)
 \ge u(Q(s)-Q(t))-\varepsilon_M|u|-C_2u^2/2,
 \qquad \varepsilon_M\to0.                                      \tag{4}
$$
保留第一份未旋转的直和分量正是为了让全实轴的对数余项有统一界。

## 周期格反射

在边长至少四的偶周期立方体上，每点给任意实标签 $g_x$，每条无向边用 $K_{M,g_x-g_y}(s_x,s_y)$。交换两端不改变核。所得配分函数记为 $Z_M(g)$。则
$$
 Z_M(g)\le Z_M(0).
$$
确实，在某一坐标方向用两个相对的半整面反射。跨面键都是相同空间中两向量的内积，将一侧内边和点先验积分到跨面端向量的张量积上，Cauchy–Schwarz 给 $Z_M(g)^2\le Z_M(g^+)Z_M(g^-)$，其中 $g^+,g^-$ 分别把一侧标签反射复制到另一侧。固定原标签的有限值集，在所有以这些值标记的配置中取配分最大者，再使端点标签相同的边数最大。若有不同标签的边，选穿过该边的半整面，反射后两种配置都仍最大。它们同标签边数的平均严格增加，因为内边平均数没变而所有跨面边都同标签。矛盾。故最优者常值，结论成立。

在每条边用 (4)，将配分除以 $Z_M(0)$，先固定周期图和 $g$，再令 $M\to\infty$，得
$$
 \mathbb E^{\rm per}\exp\left(\sum_x(Lg)_x Q(s_x)\right)
 \le \exp\left(\tfrac12 C_2\langle g,Lg\rangle\right).                 \tag{5}
$$
点先验只在反射时要求各点相同。多个 $Q_a$ 用 Hölder 即得向量版，常数至多再乘分量数。

## 任意平移不变 Gibbs 态

按[任意分量的高斯支配](../continuity/ergodic.md#一任何平移不变态的高斯支配)的稀疏平移论证传递 (5)。具体地，对有限支撑 $g$ 令 $D=\exp(\sum_x (Lg)_x Q(s_x))$，$b_g=\exp(C_2\langle g,Lg\rangle/2)$。在大偶周期格以固定正密度排列 $k'$ 个互不相邻的完整平移窗，令 $D_j$ 为这些平移读数。对任意子集，各个平移势函数的 Dirichlet 交叉项为零，故
$$
 \mathbb E^{\rm per}\prod_{j=1}^{k'}(1+tD_j)\le (1+t b_g)^{k'}\quad(t>0).
$$
任一 Gibbs 态的相应盒边缘与周期律的密度比至多为表面积阶指数。取对数并用 Jensen、平移不变性，除以 $k'$ 后取盒极限，得 $\nu(\log(1+tD))\le\log(1+t b_g)$。令 $t\downarrow0$ 即得 (5) 的无限格版本。

对有限支撑 $f$，令 $P=I-L/12$。代入 $g_n=12^{-1}\sum_{j<n}P^j f$ 时 $Lg_n=f-P^n f$。由均值遍历定理或联合谱定理，$P^n$ 作用于 $Q(s_0)$ 收敛到不变投影。点变量有界，且 $\|P^n f\|_1\le\|f\|_1$，故可在指数矩中取极限。右边由 Fourier 表达和支配收敛得到 $\langle f,L^{-1}f\rangle$，从而证明 (1)。三维格林核 $O((1+|x|)^{-1})$ 给盒平均方差参数 $C/R$，Chernoff 即得 (2)。

## 联合长波极限

对零场各向同性的平移遍历 Gibbs 态，令
$$
 \Psi_R(f)=R^{-5/2}\sum_x f(x/R)\cdot(Q(s_x)-q).
$$
在强 Schwartz 对偶中沿全列得到协方差 $A^Q/(4\pi|x-y|)$ 的向量高斯自由场，$0\preceq A^Q\preceq 2C_{Q,\beta}I$，并且所有混合矩收敛。确实，[全尺度协方差与反射零范数论证](../continuity/ergodic.md#三协方差的全尺度极限)从第三节至 Wick 式只需要 (1)、空间反射正性及混合。对单点多项式，任意空间反射照常作用于其格点位置，每个实线性组合是时空标量。零场态具有该论证所用的空间立方对称、坐标与面对角反射正性以及[块最大相关界](../continuity/maximal.md)。故该证明逐项适用。这里不把原自旋的横向振幅下界自动移给任意多项式。要得到下界仍需该观测在自旋旋转下有非零的平均导数。
