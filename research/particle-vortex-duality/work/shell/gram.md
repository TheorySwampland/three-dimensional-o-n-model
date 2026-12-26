# 全壳给定后的光滑流响应

**有限图推导，待复核。** 任意给定壳角时，实相位配分的对数二阶导数有一个与壳角无关的下界。它把[远处全钉扎的整数流矩](wire.md)传给整壳联合读数。特别给出条件平均流窗的次高斯尾，及带同边接触项的任意次响应的一阶范数界。

## 虚偏移的平方比较

取有限图铁磁 XY，固定一组外角，读其余各点。在固定角全部换成零的模型中写
$$
       Z(a)=\int \exp\left\{\sum_e J_e\cos(d_e\cdot\theta+a_e)\right\}d\theta ,
       \qquad J_e\ge0 .
$$
$e$ 可为任意有限组整数向量 $d_e$ 的标签。原固定角的影响记入实相位 $a$，也可另加任意实相位。若 $v$ 也是实向量，令 $M(v)=Z(\mathrm i v)/Z(0)$，则
$$
 \boxed{\qquad
          \frac{|Z(a+\mathrm i v)|}{Z(a)}
                \le\frac{\sqrt{M(2v)}}{M(v)} .
       \qquad}                                                             \tag{1}
$$
$M$ 是零相位下的整数流指数矩，特别 $M(v)\ge1$。

在 $Z(a+\mathrm i v)Z(-\mathrm i v)$ 中分别用角 $\phi+\psi,\phi-\psi$，利用环面的满群同态保持 Haar 概率。合并的指数为
$$
    2\sum_e J_e\cos(d_e\cdot\phi+a_e/2)
                 \cos(d_e\cdot\psi+a_e/2+\mathrm i v_e) .
$$
展开成各余弦的幂，多重次数 $n$ 的权为 $\prod_e (2J_e)^{n_e}/n_e!$。对两个积分的乘积和作 Cauchy。第一份积分的平方和把 $\phi,\phi'$ 的余弦重新合并，得 $Z(a)Z(0)$。第二份取模平方时共轭使虚部反号，重新合并得到 $Z(a)Z(2\mathrm i v)$。各级数绝对收敛，$Z(-\mathrm i v)=Z(\mathrm i v)$ 由整体反号得到，故有 (1)。

## 给定整壳的流窗

在零场自由图上取分隔壳 $S$，$\eta=\theta|_S$。普通格边上取实 $A$，只在壳内有支撑。给定 $\eta$ 后的内配分记为 $Z_\eta(t A)$，壳全钉零时的指数矩和方差记为
$$
      M_{\rm w}(tA)=\frac{Z_0(\mathrm i t A)}{Z_0(0)},\qquad
      K_{\rm w}(A)=\operatorname{Var}_{\rm w}(I,A) .
$$
这里 $I$ 可取把整壳锁为共同自由角的 Fourier 流。令
$$
       F_\eta(t)=\frac{Z_\eta(tA)}{Z_\eta(0)},\qquad
       U_\eta(A)=\mathbb E\left[\sum_e A_e J_e\sin(\nabla_e\theta)
                                                    \,\middle|\,\eta\right] .
$$
实线上 $F_\eta>0$，$(\log F_\eta)'(0)=-U_\eta(A)$。以任意实 $t$ 为中心在 (1) 取 $v=sA$，对 $s$ 在零展开到二阶，有
$$
      (\log F_\eta)''(t)\ge -K_{\rm w}(A) .
$$
故 $F_\eta(-t)\ge\exp(tU_\eta(A)-t^2K_{\rm w}(A)/2)$。对原图的真实壳律取均值，实相位的全图配分比等于全图整数流的特征函数，得到
$$
 \boxed{\quad
    \mathbb E\,e^{t U_\eta(A)}
       \le e^{t^2K_{\rm w}(A)/2}\,
                   \mathbb E_{\rm free} \cos(t(I,A))
       \le e^{t^2K_{\rm w}(A)/2},\quad t\in\mathbb R .
 \quad}                                                                     \tag{2}
$$
特别
$$
                \mathbb E U_\eta(A)^2
                      \le K_{\rm w}(A)-K_{\rm free}(A).                       \tag{3}
$$
整个二次型比较同时适用于所有 $A$。也可直接从二阶导数下界在零取均值。给定 $S$ 连同更远的所有自旋时，内条件平均不变。

## 各阶接触项

仍用原图真实壳律。由 (1) 先把虚部去掉，再对实相位的配分比取均值，任意复数 $z$ 满足
$$
                \mathbb E |F_\eta(z)|
                  \le \frac{\sqrt{M_{\rm w}(2\operatorname{Im}(z)A)}}
                                {M_{\rm w}(\operatorname{Im}(z)A)} .          \tag{4}
$$
多个流窗的版本把 $zA$ 换成 $\sum_\ell z_\ell A_\ell$。设[有场窗 (1)](wire.md#结论)的前提成立，取壳为 $\partial Q_R$，各 $A_\ell$ 在壳内，支于半径与 $R$ 成固定比例的盒，距壳至少 $c R$，各自按该页的 $1/r$ 与 Hölder 范数归一。中心可各异。则实线性组合的整数流指数矩在系数有界、窗数固定时一致有界，按 Hölder 只须逐窗应用有场窗结论。故 Cauchy 积分给出
$$
        \mathbb E\left|
             \left.\partial_{z_1}\cdots\partial_{z_n}
              \frac{Z_\eta(\sum_\ell z_\ell A_\ell)}{Z_\eta(0)}
                                \right|_{z=0}\right|\le C_n .                \tag{5}
$$
管住复源绝对值的是整壳全钉零模型。取条件期望和取第一范数的仍是自由图真律。流窗分离时 (5) 是给定整壳的流窗乘积的界，符号为 $(-1)^n$。有共同边时保留相位微分产生的同边项，例如二阶是两窗流乘积减 $\sum_e J_e A_{1,e}A_{2,e}\cos(\nabla_e\theta)$ 的条件期望。

实际上 (5) 可将期望绝对值换成任意固定 $1\le p<\infty$ 的范数。因 $\log F_\eta(t)+t^2K_{\rm w}(A)/2$ 凸且在零处为零，
$$
          F_\eta(t)^p\le F_\eta(pt)\,
                  \exp\{(p^2-p)t^2 K_{\rm w}(A)/2\},\qquad t\in\mathbb R .
$$
在 (1) 中将实部按这条不等式估计，虚部仍由有场指数矩统一控制，遂可在 $L^p$ 中使用 Cauchy 积分。

由 (2) 单个这样的窗还有一致次高斯界。不过把 $A$ 换成单键后，(3) 右侧还含该键余弦能量在两种外界下的改变。[单键二阶预测](edge.md)另用分离差分和一次双壳算子估计。
