# 零半径漏失要求许多奇数原子形状

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 满足 [W](../normalization.md)，$1/2<\Delta<3/4$。使用[单点高斯空间](dilation.md#从真空作用到整个高斯空间)及[面磁场的最优增压上盖](../comparison/source.md)。本页只用后者的上盖，不用大场主项等式。没有柱曲率、算子核心或强交换假设。

记 $\mathcal H_1$ 为指定一枚实磁分量的一次空间，$\Pi$ 为外楔交在 $p>0$ 的零半径投影。$\mathcal F_n$ 为由该单点空间生成的高斯 Fock 空间的第 $n$ 阶，$P_n$ 是它在整个磁空间中的正交投影。特别 $P_1=\Pi$，这和光向平移生成元 $p$ 分开记。

## 结论

若 $\Pi\mathcal H_1\ne0$，则
$$
 \boxed{\qquad
     \sum_{\substack{3\le n\le N,\ n\ {\rm odd}\\
                       P_n\mathcal H_1\ne0}}\frac1n
                  \ge \frac14\log N-O(\log\log N).
          \qquad}                                                  \tag{1}
$$
每个计入的 $n$ 都给一份正半径上的真实谱投影，支在标准化形状恰有 $n$ 个原子且没有连续部分的事件，且[外楔交嵌入](../atlas/causal.md#有方向的嵌入)的 $u(t)$ 在这份投影中几乎处处非零。因此若这些精确形状事件在一次空间中出现的奇数 $n$ 的调和和除以 $\log N$ 有下极限小于 $1/4$，则零半径漏失消失。此结论只消去[相位检验](phase.md)中的 $\delta$，未消去正半径的方向误差。

## 两个同时可测的实变量

由 $\Pi\mathcal H_1\ne0$，可取单位实标签 $h\in E_*$ 及一枚支在反楔内的同一实时间磁窗
$$
             X=\phi^1(t_0,f),\qquad
             \operatorname{supp}f\subset\{(x,y):x<-|t_0|\}
$$
使 $\langle X\Omega,h\rangle\ne0$。这里 $f$ 为实光滑紧支。确实 $E_*+iE_*$ 在 $\Pi\mathcal H$ 中稠密。所有这些时间平面上的磁窗向量的复张成在 $\mathcal H_1$ 中稠密，因为可以沿实时间积分得到任一反楔小双锥内的一次时空测试，后者由正能量的解析唯一性全备。这也可由[楔的一次标准实空间](../action/convex.md#一次实空间逐横坐标比较)得到。时间平面向量的连续性由[单面磁迹](../normalization.md)及真实时间平移强连续性。

取 $f$ 为满足[实时间局域性](../modular/local.md#结论)所用阶数的 Gevrey 测试即可，上述稠密性仍成立。由[等时磁酉的局域逼近](../coboundary/segment.md)，$X$ 隶属反楔代数。具体是用实时间上越来越小的光滑核平滑等时磁迹，在磁迹乘子的图核心上收敛，故谱酉群强收敛；平滑窗可始终留在反楔。

由[楔内高斯场](../modular/weyl.md)，$Z_h=\Phi(h)$ 隶属于正楔，真空分布为标准实高斯，$Z_h\Omega=h$。所以 $X,Z_h$ 的谱投影交换，以下期望均取两者的联合真空概率律。

## 一条实轴的增长

考虑
$$
            G(z)=E\left[X e^{z Z_h-z^2/2}\right],\qquad
            a_n=\langle X\Omega,h^{\otimes n}\rangle .
$$
$h^{\otimes n}$ 取在 $\mathcal F_n$ 的规范化对称张量坐标。高斯指数矩给 $G$ 为整函数。按[真空相干向量的展开](dilation.md#从真空作用到整个高斯空间)，先在 $z$ 纯虚时比较，再解析延拓得
$$
             G(z)=\sum_{n\ge0}a_n\frac{z^n}{\sqrt{n!}},
             \qquad \sum |a_n|^2\le\|X\Omega\|^2 .
                                                                    \tag{2}
$$
$a_1\ne0$。在实 $t$ 上，密度 $e^{tZ_h-t^2/2}$ 改变联合概率律的相对熵是 $t^2/2$。由[面磁窗增压 (1)](../comparison/source.md)，对任意 $s>0$，
$$
              s|G(t)|\le t^2/2+
                    c_2 s^{2/(2-\Delta)}\|f\|_{2/(2-\Delta)}^{2/(2-\Delta)}.
$$
确实在改变后的概率下把 $\pm s X$ 减去对数密度后用 Jensen 即得。优化 $s$ 给 $|G(t)|\le C_f |t|^\Delta$。取奇部 $G_o(t)=(G(t)-G(-t))/2$，在零附近另用整函数性得
$$
                 |G_o(t)|\le C\min(|t|,|t|^\Delta).
                                                                    \tag{3}
$$

## 不能只靠稀疏的高阶消去一次项

取 $T=\sqrt{N/(4e)}$。令
$$
             S_N=\{3\le n\le N:\ n\text{ 奇},\ |a_n|>2^{-N}\}.
$$
按 (2)，在 $0\le x\le1$ 有
$$
   \frac{G_o(Tx)}T=a_1 x+
                \sum_{n\in S_N} \frac{a_n T^{n-1}}{\sqrt{n!}}x^n
                      +O(e^{-cN}x^3).
$$
确实 $n>N$ 时 $T^n/\sqrt{n!}\le2^{-n}$。其余被删项的和至多是 $2^{-N}\sqrt N e^{T^2/2} x^3/T$，用 Cauchy 即得。由 (3)，
$$
      \left\|\frac{G_o(Tx)}T\right\|_{L^2((0,1),x^{-1-2\Delta}dx)}
                       \le C T^{\Delta-1}\sqrt{1+\log T} .          \tag{4}
$$
分界点为 $x=1/T$。在左段积分 $x^{1-2\Delta}$，右段是 $T^{2\Delta-2}/x$。

该带权空间中 $x^k,x^l$ 的 Gram 为 $(k+l-2\Delta)^{-1}$。因此 $x$ 到 $\{x^n:n\in S_N\}$ 线性张成的距离正好是
$$
                \frac1{\sqrt{2-2\Delta}}
                    \prod_{n\in S_N}\frac{n-1}{n+1-2\Delta}.
                                                                    \tag{5}
$$
确实平方距离为加上和未加上 $x$ 两个 Gram 行列式之比。对列表 $y_k=k-\Delta>0$，矩阵 $(1/(y_k+y_l))$ 的行列式是
$\prod_{k<l}(y_l-y_k)^2/\prod_{k,l}(y_k+y_l)$，逐行消元或同乘分母后取 Vandermonde 因子即得。相除给 (5)。

将 (5) 乘 $|a_1|$，由截断多项式及 (4) 上界。取对数，利用 $n\ge3$ 时
$$
          \log\frac{n+1-2\Delta}{n-1}
                   =\frac{2(1-\Delta)}{n}+O(n^{-2}),
$$
得到
$$
 (2-2\Delta)\sum_{n\in S_N}\frac1n
          \ge(1-\Delta)\log T-O(\log\log T) .
$$
代入 $T$ 给 (1)，甚至可只计 $|a_n|>2^{-N}$ 的次数。

## 正半径读法

由[高斯空间的协变性](dilation.md#从真空作用到整个高斯空间)，$P_n$ 与 $p,Y,R$ 的谱乘子、楔推进、横向平移及 $G_t$ 交换。故对 $n\ge2$，它在正半径坐标中对应 $\mathcal V$ 上的一个投影 $E_n$，在其它部分为零。它的形状支撑如结论所述，由高斯空间上 $\mu=\sum p_j\delta_{Y_j}$ 且几乎处处位置互异。若 $P_n\mathcal H_1\ne0$，则 $E_n u(z)$ 作为有界全纯向量不恒零，其边值几乎处处非零。实际可取一个非零标量分量，用有界全纯函数的边值唯一性。故 (1) 可在同一个实边满测集上检验。

这一步用的多原子是 Hilbert 空间的真实谱权。仅有[两个磁插入的形状迹](../coboundary/fiber.md)不保证这种谱权。也不能由 (1) 把磁场在单点高斯空间中的投影当成独立的高斯直和，恰是许多高阶分量阻止直接作这种分解。
