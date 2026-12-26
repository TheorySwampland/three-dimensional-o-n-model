# 整盒模长在有序尺度上的任意移动窗口

研究推导，待复核。三维最近邻，$N\ge2$，任意充分大偶周期边长 $L$，零场，$\beta$ 在任意正紧温区间。沿用[绕数与反集中](spread.md)的 $B=|M|^2,\ M=\bar s,\ b=\mathbb E B=\chi_L/V,\ K=\mathbb E W^2$。写
$$
        \gamma_*=\min(2,(N-1)/2),\qquad
        h=Lw,\qquad r=(1+h)\sqrt{(1+K)/L}.
$$

## 结论

任取 $0<\eta<\gamma_* /(6+2\gamma_*)$ 和 $0<\zeta<\gamma_* /(3\gamma_*+2)$。对全部 $w>0$，
$$
 \boxed{\qquad
      \sup_{a\in\mathbb R}\Pr(|B-a|\le w b)
                       \le C_{\eta,\zeta}\min(1,h^\eta,r^\zeta).
        \qquad}                                                     \tag{1}
$$
特别地，若 $\beta_L\to\beta$ 且 $m_*(\beta)=0$，则对任意固定 $A>0$，
$$
              \sup_a \Pr\!\left(\left|L(B/b-1)-a\right|\le A\right)
                                       \longrightarrow 0 .          \tag{2}
$$
这是因 $K=o(L)$，见[化学势与绕数](spread.md#反集中与最低格频)。所以在有序相的自然尺度上，整个概率质量都离开任一移动的有界区间，[相对方差的发散](spread.md#反集中与最低格频)不只是由一小份远尾产生。相反，在有序温度，[全偶宽度的矩输入](pair.md#全偶宽度的矩输入)给 $L(B/b-1)$ 的非退化极限律 $2(X_\rho-\mathbb E X_\rho)$。这里没有预设 $\mathcal D_N$ 的结构。

## 两段有权磁窗

取时间方向上相对的两个四分段，选两份非负权 $g_1,g_2$，分别支在这两个四分段的内部，最大值不超过一，层平均均大于一个固定正数，各相邻层的差至多 $C/L$。可用同一光滑函数平移半周期采样。写
$$
                      U=\frac1V\sum_x g_1(x_1)s_x,\qquad
                      V_*=\frac1V\sum_x g_2(x_1)s_x .
$$
选内部第一、二轴的平面，$P$ 为其投影，将投影向量视为复数。对 $Y=M,U,V_*$ 都有
$$
          \Pr(|P Y|<u\sqrt b)\le C_\gamma u^\gamma
                  \qquad (0<u<1,\ 0<\gamma<\gamma_*).               \tag{3}
$$
每个分量的方差由零频贡献从下控制为 $c_N b$，用[非负磁窗的投影负矩](../../../ising-to-o-n/work/non-gaussianity/cascade/radius.md)。同理，对于有界非负时间权及任一固定阶，磁窗除以 $\sqrt b$ 的矩一致有界，由单轴 Lee–Yang 乘积的次高斯上界及二点逐项非负。

更重要的是相对角 $\varphi=\arg(PU)-\arg(PV_*)$ 满足
$$
 \boxed{\qquad
      \Pr(\operatorname{dist}(\varphi,\pi\mathbb Z)\le s)
                        \le C\min(1,(s\sqrt{1+K})^{1/2}).
        \qquad}                                                     \tag{4}
$$
两份权不必关于各段中点对称。按[四段核 (5)](spread.md#从四段路径检测绕数)的同一证明，将两个插入分别换成 $e^{2\mathrm i k\arg(PU)}$ 和 $e^{-2\mathrm i k\arg(PV_*)}$，模至多一且带荷 $\pm 2k$。于是
$$
          |\mathbb E e^{2\mathrm i k\varphi}|
              \le 2\Pr(|W|\ge k)^{1/4}
              \le 2 K^{1/4}k^{-1/2}\qquad(k\ge1).
$$
小 $s$ 时取 $m\asymp 1/s$ 且 $m s\le1/4$，用 $\left|m^{-1}\sum_{j=0}^{m-1}e^{2\mathrm i j\varphi}\right|^2$ 的常数倍盖住指标，求和得 (4)。

## 有界密度代价的微转动

$J$ 为平面内正交直角转动生成元，平面外为零。分别取 $g=g_1,g_2,g_1+g_2$，按时间层施加逐点转动
$$
                s_x(t)=\exp\big(t g(x_1)J/\sqrt L\big)s_x .
$$
记 $B(t)=|\bar s(t)|^2$，$F(t)=L(B(t)-a)/b$。有
$$
 \begin{aligned}
       F'(0)&=2\sqrt L\, M\cdot J U_g/b,\\
       F''(0)&=2\big(|P U_g|^2-M\cdot P U_{g^2}\big)/b ,
 \end{aligned}                                                       \tag{5}
$$
$U_f=V^{-1}\sum_x f(x_1)s_x$。由 (3) 后的矩估计及逐项微分，
$$
         \mathbb E\sup_{|t|\le1}\big(|F''(t)|+|F'''(t)|\big)\le C . \tag{6}
$$
例如将 $\bar s(t)$ 展为一致绝对收敛的幂级数，各阶系数用 $g^j$ 的磁窗，$F$ 的第 $k\ge2$ 阶导数除去相应的 $L^{1-k/2}$ 后仍有有限阶矩的一致界。

对固定 $|t|\le1$，原律和转动后的律的两个方向密度比在对应基准律下都有任意固定阶的一致矩。事实上逐边展开两指数差，二次以上项逐构形绝对值至多 $C\sum_{x\sim y}(g(x_1)-g(y_1))^2/L\le C$。一次项为相同差权乘角流，按[角流的次高斯界 (2)](../../../ising-to-o-n/work/continuity/decouple.md#联合极限与散度)有相应的任意固定指数矩。逆变换换成 $-t$ 即可。特别对 $j=1,2$，任意 $0<p<1$，
$$
      \Pr(|F(0)|\le h,\ |F^{(j)}(0)|>\lambda)
        \le C_p\left(\int_{-1}^1
                \Pr(|F(t)|\le h,\ |F^{(j)}(t)|>\lambda)\,dt\right)^p .
                                                                    \tag{7}
$$
先对各 $t$ 用 Hölder 再积分，因转动构成同一参数的群，原点的导数在推前后正是 $t$ 处的导数。

## 只用一次导数

当 $\lambda\ge1$，(6)、(7) 给
$$
    \Pr(|F(0)|\le h,\ |F'(0)|>\lambda)
                                 \le C_p((1+h)/\lambda)^p .         \tag{8}
$$
确实除去概率 $C/\lambda$，全区间上 $|F''|\le\lambda/4$，此时若存在一点 $|F'|>\lambda$，则在整个区间同号且模大于 $\lambda/2$，所求长度至多 $4h/\lambda$。

在 $|F(0)|\le h$ 上，除去 (3) 的三个例外和 (8) 中 $g_1,g_2$ 的两个例外，有
$$
        |\sin(\arg(PM)-\arg(PU))|+
        |\sin(\arg(PM)-\arg(PV_*))|
                     \le C\lambda/(\sqrt L\,u^2).
$$
于是使用 (4) 得到
$$
    \Pr(|B-a|\le wb)
       \le C_{\gamma,p}\left[u^\gamma+
          ((1+h)/\lambda)^p+
             \left(\frac{\lambda}{u^2}
                                  \sqrt{\frac{1+K}{L}}\right)^{1/2}\right].
$$
取 $\gamma<\gamma_*$、$p<1$ 充分接近各自上限，使 $\zeta(2+1/p+2/\gamma)<1$。在 $r<1$ 时令 $u=r^{\zeta/\gamma},\lambda=(1+h)r^{-\zeta/p}$，即得 (1) 中的 $r^\zeta$ 界。

## 小于有序尺度的窗口

现在只用 $0<h<1$。对 $0<\lambda\le1$，(6)、(7) 给
$$
  \Pr(|F(0)|\le h,\ |F^{(j)}(0)|>\lambda)
            \le C_p\left[(1+\lambda^{-1})(h/\lambda)^{1/j}\right]^p
                                \qquad (j=1,2).                     \tag{9}
$$
按每个构形将 $[-1,1]$ 等分成至多 $C(1+\sup|F^{(j+1)}|/\lambda)$ 段，使各段上 $F^{(j)}$ 振荡至多 $\lambda/2$。若其中有一点超过阈值，各段上相应导数同号且模至少 $\lambda/2$，所需长度至多 $C(h/\lambda)^{1/j}$。二阶时先取 $|F'|\le\sqrt{h\lambda}$ 的一段，再对其余至多两段用一阶估计即可。计数取期望即得 (9)。

除去 (3) 中的三个小值事件，至少有一个所选 $g$ 使 $|F'(0)|$ 或 $|F''(0)|$ 大于 $\lambda=c_0u^2$，$c_0$ 为绝对小常数。否则 $PU,PV_*$ 都与 $PM$ 接近平行或反平行，故 $|(PU)\cdot(PV_*)|\ge u^2 b/2$。但因两段支撑不交，三个 $F''(0)$ 在 $g_1+g_2$ 减去 $g_1,g_2$ 后给 $4(PU)\cdot(PV_*)/b$，矛盾。代入 (9)，当 $h\le c_0u^2$ 时得
$$
                \Pr(|B-a|\le wb)
                   \le C_{\gamma,p}(u^\gamma+h^{p/2}u^{-3p}).
$$
取 $p,\gamma$ 充分接近上限且 $\eta(2/p+6/\gamma)<1$，令 $u=h^{\eta/\gamma}$，即得 (1) 其余部分。
