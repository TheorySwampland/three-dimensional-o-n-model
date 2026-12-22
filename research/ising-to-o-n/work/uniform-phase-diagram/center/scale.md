# 由两次正场读数排除固定中心异常

在三维最近邻单位球面模型中取 $3\le N<\infty$，$\beta>0$，零场最大磁化 $m_*=0$。$\pi$ 是唯一平移不变零场态。用[正场横核](../boundary/gap.md)的记号，$X$ 为场轴，$Y\perp X$，

$$
 \begin{aligned}
     K_h(x)&=\pi_h(Y_0Y_x),&
       \chi(h)&=M(h)/h=\sum_x K_h(x),\\
     \xi(h)^2&=\frac{1}{6\chi(h)}\sum_x |x|^2 K_h(x),&
       \rho(h)&=h^2\chi(h)\xi(h)^2,\\
     Q(h)&=h^2\chi(h)\xi(h)^3,&
       T(h)&=(\chi(h)\xi(h)^2)^{1/3}=(\rho(h)/h^2)^{1/3}.
 \end{aligned}
$$

$|x|$ 是欧氏模。以下为研究推导，待复核。

## 结论

设有 $h\downarrow0$ 及相应的 $0<b=b(h)\le1$ 使

$$
  \boxed{\quad
    \rho(h)\left[\log^2(2+T(h))\sqrt{\chi(b)}+T(h)M(b)\right]\ \longrightarrow\ 0 .
  \quad}                                                            \tag{1}
$$

则沿任一根固定轴[可逼近的态](../boundary/axis.md#一根轴下的可逼近态)都等于 $\pi$。因此

* 包括普通零场自由盒的**固定中心**在内，任意零场有限铁磁图的深内固定窗都收敛到 $\pi$，只要各固定内窗趋于原格。
* 同在一个闭半球内的任意确定性外自旋也有此结论，允许越界负投影总和一致有界。对任意 Gibbs 态和任一固定轴，相反符号无穷开簇共存的概率恰为该态相对 $\pi$ 的总变差，见[界面式 (1)](../boundary/interface.md#结论)。

在 $\beta_{\mathrm{ord}}$ 或 $\beta_*$ 也适用，不要求二者相等。下面列出两种较易使用的条件，任一成立即足够。

第一种条件要求 $Q(h)\le C h^{-\epsilon}$ 对充分小的正场成立，其中

$$
             0\le\epsilon<\frac{29-5\sqrt{33}}{8}.
                                                                    \tag{2}
$$

例如 $\epsilon=1/30$。特别是[相关体积一致有界](../../continuity/response-volume.md#定理)已经足够，不需再独立假定指数质量与二阶长度相配。

第二种条件只需存在常数 $C$，使

$$
       \limsup_{n\to\infty}
         \frac{\#\{1\le j\le n:Q(2^{-j})\le C\}}{\log^2(2+n)}
                       =\infty .                                     \tag{3}
$$

在计数时 $Q$ 还可换成 $\rho(h)h^{-2/5}$。

没有在实际临界模型上验证这些条件，也没有排除每根轴上都出现异号无穷簇的纯态。$N=2$ 的自由盒固定中心已有[无条件论证](../../ising-ii/center.md#两到四分量的无对数结果)，下文切面论证要在场轴以外保留两个方向。

## 从二阶矩选一张切面

记 $\tau(h)$ 为 $K_h$ 沿格轴的指数衰减率。无须另加正场假设就有

$$
 \boxed{\quad
   \tau(h)\ge c/T(h),\qquad
   \sum_x(1+|x|_\infty)^2 e^{c|x|_\infty/T(h)}K_h(x)
                              \le C\chi(h)\xi(h)^2
                       \qquad(0<h\le 1).
 \quad}                                                             \tag{4}
$$

确实近邻二点一致离零，故 $T$ 一致离零。置 $r=\lceil C_0 T\rceil$，在整数 $r\le k<2r$ 的立方割中选一个使

$$
     \sum_{\substack{i\in Q_k,\,j\notin Q_k\\ i\sim j}}
                 \left(K_h(i)+K_h(j)\right)
                \le C\chi(h)\xi(h)^2/r^3 .
$$

这是对 $k$ 求和再用二阶矩。取 $C_0$ 充分大，由两个横向分量的[切面不等式 (6)](../../continuity/charge-mass.md#三固定层数的双荷源)，$K_h(x)$ 在 $|x|_\infty>k$ 时至多为
$\frac12\max_{|y|_\infty\le k+1}K_h(x-y)$。
迭代到剩余距离不超过 $k$，得 (4) 首式。为保持右侧的真实二阶矩，用[整层谱矩](../boundary/gap.md#由质量控制二阶尾)，
$C_h(n)=\sum_{y\in\mathbb Z^2}K_h(n,y)$ 满足
$C_h(n)\le e^{-\tau(h)\lceil n/2\rceil} C_h(\lfloor n/2\rfloor)$。
按最大坐标分壳求和，再缩小 $c$ 即得第二式。单靠逐点指数上界直接求和会损失归一化。

## 一端用正场，另一端用内外压强

如有沿 $Y$ 轴可逼近的 $\lambda\ne\pi$，[单轴两端比较的推论 (5)](../boundary/gap.md#排除异态)给出某固定 $i$ 和 $c_\lambda>0$，对一切充分小的 $h$ 有

$$
        c_\lambda\le h\sum_x \sqrt{K_h(x)\lambda(Y_iY_{i+x})}.
$$

用 Cauchy 和 (4)，得

$$
        c_\lambda^2\le C\rho(h)
            \sum_x \frac{e^{-c|x|_\infty/T(h)}}{(1+|x|_\infty)^2}
                             \lambda(Y_iY_{i+x}).
                                                                    \tag{5}
$$

对半径 $R$ 的二进壳用[固定根估计 (5)](shell.md#固定根与整盒)。每壳对右边求和号的贡献至多

$$
              C e^{-c R/T(h)}
                     \left[ R M(b)+\log(2R)\sqrt{\chi(b)} \right] .
$$

小半径可用 $\chi(b)\ge\chi(1)>0$ 吸收。按二进半径求和恰给出 (1) 左端乘固定常数为 $c_\lambda^2$ 的上界，矛盾。这里的 $b$ 用于估计零场异态的盒磁窗，可以与比较两个背景所用的 $h$ 不同。

## 两个幂次

[正场最大相关界](../../continuity/density-energy.md#四三次量级的下界出现频率)及至少半数横核质量落在半径 $4\xi$ 的球内，给出 $\chi\le C\xi^2$。因而

$$
       Q(h)\ge c h^2\chi(h)^{5/2},\qquad
       \rho(h)=Q(h)^{2/3}(h^2\chi(h))^{1/3}\ge c h^2\chi(h)^2.
$$

在满足 $Q(h)\le C h^{-\epsilon}$ 的任一场强上，置 $\alpha=(4+2\epsilon)/5$，便有

$$
        \chi(h)\le C h^{-\alpha},\qquad
        \rho(h)\le C h^{2-2\alpha},\qquad
        T(h)\le C h^{-2\alpha/3}.                                   \tag{6}
$$

仅假定中间一条也够。若两次读数 $h,b=h^a$ 均满足同一 (6)，则 (1) 左端至多

$$
 C\left[
     \log^2(2/h)\,h^{2-2\alpha-a\alpha/2}
      +h^{2-2\alpha-2\alpha/3+a(1-\alpha)}
   \right].
$$

两指数同时严格为正当且仅当

$$
        \frac{8\alpha-6}{3(1-\alpha)}
                  <a<\frac{4(1-\alpha)}{\alpha}.
                                                                    \tag{7}
$$

在 $4/5\le\alpha<1$ 内，这个开区间非空等价于
$2\alpha^2-9\alpha+6>0$，即 (2)。取 $a$ 在其中的任一固定紧子区间即可，容许只在这样的成对尺度上有 (6)。

## 稀疏的有界读数

在 (6) 取 $\alpha=4/5$，可由 $Q(h)$ 或 $\rho(h) h^{-2/5}$ 有界保证。若有上述异态，则由 (5) 得任意两个充分大的合格指标 $i<j$，取 $h=2^{-j}$、$b=2^{-i}$ 后都有

$$
      c_\lambda^2\le C\left[(1+j)^2 2^{-2(j-i)/5}
                                    +2^{2j/15-i/5}\right].
$$

故必有 $j-i\le 5\log_2(1+j)+C'$ 或 $i\le 2j/3+C'$。将截至 $n$ 的合格指标中最大者记为 $j$，删去以它结束的 $5\log_2(1+j)+O(1)$ 个连续位置，余下的最大者至多为 $2j/3+C'$。重复 $O(\log(2+n))$ 次后只剩有界个小指标。合格指标总数至多为 $O(\log^2(2+n))$，这就证明了 (3)。
