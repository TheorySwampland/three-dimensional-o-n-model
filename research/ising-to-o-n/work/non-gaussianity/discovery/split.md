# 平衡场下的后验方差取等迫使两块用不同的随机点集

**研究推导，待复核。** 取[平衡场](../symmetric/fisher.md)的 W、$N=3,4$、可积纪录 $1<\rho<3/2$。这里改用[线性方差的自适应报告](budget.md)。这份报告的 Fisher 信息随报告时间一致趋零，因而与确定轮廓的必要下界形成两种实验的区别。更强的是，报告时间趋零时，先前与所有单点都正交的径向得分，必须能用**同一份原始振幅**上按报告选取的两个互补点集线性表示。报告本身看不见这两个线性量的值。

## 平衡场与三个方向

记第一块维数比例为 $p$，$p'=1-p$。平衡场为 $tM$，$M=\sqrt p\,A+\sqrt{p'}\,B$，其中 $A,B$ 是两块各一根实色的同窗磁化，取非零非负光滑紧支窗 $f$，零场 $G(f,f)=1$。记号 $^\circ$ 表减去有场均值。置
$$
 \begin{gathered}
    F=\sqrt{p'}\, A^\circ,\qquad G_1=-\sqrt p\, B^\circ,
                \quad J=F+G_1,\\
    U=M^\circ=\sqrt{p/p'}\,F-\sqrt{p'/p}\,G_1,\qquad
    D=\operatorname{Cov}(F,G_1).
 \end{gathered}
$$
$D$ 是实际有限图上这两个量的协方差。第一块平方振幅减去 $p$ 记为 $q_i$。选 $h=f/(G*f)$，取
$$
         H=\frac{D_{P-pI}(h)}{\alpha t\sqrt{pp'}}
                    =\sum_i w_i q_i,\qquad
            w_i=\frac{h(i/R)}{m_R\alpha t\sqrt{pp'}} .
$$
只读 $w_i>0$ 的点。$P$ 是第一块的正交投影。由[磁窗在报告盒内](../symmetric/fisher.md#磁窗本身在报告盒内)，对每个固定 $t$，先取热力学、格距极限，有
$$
      D\to0,\qquad
      \limsup_R\mathbb E(J-H)^2\le C_f/t^2 .
$$
$A^\circ,B^\circ$ 共同趋于两个独立标准正态，含全部固定矩。绕场向旋转给出在每一有限图
$$
             \mathbb E q_i=\operatorname{Cov}(U,q_i)=0 .
                                                                    \tag{1}
$$
在任何逐点报告后验下，$c_i^F,c_i^{G_1}$ 和 $\operatorname{Cov}_s(F,G_1)$ 都非负。因为给定振幅，两块独立，条件均值各自按所取符号递增，后验仍有振幅格条件。这也给出 $D\ge0$。

## 最接近方差上界的两个函数

用[报告 (1)](budget.md#一次分配)，报告的时刻变量为 $s$，终时 $T>0$。所有方差均在真实纵场中。取任意满足 $\sum w_i^2/r_i=1$ 的确定 $r_i>0$。写 $\epsilon^2=\mathbb E(J-H)^2$。对任意 $T,\delta>0$，
$$
   \frac1T\int_0^T\mathbb E\left[
          d_s(F)+d_s(G_1)+d_s(U)+\sum_i\lambda_i c_i^F c_i^{G_1}
                             \right]ds
          \le C_N(\delta+\epsilon^2+D/T).                           \tag{2}
$$
两后验均值鞅的交叉变差取期望至多 $D$，由终时的后验协方差非负。又
$$
 d_s(F)+d_s(G_1)\le d_s(J)+2\sum_i\lambda_i c_i^F c_i^{G_1},
          \qquad d_s(J)\le2\delta+2\operatorname{Var}_s(J-H).
$$
用 $d_s$ 是正半定二次型即可包括 $U$。结合[精确余项 (3)](budget.md#全部函数的小时间上界)，特别得到
$$
  0\le (1-e^{-T})\operatorname{Var}U-\operatorname{Var}\widehat U_T
                         \le C_N\big(T\delta+T\epsilon^2+D\big).     \tag{3}
$$
这里 $\operatorname{Var}\widehat U_T$ 也是报告对纵场强度的 Fisher 信息，计算导数时固定试验规则于设计场强，即在邻近纵场也按原先设计好的历史函数选择精度。似然中可预测控制项相消，得分恰为 $\widehat U_T$。原始 $U$ 与每个 $q_i$ 严格正交，仍须几乎取到报告的全函数方差上界。

## 逐点选边

取 $\sigma$ 在 $[0,T]$ 独立均匀，定义报告可测的集合
$$
                 S=\{i:c_i^F(\sigma)\ge c_i^{G_1}(\sigma)\},
                        \qquad H_E=\sum_{i\in E} w_i q_i .
$$
有有限图不等式
$$
 \boxed{\begin{aligned}
  \mathbb E\bigg[
      &\operatorname{Var}_\sigma(F-H_S)
        +\operatorname{Var}_\sigma(G_1-H_{S^c})
        +\sum_{i\in S,j\notin S}w_iw_j C_{ij}(\sigma)\bigg]\\
      &\hspace{27mm}\le C_N(\delta+\epsilon^2+D/T).
 \end{aligned}}                                                       \tag{4}
$$
这里 $H_S,H_{S^c}$ 仍用**未加噪声的** $q$，后验取方差会消掉各自的随机偏置。

证明记 $u_i=c_i^F/v_i$。以 $b_i=\mathbf1_{\{i\in S\}}$ 及 $v_i=c_i^H+\delta w_i/r_i$，按 $b_i=0,1$ 分开即得
$$
   \sum_i w_i v_i(u_i-b_i)^2\le
    3\sum_i\lambda_i c_i^F c_i^{G_1}
       +3\operatorname{Var}_\sigma(J-H)+3\delta .
$$
确实 $b_i=0$ 时 $(c_i^F)^2\le c_i^F c_i^{G_1}$，$b_i=1$ 时先把 $c_i^F-v_i$ 分解为 $-c_i^{G_1}+c_i^{J-H}-\delta w_i/r_i$。用[方差余项 (2)](budget.md#一次分配)把 $u$ 换成 $b$，右侧相应控制线性量误差的方差。对切割的项再用
$(b_i-b_j)^2\le3[(u_i-u_j)^2+(b_i-u_i)^2+(b_j-u_j)^2]$
及 $Cw\le v$。对 $G_1$ 取补集，平局时同样成立。由 (2) 得 (4)。

当 $t$ 充分大、$T,\delta$ 充分小且 $D/T$ 充分小时，报告本身几乎不能预测任何一个既定方差一的读数，却能指明上面这个分割。[集合的复杂度](selection.md)证明在很大的预定候选族内都找不到这样的分割。这里的限制同时覆盖两块不等维的三分量情形。
