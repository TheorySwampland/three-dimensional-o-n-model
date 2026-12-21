# 每个可见磁质量给出的角流常数

**研究推导，待复核。** 这页只取[单腿延拓](tube.md)的尺度比较、磁高斯极限、$R b(R)$ 有界，不要求质量在零处聚集。磁极限没有接触项，按
$$
 G(x)=\int\frac{e^{-m|x|}}{4\pi |x|}\,d\mu(m)
$$
写。允许质量零的原子。在[壳上一次式](linear.md)中，若 $m=0$，快度在另一个动量分量非零时仍有定义。两变量多项式论证的区间变成 $(0,\infty)$，正象限证明不变。因此[电荷识别 (3)](charge.md#每个原子都要承担一份完整电荷)仍成立。记 $S$ 为质量原子的集合。

## 结论

$K$ 表 Fourier 整数流协方差，$n_R/R\to t>0$。则
$$
 \begin{split}
      \liminf_R R^4 K_{00}(n_R e_0)
          &\ge \frac1{8\pi^2 t^4}\sum_{m\in S} e^{-2mt},\\
      \liminf_R R^4 (-K_{11}(n_R e_0))
          &\ge \frac1{8\pi^2 t^4}\sum_{m\in S}(1+mt)e^{-2mt},\\
      \liminf_R R b(R)
          &\ge \sum_{m\in S}\frac1{2\pi}
                        \int_0^1
                 \big(\sqrt{m^2+x(1-x)}-m\big)\,dx .
 \end{split}                                                        \tag{1}
$$
特别地，$\sum_{m\in S}(1+m)^{-1}<\infty$。这些常数按质量种数求和，没有乘原子大小。单个零质量的两条法向结论即为[牛顿核的常数](../../ward/current-bound.md)。

## 法向与切向

电流与它的镜像相距 $n_R$ 步时，取中面反射。对于法向流，取奇数步可用整层。对于切向流取偶数步。其它步数用轴向转移矩不增向上调整一格，见[正系数](../../ward/step.md#从平面绝对和到各向点态上界)。反射平方分别等于式中 $K_{00}$ 和 $-K_{11}$。由[同侧核 (1)](shell.md#同侧)，电流在两种磁颜色各一腿的张量积空间上的投影平方是
$$
    \sum_{m\in S}\int
       e^{-t(E_p+E_q)}
       |P_i-Q_i|^2\,
       \frac{d^2\mathbf p\,d^2\mathbf q}{(2\pi)^4\,4 E_p E_q},
           \qquad E_p=\sqrt{m^2+|\mathbf p|^2},
           \quad P=(E_p,-i\mathbf p).
$$
确切地说，格点反射平方的下极限至少是这个数。只需对有限多个磁测试的任意线性组合作反射 Cauchy，取格点极限后用稠密性。质量权已经与 $|c(m,m)|^2$ 抵消。极角积分以后，每条腿的径向权为 $dE/(4\pi)$，$E\ge m$。法向因子为 $(E_p-E_q)^2$，切向平均为 $(E_p^2+E_q^2-2m^2)/2$。分别积分得前两式。

## 横向频率

在法向反射平方中，把两处流各用同一个实光滑紧支切向窗 $\xi$ 平均，按面积计。投影下界变成每个质量各贡献
$$
  \int\frac{d^2\mathbf k}{(2\pi)^2}|\widehat\xi(\mathbf k)|^2
     \int\frac{d^2\mathbf p}{(2\pi)^2}
     \frac{(E_p-E_q)^2}{4E_p E_q}e^{-t(E_p+E_q)},
               \qquad\mathbf q=\mathbf k-\mathbf p .
$$
如[横向谱 (12)](../../ward/current-bound.md#横向谱的常数)，零法向频率在格点上是全部非负时间系数之和。对任意有限多个质量求和，按 Fatou 可先在 $t$ 上积分并乘二。用向频率 $\mathbf k=(1,0)$ 及其负点集中的实窗族，得到 $\liminf R b(R)$ 至少是相应下列函数在 $|\mathbf k|=1$ 的和。这里上界一侧的取点正用前引文的 $R b(R)$ 有界、面对角比较与轴谱凹性，先在格点取极限再放宽窗。
$$
 B_m(\mathbf k)=\int\frac{d^2\mathbf p}{(2\pi)^2}
       \frac{(E_p-E_q)^2}{2 E_p E_q(E_p+E_q)} .
$$

令 $A_p=\omega^2+E_p^2$。对 $\omega$ 作有理积分，等价地
$$
        B_m(\mathbf k)
          =2\int\frac{d\omega\,d^2\mathbf p}{(2\pi)^3}
                 \omega^2(A_p^{-1}-A_q^{-1})^2 .
$$
先固定非零 $\omega$ 对 $\mathbf p$ 积分，各项均有限。用
$1/(ab)=\int_0^1 (x a+(1-x)b)^{-2}dx$
合并交叉项分母，平移 $\mathbf p$，并用
$\int d^2\mathbf p\,(2\pi)^{-2}(|\mathbf p|^2+c^2)^{-2}=1/(4\pi c^2)$。
故 $M_x=\sqrt{m^2+x(1-x)|\mathbf k|^2}$ 时，
$$
      B_m(\mathbf k)
        =\frac1\pi\int_0^1 dx
            \int\frac{d\omega}{2\pi}
                    \omega^2\left(\frac1{\omega^2+m^2}
                                 -\frac1{\omega^2+M_x^2}\right)
        =\frac1{2\pi}\int_0^1 (M_x-m)\,dx.
$$
此式连续，$m=0$ 给 $|\mathbf k|/16$。在 $|\mathbf k|=1$ 时与 $(1+m)^{-1}$ 双向可比。对全部有限子集取上确界完成 (1)。
