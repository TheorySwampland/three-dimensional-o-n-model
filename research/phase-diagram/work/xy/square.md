# 中点赋值中条件协方差的全格平方和

研究推导，待复核。三维最近邻 XY，$0<\beta\le\beta_c$。采用[中点条件核](kernel.md)的 $P,R_b,A,C$，两份 $A,C$ 在给定 $b$ 后独立同分布。指向不同方向的重数分别保留。以下的满测集来自[固定中性荷涨落的体积界](../../../ising-to-o-n/work/xy-threshold/tilt.md#结论)。

## 条件协方差

在几乎每个 $\beta$ 上，对任意两份固定实局部多项式 $f,g$，变量取第一份的各个有向重数，均有
$$
       \boxed{\qquad
              \sum_{x\in\mathbb Z^3}
                \mathbb E_P\big|\operatorname{Cov}_{R_b}
                                    (f,\tau_x g)\big|^2<\infty .
              \qquad}                                                \tag{1}
$$
这里平方在对 $b$ 求期望之前，$f,g$ 可以是有向的，单份条件协方差不需要符号。也不要求物理零场二点的平方可和。

给两族有限多个单份读数 $f_i$，在两份独立实现上写 $X_i=f_i(A),X_i'=f_i(C)$，并令 $K$ 为给定 $b$ 后 $X$ 的协方差阵。则
$$
 \begin{aligned}
   \operatorname{Var}(\|X-X'\|^2\mid b)
      &=2\operatorname{Var}(\|X-\mathbb E[X\mid b]\|^2\mid b)
                                                 +4\operatorname{Tr}K^2,\\
         4\mathbb E_P\sum_{i,j}K_{ij}^2
      &\le\operatorname{Var}\sum_i (f_i(A)-f_i(C))^2 .              \tag{2}
 \end{aligned}
$$
第一式只须把两个向量同时中心化。交叉内积与两个长度平方都不相关，其二阶矩为 $\operatorname{Tr}K^2$。

对右边取 $f,g$ 在 $Q_L$ 中的所有平移。每个求和项是两个局部表的多项式 $B(A,C)$，且 $B(C,A)=B(A,C)$。写成下降阶乘积的线性组合，在每个单项中抹去指定箭头，得到一个角多项式 $U_B$。具体地，若指定的两份箭头表为 $k,l$，缩放前单项为
$$
      \prod_e (A_e)_{\underline{k_e}}(C_e)_{\underline{l_e}},
$$
则相应的角单项是
$$
           (\beta/4)^{\sum_e(k_e+l_e)}
                         \exp(\mathrm i\,\partial(k-l)\cdot\theta).
$$
这是[完整流的降阶乘换荷式 (2)](../../../ising-to-o-n/work/embedding/association/alpha-prefix.md#有向流的记号)加上独立公平分配，$C$ 中的箭头按反向书写。由于两表互换对称，$U_B$ 是有限个中性荷余弦的实线性组合。两组不共用底边的局部多项式，乘积的对应角多项式是各自对应物之积。因此 (2) 右端的方差与以相同位置的 $U_B$ 之和计算的自旋方差至多差 $O(|Q_L|)$，只须逐对估计有限种重叠和对角项，物理流有统一局部指数矩。

由所引中性荷体积界在零点的二次项，每个固定余弦平移和的方差至多为常数乘 $|Q_L|$，有限个实系数用三角不等式即可。所以 (2) 两边除以 $|Q_L|$ 后有一致上界。保留左边的交叉项，由平移性及 Fatou 即得 (1)。

## 近邻荷上的分母

写 $r_h=\sqrt{d(T_h)_*P/dP}$，$T_h$ 表示把 $b$ 加中性整数表 $h$。对有向真键 $e$ 写 $\xi_e$ 为它的散度，$r_e=r_{\xi_e}$。有
$$
 \boxed{\qquad
    \sum_e\mathbb E_P
       \frac{(r_{h+\xi_e}-r_h r_e)^2}{r_e}<\infty
            \qquad(h\text{ 任意固定有限中性表}) .
 \qquad}                                                            \tag{3}
$$
写成移位式，单项等于
$\mathbb E_P r_e(b)[r_h(b-\xi_e)-r_h(b)]^2$。而两个荷都取最近邻键时，更有
$$
        \sum_f \mathbb E_P
            \frac{(r_{\xi_e+\xi_f}-r_e r_f)^2}{r_e r_f}<\infty
                    \qquad(e\text{ 固定}).                          \tag{4}
$$

先说明不带分母。选择有限箭头表 $k$ 实现 $h$。按[给定记录后的局部替换](../record/conditional.md#一次局部替换)，$r_h$ 正是用 $\beta/4$ 归一的该表下降阶乘在 $R_b$ 下的均值，亦见[条件核极限 (3)](kernel.md#对称点附近的赋值可直接取极限)。若 $e$ 在该表以外，$r_{h+\xi_e}$ 是相应乘积的均值。因此 (1) 给出不带分母的 (3)。表上的有限项由局部矩直接估计。该结论也适用于 $h$ 及每个 $e$ 同时取反，或只把 $e$ 取反。

记 $D(h,p)=r_{h+p}-r_h r_p$。密度比的乘法规则给出
$$
    D(h,-p)(b-p)=-\frac{D(h,p)(b)}{r_p(b)^2},\qquad
    D(-h,-p)(b-h-p)=\frac{D(h,p)(b)}{r_{h+p}(b)^2}.
$$
将 $b$ 平移求期望，故
$$
    \mathbb E_P\frac{D(h,p)^2}{r_p^2}=\mathbb E_P D(h,-p)^2,\qquad
    \mathbb E_P\frac{D(h,p)^2}{r_{h+p}^2}=\mathbb E_P D(-h,-p)^2 .
$$
第一式与无分母式用 Cauchy 得 (3)。当 $h=\xi_e,p=\xi_f$，由[局部商界 (1)](coin.md#结论)，在半强度下有 $r_{h+p}\le C r_h r_p$，常数不依赖两条键的距离。此式可先在有限图使用再由前述中点极限传递。第二式与无分母式用 Cauchy 即得 (4)。

## 对分段信息的解释

在有限图中，(3) 的和以对应的半强度系数比代入，给出[反读时间的二阶耗散](../interface/bridge.md#不加卷积而改读数时刻)在指定中点的瞬时值，省略统一的边系数。并且
$$
 \sum_e\mathbb E_P
       \big(\sqrt{r_{h+\xi_e}}-\sqrt{r_h r_e}\big)^2 <\infty .        \tag{5}
$$
事实上每一项至多为 $\mathbb E_P D(h,\xi_e)^2/r_{h+\xi_e}$，用上面的第二个换元、Cauchy 和无分母式即可。这里对固定的 $h$ 不要求近邻或有界支撑直径的一致常数。特别 (5) 控制[抛币方差 (4)](coin.md#抛币方差和熵)涉及的未卷积项的全格和，但没有得到随源点拉开仍为温度对数预算量级的上界。上述结论是直接在全格证明的，没有用有限图总和无损传极限。
