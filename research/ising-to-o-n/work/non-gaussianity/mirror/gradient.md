# 用过去有限薄层的小梯度函数逼近整面预测

沿用[窗口估计](window.md)的临界 XY 自由态、$U=Z_R(w)$ 及 $P$。下面给出比有限窗口逼近更强的正则性。梯度对各点的两个环境实坐标取，不限于切向。对复值函数用实、虚部的平方和。结论针对真实边缘分布下的平均，允许每点先加固定强度的独立噪声。

## 结论

固定 $\sigma\ge0$，$12\beta_\chi\sigma^2\le 1/2$。令 $X_x=s_x+\sigma Z_x$，其中 $Z_x$ 独立标准二维高斯，与自旋独立。任取 $\eta>0$ 和 $\delta>0$，有 $M,B,C<\infty$，使每个充分大的 $R$ 有光滑复函数 $V_R$，只用
$$
      X_x,\qquad -\delta R\le x_1\le0,\qquad |x'|_\infty\le MR .
$$
它在全欧氏空间有 $|V_R|\le B$，共同旋转下变换如 $z_x$，且
$$
 \boxed{\quad
 \|V_R(X)-PU\|_2\le\eta,\qquad
 \mathbb E\|D^m V_R(X)\|_{\rm HS}^2\le
        C m!(24\beta_\chi)^m R^{-2}\quad(m\ge1).\quad}               \tag{1}
$$
甚至每个固定首坐标点 $x$，保留其两个实方向，求和其余 $m-1$ 个导数指标，有
$$
 \boxed{\quad
 \mathbb E\|D_x D^{m-1} V_R(X)\|_{\rm HS}^2
               \le C m!(24\beta_\chi)^m R^{-5}.\quad}               \tag{2}
$$
可对所有阶同时选同一函数。若只用一个长方体的跨界边两端，也可达到同样的逼近误差和 (1) 中 $R^{-1}$ 的上界，且可选至少 $cR$ 个两两不交的这类支撑。

## 嵌套长方体

取小常数 $0<a<\min(1,\delta)/10$，$k=\lfloor 3aR\rfloor$，$L=\lfloor aR\rfloor$。令 $D_j$ 以 $(-k,0,0)$ 为中心，时间半径 $j$，两个横向半径均为 $\lfloor M_0 R\rfloor+j$，$0\le j\le L$。$M_0$ 充分大。写
$$
 \mathcal F_j=\sigma(s_x:x\in D_j),\qquad M_j^*=\mathbb E[U\mid\mathcal F_j].
$$
这些集落在过去，均含中心时刻的整个有限窗口。[窗口估计 (1)](window.md)给
$$
       \|PU-M_j^*\|_2^2\le C_w(a+1/M_0).
                                                                    \tag{3}
$$
下文 $C_w$ 只依赖模型与 $w$。

对 $0\le j<L$，$E_j$ 为跨出 $D_j$ 的最近邻边集，两端均在 $D_{j+1}$。记
$$
  (A_j s)_{xy}=\sqrt{\beta_\chi}(s_x+s_y)\quad(xy\in E_j),\qquad
                  Y_j=A_js+\xi_j ,
$$
$\xi_j$ 为独立标准高斯向量。用 $|u+v|^2\le2(|u|^2+|v|^2)$ 及度数六有 $\|A_j\|_{\rm op}^2\le12\beta_\chi$。

给定 $Y_j$ 后，$D_j$ 内外独立。事实上观测密度中的 $-\tfrac12|A_js|^2$ 恰消去全部跨边作用，余下的线性场按内外分开。在无限态中直接在 $D_j$ 的条件 Gibbs 密度上计算即可。于是对 $T_j(Y_j)=\mathbb E[U\mid Y_j]$ 有
$$
 \mathbb E[T_j\mid\mathcal F_j]=M_j^*,\qquad
 T_j=\mathbb E[M_{j+1}^*\mid Y_j]=\mathbb E[PU\mid Y_j] .
$$
第一式因源在外部，后两式因记录只用 $D_{j+1}$ 及独立噪声。故
$$
 \begin{aligned}
 \|PU-T_j\|_2^2&\le C_w(a+1/M_0),\\
 \|T_j-M_j^*\|_2^2&\le\Delta_j:=
          \|M_{j+1}^*\|_2^2-\|M_j^*\|_2^2,\qquad
 \sum_{j=0}^{L-1}\Delta_j\le C_w(a+1/M_0).                          \tag{4}
 \end{aligned}
$$
最后一项由 (3) 和正交投影得到。

## 高斯平滑与各阶导数

用 $\pi_B$ 表示到复平面半径 $B$ 闭圆盘的最近点投影。由[复 Wick 界](../../sector/matching.md)及 $\|U\|_2\le C_w$，有 $\|T_j\|_4\le C'_w$。故截断的均方根代价至多 $(C'_w)^2/B$。

令 $\Sigma_j=I-\sigma^2 A_j A_j^{\mathsf T}\ge I/2$，对另一独立标准高斯 $Z$ 作平均，定义
$$
 V_j^*(X)=\mathbb E_Z\big[\pi_B T_j(A_j X+\Sigma_j^{1/2}Z)\big].
$$
给定真自旋时括号内的记录与 $Y_j$ 同律。把 $Y_j$ 实现为这个记录，给定自旋与 $X$ 作条件 Jensen，便有
$$
 \|PU-V_j^*(X)\|_2\le\sqrt{C_w(a+1/M_0)}+(C'_w)^2/B .                \tag{5}
$$
函数全局有界、光滑且旋转等变。等变性可直接从高斯观测密度写出的条件均值及旋转不变性得到。

对每个固定 $X$，标准高斯平移平均的 $m$ 阶导数是与 $m$ 阶 Hermite 张量的内积。若平移变量为 $u$，函数为 $\mathbb E_Z f(Z+u)$，则在 $u=0$ 有
$$
 \|D_u^m\mathbb E_Z f(Z+u)\|_{\rm HS}^2
       =m!\sum_{|\alpha|=m}\frac{|\mathbb E f(Z)H_\alpha(Z)|^2}{\alpha!}
       \le m!\operatorname{Var}_Z f(Z).
$$
这里用概率规范的 Hermite 多项式，$\alpha$ 为多重指标。等式由微分高斯密度及合并重复指标得来，不等式是正交系的 Bessel 不等式。对 $f(Z)=\pi_B T_j(A_j X+\Sigma_j^{1/2}Z)$，链式法则每个指标再乘 $\Sigma_j^{-1/2}A_j$。又给定自旋和 $X$，可用常数 $\pi_B M_j^*$ 代替 $Z$ 均值来上界方差。由圆盘投影的收缩性和 (4)，
$$
       \mathbb E\|D^m V_j^*(X)\|_{\rm HS}^2
                    \le m!(24\beta_\chi)^m\Delta_j .               \tag{6}
$$

## 平均与平移

先取 $a$ 小，$M_0,B$ 大，使 (5) 右侧小于 $\eta/2$。取偶数 $j$，其跨界边端点集两两不交，因为 $D_j$ 的内边界不交 $D_{j-1}$。由 (4)，至少 $cR$ 个这样的 $j$ 有 $\Delta_j\le C/R$，证明单个边界的结论。

再取全部偶数 $j<L$ 的等权平均 $V^*$。不同 $j$ 的导数张量支撑不交，哪怕 $m=1$ 也有平方范数相加。故 (4) 和 (6) 给 (1) 中的 $R^{-2}$，而 (5) 的误差界不变。

最后令 $V_R$ 为 $V^*$ 在 $-a'R\le b_1\le0,\ |b'|_\infty\le a'R$ 的格点平移的等权平均，$0<a'\le a$ 足够小。平移后的整面预测是把平移后的源用 $P_{-b_1}$ 预测。光滑测试的平移给 $\|\tau_b U-U\|_2\le C_w a'$，而[反射差 (3)](window.md)给 $\|P_{-b_1}U-PU\|_2^2\le C_w a'$。于是仍在要求的误差和时间范围内，放大横向常数 $M$ 即可。对导数用 Jensen 及平移不变性保留 (1)。固定首点 $x$ 后，对各平移求和至多为 $V^*$ 的全部指标平方和，再除以平移个数 $\gtrsim_{a'} R^3$ 得 (2)。

## 若全尺度平方泡图比较失败

沿[坏尺度](../../large-charge/positiveobstacle.md)用[线性预测差 (5)](../../large-charge/predictgap.md)的 $F_R$，固定充分小的 $\eta$，则
$$
           \operatorname{Re}\mathbb E[\bar F_R V_R(X)]\ge c>0 .       \tag{7}
$$
即使加上全部过去的自旋、观测线性组合来修正 $V_R$，(7) 也不变。因此只要能在这样的序列上，证明对所有满足 (1)–(2) 的有界函数有 $\mathbb E[\bar F_R V_R(X)]\to0$，就能得到平方泡图比较。单凭线性函数的方差界不能推出这个结论。

对照线性读数，在自旋的环境坐标下，$Z_R(w)$ 的梯度平方和为 $2\sum_x w(x/R)^2/(R^3X_R)\asymp1/X_R$。当 $X_R=o(R^2)$，(1) 的代价比它小一个趋零的因子。这里 (1) 对整面预测本身成立，只有 (7) 还使用了放大比。
