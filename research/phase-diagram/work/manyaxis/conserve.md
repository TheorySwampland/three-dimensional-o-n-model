# 逐层临界均场的极限保留非负测试的两种符号

**研究推导，待复核。** 接[任意确定矩阵的一步分解](matrix.md)及[逐层反例](hierarchy.md)。本页 $d\ge2$ 是真实分量数，全部用未给定可见列的 $Q,W$。不需要 $d\le4$。测试非负指矩阵**每个元素**非负，不是半正定。

## 结论

从一枚或若干独立单位自旋出发，按[逐层均场](hierarchy.md#可供下一层使用的非负窗)作任意固定有限层的提升，下一步使用上一步的非负集体窗。参数 $T$ 逐层任取，只要求对应径向极限满足 $\delta>0$。则对任一 $\epsilon>0$，按逐次取足够大副本数的方式可使新图同时对所有实对称 $A,B\ge0$ 满足
$$
  \boxed{\quad
      -\frac2d W(A,B)-\epsilon\sqrt{W(A,A)W(B,B)}
          \le Q(A,B)\le\epsilon\sqrt{W(A,A)W(B,B)} .
      \quad}                                                       \tag{1}
$$
下界即能量协方差非负的近似版，上界即异轴二次读数负关联的近似版。故同样的图可在有号测试上达到[四维无界、五至九维严格反向](hierarchy.md#结论)，同时在逐项非负测试上保持任意小误差的
$\operatorname{Var}C_A\le(2d+d^2\epsilon)W(A,A)$。对各个 $T$ 和层数不要求误差一致。尤其没有排除固定图上某两个极弱相关的键之间有远小于右端范数的负能量协方差。

## 非负测试在一步分解中的限制

用 $\eta$ 记原图 (1) 的最小非负误差。沿用[一步分解](matrix.md#结论)，将该页的 $N$ 换为 $d$。在每一份新图上取两矩阵 $A',B'$，都逐项非负，且各自的 $W$ 平方范数为一。以下按下标 $A,B$ 区分对应的系数。先写 $A'$ 的计算。矩阵分解记成
$$
      A'=D_A+p'c_A^{\mathsf T}+c_A (p')^{\mathsf T}
                                  +\gamma_A p'(p')^{\mathsf T}.
$$
由该页的一致分母下界，$\|D_A\|_{\rm HS},|c_A|,|\gamma_A|$ 均有界，暂允许依赖原图。$|p'|=O(M^{-1/4})$，故 $D_A=A'+o_{\rm HS}(1)$。又由 $D_A a_*=0,\ c_A^{\mathsf T}a_*=0$，
$$
           c_A=\frac{A'a_*}{\tau M^{1/4}}-\gamma_A p' .
$$
因此 $c_A$ 在欧氏范数下距一份非负列为 $o(1)$，因 $a=Kp$ 非负。这里使用的是原铁磁图上单轴二点逐项非负。故该页 $\mathcal P$ 的两测试极化值 $\mathcal P_{AB}\ge-o(1)$，确实每项在换回非负矩阵或非负列后都非负，替换误差由矩阵范数和 Cauchy 给出。

以 $A_j=A'_{jj}$ 表原来的第 $j$ 个物理对角块，$A_0=M^{-1/2}\sum A_j$。将 $D_A$ 的各对角块换为这些矩阵只在平方和及 $A_0$ 中引入 $o(1)$ 误差。令
$$
   x_A=\frac{Q(A_0,P)}{\sqrt\Delta},\qquad
   u_A=\frac{\gamma_A}2+
              \frac{W(A_0,P)-a^{\mathsf T} A_0 a}{\sqrt\Delta}.
$$
因为 $a_*^{\mathsf T} A' a_*=\gamma_A\sqrt{M\Delta}/2$，
$$
        u_A=\frac1{\sqrt\Delta}
               \left[W(A_0,P)+
                   M^{-1/2}\sum_{i\ne j}a^{\mathsf T} A'_{ij}a\right]
                \ge \frac{W(A_0,P)}{\sqrt\Delta}\ge0.              \tag{2}
$$
注意对角块和跨份块的分工。只知道 $A'$ 半正定不能得到 (2)。

## 两条递推

记 $b=E Y_1^2 Y_2^2$，$\delta=(E Y_1^2)^2-b$，
$v=\operatorname{Var}|Y|^2$，$Y$ 取[该层的集体极限](hierarchy.md#可供下一层使用的非负窗)。故 $\delta=2b/d-v/d^2$。由[全部矩阵的一步式](matrix.md#结论)取未条件版本再极化，
$$
 \begin{aligned}
   W_{\rm new}(A',B')&=\sum_j W(A_j,B_j)+4b u_Au_B
                                                +\mathcal P_{AB}+o(1),\\
   Q_{\rm new}(A',B')&=\sum_j Q(A_j,B_j)
       +v x_Ax_B+\frac{2v}d(x_Au_B+x_Bu_A)-4\delta u_Au_B+o(1).
 \end{aligned}                                                      \tag{3}
$$
首行取两份相同矩阵，得
$\sum_j W(A_j,A_j)\le1+o(1)$，$W(A_0,A_0)\le1+o(1)$，$u_A\le1/(2\sqrt b)+o(1)$。由原图的 (1) 和 (2)，
$$
              -2u_A/d-e\le x_A\le e,\qquad
           e=(1+o(1))\eta\sqrt{W(P,P)/\Delta}.
$$

若 $e=0$，则第二行新增项恰为
$$
         v(x_A+2u_A/d)(x_B+2u_B/d)-8b u_A u_B/d .
$$
因两个括号各位于零和 $2u/d$ 之间，且 $\delta>0$，该项非正；加上首行新增项的 $2/d$ 后则非负至 $o(1)$。对一般 $e$，将两个 $x$ 分别投影到对应区间，符号误差至多为 $C_{d,T}(e+e^2)$。各份原图上的误差和由 Cauchy 至多 $(1+o(1))\eta$。于是
$$
        \limsup_{M\to\infty}\eta_{\rm new}
          \le \eta+C_{d,T}\left(
                  \eta\sqrt{W(P,P)/\Delta}+\eta^2 W(P,P)/\Delta
                             \right).
$$
常数不读原图。下一步的 $W(P',P')/\Delta'$ 趋于本步的 $b/\delta$，只依赖参数。独立自旋上的 $\eta=0$ 由[起点的四阶矩](match.md#独立自旋上的起点)极化，或直接算
$Q(A,B)=-2\sum_i A_{ii}B_{ii}/[d^2(d+2)]$。逐层固定参数并预留误差，就得到 (1)。

在固定层数下，可把本页的误差与[有号测试的下界](hierarchy.md#迭代)同时满足，因为每步都只要求副本数足够大。不能反过来把 (1) 用作任意有限图上的两个符号。
