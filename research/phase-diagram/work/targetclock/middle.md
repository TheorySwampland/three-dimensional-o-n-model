# 两个圆周分担同一条真桥的三次占时

研究推导，待复核。有限零场铁磁球面图，$N=4$，各点平方半径为 $q_i>0$，含实际半径的复坐标为 $z_i$。采用[普通链时间密度 (4)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)的 $\mu^q_{xy}$，总质量 $G_{xy}=\langle z_x\bar z_y\rangle_q$。令 $v$ 为非负点表，$V=\operatorname{diag} v$，记
$$
   T(v)=\sum_i v_i T_i,\qquad
       M_{xy}=\int T(v)\,d\mu^q_{xy}
             =\tfrac12\sum_i v_i\langle z_i^2\bar z_x\bar z_y\rangle_q .
$$
本页所有矩阵元不除以端点质量。

## 以中间一枚时间标记分开

有
$$
       \boxed{\quad
          \int T(v)^3\,d\mu^q_{xy}\le 6 (M V M)_{xy}.
             \quad}                                                \tag{1}
$$
固定桥，三次独立抽取标记，用真实时间的先后排序。中间标记位于 $i$ 时，将它所在的停留分为两段，在此断开，保留另外两枚标记。由上述密度的时间切口规则，得到两条指定桥 $x\to i,i\to y$，各取一次 $T(v)$，两桥共用原来的一张总表 $q$。即使两次或三次标记选在同一段停留，分拆变量的 Jacobian 仍为一，前后标记依然分别在两段上积分。排序系数为六，断口权为 $v_i$。两端相同也允许。

按[共同染色 (2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/color.md#一份公共的底层测度)，两条桥分别归入两个平面，给定第一平面的平方振幅表 $a$ 后独立。故断口 $i$ 的质量除去 $6v_i$ 恰为
$$
        \mathbb E_{\rho_q}\big[
                   M^{(2)}_{xi}(a)\, M^{(2)}_{iy}(q-a)\big].
$$
这里 $M^{(2)}$ 是以相同规范在圆周图中计算的一访。由同点时间切口，它是带实际半径的平衡角矩的非负和，关于本平面的所有振幅逐项不减，用圆周 Ginibre 即得。由[两块振幅的格条件](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)，上式至多为两个均值的乘积。分别按单桥染色恢复即为 $M_{xi} M_{iy}$。这证明 (1)。染色前必须先断成两条指定桥。这里没有断言固定有序步列关于半径不减。

## 实际星形调温

保持 $v$ 不变。沿分段光滑的表 $q(s)$ 走，要求 $|\dot q_i|\le v_i q_i^2$。实际的单位自旋图中键强是 $J_{ij}\sqrt{q_i q_j}$，各端标签也要乘回半径。以下不要求增减同向。由[带一访的半径导数 (1)、(2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md#普通两点和一枚标记)，
$$
   |\dot G_{xy}|\le 3 M_{xy},\qquad
       |\dot M_{xy}|\le 4\int T(v)^2\,d\mu^q_{xy}
                           \le 4\sqrt{6 M_{xy}(M V M)_{xy}} .       \tag{2}
$$
末步是 Cauchy 及 (1)。以上逐项绝对值对不随 $s$ 变的非负端窗同样成立。处处用当前真实图的一访，改变了全部相关的振幅律。

令 $D=\operatorname{supp} v$，取
$$
     L=\max_{i\in D}\sum_j M_{ij} v_j,\qquad
                 B_x=\sum_j M_{xj}v_j,\quad E_x=\max_{i\in D}M_{xi}.
$$
非空 $D$ 有 $L>0$。若 $s\sqrt{L(0)}\le c$，则
$$
 \boxed{\begin{aligned}
     L(s)&\le 4 L(0),\\
     B_x(s)&\le 2 B_x(0),\qquad E_x(s)\le 2 E_x(0),\\
     |\sqrt{M_{xy}(s)}-\sqrt{M_{xy}(0)}|
            &\le C s\min\{\sqrt{E_x(0)B_y(0)},\sqrt{B_x(0)E_y(0)}\}.
 \end{aligned}}                                                     \tag{3}
$$
事实上对 (2) 按 $v_y$ 求和并用 Cauchy，$(M V M v)_x\le L B_x$ 给 $|\dot B_x|\le 4\sqrt{6 L} B_x$，故 $|L'|\le4\sqrt6 L^{3/2}$ 几乎处处。对取到最大值的 $i$ 用 $(M V M)_{xi}\le E_x L$ 得同一对数速度界。积分并缩小 $c$ 得前两行。对 (2) 除以 $2\sqrt{M_{xy}}$，利用 $(M V M)_{xy}\le E_x B_y$ 及交换两端得到末行。零分母可先加正数再降到零。

特别取 $v=\mathbf1_D$、$q_i(s)=(1-s v_i)^{-1}$。这是整个 $D$ 内真正增加铁磁温度参数、跨界键取几何平均的图。在路径上不曾只改条件圆周图的边强。对三分量，两块中一块为一维，尚无以上一访关于该块半径单调的输入。
