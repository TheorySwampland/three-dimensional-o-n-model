# 磁化率发散时的三次谐波下界

研究推导，待复核。三维最近邻 XY 模型，指数中有齐次纵场 $hX$，$X=\cos\theta$。记 $M=\langle X_o\rangle_h$，$C_k=\langle\cos(k\theta_o)\rangle_h$。若 $\beta\in\mathcal D_2$，则

$$
   \boxed{\qquad
       C_3\ge c h,\qquad
       C_2\ge c\sqrt{h M}\qquad (0<h\le1).
   \qquad}                                                        \tag{1}
$$

常数可在正紧逆温区间上一致选取。特别在 $[\beta_\chi,\beta_c]$ 上，
$$
      \frac{C_2}{h/M}\longrightarrow\infty .
$$
确实由[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md)和[正场倒数](../../../ising-to-o-n/work/xy-threshold/susceptibility.md#同时趋近的正场倒数)，$M^3/h\to\infty$。在假设的开温区里，(1) 也严格改进 $C_2\ge M^4$，因为[磁化上界](../../../ising-to-o-n/work/xy-threshold/field.md#结论)给 $M^7/h\to0$。

## 有限图上的不等式

在度有界的有限简单图上，点积键取任意有界非负值。令
$$
 A_i=\sum_j\langle X_i X_j\rangle_0,\qquad
        A_* = \max_i A_i .
$$
记 $m_i=\langle X_i\rangle_h$，$C_{k,i}=\langle\cos(k\theta_i)\rangle_h$。有
$$
  0\le \sum_i(A_i-m_i/h)\le \frac{C A_*}{h}\sum_i C_{3,i} .        \tag{2}
$$

证明用[弱场前缀](charge.md)的记号，取 $N=2$。先前 (3) 的纵向增加由圆周 Ginibre，横向减少由[振幅 FKG](../axis/comparison.md#两次投影)得到。故 (4) 成立。(6) 到 (12) 中的配对和度数证明亦适用于圆周，度数估计直接用带鬼点的圆周图，不用分解给定半径的第二块。这里完全不需要 (5)。

在 (11) 令 $b\downarrow0$，固定有限图可逐项传递极限。写 $Y=\sin\theta$，则
$$
  U_0(p,i)=\sum_j p_j\langle X_i X_j\rangle_{p,0}
              \le A_i,\qquad
  U_h(p,i)=\sum_j p_j\langle Y_i Y_j\rangle_{p,h}\le U_0(p,i).
$$
第一个不等号来自同时减弱各向同性耦合的 Ginibre 比较。第二个等式是共同转动，第二个不等号用横向减少。相比三、四分量的证明，现在可将另一张图的行和直接控制在 $A_*$ 内，故可把场从 $h$ 一直比较到零。

令 $D=U_0-U_h$，$a_i(p)=\langle\cos(2\theta_i)\rangle_{p,h}$。由 (11) 相减，先保留 $R_h$ 的项传播 $D$，再用 (12) 的 $|R_0-R_h|\le C a_i(p)R_0$ 及 $U_0(p,i)\le A_*$，得
$$
      0\le D(p,i)\le(\mathcal L_hD)(p,i)+C A_* a_i(p).
$$
按原页迭代，余项趋零。因此
$$
     h\sum_i D(\mathbf1,i)
            \le C A_*\sum_i\mathcal Q_i(a_i)
            \le C' A_*\sum_i C_{3,i}.
$$
末步是该页 (8) 的 $k=2$。这给出 (2)。

## 周期盒与对数凹性

在偶周期立方盒上，每个 $A_i=A_*=\chi_L/2$。故
$$
         h A_*\le M_L+C A_* C_{3,L}.
$$
固定任意正场，取 $\chi_L\to\infty$ 的子列，除以 $A_*$ 再取极限。[正场平移不变态唯一](../../../ising-to-o-n/work/continuity/face.md)识别 $C_{3,L}$ 的极限，得第一式。

有限图上 $C_{3,i}m_i\le C_{2,i}^2$。把纵场接到一个共同的自由鬼点 $g$，写 $q=\delta_i-\delta_g$。按[两个定向](../../../ising-to-o-n/work/switch/identity.md#定向数)，两侧分别为同一组非负权下 $N_{4q}N_{2q}$ 和 $N_{4q}N_0$ 的和，$N_d$ 为总重图的净源 $d$ 定向数。第一项非零时总图各点为偶度，$N_{2q}\le N_0$。送体积得到第二式。

(1) 控制各向同性图上的正场量。它没有去掉正易轴项自身已经产生的二次谐波，不能用来直接下估易轴磁化的增量。
