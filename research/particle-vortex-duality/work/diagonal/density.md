# 有界密度的退化与模长的统一高斯尾

**研究推导，待复核。** 取[固定反项后的层律](freeze.md)，$M_0=m/\delta_0>0$，$\epsilon=\delta_0 5^{-N}$。参数 $\kappa,\delta_0,\ell$ 固定。下文对 $\widetilde\rho=\rho-\rho_f$ 和实函数使用[早期构造的密度约定](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/Phi.lean)。

## 结论

有与 $N\ge1$ 及所选反项聚值无关的 $c,C>0$ 使

$$
                   \mathbb E e^{c\rho_0^2}\le C .                    \tag{1}
$$

下标 $0$ 为站点原点。设 $g_N$ 是一族实 Borel 函数，满足 $\sup_N\mathbb E|g_N(\widetilde\rho_0)|^2<\infty$，特别可取任一[有界密度函数](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Infra/DensityFn.lean)、一致有界的序列、固定多项式，或直接读 $\rho,\rho^2$。写 $b_N=\mathbb E g_N(\widetilde\rho_0)$。对任意实光滑紧支测试 $f$，

$$
 \mathbb E\left|
     \epsilon^3\sum_x f(\epsilon x)g_N(\widetilde\rho_x)
                         -b_N\int f
            \right|^2\le C_f\epsilon .                             \tag{2}
$$

若 $b_N$ 沿子列趋于 $b$，该密度在联合极限中只给出常数场 $b$。因此在本窗口内，早期构造中固定有界密度的联合特征泛函在任何聚点上都是

$$
                             Z(f_{\rm curv})\, e^{i b\int f}.
$$

曲率槽使用[单位规范动能的测试](../gauge/source.md#参数和测试)，第二槽是标量密度。相同结论适用于任意有限个这样的读数，相应的常数可以同时抽取。这里的量词限于[冻结后的系数](freeze.md#与较早构造的量词相接)，不涉及早期构造的任意容许系数。要得到非零涨落的标量场必须考察有别于 (2) 的归一化。

## 从固定背景到普通复标量

先在有限偶边长正方环面工作。恢复每个站点的复标量相位，写 $z_x=\rho_x e^{i\theta_x}$。这是插入一份归一角积分后对键作规范变化，角跨主支时以整数余边界修正面数。$dm=0$ 及真实面通量均不变。固定键角 $b_e$ 与面整数时，径向律在各单点因子外多出的因子为

$$
        Z_b(J)=\int\exp\left(\sum_{e=(x,y)}
          J_e\cos(\theta_y-\theta_x+b_e)\right)d\theta,\qquad
        J_e=\rho_x\rho_y .
$$
角积分均为乘积 Haar。与 $b=0$ 比较，$Z_b/Z_0$ 随各 $J_e\ge0$ 递减。为见此，在 $Z_0 Z_b$ 上作双角变化 $\theta=\alpha+\beta,\ \theta'=\alpha-\beta$，它为满的环面同态，保持 Haar。以 $D_e$ 表示端点差，指数成为
$$
      2\sum_e J_e\cos(D_e\alpha+b_e/2)\cos(D_e\beta-b_e/2).
$$
对指定键 $a$，两个对数导数 $\partial_a\log Z_0-\partial_a\log Z_b$ 的分子多出
$$
             -2\sin(D_a\alpha+b_a/2)\sin(D_a\beta-b_a/2).
$$
按 $J_e$ 展开并令 $\beta\mapsto-\beta$，每项为非负系数乘实平方，证毕。取两个键、背景同为零，使用两个余弦差的乘积，其期望的一半为两个余弦的协方差，同样按平方非负。第一次导数在零背景也非负，由指数作正负 Fourier 幂展开可见。

因此零背景下 $\log Z_0$ 对不同半径的混合二阶导数非负。独立单点因子不改变该性质，从而零背景径向律正关联。可直接在紧区间内逐坐标归纳证明。固定末坐标时条件律满足同一性质，该坐标增大使条件密度比对余下坐标递增。归纳的关联性给条件均值递增，再用一维关联性，最后去掉区间限制。因 $Z_b/Z_0$ 递减，对任意非负坐标递增函数 $H$，

$$
 \mathbb E_b H(\rho)=
   \frac{\mathbb E_0[H(\rho) Z_b/Z_0]}{\mathbb E_0[Z_b/Z_0]}
                       \le \mathbb E_0 H(\rho).                    \tag{3}
$$
先截断即可允许无界 $H$。对实际背景再取平均，(3) 仍成立。

## 零背景的常模和涨落

零背景复标量取两实分量，每个站点用 Lebesgue 测度。忽略常数的作用为

$$
 \tfrac12\sum_{(x,y)}|z_y-z_x|^2+
             \sum_x(K|z_x|^4+h|z_x|^2),\qquad
     K=\lambda_f,\quad h=d/2-2K\rho_f^2 .
$$
$d$ 为实际质量反项。由[反项界](../gauge/family.md#共同结论)，$|h|\le C_0 K$，$C_0$ 对 $N$ 一致。以下只需体积 $V=n^3$ 满足 $KV\ge1$，对每个固定层的热力学极限没有额外限制。

分解 $z_x=w+u_x$，$w=V^{-1}\sum_x z_x$，$\sum_x u_x=0$。忽略公共因子，参考积分为 $dw$ 乘均零部分的梯度高斯概率律，两个实分量独立。每个分量的单点方差为
$$
       G_n(0)=\frac1V\sum_{p\ne0}
             \left(4\sum_{j=1}^3\sin^2(p_j/2)\right)^{-1}\le C .
$$
动量为环面离散频率，按以 $2\pi/n$ 为单位的整数壳求和即得三维一致界。

当 $|w|\le(KV)^{-1/4}\le1$ 时，由高斯四阶矩及 Jensen，关于 $u$ 积分后的势因子至少 $e^{-C KV}$。反向用
$$
        \sum_x(K|z_x|^4+h|z_x|^2)\ge
                 \tfrac12 KV |w|^4-C KV
$$
即可。故对所有充分大 $t$ 有 $\mathbb P_0(|w|>t)\le C'e^{-c KV t^4}$。具体地，分母下界为 $c(KV)^{-1/2}e^{-C KV}$，分子在 $|w|>t$ 时抽出 $e^{-KV t^4/4}$，余下积分至多 $C(KV)^{-1/2}e^{C KV}$。

再证明 $z_x-w$ 的次高斯界。任给实二维平移表 $a_x$，仅把梯度项换为 $\tfrac12\|\nabla(z+a)\|^2$，令新配分为 $Q(a)$。有 $Q(a)\le Q(0)$。在固定一个 $a_x=0$ 后，配分关于 $a$ 连续，且 $a$ 逃向无穷时至少有一条边差沿再抽列趋于无穷，由有界收敛得配分趋零。取非恒定边数最少的极大表。若仍有非恒定边，用经过它的中键面及对面切开周期格。交界核 $\exp(-|s-t|^2/2)$ 在 $s=z_x+a_x$ 和 $t=z_y+a_y$ 上正定。核 Cauchy–Schwarz 使极大表的两个半边反射复制也都取极大值。复制后穿过切口的差全为零，两个新表非恒定边数之和严格小于原表的两倍，矛盾。

取 $-\Delta a=(\mathbf1_x-1/V)\xi$，其中 $\xi\in\mathbb R^2$，$-\Delta$ 表示正格点 Laplace 算子。展开 $Q(-a)\le Q(0)$ 得
$$
      \mathbb E_0 e^{\xi\cdot(z_x-w)}
                 \le e^{|\xi|^2 G_n(0)/2}.
$$
结合常模尾，得到零背景 $\mathbb E_0e^{c|z_x|^2}\le C$，由 (3) 和局部极限得到 (1)。此步在固定层先取偶环面，没有把零背景的正关联加给真实规范律。

## 连续密度

取 $X=g_N(\widetilde\rho_0)-b_N$，在[局部平均 (7)](infrared.md#物理格距下的局部平均)用范围 $R=0$。方差为 $O(\epsilon)$，均值用 Riemann 和给 $O_f(\epsilon)$ 误差，得 (2)。有限个密度字符的额外相位用 $|e^{is}-e^{it}|\le |s-t|$ 比较即可，允许与曲率字符同取。对满足 (1) 所给统一高阶矩的函数，Jensen 给未重标配对的所有固定高阶矩一致可积，故也有相应的联合矩结论。

若对中心化密度乘 $\epsilon^{-1/2}$，上述红外界和切片均方增量仍保持有限。此时 (2) 已不足以判定其是否退化。
