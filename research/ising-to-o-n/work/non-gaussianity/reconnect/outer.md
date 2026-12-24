# 盒缝以外四枚普通腿一起向内替换

**研究推导，待复核。** 沿用[盒缝外三枚普通腿](../summable/cubic.md)的三维最近邻、固定有限 $N\ge2$、周期磁化率端点 $\beta_*$ 及平移不变态，先取热力学极限。这里只用净二荷扇区的非负性、反射正性和体积磁窗的累积量。固定比较窗和外层之间的**尺度比**，把原来三枚普通腿的替换扩展到四枚，将初始半径改到原盒附近。

## 结论

给出盒及全部邻点支于 $Q_a$，$P,Q$ 为盒内任意格点概率。用[净二荷盒缝](../arrival/weight.md#结论)的 $A(P,Q),B,d\omega$。取固定二进整数 $b_0\ge 1$，
$$
     H_t=v_{t/b_0},\qquad J_t(i)=t^{-2}f(i/t),
$$
其中 $v$ 为[单桥壳](prefix.md)；$f$ 为非负光滑径向母窗，支于 $1/3<|x|<3$，其牛顿势在内球也为 $1/2$。记
$$
      \epsilon_t=\sum_{s\ge1}2^{-|\log_2(s/t)|/2}\eta_s,\qquad
          K_t=t^{-1}B(H_t,J_t,J_t;J_t),\qquad X_t=B(H_t,H_t) .
$$
$s,t$ 均二进，$\eta_t^2$ 如[盒缝三腿](../summable/cubic.md#结论)，按下面的固定几何作常数放宽。特别 $\sum_t\epsilon_t^2<\infty$。只要 $t\ge C_{b_0}a$，就有
$$
   \boxed{\quad
      \int A(P,Q)\,|K_t-c_t X_t|\,d\omega
                   \lesssim_{b_0,f} a/t+\epsilon_t,\qquad
      c_t=\frac{2V(J_t,J_t)+V(J_t,H_t)}t\lesssim1 .
           \quad}                                                   \tag{1}
$$
$X_t$ 也可换成 $B(v_t,v_t)$。因此前一枚窗和其它三枚窗可以只差固定比例距离，仍没有固定的比值误差。衰减项只来自**内盒相对外腿**的尺度。结论控制绝对误差的积分，并未把右端改成相对于 $A(P,Q)X_t$ 的误差。

## 带筛选的内读数

用任意 $|h|\le1$ 的实盒缝筛选及[局部函数](../arrival/weight.md#读出盒缝的局部函数)置
$$
                        F=L_h z_P z_Q .
$$
$F$ 的净荷为二。$Z_j$ 为外部普通体积磁窗，每枚用 $z$ 或 $\bar z$，高至多 $Ct^{-5/2}$，支在 $ct\le |x|\le Ct$。与[删掉筛选 (4)](../summable/cubic.md#保留一份任意筛选)相同，只要 $F$ 与所取的 $Z_j$ 同侧且离镜面均有正比例 $t$ 间隙，有
$$
                \left\|F\prod_{j=1}^m Z_j\right\|_\Theta\lesssim t^{-1}
                          \qquad (0\le m\le4).                     \tag{2}
$$
确实两枚真点各乘 $\sqrt t$ 后，删去两处筛选，异号腿二点都有常数界，与真点同侧的反号腿是体积窗。用[逐对抽取](exchange.md#结论)即可。非反射的平衡乘积同样有界。所有固定支撑常数可依赖 $b_0$。

## 四枚普通腿中的一枚是 Laplace

考虑三负一正的普通四腿，用准确二点定义
$$
       :Z_1 Z_2 Z_3 Z_4:
          =Z_1 Z_2 Z_3 Z_4-
                 \sum_{i<j}\langle Z_i Z_j\rangle
                               \prod_{k\notin\{i,j\}} Z_k .
$$
因只有一枚正腿，无二次收缩。若 $Z_1$ 的权为 $t^{-1/2}L[\phi(\cdot/t)]$，$\phi$ 为支在固定紧环带的实光滑母窗，则
$$
              |\langle F:Z_1 Z_2 Z_3 Z_4:\rangle|
                                        \lesssim t^{-1}\eta_t .     \tag{3}
$$
为证，先分割势再施格点 Laplace。逐个坐标方向片处理，将其余三窗分成固定数目的小盒。每种组合取一张面，令第一片和 $F$ 分居两侧，避开另三盒并保持固定比例间隙。这如同[三枚普通腿的分面](../summable/cubic.md#三枚普通腿中一枚为-laplace)。

把两侧普通窗各自用同一规则作 Wick 排序，尚有的跨面二点在下一步处理。含 $F$ 的一侧由 (2) 控制。含第一片的一侧，所用一至四枚普通窗的排序乘积有反射范数 $O(\eta_t)$。事实上纯二点分拆只留跨面配对，两枚 Laplace 腿合付 $O(e_t^2)$。出现任一至少四次的累积量的分拆合计为 $O(d_t)$。到六次直接用[四阶与六阶](../summable/average.md#两对变量的正性)。八次也一样，所引页的锥方向 $H$ 给
$$
           |\operatorname{cum}_8(H)|
             =\frac{8!}4\sum_\nu \lambda_\nu^4
             \le\frac{8!}4\left(\sum_\nu\lambda_\nu^2\right)^2
             \lesssim d_t^2 .
$$
对八个参数在足够小固定立方体内作同样的多项式插值即可用于任意八枚体积窗。其它二点和收缩系数由红外核有界。

若额外的跨面二点包含第一片，则付 $O(e_t)$，其余用 (2)。若不含第一片，余下两枚腿同为负，第一片在内。沿刚才的面作反射 Cauchy，第一片所在侧若还含第二枚腿，它同号故内部收缩为零，仍有 $O(\eta_t)$ 反射范数。得到 (3)。同样分面直接给两枚负腿时的
$$
       |\langle F Z_1 Z_2\rangle|\lesssim t^{-1}\eta_t               \tag{4}
$$
其中一枚用上述 Laplace 权。

## 外部余尾

若第一片改成半径 $s\ge C t$ 上的 $s^{-1/2}L[\phi(\cdot/s)]$，其余腿仍在 $t$ 级，(3)、(4) 的上界可改为
$$
                     C t^{-1}\sqrt{t/s}\,e_s .                     \tag{5}
$$
确实 $F$ 乘上其余全部腿的净荷为一或负一，由 (2) 在六张 $O(t)$ 的外面有 $O(t^{-1})$ 反射范数，按[六面预测](../../continuity/prediction.md#结论)传到 $s$ 级。再与第一片反射 Cauchy。若所扣收缩只用余下三枚中的两枚，未收缩的近区乘积仍有非零荷。若其中包含第一片，二点本身付 $O(\sqrt{t/s}\,e_s)$。同一证明对普通 $s$ 级窗允许去掉 $e_s$。

考虑四个未定标窗，各为 $H_t$ 或 $J_t$，取一枚的差 $H_t-H_{t/2}$ 或 $J_t-J_{t/2}$，其它均取同一对半径的任一选择。各腿除以 $\sqrt t$。由[径向势的环带分解](../summable/cubic.md#把球壳逐次移近)，该差窗在近区是固定数目的上述 Laplace 权，在远处 $s\ge C t$ 各有一个 (5) 的权乘 $O(\sqrt{t/s})$，另有格点与连续 Laplace 的差，在各相应位置多付 $O(s^{-2})$。所以 (3)、(4) 的右端此时可用
$$
                  C t^{-1}\sum_{s\ge t}(t/s)\eta_s .
$$
将 $H_t$ 与 $J_t$ 直接作差也一样，因为两势在内区同为 $1/2$。对 $v_t$ 亦然。

## 逐个半径求和

令
$$
              M(t)=\left\langle F:
                 \bar z_{H_t}\bar z_{J_t}^{\,2} z_{J_t}:
                         \right\rangle .
$$
恢复四腿各自的 $\sqrt t$ 倍，逐腿相减得
$$
        |M(t)-M(t/2)|\lesssim t\sum_{s\ge t}(t/s)\eta_s .
$$
在最低的允许尺度 $t_0\asymp_{b_0} a$，由 (2) 的非反射版本有 $|M(t_0)|\lesssim t_0$。对半径求和后除以 $t$，得
$$
                         |M(t)|/t\lesssim a/t+\epsilon_t .
$$
两枚负腿的估计 (4) 则给出
$$
    |\langle F\bar z_{H_t}(\bar z_{J_t}-\bar z_{H_t})\rangle|
       +|\langle F(\bar z_{J_t}^2-\bar z_{H_t}^2)\rangle|
                              \lesssim\epsilon_t .
$$
展开 $M(t)$ 所扣的三个二点，用这两项替换余下的两枚负腿，再对筛选 $h$ 取上确界，就得到 (1)。

若 $Q$ 是真点，[净二荷一枚反端通量 (2)](../arrival/weight.md#结论)中还需要去掉镜侧真点的高度限制。[两侧同时平均](screen.md)给出不含这一限制的推论。
