# 普通磁化率增长纪录上的四阶下界

**研究推导，待复核。** 三维最近邻零场铁磁 XY，取 $\beta_\chi$ 及普通自由盒极限。记
$$
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle z_x\bar z_0\rangle,
 \quad g(r)=G(re_1),\quad k(r)=\langle z_{re_1}^2\bar z_0^2\rangle .
$$
取最大范数，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G$，$a_R=X_R/R^3$。用 $f=\mathbf1_{Q_R}$、$M=\sum f_i z_i$，令
$$
 V=\langle|M|^2\rangle,\qquad
 d_R=1-\frac{\langle |M|^4\rangle}{2V^2}.
$$
给定 $0<\eta<1/2$，在二进半径 $s=2^i$ 写
$$
 A_i=s^{3/2}a_s,\qquad w_i=s^3 k(s),\qquad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)}\sqrt{w_j},\qquad b_s=s^{-3/2} V_i .
$$
$V_i$ 是[近腿估计](../../large-charge/nearleg.md)的荷二壳读数，与不带下标的磁窗方差 $V$ 区分。

## 结论

固定 $0<\sigma<1/2$，$0<\eta<\sigma$，$C_0\ge1$。只在待测半径 $R=2^n\ge2$ 要求
$$
          X_s/X_R\le C_0(s/R)^{3/2+\sigma}\qquad (1\le s\le R).       \tag{1}
$$
则有只依赖上述参数与模型的 $c>0$，使
$$
 \boxed{\qquad
       d_R\ge c(1+V_n^2)^{-(3/2-\sigma)/(\sigma-\eta)}.
       \qquad}                                                       \tag{2}
$$
这是直接估计普通磁场的负累积量。在 $\Re M$ 方差为一的单位下，负四阶累积量是 $3d_R$。不要求荷二盒和在任何一段内有正增长指数。

例如若沿任意一列满足 (1) 的半径，$V_n$ 有界，则有非高斯重构子列。反过来，若所有方差规范磁场极限的四点都满足 Wick 分解，则沿**每一列**满足 (1) 的半径都有
$$
            V_n^2\gtrsim d_R^{-(\sigma-\eta)/(3/2-\sigma)}
                    \longrightarrow\infty,\qquad d_R\ge R^{-o(1)}.      \tag{3}
$$
第二式用[荷二增长判据](../../large-charge/chargecriterion.md)的逆否命题及 $V_n^2\lesssim\sum_{Q_R}\langle z_x^2\bar z_0^2\rangle$，后者用 $k$ 递减及一范数内球。若 $\limsup\log_R X_R>3/2$，可取更小的 $\sigma$ 并在 $X_R/R^{3/2+\sigma}$ 的二进历史纪录上应用。与[大壳正密度](../../large-charge/shellfrequency.md)的区别是这里先指定普通磁化率的单个增长纪录，给出该处四阶量的数值下界。这里用到从内层到此处的几何折扣，未将 $V_n^2$ 换成 $w_n$。

## 两尺度式

先证明稍一般的版本。假设 (1) 右边的指数换成 $\rho$，其中 $3/2-\eta\le\rho\le2$。则对每个 $r=2^j\le R$，
$$
 \boxed{\quad
  1\le C\left[
    \frac{g(r)}{a_R}d_R+
    \frac{V_n}{A_n}\sum_{i=0}^{j} A_i V_i
                   +\frac{X_r}{X_R} V_n^2\right].
 \quad}                                                              \tag{4}
$$
所用的[二点位置及两尺度估计](../../infrared/scale.md)包括 $G(x)\le g(|x|)$、$g(s)\lesssim a_s$、$a_D\lesssim(s/D)a_s$ 对 $D\ge s$ 成立。对 $b$ 给非二进参数时向下取最近二进半径，$b_0=b_1$。令 $\alpha=3/2+\eta$。对 $1\le t\le s$ 有 $b_s\lesssim b_t\lesssim(s/t)^\alpha b_s$，且
$$
              b_D\lesssim (R/D)b_R\qquad (D\ge R).                    \tag{5}
$$
为证后式，按[平滑荷比 (1)](../../large-charge/chargeratio.md)取 $\mathcal A_D=\max_{1\le l\le D}(l/D)^\alpha a_l$，$\mathcal B_D$ 是把 $a_l$ 换成 $\sqrt{k(l)}$ 的最大值。固定倍率比较及 $k$ 递减给 $\mathcal B_D\asymp b_D$。由 $3-\rho\le\alpha$，$\mathcal A_R\asymp a_R$。在 $\mathcal A_D$ 中，$l\le R$ 的项至多为 $C(R/D)^\alpha a_R$，$l\ge R$ 的项至多为 $C(R/D)a_R$。故 $\mathcal B_D/\mathcal A_D\lesssim \mathcal B_R/\mathcal A_R$ 给出 (5)。

取标记区 $S=Q_{\lfloor R/2\rfloor}$。在全空间 $m_x=G_{xf}\asymp X_R$ 于 $S$，下界用 $Q_R-x$ 含有一个半径 $R/2$ 的盒。且 $V\asymp R^3 X_R$。在充分大的有限自由盒中对这些量保留固定倍数的下界，上界均可用 Ginibre 换成全空间。用[时间积分比较 (1)](response.md#有限图比较)，取 $l=\mathbf1_S$ 和截断常数 $b=C_* g(r)/X_R$，$C_*$ 足够大。则正部只可能在 $|u-x|<r$，于是送有限盒趋于无穷得到
$$
  R^3 X_R^2 \lesssim \frac{g(r)}{X_R}\,V^2d_R+
  \frac1{X_R}\sum_y H_{ff}(y)
     \max_{u\in S}\sum_{\substack{x\in S\\|x-u|<r}}
                          G(u-x) H_{xf}(y).                           \tag{6}
$$
这里 $H_{ij}(y)=\langle z_i z_j\bar z_y^2\rangle$。以下直接控制非负的全空间和，不需要对开迹本身取热力学极限。

## 在窗内及附近

对 $|y|\le4R$、$x\in Q_R$、$t=\max(1,|x-y|)$ 有
$$
          H_{xf}(y)\lesssim X_R b_t,\qquad
          H_{ff}(y)\lesssim R^3 X_R b_R .                             \tag{7}
$$
将 $u\in Q_R$ 依 $|u-y|\vee1$ 分壳。对半径 $s$ 的壳，[近腿三点式 (1)](../../large-charge/nearleg.md#任意两端的一访上界只用近端以内的荷二壳)给
$$
    H_{xu}(y)\lesssim a_{\max(t,s)} b_{\min(t,s)} .
$$
在 $s\le t$ 时用 $\sum_{s\le t}s^3 b_s\lesssim t^3 b_t$，在 $s>t$ 时用 $\sum_{s\le 8R}s^3a_s\lesssim X_R$，后式按 $\rho>0$ 的纪录假设。所有壳和按二进半径取。对 $x$ 再求和即证 (7)。

在 $x$ 的内层和中，把两个核从上放大为径向递减的 $g$ 和 $b$，第一个还截在 $|x-u|<r$。两核中心重合时卷积最大，因为逐层展开后每对同心球交集达到两者体积的较小者。因此
$$
  \max_{u\in S}\sum_{x\in S:\, |x-u|<r} G(u-x)H_{xf}(y)
       \lesssim X_R\sum_{i=0}^j A_i V_i .
$$
代入 (6) 并除以 $R^3 X_R^2$，这一区域的费用至多为 $C (V_n/A_n)\sum_{i\le j}A_i V_i$。

## 远区

在 $D\le |y|<2D$、$D\ge4R$，每根普通外腿距 $y$ 同阶于 $D$。故
$$
 H_{ff}(y)\lesssim R^6 a_D b_D,\qquad
 H_{xf}(y)\lesssim R^3 a_D b_D\quad (x\in S).
$$
内层求和只再付 $X_r$。依 (5) 与 $a_D\lesssim (R/D)a_R$，
$$
 \sum_{D\ge4R} D^3 a_D^2 b_D^2\lesssim R^3 a_R^2 b_R^2 .
$$
于是 (6) 标准化后远区至多为
$$
         C\frac{R^6 X_r}{X_R^3} R^3 a_R^2 b_R^2
         = C\frac{X_r}{X_R}V_n^2 .
$$
(6) 中四阶项标准化后至多为 $C g(r)d_R/a_R$，得到 (4)。

## 取截断距离

在原来的 (1) 下，$A_i\le C_0 2^{-\sigma(n-i)}A_n$，$V_i\le 2^{\eta(n-i)}V_n$。故 (4) 化为
$$
      1\le C\left[(R/r)^{3/2-\sigma}d_R+
                           (r/R)^{\sigma-\eta}V_n^2\right].           \tag{8}
$$
取 $r$ 为不超过 $c_1 R(1+V_n^2)^{-1/(\sigma-\eta)}$ 的最大二次幂，$c_1$ 足够小。若 $r\ge1$，把第二项移到左侧即得 (2)。若可取的半径不足一，直接在 (1) 的有限图比较中取 $b=C_*/X_R$，使正部恒零，得到 $d_R\gtrsim a_R\gtrsim R^{-3/2+\sigma}$，也蕴含 (2)。

最后，(2) 到场论的传递只用[磁场紧性](../../os/field.md)和[四阶判别](../../os/gaussian.md)。用一个在单位盒上至少为一的非负光滑紧支撑窗覆盖等权窗，按[复四点亏损逐项非负](../../switch/identity.md)保留下界，标准差按 $V$ 的平方根比较。先归一再取子列，矩一致可积，故若 $d_R$ 有正下界，就有非高斯重构子列。反向的 (3) 也按这个覆盖证明。这里未排除 $V_n\to\infty$，也没有无条件得到 (1) 的无穷列。
