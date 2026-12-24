# 一枚真二荷插入时磁端均数的两步增量

**研究推导，待复核。** 在[删除一枚磁端](deletion.md)的单侧实磁源下，改由一枚真二荷标签选择格点及电荷表。插入这枚标签要连续走两步，起点表的偏置与两次按普通端点选择不相同。下面直接证明两步的总增量在此偏置下仍有确定极限。证明也适用于一个由许多真二荷组成的正窗，不需要负荷源的二阶对数导数。

## 取一枚真二荷

沿用[单侧实源](deletion.md#单侧实磁源)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W、可积二荷牛顿纪录、双向正分配及记号。令 $\alpha=1/\sqrt2$。固定 $f\ge0$ 光滑紧支，$G(f,f)=1$，$p=G*f$，$h$ 为实光滑测试，写
$$
      g=f h,\qquad q=G*g,\qquad Ph=q/p .
$$
取 $v\ge0$ 光滑紧支，不要求支于 $\{f>0\}$。这点允许在远离磁窗的地方插入标签。置
$$
         B=\frac1{\alpha R^3 b_R}\sum_i v(i/R)z_i^2,
            \qquad \Delta_i U_h=U_h(n+2 e_i)-U_h(n).
$$
把波函数的系数记为 $\psi_n=t^m C_n$，$m=\sum n_i\ge0$，其余取零。对单枚 $i$ 的权取
$$
   dI(i,n,y)=\frac1{Z_t}\,
        \frac{v(i/R)r_i^2}{\alpha R^3 b_R}
              \psi_n\psi_{n+2e_i}\,d\nu_{\rm ext}(y).
$$
这里 $Z_t$ 为[单侧抽样](deletion.md#单侧实磁源)的总质量，角源及平面外的实指数权都包含。可以去掉平面外的秩一权，证明不变。$I$ 的总质量恰为 $B$ 在相应实源自旋律下的均值 $\langle B\rangle_t$。

依次送热力学体积、格距、$t\to\infty$，有
$$
  \boxed{\qquad
     t^{-2}\|I\|\longrightarrow\int v p^2,\qquad
     t^{-2}\int[\Delta_i U_h-2 Ph(i/R)]^2\,dI\longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
因 $b_i$ 可在插入点为零，$C_{n+2e_i}>0$ 要用双向可达性。此时仍可对 $C_{n+e_i}$ 形式微分后把该点的 $b_i$ 置零，故[逐点单调性](coupling.md#固定一张表)适用，$\Delta_i$ 是一份质量二的正测度。这里尚未在同一个 $I$ 下分别确定两步。

## 两个取像恒等式

记 $\widehat Z_g=Z_g-tG(f,g)$，$\widehat Z_g^-=Z_g^--tG(f,g)$，$\mathcal U_t$ 为按 $\psi_n$ 取像的映射。写
$$
            X=\mathcal U_t\widehat Z_g
                   = U_h/t-tG(f,g),\qquad T=B+\bar B .
$$
则
$$
 \begin{aligned}
      \int \Delta_i U_h \,dI
                &= t\langle B(\widehat Z_g^--\widehat Z_g)\rangle_t ,\\
      t^{-2}\int (\Delta_i U_h)^2 \,dI
                &=\mathbb E_t[X^2\,\mathcal U_t T]
                        -\langle|\widehat Z_g|^2 T\rangle_t .
 \end{aligned}                                                       \tag{2}
$$
确实，乘回波函数的系数后，$X\psi_n$ 正好是 $\widehat Z_g\Psi$ 的第 $n$ 个系数。这份新函数仍只支于非负总电荷，因为 $\widehat Z_g$ 只增一枚或保持不变。故在 $n+2e_i,n$ 各有一份 $X$ 时，读出的是 $\langle B|\widehat Z_g|^2\rangle_t$。只在一端有一枚 $X$ 时，按所在端分别插入 $\widehat Z_g^-$ 或 $\widehat Z_g$。若一端有 $X^2$ 而另一端为空，将两端合并就给 $\mathbb E_t[X^2\mathcal U_t T]$。因为 $\langle B|\widehat Z_g|^2\rangle_t$ 为实数，展开两步增量即为 (2)。

横向真实读数 $H(y)$ 可在 (2) 的第二行右侧从 $T$ 中直接减去。确实 $\mathcal U_t H=H$，而
$\mathbb E_t H X^2=\langle H|\widehat Z_g|^2\rangle_t$
由刚才的支撑性质和 Parseval 成立。在必须先对 $H$ 截断时，最后由两边可积性撤去截断即可。

## 消去一次项

按[横向替代 (5)](../skew/mixing.md#纯平面平方可以在两端同侧换成横向真实读数)，有只读 $y$ 的 $H_{R,\epsilon}(v)$，可在格距极限后送 $\epsilon\downarrow0$，在二阶均方逼近平面磁场 Wick 平方的两倍。确切地说，取所引页中的
$2(P_\epsilon(v)+D(v)/\alpha)$。允许实源与平面外增边，固定 $t,\tau$ 时只需把平面外增边系数稍放大及用原图各固定阶的矩上界，见[强实源的横向替代](curvature.md#用真实变量乘法)。

令 $W=T-H_{R,\epsilon}(v)$。写 $\zeta$ 为零均值圆对称复高斯，协方差 $G$。在固定 $t$ 时，格距极限后再送 $\epsilon\downarrow0$，按[真二荷余核为零](../plateau/selector.md)及[实张量分解](../frequency/residual.md#等式)，下列量联合取矩极限，
$$
  \begin{aligned}
         \widehat Z_g &\ \longrightarrow\ \zeta(g),\\
         B &\ \longrightarrow\ \int v\,{:}(\zeta+t p)^2{:},\\
         W &\ \longrightarrow\ W_*=\int v\,{:}(\zeta-\bar\zeta)^2{:}.
  \end{aligned}                                                       \tag{3}
$$
确实，$T$ 的极限中两种荷分别给平移后的平方，而 $H_{R,\epsilon}$ 给 $2{:}|\zeta+tp|^2{:}$。因此 $W_*$ 不随 $t$ 变化。特别是这些次序下的 $\|W\|_2$ 有与 $t$ 无关的最终上界，不能直接对 $T$ 使用同一上界。

在记录一侧有
$$
            X^2=\mathcal U_t(\widehat Z_g^2)
                                     +\frac m{t^2}D(h,h).
$$
这是[正荷两阶导数 (2)](deletion.md#正荷的多次导数与一枚负荷)及 $F(0)=1$ 的等价形式。最后一项依上述次序再送 $t$ 到无穷时，趋于 $G(g,g)$ 于二阶均方。这里 $D$ 的总质量是一，而 $m$ 在格距极限后服从均值 $t^2$ 的 Poisson 分布。对 $\mathcal U_t W$ 用二阶收缩及 (3)，于是
$$
 \begin{aligned}
  \mathbb E_t X^2\mathcal U_t W
      &=\big\langle W\big((\widehat Z_g^-)^2+G(g,g)\big)\big\rangle_t
                                                            +o(1),\\
  t^{-2}\int(\Delta_i U_h)^2\,dI
      &\longrightarrow
       \mathbf E\, W_*\big(\bar\zeta(g)^2+G(g,g)-|\zeta(g)|^2\big)
        =4\int v q^2 .
 \end{aligned}
$$
首行再用了一次 Parseval，$\widehat Z_g^2\Psi$ 没有负总电荷。末行只用复高斯配对，两枚线性腿与 $\zeta-\bar\zeta$ 的配对分别为 $-q,q$，各项有两种连法。第一阶则直接由 (2)、(3) 得到
$$
             t^{-2}\int\Delta_i U_h\,dI\longrightarrow 2\int v p q .
$$
总质量的极限也由 (3) 得出。将测试窗 $v$ 依次换为 $vPh$ 和 $v(Ph)^2$，合并三式得到 (1)。测试带号时用两个非负窗之差。
