# 一个坐标任意重权时的共端点正响应

取任意有限铁磁单位球面图，$N\ge3$。记零场测度为 $\mu_0$，固定方向 $e$，写
$$
 X_i=e\cdot s_i,\qquad g_{ij}=\mu_0(s_i\cdot s_j).
$$
沿 $e$ 加任意实场 $h$，且 $h_i=0$，所得概率记为 $\mu_h$。令 $L=\sum_a|h_a|$。下列常数只依赖于 $N$，与图、耦合和顶点位置无关。

**定理。** 存在 $c_N>0$ 和 $C_N<\infty$，当 $L\le c_N$ 时，在整个闭区间 $[-1,1]$ 都有
$$
 \boxed{\qquad
  \left|\frac{d}{dx}\mu_h(X_j\mid X_i=x)-g_{ij}\right|
            \le C_N L g_{ij}\le \tfrac12 g_{ij}.
       \qquad}                                                       \tag{1}
$$
条件均值取下面的连续版本，端点用单侧导数。因此在 $i$ 还可施加**任意**实场，甚至任意改写 $X_i$ 的边缘分布，只保持给定 $X_i$ 的条件律。对所得概率 $\mu$，
$$
 \boxed{\quad
 \operatorname{Cov}_\mu(X_i,X_j)\ge
             \tfrac12 g_{ij}\operatorname{Var}_\mu(X_i).\quad}          \tag{2}
$$
更一般地，可将左边第一项 $X_i$ 换成任意有界不减 $f(X_i)$，同时把右侧方差换成 $\operatorname{Cov}_\mu(f(X_i),X_i)$。这由 (1) 对 $X_i$ 的两次独立抽样作差得到。

在零场图上固定共同端点 $o$ 的方向，余图以 $J_{oa}$ 为同轴场。故只要 $\sum_{a\ne i}J_{oa}\le c_N$，两键 $oi,oj$ 就正关联，$J_{oi}$ 可任意大。式 (2) 的 $g_{ij}$ 取在删根后的零场图上。这里要求允许任意重权的点本身是一个测量点。与[单键和整组星边](bridge-index.md)相比，这里是逐点结论，余场范围没有取到 $\sqrt N$。

## 整函数的单虚坐标控制

令 $Z(h)=\mu_0(e^{h\cdot X})$，$Q(h)=ZZ_{ij}-Z_i Z_j$，下标是场偏导。首先需要
$$
 |Q(b+\mathrm i v\mathbf e_k)|
       \le A g_{ij}\exp(B\|b\|_1)
        \qquad (b\text{ 实},\ v\in\mathbb R).                         \tag{3}
$$
$A,B$ 及以下允许增大的常数只依赖 $N$。这是[小总场估计](cubic/axial.md#逐坐标复化与二次误差)中单虚坐标界的线性指数版本。

写 $D=\|b\|_1$。给定 $X_k=x$，令 $m_a(x)=\mu_b(X_a\mid X_k=x)$，条件纵向协方差为 $H_{ij}(x)$。由[条件协方差支配](cubic/axial.md#实导数的估计)，在此只须以单点对数凹权 $\exp(-n(X_k-x)^2)$ 逼近条件化，故[余维二比较](../ising-ii/lorentz.md#任意分量数的协方差支配)适用于 $N\ge3$，从而
$$
 \int |H_{ij}(x)|\,d\mu_b(x)
       \le\mu_b(Y_iY_j)\le e^{2D}g_{ij}/N ,
$$
其中 $Y$ 垂直于 $e$。第二步可先给定除 $Y$ 符号外的全部数据，条件 Ising 二点非负，实场只改这些数据的权。又有
$$
 \sup_x |m_a(x)-m_a(0)|\le(\pi/2)e^{2D}g_{ak}.
$$
具体地，固定 $s_k=x e+\sqrt{1-x^2}\,e_Y$，绕这个平面转动，均值的角导数模由[算子范数支配](../ising-ii/lorentz.md#共同余维二时的全矩阵上界)至多为给定方向下的 $\langle Y_a\rangle/\sqrt{1-x^2}$，见[单点旋转](cubic/axial.md#横向链与单点旋转)。$N=3$ 时转动的平面占了两个维数，此步改用[斜场微分比较 (7)](../ising-ii/semicircle.md#圆周和三分量的另一种微分证明)，其中沿 $Y$ 的场为 $J_{k\ell}\sqrt{1-x^2}$，零值由连续性处理，除以 $\sqrt{1-x^2}$ 后得同一界。该比值在零场恰为 $g_{ak}$。实场引入至多 $e^{2D}$ 的因子，因为给定其余数据后 $Y$ 符号为边界非负的铁磁 Ising，未归一化均值的条件项非负。$a=k$ 时直接有 $m_k(x)=x$。

取 $X_k$ 边缘的两次独立抽样 $x,x'$。除以 $Z(b)^2$ 后，(3) 左边的复数取模前为
$$
 \mathbb E\left[e^{\mathrm i v(x+x')}
       \left(H_{ij}(x)+\tfrac12[m_i(x)-m_i(x')][m_j(x)-m_j(x')]\right)\right].
$$
结合 $Z(b)\le e^D$ 和[单点传递](pin.md) $g_{ik}g_{jk}\le g_{ij}$，得到 (3)。

## 允许虚坐标数随阶数增长

若实向量 $w$ 的支撑至多有 $m\ge1$ 个点，则
$$
 |Q(b+\mathrm i w)|\le A g_{ij}
       \exp\{B\|b\|_1+C(m-1)\|w\|_1\}.                               \tag{4}
$$
归纳起点为 (3)。若有至少两个非零坐标，分为两个非空不交组 $w=w_1+w_2$。记 $U=\|w\|_1$，$\theta=\|w_1\|_1/U$。在竖带 $0\le\Re z\le1$ 取
$$
 Q\left(b+\mathrm i z w_1/\theta+\mathrm i(1-z)w_2/(1-\theta)\right)
          \exp\{U(z-\theta)^2\}.
$$
边界虚部至多 $m-1$ 个非零坐标，范数恰为 $U$。实部场范数至多 $\|b\|_1+2U|\Im z|$。因 $1+2B|y|-y^2\le1+B^2$，可取 $C=1+B^2$。带内有界由自旋有界和高斯衰减直接得到。三线定理在 $\theta$ 给出 (4)，保持 $A,B$ 不变。

## 通过实参数恢复条件密度的矩

取 $0<\rho<\log(3/2)$ 固定。对实 $z\ge0$ 和复向量 $h$ 记
$$
 F(z,h)=Z(h+z\mathbf e_i),\qquad
 R(z,h)=F(0,h)\,\partial_{h_j}F(z,h)-\partial_{h_j}F(0,h)\,F(z,h).
$$
若 $\sum_a |h_a|\le\rho$，有
$$
 |F(z,h)-F(z,0)|\le(e^\rho-1)F(z,0),\qquad
 1\le F(z,0)\le e^z .
$$
分母在整段实 $z$ 上离零，故
$$
 R(z,h)=F(0,h)F(z,h)\int_0^z
           \frac{Q(h+r\mathbf e_i)}{F(r,h)^2}\,dr.                     \tag{5}
$$
对于支撑至多 $n\ge1$ 个点的 $h$，(4)、(5) 给出
$$
    \sup_{0\le z\le n+1}|R(z,h)|\le C_1^n g_{ij}.                      \tag{6}
$$

用多指标 $\alpha$，$n=|\alpha|\ge1$。仅保留 $\alpha$ 支撑内的变量，各取复圆盘半径 $\rho\alpha_a/n$。对 (6) 作 Cauchy 估计得
$$
 \left|[h^\alpha]R(z,h)\right|
     \le C_2^n\,\frac{n!}{\alpha!}\,g_{ij}\qquad(0\le z\le n+1).        \tag{7}
$$
这里用了 $n^n\le e^n n!$ 和 $\alpha_a!\le\alpha_a^{\alpha_a}$。保留多项式系数 $n!/\alpha!$ 使常数与图的点数无关。

令 $\nu_N$ 是零场 $X_i$ 的边缘，等于单位球面第一分量分布。记
$$
 B(x,h)=\mu_0(e^{h\cdot X}\mid X_i=x),\qquad
 A(x,h)=\mu_0(X_j e^{h\cdot X}\mid X_i=x),
$$
并置
$$
 P(x,h)=Z(h)A(x,h)-Z_j(h)B(x,h),\qquad P_\alpha(x)=[h^\alpha]P(x,h).
$$
有 $R(z,h)=\int e^{zx}P(x,h)\,d\nu_N(x)$。每个 $P_\alpha$ 都是次数至多 $n+1$ 的实多项式。事实上给定整个 $s_i$ 以后，零场下的 $n$ 个方向投影乘积取条件均值，只可能给 $e\cdot s_i$ 的次数至多 $n$ 的多项式。可将 $e$ 分为平行分量和正交分量，后者的奇次项消失，偶次项只给 $1-x^2$ 的幂。插入 $X_j$ 再增一次。常数项 $P_0(x)=g_{ij} x$。

### 多项式的恢复

若实多项式 $p$ 的次数至多 $d\ge1$，则
$$
 \|p\|_{\infty,[-1,1]}\le C_3^d
              \max_{0\le k\le d}\left|\int p(x)e^{kx}\,d\nu_N(x)\right| .
                                                                         \tag{8}
$$
右侧只用整数 $k$。假设 $p$ 不恒零。取其在 $(-1,1)$ 的全部变号根 $a$，令
$$
 T(x)=\pm\prod_a(e^x-e^a),
$$
选符号使 $pT\ge0$。作为 $e^x$ 的多项式，$T$ 的系数绝对值之和至多 $(1+e)^d$。另一方面，对全部复数 $r$，
$$
 \int\log|x-r|\,d\nu_N(x)
       \ge \log\max_{|x|\le1}|x-r|-C_4 .
$$
当 $|r|\ge2$ 时由最大最小距离之比至多三得到。其余情形用 $\nu_N$ 密度有界、$\log|x-\Re r|$ 的负部一致可积。对 $p$ 全部根逐个应用，再用 $|e^x-e^a|\ge e^{-1}|x-a|$，得
$$
 \int \log|pT|\,d\nu_N\ge \log\|p\|_\infty-C_5 d .
$$
Jensen 下界与 $T$ 的系数上界合用即得 (8)。

## 取导和重权

由 (7)、(8) 和一元多项式 Markov 不等式，
$$
 \|P_\alpha\|_\infty+\|P_\alpha'\|_\infty
       \le C_6^n \frac{n!}{\alpha!}g_{ij}\qquad(n\ge1).
$$
因此对充分小的 $L$，$\|P(\cdot,h)-g_{ij}x\|_{C^1}\le C_7 Lg_{ij}$。同理 $B$ 的 $n$ 次系数在 $[-1,1]$ 上至多 $1/\alpha!$，次数至多 $n$，故 $\|B(\cdot,h)-1\|_{C^1}\le C_8 L$。实轴上 $Z(h),B(x,h)\ge e^{-L}$，且 $|Z(h)-1|\le e^L-1$。代入
$$
 \mu_h(X_j\mid X_i=x)-\mu_h(X_j)
              =\frac{P(x,h)}{Z(h)B(x,h)}
$$
便证 (1)。整个论证允许任意实符号的余场，$g_{ij}=0$ 时给恒零的导数，并未用它作分母。

## 任意有界余场的一致上界

还有一个不限 $L$ 小的版本。对任意 $L<\infty$ 存在只依赖 $N,L$ 的有限常数 $C_N(L)$，使得
$$
 \boxed{\quad
  \|\partial_x\mu_h(X_j\mid X_i=x)\|_\infty\le C_N(L) g_{ij},
 \qquad
  |\operatorname{Cov}_{\mu}(X_i,X_j)|
          \le C_N(L) g_{ij}\operatorname{Var}_\mu(X_i).
  \quad}                                                             \tag{9}
$$
这里仍允许 $X_i$ 的边缘任意重权，且 $L$ 不计该点的权。此界本身没有给出 $L$ 大时的符号。

### 选择一条射线和一个圆周

先证一个一复变量事实。设 $f$ 在 $|z|\le8r$ 解析，$r>0$，$M\ge1$，
$$
              \max_{|z|\le8r}|f(z)|\le e^M,\qquad |f(0)|\ge e^{-M}.
$$
则有半径 $s\in[r,2r]$ 及一条由原点至 $|z|=s$ 的直线段，使得在整个圆周和这条线段上都有 $|f|\ge e^{-C M}$，$C$ 是绝对常数。

缩放到 $r=1$。取 $4<R<5$，圆周不含零点。Jensen 公式在半径八给出 $R$ 内的零点 $a$ 按重数计至多 $C M$ 个，且 $\sum_a\log(8/|a|)\le 2M$。将 $f$ 除以这些零点在半径 $R$ 圆盘内的 Blaschke 因子
$$
                   b_a(z)=\frac{R(z-a)}{R^2-\bar a z}.
$$
所得无零函数 $f_0$ 有 $\log |f_0|\le M$ 且 $\log |f_0(0)|\ge-M$，对 $M-\log |f_0|$ 用 Harnack 不等式，知 $|z|\le2$ 时 $\log|f_0|\ge-C M$。此盘内 $|b_a(z)|\ge|z-a|/7$。在半径 $s$ 的圆上距离至少 $|s-|a||$，在角度 $\theta$ 的射线上距离至少 $|a|\,|\sin(\theta-\arg a)|$。前一界对 $s\in[1,2]$ 取负对数平均有统一上界，后一界对 $\theta$ 取负对数平均至多 $\log(8/|a|)+C$。对全部因子求和后分别选取 $s,\theta$ 即得结论。

### 高阶系数的改进

在 (4) 的归纳中按支撑点数均分两组，则 $m-1$ 可换成 $\lceil\log_2 m\rceil$。另有一个特殊虚坐标 $i$ 时，在第一次分组中单独取出 $i$。若其余虚坐标的支撑数至多 $n$、范数为 $U$，$i$ 上为 $v$，则
$$
 |Q(b+\mathrm i v\mathbf e_i+\mathrm i w)|
       \le A g_{ij}\exp\{B\|b\|_1+C'(|v|+U\log(2n))\}.                 \tag{10}
$$
这里 $w_i=0$，$n\ge1$。为细说权重，在两非空组间仍取 $\theta=|v|/(|v|+U)$。与 (4) 不同，保留三线定理中两侧对数界的权 $\theta,1-\theta$。在 $i$ 单独虚化的一侧无支撑代价，另一侧的代价 $C\lceil\log_2 n\rceil(|v|+U)$ 乘 $1-\theta$ 后只剩 $C\lceil\log_2 n\rceil U$。高斯衰减和实部平移的总代价仍至多 $C(|v|+U)$。两组有空组的情形直接由原估计得到。

任取实向量 $a$，$a_i=0$，$\|a\|_1\le1$，支撑数至多 $n$。设
$$
 r_n=n/\log(2n),\qquad h=\zeta a .
$$
对 $\zeta\mapsto F(0,\zeta a)$ 用上述圆周结论，取 $r=r_n$，因模至多 $e^{8r_n}$ 且原点值为一，得到半径 $s\in[r_n,2r_n]$ 的圆周，其上 $|F(0,h)|\ge e^{-C n}$。对这条圆周上的每个 $\zeta$，再对 $z\mapsto F(z,h)$ 使用同一结论，取 $r=n+1$。在八倍盘上模至多 $e^{8(n+1)+2r_n}$，故在选得的射线段和圆周上 $|F(z,h)|\ge e^{-C' n}$。在这些路径上 (10) 给
$$
                       |Q(h+z\mathbf e_i)|\le e^{C'' n}g_{ij}.
$$
式 (5) 沿射线段接圆弧积分合法，因为整条路径上分母不为零。路径长至多 $C n$。因此在选得的整个 $z$ 圆周上 $|R(z,h)|\le e^{C''' n}g_{ij}$。$R$ 自身是整函数，最大模原理把该界传到 $|z|\le n+1$，不受盘内 $F$ 的零点影响。最后对 $\zeta$ 作 Cauchy 估计，得到
$$
      \sup_{0\le z\le n+1}|[\zeta^n]R(z,\zeta a)|
                 \le (C/r_n)^n g_{ij}.                              \tag{11}
$$

右边同样控制对应的对称 $n$ 线性式在任意 $n$ 个坐标向量上的值，只多付 $n^n/n!\le e^n$。确实按极化公式，这些值是把 $a$ 取成 $n$ 个带号坐标向量的平均，对全部符号再乘符号积作平均，最后乘 $n^n/n!$。这样的 $a$ 正好满足 (11) 的支撑和范数要求。于是 (7) 中的 $C_2^n$ 可改为 $(C/r_n)^n$。沿用 (8) 和 Markov 不等式，得到
$$
 \|P_\alpha\|_{C^1}\le
           \left(\frac{C\log(2n)}{n}\right)^n \frac{n!}{\alpha!}g_{ij}
                  \qquad(n=|\alpha|\ge1,\ \alpha_i=0).
$$
这可对任意有限 $L$ 绝对求和。结合 $B$ 的原始系数界和 $Z(h),B(x,h)\ge e^{-L}$，证得 (9)。
