# 分别定荷时磁化方向的选择

取[有序稀荷极限](charge-ordered.md)的三维模型，固定整数 $N\ge4$，$m=m_*(\beta)>0$，取 $2\le d\le\lfloor N/2\rfloor$ 个正交平面。周期横截面边长 $L$ 为偶数，面积 $A=L^2$。指定各平面非负整数荷 $\mathbf q=(q_1,\ldots,q_d)$，总数 $q=\sum_b q_b$。负荷可先反射相应平面。以下取无限时间首态，再取
$$
             q/A\to0,\qquad \eta(L)=o(q/A),\qquad
                   q_b/q\to p_b ,
$$
其中 $\eta(L)=1/L$ 在 $N=4$，$\eta(L)=\log(2L)/L$ 在 $N\ge5$。允许某些 $p_b=0$。以下为研究证明，待复核。

## 定理

分别定荷的固定时空窗读数沿全列趋于
$$
           \boxed{\qquad
                 \int \nu_{w(\theta)}
                          \prod_{b=1}^d\frac{d\theta_b}{2\pi},
     \qquad w_b(\theta)=\sqrt{p_b}\,e^{\mathrm i\theta_b}.
                    \qquad}                                        \tag{1}
$$
$\nu_n$ 为磁化 $mn$ 的唯一平移遍历 Gibbs 态。$w$ 记成各平面的复坐标，其它方向均为零，各角独立均匀。收敛可按相对球面先验的密度一致收敛读取。尤其各平面的投影磁化模平方在纯态分解中**几乎必然**为 $m^2 p_b$。

若只指定 $Q_1+\cdots+Q_d=q$，在整个首空间取归一化首投影，则相应极限为磁化方向在 $2d$ 维子空间的单位球面上均匀分布的混合。两项都先送时间趋于无穷。本页不把固定时间周期热迹在多个平面的分配用首空间替换。

## 一　相干张量上的精确等式

前 $d$ 个复坐标上的 $\mathrm U(d)$ 与转移 $T$ 对易，取[首空间同构 (2)](charge-order.md#一总荷空间)中的幺正约定。在总荷 $q$ 的首空间 $\mathcal V_q\simeq\operatorname{Sym}^q\mathbb C^d$，每个非负分配有一个单位权向量 $|\mathbf j\rangle$，首值均为 $\lambda_q$。对支在中间 $r-1$ 层的固定窗测试 $F$，置
$$
                   B(F)=\lambda_q^{-r}
                   \operatorname{pr}_{\mathcal V_q}\,
                           T_F^{[r]}|_{\mathcal V_q} ,
$$
用[跨层插入 (1)](charge-box.md#结论)。$B(F)$ 对整层酉转动协变，因为两端投影及每步转移与群对易。待求读数恰为
$f_{\mathbf q}=\langle\mathbf q|B(F)|\mathbf q\rangle$。可以先将 $F$ 在各指定平面共同转角下平均，这不改变各对角元，也不改变 (1) 的右侧。于是 $B(F)$ 为对角矩阵。

对单位复向量 $w$，记 $s_b=|w_b|^2$。相干张量的矩阵元恰为
$$
       b_{L,q}(s)=\langle w^{\otimes q},B(F)w^{\otimes q}\rangle
         =\sum_{|\mathbf j|=q}
           \binom q{\mathbf j}\prod_b s_b^{j_b}\, f_{\mathbf j} .    \tag{2}
$$
另一方面 $w^{\otimes q}$ 是 $e_1^{\otimes q}$ 的全层幺正转动。后者就是只指定第一荷 $q$ 的单位首态。按[单平面选态](charge-ordered.md#三等号确定磁化方向)，对每个固定 $w$，
$$
              b_{L,q}(s)\ \longrightarrow\
                   \int_0^{2\pi}\nu_{e^{\mathrm i t}w}(F)\,
                                               \frac{dt}{2\pi}.      \tag{3}
$$
具体地，取第一列为 $w$ 的酉阵，把测试换回第一平面，再用原结论。若对复多项式采用相反的群表示约定，方向 $w$ 换成 $\bar w$，这不改变已取平均的测试。右侧只读 $s_b$，恰为 (1) 用 $s$ 代 $p$ 后的值。

## 二　只需反演固定次数

先取总次数至多为 $k$ 的自旋坐标多项式 $F$。此时 (2) 虽以次数 $q$ 展开，但作为单纯形上的多项式，其次数有与 $q,L$ 无关的上界。

给出验证。把作用在 $e_1^{\otimes q}$ 上的酉阵 $U$ 移至测试后，所得读数是 $U,\bar U$ 各矩阵元的总次数至多 $k$ 的多项式。它只读第一列 $w$，故可将其它列在 $w^\perp$ 中按均匀正交标架平均。依次从最后一列往前积分。给定前面各列，当前列 $z$ 是正交补上的均匀复单位向量。$z,\bar z$ 次数不等的项为零，次数同为 $j$ 时积分为
$$
      \frac{1}{D(D+1)\cdots(D+j-1)}
       \sum_{\pi\in\mathfrak S_j}
             \prod_{h=1}^j P_{a_h b_{\pi(h)}} ,
$$
$D$ 是余维，$P=I-\sum_{i<j_0}u_i u_i^*$ 为积分第 $j_0$ 列时的相应投影，指标取所积的 $j$ 个坐标及 $j$ 个共轭坐标。这个式子由标准复高斯在余空间中作径向分解得到。因此积分不增加次数。最后只剩 $w,\bar w$，再对各坐标相位平均，只留下 $s$ 的次数至多 $\lfloor k/2\rfloor$ 的多项式。

取前 $d-1$ 个坐标为单纯形自变量。固定次数空间有限维，(3) 的逐点收敛给全部普通幂系数收敛，只需在固定的一组可逆插值点上计算。求 (2) 的指定系数时，每个普通单项式 $s^\alpha$ 对应
$$
      \frac{\prod_{b<d} (q_b)_{\underline{\alpha_b}}}
                    {(q)_{\underline{|\alpha|}}}
                           \longrightarrow \prod_{b<d}p_b^{\alpha_b},
                                                                        \tag{4}
$$
下划线表示下降阶乘。事实上以多项分布求此比值的期望即为 $s^\alpha$，而次数 $q$ 的 Bernstein 基线性独立，由齐次化即可。这里 $q$ 最终超过所用固定次数。故 $f_{\mathbf q}$ 趋于 (3) 在 $p$ 处的值，证明多项式情形。仅凭 (2) 的普通连续函数收敛，无法一般地反推中间的单个系数。

按[固定窗的迹范数 (5)](charge-box.md#二固定窗的迹范数)后送时间趋于无穷，每个分别指定的荷的读数在固定窗密度及其一阶导数上有统一界。故多项式的结论经稠密性和紧性提升到密度一致收敛。

## 三　总荷首空间

均匀复单位向量满足
$$
       \int |w^{\otimes q}\rangle\langle w^{\otimes q}|\,dw
                        = I_{\mathcal V_q}/\dim\mathcal V_q ,
$$
由酉不变、不可约和迹一得到。因此只指定总荷的归一化首投影恰为相干态的均匀混合。对固定连续测试用 (3) 及上述密度界即得最后一项。
