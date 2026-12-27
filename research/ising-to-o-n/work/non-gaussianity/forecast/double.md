# 同号弱外腿的任意固定幂与逐格报告

**研究推导，待复核。** 在[一根任意弱外腿](../harmonic/weak.md#设定及结论)及[有号报告后的整个函数](../harmonic/weakpost.md#记号与结论)中，增加一批来自同一零方向的外标签。外腿只按与内区的二点作单位。未用外窗自己的方差或给定长度后的单调性。

## 结论

三维最近邻零场单位球面，固定有限 $N\ge3$，偶周期磁化率端点先取原温度的周期极限，W 和 $3/2<\rho<2$ 的宽二荷纪录。沿用所引两页的所有内盒记号，$U=(-\mathrm iY^0,Y^\perp)$，$n=R^3$，$\eta$ 是主窗亏损四次根。外窗取
$$
              X=\sum_l w_l(U_l^0+U_l^1),\qquad
              w_l\ge0,\qquad
         \max_{i\text{ 在内盒}}\sqrt n\sum_l K_{il}w_l\le C_0 .
$$
允许内外位置重叠。只需外窗有限支撑，可随格距变化。写 $Y_*=\eta X$，$\mathcal W(z)=\exp\{z^\top U-z^\top A z/2\}$，其中 $A=\pi UU^\top$ 只取内盒。对任意固定整数 $m\ge0$，令
$$
      T_l^{(m)}=\left.\partial_z^{\otimes l}
                            \pi[Y_*^m\mathcal W(z)]\right|_{z=0}.
$$
对每个固定 $k\ge0$ 及逐点模至多 $C_1/\sqrt n$ 的复色内列 $F_1,\ldots,F_k$，有 $a>0$，
$$
 \boxed{\qquad
    \left\|T_{k+j}^{(m)}
                  [F_1,\ldots,F_k,\cdot^{[j]}]\right\|_{\rm HS}
           \le C_{m,k} C_m^{j+1}\sqrt{j!}\,\eta^{k+a}
                         \qquad(j\ge1).
       \qquad}                                                       \tag{1}
$$
$j=0$ 时去掉额外幂。

在[有号报告](../harmonic/weakpost.md#记号与结论)中，记
$$
      \chi^{(m)}(F)=\pi[Y_*^m\mathcal W(F/\eta)],\qquad
      \chi_y^{(m)}(F)
         =\pi_y\left[Y_*^m e^{g^\top(U-m_y)/\eta-g^\top C g/(2\eta^2)}\right].
$$
$g=(I+Q A)F$，$m_y,C$ 为参考高斯后验的均值和协方差。要求报告在连同外腿时保持实锥的稳定性。固定任意有限个上述内列和任意整数 $m_0$，则在参考记录概率至少 $1-\eta^b$ 的同一事件上，
$$
 \boxed{\quad
     \max_{0\le m\le m_0}
        |\chi_y^{(m)}(F)-\chi^{(m)}(F)|\le\eta^b,\qquad
     F=\sum_l z_l F_l,\qquad
                  \sum_l|z_l|\le\log^{1/8}(1/\eta).
       \quad}                                                       \tag{2}
$$
$b>0$ 可依赖固定上界。极化后允许各外窗不同，仍须同号且满足同一二点条件。这里的外腿保留为本身，未用报告把它预测为内区的某一线性式。

## 小复盘中的外腿矩

令 $Z=F^\top U$，先取实闭未来锥内的 $F$。对 $|s|\le c/\eta$，令 $\mu_s$ 为按 $e^{sZ}$ 归一的表。则
$$
         |\mu_s Y_*^l|\le C^l
                          \qquad(l\ge1).                           \tag{3}
$$
这里先只需任意固定阶。按[两变量行列式](../fock/pencil.md#两块的谱)沿内方向 $Z$ 及外方向 $X$ 作实稳定多项式逼近。在实际变量 $s,t$ 上归一常数项为一，得表示
$$
 P(s,t)=\det
       \begin{pmatrix}
               I+sB&t D\\
               sD^\top&I+t C'
       \end{pmatrix}.
$$
$B,C'$ 实对称。它来自常数可逆的实对称铅笔，$s,t$ 的系数半正定，按 Sylvester 恒等式改至两块。外方向取同号纯荷的零方向，球面稳定逼近按[配平的两荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)保留 $P(0,t)=1$，故 $C'=0$。也可不要求每次逼近保留该等式。事实上 $P(0,t)\to1$ 给 $\operatorname{tr}(C')^2\to0$（指矩阵平方的迹）、$\operatorname{tr}C'\to0$，在以下固定格距的极限可先去掉这块。

由内窗四阶系数，$\|B\|\lesssim\eta$。又 $\operatorname{tr} D^\top D$ 为负的混合二阶对数导数，极限 $-\pi[X Z]\lesssim1$。因此在 $|s|\le c/\eta$，
$$
          \frac{P(s,t)}{P(s,0)}
                 =\det(I+t C'-s t D^\top(I+sB)^{-1}D).
$$
去掉 $C'$ 后的非恒等部分迹范数至多 $C|s t|$。在每个固定格距，也可由 $\operatorname{tr} C'\to0,\ \|C'\|_{\rm HS}\to0$ 对各个固定次对数系数先取极限，得到相同的系数界。用行列式逐阶估计，$t^l$ 的系数至多 $(C |s|)^l/l!$，这就给 (3)。沿闭锥方向的这些界对所有所取标记一致。对 $s$ 用 Cauchy，再在严格时间窗附近极化，每次只多付次数的指数，故缩小 $c$ 后 (3) 对复标记成立，常数至多再乘 $C^l$。

## 每次加入一根居中的外腿

在实区间 $|s|\le c/\eta$ 固定 $\mu=\mu_s$，只取实闭锥标记。由[单外腿 (2)](../harmonic/weak.md#设定及结论)，
$$
                 \|\operatorname{Cov}_\mu(Y_*,U)\|_2
                                               \lesssim\eta^{a_0}.
$$
依次令 $\mu_0=\mu$，
$$
    m_i=\mu_i Y_*,\quad
    d\mu_{i+1}=(1+Y_*-m_i)\,d\mu_i,\qquad
    d\widetilde\mu_{i+1}=(1+\lambda(Y_*-m_i))\,d\mu_i,\qquad
                             \lambda=\eta^{-a_0}.
$$
$i$ 只到 $m-1$，继续递推时只用 $\mu_{i+1}$。每份都已归一，是实常数加一次方向导数，因而保留所有内外变量的实稳定逼近，参见[单根居中](../harmonic/weak.md#在实区间上先中心化外腿)。由 (3) 归纳，$\mu_i$ 的全部所需固定阶 $Y_*$ 矩有界。

记 $v_i=\operatorname{Cov}_{\mu_i}(Y_*,U)$，在一组固定闭锥色基内按位置读出各坐标。由[三阶微分界 (4)](../slow/array.md#实稳定多项式的一项微分界)，
$$
 \begin{aligned}
     (v_{i+1})_l
         &=(v_i)_l+\kappa^{\mu_i}_3(Y_*,Y_*,U_l)
                                    -\kappa^{\mu_i}_2(Y_*,Y_*) (v_i)_l,\\
     |\kappa^{\mu_i}_3(Y_*,Y_*,U_l)|
         &\le2\sqrt{-\kappa^{\mu_i}_2(Y_*,Y_*)}\ |(v_i)_l|.
 \end{aligned}
$$
故 $\|v_i\|_2\lesssim_m\eta^{a_0}$。尤其可以每次都用同一个 $\lambda$。

两种改表中若系数为 $d=1$ 或 $\lambda$，内均值的变化为 $d v_i$。写 $B_{lk}=-\operatorname{Cov}_{\mu_i}(U_l,U_k)$，内协方差的变化逐项至多
$$
            2 d\sqrt{B_{lk}|(v_i)_l (v_i)_k|}
                          +d^2 |(v_i)_l (v_i)_k| .
$$
由矩阵算子范数和 $d\|v_i\|_2\lesssim_m1$，后者在 Hilbert–Schmidt 范数有界。初表 $\mu$ 相对于 $sAF,A$ 的两个误差有界，见[宽纪录协方差](../harmonic/wide.md#结论)。归纳便知所需的 $\mu_i,\widetilde\mu_{i+1}$ 两类表都有这两个一致界。

于是对参考均值 $sAF$ 和参考协方差 $A$ 的 $j$ 阶 Wick 词 $\mathcal P_j$，两类表的期望平方和开根都至多 $C_m^{j+1}\sqrt{j!}$，由[稳定矩平方和](weight.md#结论)后补回均值、协方差的有界误差即可。将 $\widetilde\mu_{i+1}$ 与 $\mu_i$ 相减再除以 $\lambda$，得到
$$
    \|\mu[P_{i+1}(Y_*)\mathcal P_j]\|_{\rm HS}
                    \le C_m^{j+1}\sqrt{j!}\,\eta^{a_0},\qquad
    P_{i+1}(z)=(z-m_i)\prod_{d<i}(1+z-m_d).
$$
$P_l$ 均首一，$\mu P_l(Y_*)=0$，其余系数有界。因此可按次数从低到高换回 $Y_*^l-\mu Y_*^l$，代价只依赖 $m$。这一步保留了双外腿中 $\mu Y_*^2$ 的常数项；不需要用它的大小支付居中误差。

## 固定次数和整批记录

设 $V_j(s),V^{(m)}_j(s)$ 分别为 $\pi[\mathcal W(sF+z)]$ 和 $\pi[Y_*^m\mathcal W(sF+z)]$ 在 $z=0$ 的 $j$ 阶导数。上一节乘回标量 Wick 指数，得到
$$
       \|V^{(m)}_j(s)-(\mu_s Y_*^m)V_j(s)\|_{\rm HS}
               \le C_m^{j+1}\sqrt{j!}\,\eta^{a_0}
                         \qquad(s\text{ 实},\ |s|\le c/\eta).
$$
在复盘上可用粗界 $C_m^{j+1}\sqrt{j!}\eta^{-j}$。只须对如下有限批零场表使用[交错大圆](dense.md#结论)：
$$
                       \pi_i=(1+Y_*)^i\pi,\qquad 0\le i\le m .
$$
因纯荷配平，全部表在零处已归一。均值改变量逐点至多 $C_m\eta/\sqrt n$，协方差改变量至多 $C_m\eta^2/n$，后者只用同号两腿与外窗的二点积上界，两个外腿不能自配。沿 $sF$，所添标量因子为 $\mu_s(1+Y_*)^i$，由 (3) 在复盘上一致有界且在零取一，故在略小复盘有正模下界，前四次对数系数分别为 $O_m(\eta^l)$。这些就是[一根情形的大圆输入](../harmonic/weak.md#复盘与取系数)。将 $Y_*^m$ 写成上述各份表的固定线性组合，得所说复盘粗界。

再按同处的实区间插值、Cauchy 与极化，$k$ 根标记的代价至多 $C_{m,k}\eta^k(1+\log(1/\eta))^{2k}$。乘积部分用 (3) 和[内窗混合估计](../harmonic/rough.md#结论)，得 (1)。无自由腿时由 (3) 及标量 Wick 指数直接取系数即可。

最后对上面的 $\pi_i$ 逐份用[一根外腿的报告证明](../harmonic/weakpost.md#两张初始表)。具体地，初表 (2) 的第一行仅把 $C$ 换成 $C_m$：刚才的实区间插值对变动 $k\le J=\log(1/\eta)$ 截断到 $C_m(k+j+1)J$，故费用至多 $(C_m(k+1)J)^{C_m(k+1)}$ 乘一份 $C_m^j$。该处初表第二行沿闭锥的整个函数界只用零至四次对数系数，已在前段核实。恢复半径处每份实际后验仍是同一个实仿射方向因子的 $i$ 次方插入，实稳定性不变。因而有限批表共同选记录，除回原配分，最后对各 $i$ 作二项式反演，即得 (2)。
