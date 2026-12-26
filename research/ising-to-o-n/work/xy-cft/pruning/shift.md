# 不同典型磁场的涂抹差至少按正幂增长

**条件定理，研究推导待复核。** 取[消失矩恢复](lift.md)的三维自由 XY 的非零全格距极限 W，仍记 $Z$ 为复磁场，$1<q=2\Delta<D_2<3/2$，$\alpha=D_2-q$。对单实色及曲面的[任意可积扰动](../locality/recovery.md)已有定性恢复和任意小梯度。这里使用两色同号平方，取得**涂抹差的定量下界**，只需二点及四点。

取开集 $\mathcal O$ 和紧含其中的有理开盒 $K$。取[同号与异号估计 (2)](lift.md#同号与异号的两个尺度)所用的光滑概率窗，下标表示卷积。记
$$
   \rho_*=\frac{\alpha}{\Delta+\alpha},
   \qquad s_*=(1-\rho_*)\Delta=\frac{\Delta^2}{D_2-\Delta}.
$$
存在同一满测度样本集 $\mathcal A$。若 $Z,Z'\in\mathcal A$ 在 $K$ 上不等，则对任意 $s>s_*$，
$$
 \boxed{\quad
       \lim_{n\to\infty}2^{-n\eta}\,
          \|Z'_{2^{-n}}-Z_{2^{-n}}\|_{H^s(K)}
                         =\infty \qquad(0<\eta<\eta_s) .
       \quad}                                                       \tag{1}
$$
这里可取
$$
        \eta_s=\min\{\rho_*\Delta/2,\ s-s_*,\ \rho_*\Delta s\}>0 .
$$
例如 $s\ge\Delta$ 时，任意 $\eta<\alpha\Delta/(2(\Delta+\alpha))$ 都可取。结论不预定两份场的耦合。若两份样本在开集上之差已属于某个 $H^s_{\rm loc}$，$s>s_*$，则必须相等。特别地，协方差相同的高斯场的非零 Cameron–Martin 位移使真磁场律互奇，只要求该位移在开集上不为零。确实全空间协方差的谱密度正比于 $|\xi|^{q-3}$，其平方根作用于 $L^2$ 的像在局部属于 $H^{(3-q)/2}$，而 $(3-q)/2>\Delta$。低频部分由 $|\xi|^{q-3}$ 在零点可积给局部光滑函数。

## 同一满测度集

只需证明 $s_*<s<1$ 的有理数情形并取可数交，再由 Sobolev 嵌入得到所述范围。固定 $0<\rho<\rho_*$，取 $\epsilon=2^{-n}$、$h=\epsilon^\rho$。在 $K$ 内给定紧支光滑测试 $f$，取 $K_0\Subset K$ 包含其支撑及固定小邻域。以下各估计均可对任意固定 $\delta>0$ 在同一组典型样本上取得，常数允许依赖样本，$\rho,\delta$ 先取有理数，测试只用可数稠密组。

置 $c=E|Z_1(0)|^2$。有
$$
 \begin{aligned}
  \|h^\Delta Z_h\|_{L^\infty(K_0)}
       &\lesssim\epsilon^{-\delta},\\
  \|(Z_\epsilon^2)_h\|_{L^1(K_0)}
       &\lesssim\epsilon^{-\delta}\epsilon^\alpha h^{-D_2},\\
  \big\|f(h^q\overline{Z_h}(Z_\epsilon)_h-c)\big\|_{H^{-s}(\mathbb R^3)}
       &\lesssim\epsilon^{-\delta}(h^{qs/2}+\epsilon/h).
 \end{aligned}                                                      \tag{2}
$$
第一条把 $K_0$ 分成 $O(h^{-3})$ 个尺度 $h$ 小盒。每盒归一后的光滑涂抹及固定阶导数均有任意固定阶矩，取局部 Sobolev 上界和足够高矩。第二条用[细平方的大窗界 (3)](lift.md#同号与异号的两个尺度)。第三条先把 $(Z_\epsilon)_h$ 换成 $Z_h$，在 $L^2(dx\,d\Pr)$ 中的代价为 $O(\epsilon/h)$，由放大窗单位下的光滑差及四阶配对上盖可知。余下 $f(h^q|Z_h|^2-c)$ 在空间 $H^{-2}$ 内的二阶均值根至多 $C h^q$，这是对 $f(x)e^{-\mathrm i\xi x}$ 用[异号估计 (2)](lift.md#同号与异号的两个尺度)，再对 $\xi$ 积分。在空间 $L^2$ 内的二阶均值根有界，两者插值得 $H^{-s}$ 的断言。以上由 Markov 不等式、二进可和性得到逐样本界。

再取标准单位格盒 $Q=[0,1]^3$。$Q^*$ 为固定扩大盒，使 $v-\operatorname{supp}\varphi$ 对 $v\in Q$ 总在其内部。取 $\chi$ 光滑紧支，在 $Q^*$ 上为一。对与 $K_0$ 相交的 $h(j+Q)$ 定义
$$
     F_{j,h}(u)=h^\Delta Z_\epsilon(hj+hu),\qquad
     R_h^2=\sum_j h^3\|\chi F_{j,h}\|_{H^{-s}(\mathbb R^3)}^2 .
$$
从充分小的 $h$ 起，所有需要读的点均在 $K$ 内。每个 $F_{j,h}$ 与原场在尺度 $\epsilon/h$ 涂抹后的场同律。谱密度给出
$$
   E R_h^2\lesssim
     \int (1+|\xi|)^{-2s}|\xi|^{q-3}
                       |\widehat\varphi((\epsilon/h)\xi)|^2\,d\xi
   \lesssim (1+\log(1/\epsilon))(h/\epsilon)^{2(\Delta-s)_+}.
$$
第一步已用固定截断的 Fourier 变换快速下降吸收频率卷积。故在同一满测度集上
$$
                      R_h\lesssim\epsilon^{-\delta}(h/\epsilon)^{(\Delta-s)_+}.
                                                                    \tag{3}
$$

## 在一只小盒交换乘法与涂抹

对任意光滑函数 $B$，有逐样本界
$$
       h^\Delta\|(BZ_\epsilon)_h-B(Z_\epsilon)_h\|_{L^1(K_0)}
                       \le C h^s R_h\,[B]_{H^s(K)},                 \tag{4}
$$
方括号表分数阶差分半范数。确实在 $x=h(j+v)$，置 $B_j(u)=B(hj+hu)$。左侧被积项由对偶至多为
$$
  \|\chi F_{j,h}\|_{H^{-s}}\,
             \|\varphi(v-\cdot)(B_j-B_j(v))\|_{H^s}.
$$
后一范数对 $v\in Q$ 的平方积分至多 $C[B_j]_{H^s(Q^*)}^2$。先减去 $B_j$ 在 $Q^*$ 上的平均，涂抹窗在内部紧支且具有一致一阶界，再用分数阶 Poincaré 不等式控制剩下的两份二阶范数。变尺度及扩大盒的有界重叠给
$$
          \sum_j h^3[B_j]_{H^s(Q^*)}^2
                            \le C h^{2s}[B]_{H^s(K)}^2 .
$$
Cauchy 不等式即得 (4)。

## 同号平方测出低频差

取 $Z,Z'\in\mathcal A$，令 $B=Z'_\epsilon-Z_\epsilon$，$N=\|B\|_{H^s(K)}$。则
$$
                     2 B Z_\epsilon
               =(Z'_\epsilon)^2-Z_\epsilon^2-B^2 .
$$
将两边在 $h$ 处涂抹，再乘 $h^q f\overline{Z_h}$ 积分。右侧用 (2) 前两式及 $\|(B^2)_h\|_{L^1(K_0)}\le N^2$。左侧用 (4) 和 (3) 移出 $B$，再用 (2) 第三式把剩下的磁对换成 $c$。与 $B$ 配 $H^{-s}$ 时可先乘在 $\operatorname{supp}f$ 上为一的内截断。合计得
$$
 \left|\int f B\right|\lesssim
 \epsilon^{-2\delta}\left[
     \epsilon^\alpha h^{\Delta-D_2}
      +h^\Delta N^2+
         \left(h^s(h/\epsilon)^{(\Delta-s)_+}
                   +h^{qs/2}+\epsilon/h\right)N
                    \right].                                      \tag{5}
$$
若在一条子列上 $N=O(\epsilon^{-\eta})$，$\eta<\eta_s$，先取 $\rho$ 充分接近 $\rho_*$，再取 $\delta$ 充分小。首项有正幂因为 $\rho<\rho_*$。第二项要求 $2\eta<\rho\Delta$。后三项在 $\rho_*$ 处所给指数分别为
$$
   \min(\rho_*s,s-s_*),\qquad \rho_*\Delta s,\qquad1-\rho_* .
$$
它们均大于 $\eta$，最后一项用 $\alpha<1/2$。所以 (5) 趋零。但左边趋向 $|(Z'-Z)(f)|$，在 $K$ 上有差时总能取到非零的一枚测试，矛盾。由此证明 (1)。

(5) 是一条对真实涂抹场之间的差同时有效的稳定性估计。若只需在局部可积的扰动下恢复真场，前引实色结论已有更大范围，不需要此处的微分阶数。
