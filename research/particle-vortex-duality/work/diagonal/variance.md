# 角长波的二阶矩不损失

**研究推导，待复核。** 在[固定格距角方向](ray.md#结论)及[联合 Poisson 边量](parallel.md#结论)的条件下，送 $r\to\infty$，保持格距固定。则所有弱极限中的高斯强度都满足
$$
             \boxed{\quad a=\lambda_{\epsilon,t}.\quad}            \tag{1}
$$
故单极各整数方向在这些测试上与 Poisson 边量联合趋于同一个高斯极限，协方差由[联合式 (1)](parallel.md#结论)给出。对每个固定标量窗，各个实、虚分量的平方一致可积。在任一固定组测试上，联合弱收敛也给出二阶 Wasserstein 收敛。未声称四阶矩收敛，未在去格距前作普通二阶矩的统一控制。

## 对有界角块使用固定层留数

取紧支光滑实径向 $f$，$\int f=1$。记 $\Phi_r=\Phi_{1,r}$，$L=\epsilon r$。令 $\sigma(u)=\sin u$，取一列有界标号
$$
                             A_r=\sigma(\Phi_r(f)).
$$
这是[角块的旋转公式](rotate.md#结论)所用的立方标量，盒心取对偶站，支撑半径至多 $D r$。对于任何一条得到[高斯聚点](ray.md#结论)的子列，
$$
       \frac{E\dot A_r}{\sqrt L}
          =E\left[\sigma'(\Phi_r(f))
             \frac1{r^3}\sum_x f(x/r)
                  \frac{\operatorname{Re}(Z_x\bar U)}{\sqrt{m_1}}
             \right]
          \longrightarrow E\cos\Phi(f)=:b>0 .
$$
确实第二因子在二范数中趋于一，余下只用有界连续函数收敛。令 $C_r(n,y)$ 为 $A_r$ 在格点平移 $(n,y)$ 下的中心化配对。对任意固定 $t>2D+2$，取 $n=\lceil tr\rceil$。将[留隙下界 (2)](rotate.md#结论)在 $n$ 到 $2n-1$ 求平均，除以 $L$，得
$$
       \frac{2}{nr}
              \sum_{y\in\mathbb Z^2}[C_r(n,y)-C_r(2n,y)]
                           \ge \lambda_{\epsilon,t_{\rm phys}}
                                          (E\dot A_r)^2/L .
                                                                    \tag{2}
$$
本页 $t$ 是重标时间，$t_{\rm phys}$ 表固定的物理质量平方增量。右端的 $\lambda_{\epsilon,t_{\rm phys}}$ 正是 (1) 中使用的系数。

左边用有界性即可取有限横向盒极限。移动测试中心的取整由 $\Phi_r$ 的二矩控制。在 $|y|\ge C(t+D)r$，由时间偶性与[空带差分 (3)](rotate.md#紧支角词的留数)，
$$
             |C_r(n,y)-C_r(2n,y)|\le C_D r n^2 |y|^{-3}.
$$
这是二阶单位差分从时间零两次累加得到，所积尾在重标后可和，无须将两个未作差的和分别送到无穷。故取格步尺度极限得到
$$
       \frac2{t}\int_{\mathbb R^2}
            [C_\sigma(t,y)-C_\sigma(2t,y)]\,d^2y
                         \ge \lambda_{\epsilon,t_{\rm phys}} b^2 ,
                                                                    \tag{3}
$$
其中 $C_\sigma$ 是极限高斯场中 $\sin\Phi(f)$ 的中心化配对。

## 用远处的高斯配对识别常数

对 $|x|>2D$，由 $f$ 径向及均值公式，
$$
     E[\Phi(f)\Phi(\tau_x f)]=a/(4\pi |x|).
$$
因此
$$
       C_\sigma(x)=b^2\sinh\!\left(\frac{a}{4\pi |x|}\right)
                    =\frac{a b^2}{4\pi |x|}+O(|x|^{-3}).
$$
将其代入 (3)，误差为 $O(t^{-2})$。主项用
$$
     \int_{\mathbb R^2}\left(
          \frac1{\sqrt{t^2+|y|^2}}-\frac1{\sqrt{4t^2+|y|^2}}
                        \right)d^2y=2\pi t .
$$
令 $t\to\infty$，得 $a b^2\ge\lambda_{\epsilon,t_{\rm phys}} b^2$。反向已由原格二点收敛与 Fatou 得到。由于 $b>0$，(1) 成立。

任何子列均可再抽成上述高斯弱极限，强度相同。原二矩收敛到同一值，故平方一致可积，联合有限维分布也有相同结论。这里使用有界正弦而仍能读到完整留数，依靠的是先对每个固定块用**无穷远**确定 (2) 的右端，再由谱单调性在有限间隔保留该下界。
