# 三个位置的首项恰好是平方的和

研究推导，待复核。$U=\mathcal L^{-1}$ 是三维正格点 Laplace 算子的格林核，$G_0=U(0)$。如[临界平移](shift.md#结论)，记 $h=\widehat U,\ p_v=p^1_v$ 为 $1/(h*h)$ 的格点系数。对 $a\ne0$，令
$$
 \begin{gathered}
    u_z=U(z),\quad v_z=U(z-a),\quad c_z=\mathbf1_{z=0}+\mathbf1_{z=a},\\
    W_a(z)=2\sum_l p_l u_{z-l}v_{z-l}-c_z U(a)/G_0,\qquad
    A=|a|,\quad R=1+|z|,\quad S=1+|z-a|.
 \end{gathered}
$$
这是[两宽端估计](ordinary.md#结论)的主项扣除接触贡献的极限形式。以下都用欧氏距离。

## 平方与尺度

有
$$
 \boxed{\quad
    W_a(z)=\sum_{l\ne0}(-p_l)
      \left(\sqrt{v_z/u_z}\,u_{z-l}-\sqrt{u_z/v_z}\,v_{z-l}\right)^2
          \asymp \frac{A}{R^2 S^2}>0,\qquad -p_l\ge0\ (l\ne0).
 \quad}                                                             \tag{1}
$$
在 $A\to\infty$ 且 $R,S$ 与 $A$ 可比时，更有
$$
                 W_a(z)=\left(\frac{2}{\pi^3}+o(1)\right)
                                \frac{A}{R^2 S^2}.                  \tag{2}
$$

先证系数的符号。用 Dellacherie、Martínez、San Martín 的[逆 M 矩阵逐项幂定理 2.2](https://arxiv.org/pdf/math/0601688#page=6)。在有限环面上给 $\mathcal L$ 加 $t>0$，其逆 $U_t$ 为逆 M 矩阵，故逐项平方的逆在非对角处非正。在环面上这一逆的乘子就是 $1/(\widehat U_t*\widehat U_t)$，卷积取动量的概率平均。先送边长到无穷，再送 $t$ 到零。前一步是连续函数的 Riemann 和，后一步用单调收敛于分母，倒数一致有界。得到 $p_l\le0$ 于 $l\ne0$。又 $p*(U^2)=\mathbf1_0$，因 $p$ 可和而 $h*h$ 可积。按平方展开，$u^2,v^2$ 两项产生的正是两个接触量，得到 (1) 的恒等式。

还需要
$$
     -p_l=\left(\frac{8}{\pi^2}+o(1)\right)|l|^{-4},
     \qquad U(x)=\frac{1}{4\pi|x|}+O(|x|^{-3}).                      \tag{3}
$$
前一式由[访问核证明](../../../ising-to-o-n/work/phase-diagram/renewal.md#二严格正的访问核)中 $(h*h)(k)\sim1/(8|k|)$ 和[符号差分估计](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)得到。具体地 $1/(h*h)$ 减 $8|k|$ 乘零附近的光滑径向截断，在半径 $s$ 的带上对 Fourier 系数的贡献至多 $o(s^4)$，也至多 $C_m s^4(1+s|l|)^{-m}$，求和得 $o(|l|^{-4})$。截断的 $|k|$ 的系数主项由径向正弦积分分部得 $-1/(\pi^2 |l|^4)$。第二式同样把 $h$ 减去光滑截断的 $|k|^{-2}$，余下符号为零阶。特别每个充分远的 $l$ 在 (1) 中都有严格正的权。

## 不要求三个距离同阶

交换两端令 $R\le S$。分两种尺度。

* $A\ge R/2$，于是 $S\asymp A$。当 $R$ 大时取 $w=z-l$ 在 $|w|\le c R$ 内。取 $c$ 充分小，平方中第一项至少是第二项的两倍，由 $U(x)\asymp(1+|x|)^{-1}$ 即知。因此这部分至少是 $c'R^{-4}(R/S)R$。若 $R$ 有界、$A\to\infty$，固定一个充分远的 $l$ 使 $U(z-l)<U(z)/2$，且 $v_{z-l}/v_z\to1$，也给出 $c/S$ 的下界。
* $A<R/2$，于是 $R\asymp S$。当 $A$ 大时取 $|w|\le c A$ 同算即得 $c'A/R^4$。若 $A$ 有界、$R\to\infty$，取 $w=0$，利用 $u_z/v_z\to1$ 及 $U(0)>U(a)$ 即得所需。

两个尺度都有界时只须严格性。若平方和为零，则 $U(w)/U(w-a)$ 在充分远处恒等于 $u_z/v_z$。由 (3) 应等于一，沿 $w=k a$ 这与 $U(k a)\to0$ 且严格正矛盾。

给出上界。第一种尺度，在 $|l|\le R/4$ 且 $R$ 充分大时用平方中两项在 $l=0$ 相等，每项的一阶差分至多 $C/(R\sqrt{RS})$。因 $\sum_{|l|\le R}|p_l||l|^2\lesssim R$，费用为 $O(1/(R^2S))$。其余 $|l|\gtrsim R$ 将平方分开，对 $u$ 用 $\sum_{|l|\asymp t} u_{z-l}^2\lesssim t$。对 $v$ 在 $R\lesssim t\ll S$ 时用 $C t^3/S^2$，$t\gtrsim S$ 时也用 $C t$，乘两个对应系数 $R/S,S/R$ 及 $C t^{-4}$ 后均足够。

第二种尺度，在 $|l|\le c R$ 用 $|\nabla U|\lesssim R^{-2}$、$|\nabla^2 U|\lesssim R^{-3}$ 及 $|u_z/v_z-1|\lesssim A/R$。沿坐标最短路比较时可改走保持在连接线有界邻域的格路。故平方中之差为 $O(A|l|/R^3)$，代价至多 $C A^2/R^5$。外部 $|l|\gtrsim R$ 用
$$
       \sum_w |U(w)-U(w-a)|^2\le C A ,
$$
这是两个半径 $2A$ 的盒内用格林核平方，外部用梯度。系数偏离一的部分再用 $\sum_{|l|\asymp t}U(z-l)^2\lesssim t$，给 $O(A^2/R^5)$。得到 (1) 的两边估计。

## 连续极限的常数

取 $x=z/A,\ e=a/A$，先令它们沿子列收敛到两两分离的 $0,x,e$ 中后两点。按 (3) 缩放 (1)，$A^3W_a(z)$ 趋于
$$
   \frac1{2\pi^4}\int_{\mathbb R^3}\frac{dw}{|w-x|^4}
      \left(\frac{\sqrt{|x|/|x-e|}}{|w|}
            -\frac{\sqrt{|x-e|/|x|}}{|w-e|}\right)^2 .
$$
在三个奇点外为普通 Riemann 和。缩放后 $0,e$ 附近半径 $\alpha$ 的费用皆 $O(\alpha)$，$x$ 附近用梯度和平方中之差的消失同样得 $O(\alpha)$。距三点 $M$ 以外为 $O(M^{-3})$。故取极限合法。

以 $x$ 为中心反演，$y=(w-x)/|w-x|^2,\ y_1=-x/|x|^2,\ y_2=(e-x)/|e-x|^2$。除去 $1/(2\pi^4)$，上式等于
$$
   \frac1{|x||x-e|}
      \int_{\mathbb R^3}\left(|y-y_1|^{-1}-|y-y_2|^{-1}\right)^2dy
          =\frac{4\pi|y_1-y_2|}{|x||x-e|}
          =\frac{4\pi}{|x|^2 |x-e|^2}.
$$
中间的积分可用 Plancherel。对 $b=y_1-y_2$ 用 $4\pi(1-e^{-\mathrm i k\cdot b})/|k|^2$，积分后即得 $4\pi|b|$。也可用球壳定理分别对两项 $|y-y_i|^{-1}(|y-y_i|^{-1}-|y-y_j|^{-1})$ 在各自球心截断，其积分各为 $2\pi|b|$，两个大球之差只产生 $O(|b|^2/M)$ 的误差。这证明 (2)。

## 小平移的界

若 $D=\min(A,|z|,|z-a|)\ge 4$，则三点任一位置的单步差分有
$$
                    |\nabla W_a(z)|\le C\log(2+D)/D^4.               \tag{4}
$$
用原始 $p$ 卷积而非平方。对 $|l|\le D/4$ 减去常数，按偶性保留二阶差，乘积多作一次标签差分后至多 $C |l|^2 D^{-5}$。截去的质量为 $O(1/D)$，常数项至多 $C D^{-3}$。对 $|l|\asymp t\gtrsim D$ 用 $Ct^{-4}$ 乘两个移位的一次、二次倒数之积，按 Hölder 在 $t$ 盒内的和至多 $C\log(2+t)$。这就给出 (4)。
