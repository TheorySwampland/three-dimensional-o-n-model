# 一列可见时的平方公式和消除剩余信号的二次型判据

**研究推导，待复核。** 有限零场铁磁图，分量 $d\ge2$，各点可带任意固定正半径。令 $U$ 为每行一根自旋的实矩阵，$T,Y$ 是它的两列。对**任意实对称矩阵** $A$，记
$$
     S=U^{\mathsf T}A U,\quad C=\operatorname{tr} S,\quad
     V=\operatorname{Var}(T^{\mathsf T}A T),\qquad
     W=E(T^{\mathsf T}A Y)^2 .
$$
本页的判据是
$$
       \boxed{\qquad
          \operatorname{Var} C\le r_d d(d+2)W,\qquad r_d<1 .
                    \qquad}                                      \tag{1}
$$
只需 $r_d$ 依赖 $d$ 和给定的边强、度数上界。可将所有半径乘进边强，测试矩阵同步作对角合同。两列同时转角 $\pi/4$ 给 $E(S_{11}-S_{22})^2=4W$，故
$$
  V=\frac{\operatorname{Var} C}{d^2}+\frac{2(d-1)}d W,\qquad
         E\|S-C I/d\|_{\rm HS}^2=(d-1)(d+2)W .
$$
因此 (1) 等价于 $V\le(3-\epsilon_d) W$，某个 $\epsilon_d>0$。这个判据只关涉能量和二次谐波，且允许有号四腿收缩。以下证明若对每个 $d=4,\ldots,N-1$ 有 (1)，则[两个原表事件](star.md)的隔离不可能。未证明这些维数的 (1)。

## 只读一根轴

现在取 $d+1$ 分量自旋 $(z_i,U_i)$，各点单位长度，真实律记作 $\mu$。给定列 $z$ 后，$U$ 是 $d$ 分量条件模型，半径 $\sqrt{1-z_i^2}$。只在本节使用条件二点矩阵 $K_{ij}(z)=E[T_iT_j\mid z]$。对光滑函数 $\psi(z)$ 写
$$
   \widetilde L\psi
      =\sum_i z_i\psi_i-\frac1d\sum_{ij}(U_i\cdot U_j)\psi_{ij},
       \quad
   L\psi=E[\widetilde L\psi\mid z]
      =\sum_i z_i\psi_i-\sum_{ij}K_{ij}(z)\psi_{ij}.
$$
这里的 $L$ 使用整个条件二点矩阵。它与[隐一符号的对角算子](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)不同。置
$$
             \Gamma(\psi)=\mu\sum_{ij} K_{ij}\psi_i\psi_j .
$$
下式中的 $S,C,V,W$ 均在给定 $z$ 后取 $A=(\psi_{ij}(z))$，特别 $V,W$ 是 $z$ 的函数，$\operatorname{Var}(C\mid z)$ 亦是逐表计算。则有
$$
 \boxed{\begin{aligned}
      \mu \psi L\psi&=\Gamma(\psi),\\
      \|\widetilde L\psi\|_2^2
            &=\Gamma(\psi)+\frac{d+2}d\,\mu W,\\
      \|L\psi\|_2^2
            &=\Gamma(\psi)+\mu(3W-V).
 \end{aligned}}                                                     \tag{2}
$$

确实在固定整张自旋后，对一个共同的单位方向 $n\in S^d$ 取 $z_i(n)=n\cdot s_i$，$\psi$ 读出这些投影。将 $n$ 在球面上平均等价于转动整张真实自旋。球面负 Laplace 算子除以 $d$ 正是 $\widetilde L$。在以其余坐标轴为切向标架的点，球面 Hessian 是
$$
                   S-I\sum_i z_i\psi_i .
$$
球面分部即证第一行及 $L$ 自伴的对称式。再用球面积分 Bochner 等式
$$
        \int(\Delta\psi)^2
        =\int\|\nabla^2\psi\|_{\rm HS}^2+(d-1)\int|\nabla\psi|^2.
$$
取下 Hessian 的纯迹部分，余下平方积分等于
$d(d-1)(\|\widetilde L\psi\|_2^2-\Gamma(\psi))$。代入无迹平方的旋转公式得到第二行。第三行只需减去 $\mu\operatorname{Var}(C\mid z)/d^2$。特别 (1) 给
$$
          \|L\psi\|_2^2
                \ge (1-r_d)\|\widetilde L\psi\|_2^2
                                      +r_d\Gamma(\psi).              \tag{3}
$$

## 像的稠密性

$L$ 在光滑测试上的像稠密于 $z$ 函数的中心化空间。给出在边界退化时的细节。设 $u_i^2=1-z_i^2$。在有限图内，$K_{ii}=u_i^2/d$，$i\ne j$ 时 $K_{ij}=u_i^2 u_j^2 b_{ij}(z)$，$b_{ij}$ 在闭方盒上光滑。确实条件分子按边指数展开只剩半径偶次，并在两个测试点各至少有二次。又 $K\succeq c_{\rm graph}\operatorname{diag}(u_i^2)$，由条件角体系相对乘积均匀律的密度下界可见，不要求体积一致。

令 $p(z)$ 为 $z$ 边缘相对球面乘积投影的密度，光滑且严格正。把 $z$ 函数提升到球面乘积，记球面梯度为 $\nabla_i$，$H_i=\nabla_i z_i\cdot\nabla_i$。在整个球面乘积上取自伴微分算子 $B$ 的二次型为
$$
       \int p(z)\left[\frac1d\sum_i|\nabla_i F|^2
                    +\sum_{i\ne j} b_{ij}(z)H_i F\,H_j F\right]
                                      \prod_i d\sigma(s_i).
$$
第一项沿各 $\nabla_i z_i$ 的部分和第二项合成为 $K$ 的二次型，其余切向分量仍有 $1/d$ 的系数，故这是光滑一致椭圆的算子，常数可依赖图。它在每点独立转动隐藏坐标下不变，限制到 $z$ 函数上由 (2) 首行得 $B=pL$。若某个 $z$ 函数垂直于 $L$ 的像，则其提升在分布意义下满足 $BF=0$，因为任一球面多项式可先逐点按隐藏转动平均，得到 $z$ 的多项式，球面多项式在光滑测试中稠密。由椭圆正则性与上述正定二次型，$F$ 必为常数。也可用[球谐截断](../../../ising-to-o-n/work/center-kernel/projection.md#四像的稠密性)完成最后一步。

## 从单列消去共同不变量

令 $P_z$ 表示只保留 $z$ 的条件期望，$G$ 表示按整张自旋的共同旋转平均，读数只依赖所有点积。对任意平方可积 $F$，在 (1) 下有
$$
 \boxed{\quad
   \operatorname{Var}_\mu F\le
      \frac{C}{1-r_d}\left[
             \|F-P_z F\|_2^2+\|F-GF\|_2^2
                   \right].
       \quad}                                                       \tag{4}
$$
可设 $F$ 中心化，记 $g=P_z F$。因为 $G\widetilde L\psi=0$，
$$
 \begin{aligned}
      \mu[gL\psi]
          &=\mu[(F-GF)\widetilde L\psi]
                                 +\mu[(g-F)\widetilde L\psi]\\
          &\le(\|F-GF\|_2+\|g-F\|_2)\|L\psi\|_2/\sqrt{1-r_d}.
 \end{aligned}
$$
用像的稠密性即得。这里特别需要控制条件期望之前的 $\widetilde L\psi$，仅从 (2) 第三行得到 $\Gamma$ 的谱隙时还不能直接推出 (4)。

## 逐轴归纳

回到 $N$ 分量模型。固定含 $P$ 的一套坐标，令 $K_{jk}$ 激活 $P$ 和两根互补轴 $j,k$，在全图同时更新。若 $4\le d<N$ 全部有 (1)，统一适用原图任意逐点半径削弱，则
$$
 \boxed{\quad
     \operatorname{Var}_\mu F
       \le C_N\sum_{3\le j<k\le N}\|(I-K_{jk})F\|_2^2 .
       \quad}                                                       \tag{5}
$$
常数允许依赖 (1) 的余量。$N=4$ 时是等式。更高维用 (4)，其中 $z$ 为最后一根轴。给定这一整列后对余下的 $N-1$ 根轴作归纳，外给的长度只是在原边强上逐点乘以至多一的因子。每次在条件图中激活的四轴重采恰好给原图中相同的更新。故第一项有 (5) 右边的上界。

任意共同正交变换都可分解为至多 $C_N$ 个包含在某个 $K_{jk}$ 激活空间内的变换。一次这样的变换 $V$ 满足
$\|F-F\circ V\|_2\le2\|(I-K_{jk})F\|_2$。用三角式并对正交群平均即控制第二项。归纳证毕。这里 $F$ 甚至不必单调。

(5) 与[隔离事件给出的低能量 (3)](star.md#两个原表事件隔离后必有零场重采的低能量信号)矛盾。因此若 (1) 可证，零磁化点两份概率至少 $e^{-D}$ 的原表事件，总能同时取值使单向超额费用不超过
$$
   \exp\left(C_N\sqrt{\log(en)
                \{\log(e+D)+\log\log(e^e n)+\log(1/\delta)\}}\right)
$$
在 $D=n^{o(1)}$ 和固定 $\delta>0$ 下成立。此处只处理两份**原表事件**，没有给任意外半径下的结论。
