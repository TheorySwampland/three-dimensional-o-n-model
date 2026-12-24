# 以单键点积配准的 Ising 上界

研究推导，待复核。对任意有限无自环图的零场 XY，在每条边另取一条 Ising 键，使两种模型分别只留这一条边时点积相同。则任意总荷为零的整数 Fourier 矩，都不超过 Ising 中相应的奇偶矩。记边强 $J_e\ge0$，令

$$
  t_e=\frac{I_1(J_e)}{I_0(J_e)},\qquad K_e=\operatorname{arctanh} t_e.
$$

具体结论为

$$
   \boxed{\qquad
       \langle e^{\mathrm i\sum_x p_x\theta_x}\rangle_{\rm XY,J}
             \le \Big\langle\prod_{x:p_x\ {\rm odd}}\sigma_x
                                  \Big\rangle_{\rm Ising,K}.
      \qquad}                                                       \tag{1}
$$

对共同正场可在两图加相同鬼点，场键也照此换算。只含单边时已不能逐边普遍减小这个 $K_e$。对普通二点，该式可和 [Aizenman–Simon 的比较](https://doi.org/10.1016/0375-9601%2880%2990493-4)对照。后者用 $J_e/2$ 作相应 Ising 强度。这里 $K_e<J_e/2$ 对 $J_e>0$ 成立。事实上 $r=I_1/I_0$ 满足 $r'=1-r/J-r^2$，$s=\tanh(J/2)$ 满足 $s'=(1-s^2)/2$。在 $r=s$ 的正点由 $J<\sinh J$ 有 $r'<s'$，原点右侧 $s-r=J^3/48+O(J^5)$。

## 边区间的中心计数

边固定方向一次。给定非负整数 $l_e$，每边允许取

$$
                   -l_e,-l_e+2,\ldots,l_e-2,l_e
$$

中的任一个，赋值 $n$ 的散度是出减入。记 $N_l(q)$ 为散度 $q$ 的赋值数。若所有点的入射 $l_e$ 之和均为偶数，则

$$
                  N_l(q)\le N_l(0).                                  \tag{2}
$$

这也见本单元的[容量记录式 (1)](../xy/interval.md#对称区间与减去闭流)，该文还给出等号判据。证明借用[两列定向的归纳](../../../ising-to-o-n/work/xy-threshold/dormant/midpoint.md#只有一对奇点)，此处每个允许的整数只计一次。先将每条边展开为 $l_e$ 份，逐分量取 Euler 圈定向再相加，得 $N_l(0)\ge1$。对两份散度同为 $q$ 的赋值 $n,n'$，用 $m=(n-n')/2$，$s=(n+n')/2$。固定零散度的 $m$，$|m|\le l$，则 $s$ 逐边恰可取上面的区间把 $l$ 换成 $l-|m|$ 所得的值，故

$$
                N_l(q)^2=\sum_{\operatorname{div}m=0,\ |m|\le l}
                                             N_{l-|m|}(q).
$$

由于 $|m|$ 的点度都是偶数，除 $m=0$ 一项外均可沿 $\sum l_e$ 归纳，得
$(N_l(q)-N_l(0))(N_l(q)+N_l(0)-1)\le0$，证毕。

于是对逐边任意非负可和权 $a_e(j)=a_e(-j)$，只要它们在 $j\ge0$ 上不增，就有

$$
        \sum_{\operatorname{div}n=q}\prod_e a_e(n_e)
                \le \sum_{\operatorname{div}n=0}\prod_e a_e(n_e).     \tag{3}
$$

逐边写成中心整区间 $[-k,k]$ 指标的非负组合，将每个支持和散度都乘二，便可用 $l_e=2k_e$ 的 (2)。

## 按合计奇偶分组

删掉零强度键，设各 $J_e>0$。写 $b_e(j)=I_{|j|}(J_e)/I_0(J_e)$。先将 (1) 两端各自的分母乘到另一侧。展开 XY 为整数净流 $n$，权为 $\prod b_e(n_e)$。Ising 展开为二元表 $A_e\in\{0,1\}$，权为 $\prod t_e^{A_e}$，散度在模二下计算。两边都可按

$$
                       B_e=A_e+n_e\pmod 2
$$

分组，其中 $\operatorname{div}B=p\pmod2$。给定 $B,n$ 后 $A$ 唯一。左、右的该组分别是同样的边权

$$
              a_e(j)=b_e(j) t_e^{\mathbf1_{j\not\equiv B_e\pmod2}}
$$

在 $\operatorname{div}n=p,0$ 上的和。$I_{j+1}/I_j$ 对 $j\ge0$ 不增，例如用[两角公式](ladder.md#细分梯子的传递算子)中对 $I_j^2-I_{j-1} I_{j+1}$ 的积分。故 $a_e(j+1)/a_e(j)$ 至多为 $t_e^2$ 或一。由 (3) 逐组比较完成证明。该步只用了 $b_e(0)=1$ 和 $b_e(j+1)\le t_e b_e(j)$，所以也覆盖具有这种 Fourier 系数的其它边核。

## 三维数值推论

三维最近邻取本文单位边规范。引用 [Qiu 预印本的定理 1.1 及第 5 节](https://arxiv.org/pdf/2611.31872v1#page=3)，在 $e^{2K}$ 略大于下列 $r_-$ 的一段区间内，Ising 的偶环面磁化率有统一上界，

$$
 r_-=\frac{275442362401406827838944754146320499627}
                {178669509598593172161055245853679500373}.
$$

该输入包含原论文的计算机辅助有限证书，这里不另行复核。由于 $I_1(\beta)/I_0(\beta)$ 连续递增，用 (1) 和 Ising 单调性得到

$$
                \boxed{\quad 0.4362676<\beta_*\le\beta_c<0.477 .\quad}
$$

上界由[全部法向分量](normal.md)给出。下界所需的有理数比较可在本目录执行 `uv run --no-project python -B -` 并给入

```python
from fractions import Fraction as F
from transfer import bessel_bound

b = F("0.4362676")
r = F(275442362401406827838944754146320499627,
      178669509598593172161055245853679500373)
assert bessel_bound(1, b)[1] / bessel_bound(0, b)[0] < (r - 1) / (r + 1)
```

(1) 只给出由 Ising 向 XY 的可和侧比较。没有得到可将 Ising 有序性反传给 XY 的估计。
