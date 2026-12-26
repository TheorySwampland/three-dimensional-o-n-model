# 真角流的正质量表示与动量空间的横向投影

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，沿用[原格角流](transverse.md)的键中点位移 $x$ 和整数净流协方差 $K_{ij}(x)$。记
$$
          \xi_i=2\sin(p_i/2),\qquad \ell=|\xi|^2,\qquad
          \widehat K_{ij}(p)=\sum_x K_{ij}(x)e^{-ip\cdot x}.
$$
非对角元按键中点约定，在含有指标的一根动量轴平移 $2\pi$ 时变号。

## 两种表示

存在有限正测度 $\sigma$ 在 $0<m<\infty$ 上，$\int m^{-1}d\sigma(m)<\infty$。令
$$
 \begin{aligned}
    P(x)&=\frac1{2\pi |x|}\int \frac{e^{-m|x|}}{m}\,d\sigma(m),\\
    M(s)&=\int\frac{\coth(m/2)}{s+4\sinh^2(m/2)}\,d\sigma(m),
                                                    \qquad s>0.
 \end{aligned}
$$
有 $\delta>0$ 使所有方向在远距及低动量分别满足
$$
 \boxed{\begin{aligned}
      K_{ij}(x)&=(\partial_i\partial_j-\delta_{ij}\Delta)P(x)
                                  +O(|x|^{-4-\delta}),\\
      \widehat K_{ij}(p)&=(\ell\delta_{ij}-\xi_i\xi_j)M(\ell)
                                  +O(|p|^{1+\delta}).
 \end{aligned}}                                                      \tag{1}
$$
$\Delta$ 是通常欧氏 Laplace 算子。两行余项分别可取任意固定阶的格差分和频率导数，按每阶再除一次 $|x|$ 或 $|p|$ 估计。在每条格轴上第二行误差严格为零，所有频率均成立。未假定角流的重整化单位或场极限唯一。

## 从一列横向整层配对出发

令 $j\ne1$，在 $n\ge1$ 取
$$
             c_n=-\sum_{v\perp e_1} K_{jj}(n e_1+v)
                         =\int e^{-nm}\,d\sigma(m).
$$
确实可以先在整层方片上对真实切向角流作面积平方根归一化的和，取时间转移的正谱。由[角流点态界](../../infrared/plane.md#从自旋异常指数到电流增益)及磁二点严格上幂，其零阶矩一致有界，取 $e^{-m}$ 的弱极限即得所求，$m=\infty$ 的质量不影响 $n\ge1$。同一界给 $c_n\lesssim n^{-1-\eta}$，某个 $0<\eta<1$。因此 $m=0$ 无质量，且对 $n\ge1$ 求和得到所需的 $m^{-1}$ 可积性。

在频率格轴上，由散度恒等式及绝对可和性有 $\widehat K_{ij}(0)=0$。事实上任一非零格轴频率的纵行和列都为零，再取连续极限。在第一轴上，两个切向对角元相同，混合项由反射消失。因此
$$
           \widehat K_{jj}(q,0,0)
                 =2\sum_{n\ge1} c_n(1-\cos nq)
                 =s M(s),\qquad s=2-2\cos q .
$$
末步是几何级数求和，与[横向单轴的正测度](../../ward/step.md#单步控制与泡图)一致。

## 恢复径向标量

令 $c(t)=\int e^{-tm}\,d\sigma(m)$。由[角流旋转结构 (1)](transverse.md#结论)，记其中法向标量为 $A(r)$，用横向格胞积分得
$$
 \begin{aligned}
 c(n)&=-2\pi\int_n^\infty
       \left(A(r)+\frac{r A'(r)}4+\frac{n^2A'(r)}{4r}\right)r\,dr
                                  +O(n^{-2-\delta_0})\\
     &=\pi\left(n^2 A(n)-\int_n^\infty r A(r)\,dr\right)
                                  +O(n^{-2-\delta_0}).
 \end{aligned}                                                       \tag{2}
$$
这里 $\delta_0>0$ 可缩小，格胞误差如[整面和与径向导数](transverse.md#整面和与径向导数)。圆周平均把 $x_j^2$ 换成 $(r^2-n^2)/2$。因 $|c^{(l)}(t)|\lesssim_l t^{-1-\eta-l}$，右侧主项同样，(2) 适用于所有实 $t\ge1$，余项允许固定阶导数，按同文短区间插值略缩 $\delta_0$ 即可。

对 (2) 求导、乘 $t$，主项即 $\pi(t^3 A(t))'$。在无穷远 $t^3 A(t)\to0$。所以
$$
 \begin{aligned}
      \pi t^3 A(t)
        &=t c(t)+\int_t^\infty c(r)\,dr+O(t^{-1-\delta_0})\\
        &=\int (t+1/m)e^{-tm}\,d\sigma(m)+O(t^{-1-\delta_0}).
 \end{aligned}
$$
右侧积分除以 $\pi t^3$ 即 $-2P'(t)/t$。代回真角流的径向展开得 (1) 实空间式。

## 低频精度

欧氏全空间的 $P$ 在 Fourier 侧为
$$
              \widehat P(p)=2\int
                          \frac{d\sigma(m)}{m(|p|^2+m^2)}.
$$
取光滑截止 $\chi$ 支于周期胞内，近零等于一。按[直接核的低频误差](inverse.md#直接核的低频误差)的证明，
$\chi(p)(|p|^2\delta_{ij}-p_i p_j)\widehat P(p)$
的格点系数在非零位置等于 (1) 的实空间主项加快速下降余项。对混合项只须在相应半格平移的陪集上取样，论证不变。高频截断部分微分超过三阶即绝对可积，因为乘了二次动量。

在 $p$ 靠近零点时，
$$
        (\ell\delta_{ij}-\xi_i\xi_j)M(\ell)
                 -(|p|^2\delta_{ij}-p_i p_j)\widehat P(p)
                                      =O(|p|^2).
$$
这个界允许按阶损失 $|p|^{-1}$ 的导数。确实 $0<m\le1$ 时 $\coth(m/2)=2/m+O(m)$，两个分母的差是 $O(m^4+|p|^4)$，两个二次前因子之差为 $O(|p|^4)$。各误差按 $m^{-1}d\sigma$ 积分即可。$m\ge1$ 部分为光滑函数。对近零部分作二进分片及 Fourier 分部积分，二次误差的格点系数为 $O((1+|x|)^{-5})$，每格差分再降一次幂。周期胞的其余部分在相应陪集上快速下降。

故 (1) 的频率余项有 $O((1+|x|)^{-4-\delta_0})$ 的格点系数及同样的格差分增益。它本身在零点消失，因两个表达的常数项均为零，后者用 $sM(s)\to0$。一次导数由反号对称性消去。取 $0<\delta<\delta_0<1$，则绝对 $1+\delta$ 阶矩有限，得 (1) 第二行及其一阶导数。更高阶由同一实空间系数的二进分片和格上分部求和给出。

特别，若在一列尺度上 $\widehat K_{22}(1/R,0,0)=O(1/R)$，则按 $R$ 放大的全张量在 $p/R$ 处与同一轴谱的横向投影之差趋零。是否有该尺度界，尚未由 (1) 决定。
