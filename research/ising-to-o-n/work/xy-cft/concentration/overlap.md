# 二点平方紧性与整盒重叠的任意指数矩

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$，格胞常值场 $\phi_a$。假设沿所取一列光滑磁窗收敛，且在每个有界盒 $D$ 上
$$
     G_a(x,y)=E\phi_a^1(x)\phi_a^1(y),\qquad
                \{|G_a|^2\}\text{ 在 }D^2\text{ 上一致可积}.         \tag{1}
$$
再假设在每个立方体 $D$，极限同色正窗的增压满足
$$
              \log E e^{t\Phi^1(\mathbf1_D)}=o(t^2),
                         \qquad t\to+\infty .                         \tag{2}
$$
[非高斯伸缩协变子列](../coboundary/power.md#结论)在 $1<2\Delta<2$ 自动给 (2)。此时 $2\Delta<3/2$ 仍未单独给出 (1)，[非零全列](../endpoint/strict.md#结论)则两者皆有。此处可以只取一条子列，(1) 不要求局部 $L^{2+\epsilon}$ 有界，(2) 也不要求固定幂增益。

## 结论

令 $\phi'_a$ 为独立副本，$Z_a=\int_D\phi_a(x)\cdot\phi'_a(x)\,dx$。则
$$
        \boxed{\quad
                  \lim_{n\to\infty}\sup_a\frac{\|Z_a\|_n}{n}=0,
                  \qquad
            \sup_a E e^{t|Z_a|}<\infty\quad (t<\infty).
        \quad}                                                       \tag{3}
$$
因而对任意 $\epsilon>0$、任何原格 $F_a\in L^2$，有
$$
        \left\|E[F_a\phi_a^{\otimes n}]\right\|_{L^2(D^n)}
                \le C_{\epsilon,D}\,\epsilon^n\sqrt{n!}\,\|F_a\|_2 ,
                                                                      \tag{4}
$$
含两色求和，常数与 $n$ 和格距无关。这里 $F_a$ 无支撑限制。对整盒任意固定精度白噪声报告，分子算子从原场 $L^2$ 到纯噪声任意有限 $L^p$ 一致有界。这个估计对[薄带报告的一点正矩](../pressure/report.md#结论)改用 (2) 提升到任意阶，无需[原格严格幂](../arm/moment.md#全阶与报告)。

## 单份正窗

可将 $D$ 补到一个立方体，以下只证立方体。置 $X_a=\int_D\phi_a^1$，$P_a(t)=\log E e^{tX_a}$。由 (1) 和 Wick，有限 $t$ 的矩母函数收敛到极限。具体地，指示窗由光滑窗逼近，二阶误差由一致 Hilbert–Schmidt 界乘窗的 $L^2$ 误差平方控制，各阶用逐项正配对。有界盒上正窗方差一致有界，故可传指数。

由[正窗响应](../../lee/response.md#单点谱表示)，$P_a'(t)/t$ 在 $t>0$ 不增。因此
$$
       \frac{P_a(t)}{t^2}
                =\int_0^1 u\,\frac{P_a'(ut)}{ut}\,du
$$
也不增。可先在自由有限图使用，再取耗尽。给定 $\eta>0$，由 (2) 选定一个 $T$，再用固定 $T$ 的收敛，得对足够小的格距同时有 $P_a(t)\le\eta t^2$，$t\ge T$。余下有限个格距的正窗本身有界。增大常数，可对所有 $a,t\in\mathbb R$ 写为 $P_a(t)\le C_\eta+\eta t^2$，这里 $a$ 只取所给格距列。指数 Markov 并积分尾界，得
$$
                   \lim_{n\to\infty}\sup_a
                           \frac{\|X_a\|_n}{\sqrt n}=0 .             \tag{5}
$$

## 只放大一份配对

对偶数 $n$，写 $S_n$ 为全第一色核，$W_n=\sum_\pi\prod_{ij\in\pi}G_a(x_i,x_j)$ 为完全配对和。每个实颜色核都在 $[0,S_n]$ 内，可由[分量比较](../../os/cluster.md#分量不等式)、同色 Ginibre 得到。也可把正弦余弦展开为角荷，用各荷矩非负直接取绝对值。故
$$
            E Z_a^n\le 2^n\int_{D^n} S_n^2
                         \le 2^n\int_{D^n} W_n S_n .
$$
截断 $G_a\le M+R_a$，$R_a=(G_a-M)_+$。置
$$
               Q_a=\int_{D^2}R_a(x,y)\phi_a^1(x)\phi_a^1(y)\,dx\,dy .
$$
对固定配对 $\pi$，由于只把第一份矩放大到配对和，第二份矩未动，立即有
$$
        \int_{D^n} S_n\prod_{ij\in\pi}(M+R_a(x_i,x_j))
                            = E(M X_a^2+Q_a)^{n/2}.                  \tag{6}
$$
无需 $R_a$ 为正定核。取偶数 $l\ge n/2$ 且 $l\le n$，由 Cauchy 及普通 Wick，
$$
       E Q_a^l\le\|R_a\|_2^l\|S_{2l}\|_2
               \le\|R_a\|_2^l(2l-1)!!\,\|G_a\|_2^l .
$$
由 (6) 及配对数的 $n$ 次根至多 $\sqrt n$，
$$
          \frac{\|Z_a\|_n}{n}
               \le 2\left(
                     M\frac{\|X_a\|_n^2}{n}
                            + C\|R_a\|_2\|G_a\|_2\right)^{1/2}.      \tag{7}
$$
先按 (1) 固定 $M$ 使第二项任意小，再由 (5) 送 $n$ 趋于无穷。奇数阶用下一偶数阶。通常的指数级数即给 (3)。若 $D$ 只是有界可测子集，偶阶的 $E Z_a^n$ 由较大立方体的同阶矩控制，因其等于各色核在 $D^n$ 上的平方积分。

最后以 $F'_a$ 为同一独立副本上的相应变量，
$$
           \left\|E[F_a\phi_a^{\otimes n}]\right\|_2^2
                 =E[F_a\overline{F'_a} Z_a^n]
                 \le\|F_a\|_2^2\,\|Z_a\|_{2n}^n ,
$$
由 (3) 得 (4)。

## 报告与固定步长差分

令 $Y_a=A\phi_a|_D+W$，$A<\infty$ 固定，$\gamma$ 为纯噪声，$p_a$ 为报告相对密度。对 $p_a E[F_a\mid Y_a]$ 用 (4) 估计第 $n$ 阶 Hermite 投影，再用超收缩，费用至多 $C_{\epsilon,D}(A\epsilon\sqrt{p-1})^n\|F_a\|_2$，$p\ge2$。因此高阶尾在 $L^p(\gamma)$ 中以任意几何率一致收敛。特别地 $p_a$ 的任意固定正矩一致有界，[反超收缩](../arm/report.md#整盒报告的负矩)也给全部固定负矩。于是
$$
             \|E[F_a\mid Y_a]\|_{L^p(\mathcal L(Y_a))}
                             \le C_{D,A,p}\|F_a\|_2 .
$$
任意线性报告的系数算子范数至多 $A$，且各行在 $D$ 内时，均可由整盒降级，条件均值结论保持。

若 $G_a$ 还局部强收敛于二点核，且 $(F_a,\phi_a)$ 联合收敛、$\sup_a\|F_a\|_2<\infty$，由[整盒紧性](../pressure/report.md#结论)分子和密度均在某个 $L^{1+\delta}(\gamma)$ 中强收敛。插值得任意有限阶强收敛，结合负矩可对商同样操作。因此[任意有界局部读数的外预测差分 (3)](rigid.md#差分及原格的固定窗口)在该条件下直接适用于**原格每一格都读**，$D=\{1\le |x|_\infty\le L\}$。对每个固定物理步长差，取任一联合聚点逐项传递，所得上极限与该式相同。由降级，原格表长和行窗甚至可随格距变化。对这一有界读数的差分传递，其实只需上述整盒紧性和有界性。式 (3)、(4) 的增益在于各阶混沌、积分换权和无界根读数也可一并控制。
