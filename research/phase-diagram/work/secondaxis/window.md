# 正场相位曲率控制零场盒和与 XY 刚度的严格下幂

**研究推导，待复核。** 三维最近邻铁磁 XY，任何固定 $\beta>0$，取自由穷竭的零场点积 $G(x)$。在齐次场 $hX$、$0<h\le1$ 记
$$
  T_h(x)=\langle Y_0Y_x\rangle_h,\qquad
  M=M(h)=\langle X_0\rangle_h,\qquad \chi=M/h=\sum_x T_h(x).
$$
用 $|x|=|x|_\infty$，$Q_R=\{x:|x|\le R\}$，
$$
 \begin{aligned}
   X_R&=\sum_{Q_R}G,\qquad
   B_h(R)=h^2\sum_x \min(R^2,|x|^2)T_h(x),\\
   V_h(t)&=h^2\sum_x(1-\cos(t x_1))T_h(x),\qquad
   \rho(h)=\tfrac12 h^2\sum_x x_1^2 T_h(x).
 \end{aligned}
$$
这里 $\rho$ 是[带场刚度](../response/scale.md)，结论不涉及指定远边界下的局部极限。

## 结论

对全部整数 $R\ge1$，
$$
 \boxed{\quad
        X_R\le C(1+\chi)\exp[C R B_h(R)] .
       \quad}                                                       \tag{1}
$$
因此 $X_{\lfloor 1/\rho(h)\rfloor}\lesssim 1+\chi$。更细地，$R^3V_h(1/R)$ 有界就给同一半径上的比较。

在 $\beta=\beta_\chi$，取 $3/2<A<B<2$ 满足
$$
                     c R^A\le X_R\le C R^B .
$$
这由[临界自由 XY 的全半径下幂](../../../ising-to-o-n/work/xy-cft/growth.md)及[普通二点的严格上幂](../../../ising-to-o-n/work/large-charge/magneticpower.md#结论)给出，也可对[严格逐点下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)求和。置
$$
                    \gamma=\frac{2}{1+A(1+2/B)}<\frac12 .
$$
则在全部 $\beta\ge\beta_\chi$ 上，充分小的 $h$ 满足
$$
 \boxed{\qquad
          V_h(t)\gtrsim t^2 h^\gamma
                \quad (0<t\le h^\gamma),\qquad
          \rho(h)\gtrsim h^\gamma .
          \qquad}                                                   \tag{2}
$$
特别地 $V_h(\sqrt h)\gtrsim h^{1+\gamma}$。与[原来的全尺度下界](../../../ising-to-o-n/work/large-charge/lower.md#全尺度下界)相比，这里用实际盒和的两端幂次，得到严格的幂增益。不要求任意两半径的相对增长，不要求先认定 $\beta_\chi=\beta_c$。也未证明横向核在正场的逐点切面式。

## 在小配分代价的窗中只取一对外腿

在有限自由图上给每点一条纵场边 $u_i\ge0$，相位速度为任意实表 $f_i$。令
$$
 Z_u(s)=\left\langle\exp\sum_i u_i\cos(\theta_i-s f_i)
                                           \right\rangle_0,\qquad
 \mathcal E_u(f)=-(\log Z_u)''(0).
$$
有限图零场点积记为 $G_{ij}$。对任意 $0\le u_i\le h$，
$$
 \boxed{\quad
       \mathcal E_{h\mathbf1}(f)\ \ge\
       c\,\frac{\sum_{i,j}u_i u_j G_{ij}(f_i-f_j)^2}
                    {1+\sum_{i,j}u_i u_j G_{ij}} .
       \quad}                                                       \tag{3}
$$
事实上令 $v=u/\sqrt{1+\sum_{i,j}u_i u_jG_{ij}}$。由[相位 Rayleigh 单调性 (2)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$\mathcal E_{h\mathbf1}(f)\ge\mathcal E_v(f)$，比较时每条场边的速度都不变。由[零场次高斯估计](../../../ising-to-o-n/work/walsh/finite/pencil.md#结论)，
$$
                   Z_v(0)\le\exp(\tfrac14\sum_{i,j}v_i v_jG_{ij})
                             \le e^{1/4}.
$$
零场对称给 $Z_v'(0)=0$。将场项写成 $v_i(e^{\mathrm i\theta_i-\mathrm i s f_i}+e^{-\mathrm i\theta_i+\mathrm i s f_i})/2$ 后展开，$-Z_v''(0)$ 的各项都是非负的整数角矩乘以频率平方。只取正负各一枚外腿，便有
$$
         -Z_v''(0)\ge \tfrac14\sum_{i,j}v_i v_j G_{ij}(f_i-f_j)^2 .
$$
相除即得 (3)。此处保留了未取对数的二阶导数分子，因而拾取两枚外腿时没有减去其它项的代价。

按[标签相位公式 (3)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)，对有限支撑 $f$，左侧的全格极限为
$$
              \mathcal E_h(f)=
                    \frac{h^2}{2}\sum_{i,j}T_h(i-j)(f_i-f_j)^2 .
                                                                    \tag{4}
$$
固定 $h>0$ 使用 [Lees–Taggi 定理 1.1](https://arxiv.org/pdf/2006.06654v3#page=2) 在有界度图有限子图、自由边界的横向指数尾。这里先送盒长，未要求该定理的常数随 $h$ 趋零一致。取有限支撑 $u$，(3) 的右端就只需局部收敛。

## 按半径累计

任一固定 $D\ge1$ 有 $X_{Dr}\lesssim_D X_r$。可将 $Q_{Dr}$ 用有界个边长 $r+1$ 的小盒覆盖，对盒间自旋和用 Cauchy，其平方均值各至多 $(r+1)^3X_r$。另一方面在两倍大盒中每个 $Q_{Dr}$ 位移有至少 $c_D r^3$ 对实现。用此论证时覆盖和估计方差均对这个两倍大盒作。

在 (3) 用 $u=h\mathbf1_{Q_{3r}}$。分两种速度。

* 各点独立取公平正负一，窗外取零，最后对这些速度平均。由 (4) 上界是 $C h^2 r^3\chi$。由 (3) 的分子下界为 $c h^2 r^3(X_r-1)$，用 $i\in Q_r$ 及 $0<|j-i|\le r$。分母至多为 $C(1+h^2r^3 X_r)$。于是 $h^2r^3 X_r\le1$ 时，$X_r\le C(1+\chi)$。
* 对 $k=1,2,3$ 分别取 $f_i=i_k/r$ 于 $Q_{3r}$，在 $Q_{6r}$ 内用截断函数延拓成有界、Lipschitz 常数 $C/r$ 的紧支表，再对三式求和。上界由 (4) 给 $C r B_h(r)$。在分子保留 $i\in Q_r,\ r<|j-i|\le2r$，三种速度的平方差之和至少一。得到
  $$
          \frac{h^2r^3(X_{2r}-X_r)}{1+h^2r^3 X_r}
                                 \lesssim r B_h(r).
  $$
  所以在 $h^2r^3 X_r\ge1$ 的全部半径，
  $$
                  X_{2r}\le X_r[1+C r B_h(r)].                     \tag{5}
  $$

从 $r=1$ 按二进半径走到第一个不小于 $R$ 的半径。第一次进入 (5) 时用固定倍数比较与前一尺度的随机速度界，若从 $1$ 开始则用 $X_1\le27$。以后都可应用 (5)，因 $h^2r^3 X_r$ 不减。在 $r<R$ 上 $B_h(r)\le B_h(R)$，总计只付 $\exp(C R B_h(R))$，这证明 (1)。

## 从盒和得到单频率下界

对 $R\ge1$ 有
$$
                B_h(R)\asymp R^2 V_h(1/R)\lesssim \rho(h).
$$
后一比较直接用 $1-\cos x\le x^2/2$。前一比较的非平凡方向在 $t\in[0,1/R]$ 平均，使用 $1-\sin(x_1/R)/(x_1/R)\gtrsim\min(1,x_1^2/R^2)$、立方对称和 $V_h(t)$ 在 $[0,\pi]$ 不减。单调性由[轴向反射谱](../../../ising-to-o-n/work/lee/goldstone.md#横向核的旋转和轴谱)给出，亦见[单频率截断](../../../ising-to-o-n/work/large-charge/frequency.md#把混合扭角估计截在观测尺度)。

取 $\beta=\beta_\chi$，$R=\lceil h^{-\gamma}\rceil$。若 $R B_h(R)>1$ 已有 $B_h(R)\ge1/R$。否则由 (1) 有 $\chi\gtrsim R^A$。又由[横向核比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，$T_h\le G/2$。取 $l=\lfloor c_0 R^{A/B}\rfloor$，$c_0>0$ 足够小，则 $\sum_{Q_l}T_h\le C l^B\le\chi/2$。从而
$$
               B_h(R)\ge\tfrac12 h^2 l^2\chi
                       \gtrsim h^2 R^{A(1+2/B)}
                       \gtrsim R^{-1} .
$$
对 $0<t\le h^\gamma$，$1/t\ge R/2$，故 $V_h(t)\gtrsim t^2 B_h(R)$。传到更大逆温度时，只须对每个固定正场、固定频率，用[相位 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)同时增加普通键。具体地在 (4) 中分别使用支于大盒的正弦、余弦速度，相加除以体积再送盒长，得 $V_h(t)$ 随 $\beta$ 不减。最后送 $t\downarrow0$ 即得 (2)。
