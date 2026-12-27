# 有限盒 Taylor 系数沿真实通道的传递

**固定共形聚点上的条件推导，待复核。** 从[真实归一割线](../modulus/score.md)的有限盒密度出发，允许任意固定有限阶。先在每个固定盒上读取系数，再控制这些系数随盒径的增长。以下证明输出根及给定整份输出后的细表都具有相应的 Taylor 系数。只在输入要求有势提升，不要求输出侧另有提升或根极限。不要求相邻实际律在全表上绝对连续。

## 输入与结论

记实基场的固定字母律为 $q$，$qK=q$，细表 $A$，粗表 $Y$。采用[实际通道的匹配分隔](../relative/matched.md#结果)和[全部有限矩空间](../relative/lift.md#实部的二阶估计) $\mathcal S_\infty$。对有限局部系数代数 $\mathcal A$，极大理想 $\mathfrak n^{m+1}=0$，取平移不变、归一的柱泛函 $\mu$，模 $\mathfrak n$ 等于 $q$。剩余域可取实数，或把所有测试同时复化。记
$$
       D_U=\frac{\mu_U}{q_U},\qquad
       \|D_{B_n}\|_{L^p(q)}\le C_p(1+n)^{a_p}
                              \quad(1<p<\infty).                  \tag{1}
$$
这里 $B_n$ 是格上半宽 $n$ 的立方，任取系数空间范数。$\mu$ 可以是实际律在每个柱上的截断 Taylor 展开。来自若干列的系数只需组成一份相容的 $\mu$。例如在一阶，实常数项为 $q$，正阶可取两份实际访问的概率差除公共正数后的逐柱极限，参见[有限盒对数密度差](../modulus/score.md#有限盒对数密度差)。

用 $p^\mu_{U,c}=\mu(A_0=c\mid A_{U\setminus0})$，即在有限表上逐点形式相除，$0\in U$。分母实部严格正。以字母 $a$ 为参考。要求
$$
      \log\frac{p^\mu_{B_n,c}}{p^\mu_{B_n,a}}
           -\log\frac{p^q_{B_n,c}}{p^q_{B_n,a}}
                  \longrightarrow \partial_c H
                    \quad\text{于 }L^1(q),\qquad
       H\in\mathcal S_\infty\otimes\mathfrak n .                     \tag{2}
$$
$\partial$ 是[真实根梯度](../modulus/letter.md#梯度和反向条件期望)。若仅给出根极限而无 $H$，本页第一节的速度论证仍适用，只要极限属于 $\mathcal S_\infty$。

置 $\widehat\mu(dA,dY)=\mu(dA)K(dY\mid A)$，$\mu^+=\mu K$。两者在各自的联合或单表上有 (1)，因 $D_{B_{C_b(n+1)}}$ 给定小盒后正是所得密度，故所有泛函可连续作用于 $\mathcal S_\infty$。记 $\mathscr L_H,\mathscr L_{H,-0}$ 为[全表或省去粗根的后验](../relative/formal.md#输入的精确意义)，实部取 $q$，正阶按全格的 $H$ 插入。以下结论不要求 $\mu$ 驻定。

* 对 $I=\mathbb Z^3$ 或 $\mathbb Z^3\setminus\{0\}$，任意细测试 $F$ 和只读 $Y_I$ 的粗测试 $g$ 属于相应 $\mathcal S_\infty$ 时，
  $$
           \widehat\mu(Fg)=\mu^+\big(g\,\mathscr L_{H,I} F\big).      \tag{3}
  $$
* $\mu^+$ 的有限根条件概率在每个有限矩中超多项式趋于 $\mathscr L_{H,-0}K_0(c\mid A)$。而且 (2) 在输出成立，可用势
  $$
     \boxed{\quad
       \mathcal T(H)=\int_0^1\mathscr P_{sH}H\,ds,\qquad
       \mathscr P_J F=\sum_{e\in J_b}\mathscr L_J\tau_e F .
       \quad}                                                       \tag{4}
  $$
  其中 $J$ 表后验势，$J_b=B_{(b-1)/2}$。势只需按根梯度取商。对任一额外方向 $V$，有
  $$
                 \partial\, D\mathcal T(H)V=\partial\mathscr P_H V. \tag{5}
  $$
  这里可另添平方为零的参数后再取它的系数。
* 若 $\mu^+=\mu$，则得到[驻定根方程 (3)](../relative/formal.md#输入的精确意义)，$\mu$ 等于相应唯一归一不变泛函。反之满足 (2) 时，只知根方程还需识别所用 $\mu$ 的驻定性。

## 根的弱极限自动给各阶速度

选择系数空间分解，使第 $j$ 阶在 $\mathfrak n^j$ 中，投到 $\mathfrak n^j/\mathfrak n^{j+1}$ 为同构。记
$$
             p_c^\infty
                =\frac{p^q_c\exp(\partial_c H)}
                              {\sum_d p^q_d\exp(\partial_d H)}
$$
其中 $p_c^q$ 是给定整份根外表的真实条件概率。实部 $p^q_{U,c}$ 对含 $B_n$ 的任意 $U$ 以 $O_p(e^{-c_p n})$ 逼近 $p_c^q$，由[根层尾 (11)](../relative/matched.md#真实根规格的加权入口)及鞅收缩。$p_c^\infty$ 在 $\mathcal S_\infty$ 中，因真实根概率有共同正下界和上述逼近，正阶只需有限次乘法。

断言当 $B_n\subset U\subset B_{C(1+n)}$，任意 $p>1$、$N>0$ 都有
$$
              \|p^\mu_{U,c}-p_c^\infty\|_p
                                     \le C_{p,N,C}(1+n)^{-N}.       \tag{6}
$$
从阶数零开始归纳。设低于 $j$ 的各阶已得 (6)。在 $B_n$ 中第 $j$ 阶的 $p^\mu$ 已有 $L^1$ 极限，因为形式概率归一的这一次项对第 $j$ 阶对数比线性、系数有界且收敛，其余只含已有各有限矩收敛的低阶项。对低阶对数比的速度直接用 (6) 与实部概率下界。

写 $\mathsf E_U$ 为给定 $A_{U\setminus0}$ 的真实条件期望。若 $U\subset V$，有限表相容给
$$
   p^\mu_{U,c}-\mathsf E_U p^\mu_{V,c}
     =\mathsf E_U\!\left[
          (p^\mu_{V,c}-p^\mu_{U,c})(D_{V\setminus0}-1)\right].
$$
取第 $j$ 阶，右侧只需低阶概率差。若 $V$ 在固定倍半径以内，则 (1)、(6) 和 Hölder 使它在任意固定 $p$ 中比任意负幂小。取 $V$ 为包住 $U$ 的固定倍大盒，此后按半径加倍。由条件期望塔式，费用按几何级数求和，末项在 $L^1$ 中趋于 $\mathsf E_U(p_c^\infty)^{[j]}$。因 $p_c^\infty\in\mathcal S_\infty$ 且不读根，与它的 $\mathsf E_U$ 之差有同样的任意幂上界。这里可用有限盒的根外逼近，具体地把含根逼近中的根固定成 $a$，真实条件概率下界控制改写费用。得 (6)。

由 (6) 和 (1)，$\mu$ 满足以 $p_c^\infty$ 为核的单点 DLR。确实对根外柱 $f$，有
$$
          \mu(f\mathbf1_{\{A_0=c\}})
                   = E_q[D_{B_n} f p^\mu_{B_n,c}]
                   \longrightarrow \mu(f p_c^\infty).
$$
换根后误差用 (6)，最后极限由 (1) 逐层算。平移及连续性允许各个位置和一般根外 $\mathcal S_\infty$ 测试。还可保留从其它格胞产生的粗报告，因为给定细表后这些通道因子不读被改写的位置。

## 固定盒的形式条件化

取 $I_n=I\cap B_n$、$\Lambda_n=b B_n+J_b$，在真实联合表上条件于
$$
            \mathcal C_n=\sigma(Y_{I_n},A_{\Lambda_n^c}).
$$
记 $\mathsf R_n=E_{qK}[\cdot\mid\mathcal C_n]$。将 $H=\sum_r H_r$ 按 $B_r$ 的柱分层，置
$$
       W_n=\sum_{i,r:\ (i+B_r)\cap\Lambda_n\ne\varnothing}
                          \tau_i H_r,\qquad
       R_n^H F=\frac{\mathsf R_n(F e^{W_n})}{\mathsf R_n e^{W_n}} .
$$
每个固定 $n$ 时 $W_n\in\mathcal S_\infty\otimes\mathfrak n$，层范数至多为 $n$ 的固定幂，指数和倒数仅需有限次运算。对固定柱 $F$ 及 $g(Y_{I_n})$ 有
$$
                     \widehat\mu(Fg)=\widehat\mu(g R_n^H F).        \tag{7}
$$

说明此处只用形式单点 DLR。固定 $n$，列出 $\Lambda_n$ 内全部细赋值 $\sigma$。真实条件概率 $p_n(\sigma\mid\mathcal C_n)$ 有依赖 $n$ 的严格正下界，属于联合表的 $\mathcal S_\infty$，由[真实细外部逼近 (9)](../modulus/score.md#粗细联合测试)对固定有限盒使用同一完整细环分隔。$W_n(\sigma,A_{\Lambda_n^c})$ 亦在该空间，因为任一固定有限改写的测度代价有限。对只差一个位置的两份 $\sigma,\sigma'$，把上一节的单点 DLR 乘读到的通道因子和其它位置指标，用真条件概率作同样运算。可知在 $\mathcal C_n$ 测试上的两份泛函
$$
             f\longmapsto
        \widehat\mu\!\left[
             f\,\mathbf1_{\{A_{\Lambda_n}=\sigma\}}\,
                       p_n(\sigma\mid\mathcal C_n)^{-1}
                       e^{-W_n(\sigma,A_{\Lambda_n^c})}\right]
$$
对 $\sigma,\sigma'$ 相同。这里通道的实际因子在真概率比和正式概率比中相消，剩余比值正是 $e^{W_n(\sigma)-W_n(\sigma')}$。这些等式可先逐个固定 $Y_{I_n}$ 的值证明。所有除以实概率的运算都在此固定盒内进行，有下界的有界实概率及其逆是乘子，由固定盒的指数尾及[乘子估计](../relative/graded.md#按阶的空间)。有限次改写连通全部赋值，乘回概率和势再求和即得 (7)。不将任何随 $n$ 指数增长的改写代价传入下一步。

## 放开真实细外部

对于固定有界细柱 $F$，有
$$
            R_n^H F\longrightarrow\mathscr L_{H,I}F
                         \quad\text{于联合表的 }\mathcal S_\infty. \tag{8}
$$
以下按每个固定有限矩及层权证明。比照[真实细外部的固定阶推导](../modulus/chart.md#全部固定阶与闭路相容)，此处允许所有有限矩的势并保留空间层权。

先证在普通 $L^p$ 中有任意负幂的误差。把 $H$ 中半宽超过 $n^{1/6}$ 的层丢去，任意固定幂损失后仍为任意负幂，因为 $\|W_n\|_p\le C_p(1+n)^3$，截断误差用 $\sum_{r>n^{1/6}}(1+n+r)^3\|H_r\|_p$。未给细外部的比较项也同样截断，势中心只取 $\Lambda_n$。在两份条件期望商中展开联合累积量，每项除 $F$ 外至多有 $m$ 枚势。若至少一枚中心在 $\Lambda_{n/2}$ 以外，在 $F$ 和最远项之间取一段宽 $c_{m,b}n$ 的完整粗环避开每枚支撑。给定细外部的版本把 $A_{\Lambda_n^c}$ 并入外端。按[匹配分隔](../relative/matched.md#真实报告环的分隔)换成内外条件边缘的积，混合累积量为零，误差在 $L^p$ 指数小。若全部中心都在内半盒，两项的中心表相同，再以外半盒的环分隔，添读细外部的改动同样指数小。这些估计可直接对截断后各项用 $\|\cdot\|_\infty\le e^{C n^{1/2}}\|\cdot\|_2$，因项数固定，指数仍有余量。位置个数只付多项式。只给粗表的比较项由[有限阶混合算子](../relative/graded.md#有限阶混合算子)收敛到 $\mathscr L_{H,I}F$，速度也为任意负幂，具体可在相同截断下用该文的指数层尾。

为保留空间权，对联合表取半宽 $\ell\ge C_b(1+n)$。把势截到半宽 $c_b\ell$，$c_b$ 足够小，使所有支撑在 $B_{\ell/2}$。费用在 $L^p$ 中为 $\ell$ 的任意负幂。用 $Y_{I_n},A_{B_\ell\setminus\Lambda_n}$ 代替 $\mathcal C_n$。中间现在是一道完整的**细字母**环，在其内端留本来已读的粗报告。由同一匹配分隔，任一固定阶条件矩的改动在 $L^p$ 为指数小乘固定幂 $\ell$。这一步只须有限高矩，不能对整个 $\ell$ 盒付最小概率。具体地，对一个乘积测试 $Q$ 先以 $e^{\epsilon\ell}$ 作截断，误差用 $Q$ 的 $2p$ 阶矩，后者按各因子的更高固定矩至多为 $\ell$ 的固定幂；截断后的差用平均总变差和有界性插值，$\epsilon$ 取小。多项相乘用 Hölder。得到 $R_n^H F$ 在这些层的共同任意负幂尾。极限项本身属于 $\mathcal S_\infty$，较低层总权由前段普通 $L^p$ 的任意负幂支付，证明 (8)。

将 (7) 中固定 $g$ 后取极限，用 $\widehat\mu$ 的联合表连续性得到 (3)。柱稠密及[乘法和后验连续性](../relative/graded.md#有限阶混合算子)给一般测试。

## 输出根与整格势

取 $I$ 略去粗根、$F=K_0(c\mid A)$，由私有通道的条件独立性，
$$
          \mu^+\big(g\mathbf1_{\{Y_0=c\}}\big)
                       =\mu^+(g p_c^+),\qquad
            p_c^+=\mathscr L_{H,-0}K_0(c\mid A).
$$
$p_c^+$ 是不读根的 $\mathcal S_\infty$ 函数。记 $U=B_n\setminus0$，选根外柱 $p_{c,n}^+$ 在 $U$ 内逼近它，全部有限矩误差随 $n$ 超多项式小，且可逐层取逼近。则
$$
  E_q\big[g D^+_U(p^{\mu^+}_{B_n,c}-p_{c,n}^+)\big]
                        =\mu^+(g(p_c^+-p_{c,n}^+))
$$
对每个 $U$ 上的测试成立。右端按 (1) 对余项逐层求和，至多为 $C_{p,N}(1+n)^{-N}\|g\|_{p'}$，$p'=p/(p-1)$，因为每层用 $D^+_{B_\ell}$ 及该层的 $2p$ 阶矩。由对偶及实部为一的 $D_U^+$ 的有限倒数有多项式矩界，得所述输出速度。

最后以 $H$ 为后验插入时，真实根比的形式微分满足
$$
       D_V\log\frac{\mathscr L_{H,-0}K_0(c\mid A)}
                        {\mathscr L_{H,-0}K_0(a\mid A)}
                              =\partial_c\mathscr P_H V
$$
由[条件协方差 (6)–(7)](../relative/variation.md#势的条件协方差)。该步只用给定势的后验和 Bayes 恒等式，无需先验驻定性。沿 $sH$ 作多项式积分即为 (4)，再作一枚方向导数得 (5)。若 $\mu=\mu^+$，输入输出根极限相同，(3) 给 $\mu\mathscr L_H=\mu$，故[正式归一泛函](../relative/formal.md#输入的精确意义)唯一。

(1) 和 (2) 仍为实际访问所需的输入。这里没有证明任意两份真实根之差按选定步长归一后满足 (1)，也没有将有限阶的相容提升成共同半径的解析更新。
