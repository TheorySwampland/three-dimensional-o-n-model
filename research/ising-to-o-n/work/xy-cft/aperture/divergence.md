# 两份真实律的相对熵交换

**概率引理，待复核。** 用[平方和交换](exchange.md)的两组补读。若只要求比较相对熵，在一处交换中可以只测参考端的条件相关性，不必先控制两份律的混合产生的额外项。以下保留该比较尚未消去的坏事件费用。

## 单侧比较

给两份概率 $P,Q$ 及两个记录 $A,B$，各相对熵有限。记
$$
     d_A=D(P_A\Vert Q_A),\quad d_B=D(P_B\Vert Q_B),\quad
     d_{AB}=D(P_{AB}\Vert Q_{AB}),\quad
     f_A=dP_A/dQ_A,\quad f_B=dP_B/dQ_B .
$$
则
$$
 \boxed{\quad
           d_A+d_B-d_{AB}
               \le \log\!\left(1+\operatorname{Cov}_Q(f_A,f_B)\right).
       \quad}                                                        \tag{1}
$$
直接以 $f_A f_B$ 倾斜 $Q_{AB}$。若归一常数有限，$P_{AB}$ 相对于该新概率的相对熵非负即为 (1)。归一常数正，因为 $P_{AB}\ll Q_{AB}$ 且 $P_{AB}$ 几乎处处两个因子都正。常数无限时用扩展上界解释。若 $Q$ 下两者独立，则右侧恰为零，即使 $P$ 下两者不独立。

若两者有限字母且参考边缘的每个可能字母概率至少 $\kappa>0$，写 $\eta_Q=d_{\rm TV}(Q_{AB},Q_A Q_B)$。由 Pinsker 及 $\log(1+u)\le u$，
$$
              d_A+d_B-d_{AB}\le
                       C\kappa^{-2}\eta_Q\,(d_A+d_B).              \tag{2}
$$
确实对 $f_A-1,f_B-1$ 用上确界 $\kappa^{-1}\sqrt{2d_A},\kappa^{-1}\sqrt{2d_B}$，相对边缘积配对为零。还可直接用参考端的最大相关 $\rho_Q$ 和两项 $\chi^2$ 的几何平均替代右侧，后一版本不需要有限字母。

## 矩形求和

给共同背景 $D$、报告 $A_1,\ldots,A_m$ 和 $B_1,\ldots,B_n$。令 $V_{ij}=D A_{<i}B_{<j}$，给定前缀后的两种条件律仍分别取各自的真实后验。对每个 $(i,j)$ 在前缀外的单根参考概率有统一下界 $\kappa$。记
$$
 a_{ij}=E_P D(P_{A_i\mid V_{ij}}\Vert Q_{A_i\mid V_{ij}}),\qquad
 b_{ij}=E_P D(P_{B_j\mid V_{ij}}\Vert Q_{B_j\mid V_{ij}}).
$$
以 $\mathcal D(C)=D(P_C\Vert Q_C)$ 记任意子表的边缘相对熵，$d=\mathcal D(DAB)$。取前缀可测事件 $H_{ij}$，使其补集上有
$C\kappa^{-2}\eta_{Q,ij}\le r_{ij}$，其中 $\eta_{Q,ij}$ 是给定前缀下的参考条件总变差。令 $r$ 为矩阵 $(r_{ij})$ 最大行和与最大列和的较大者，假设 $2r<1$。记 $\widetilde a_{ij},\widetilde b_{ij}$ 为 $a_{ij},b_{ij}$ 在取前缀平均前的量。则
$$
 \begin{aligned}
 &\mathcal D(DA)-\mathcal D(D)
        \le \mathcal D(DAB)-\mathcal D(DB)
            +\frac{2rd+L}{1-2r},\\
 &L=\sum_{i,j} E_P\!\left[
          \mathbf1_{H_{ij}}\min(\widetilde a_{ij},\widetilde b_{ij})
                          \right].                                 \tag{3}
 \end{aligned}
$$
相对熵的链式公式给
$a_{ij}-a_{i,j+1}=b_{ij}-b_{i+1,j}$。在给定当前共同前缀后，正差用 (2)，在坏事件上由数据处理直接不超过两单根相对熵的较小者。仿照[矩形的正差](exchange.md#矩形的正差)，全部正差之和 $C_*$ 满足 $C_*\le2r(d+C_*)+L$。这就给 (3)。只有 $Q$ 端的后验混合用于定 $r_{ij}$。若反向也要比较，则交换 $P,Q$ 再做一次。

## 坏概率的两种上盖

设参考端有
$$
                    E_Q\eta_{Q,ij}\le C_0 e^{-c_0 l_{ij}},
                \qquad l_{ij}=|x_i-y_j|\ge l .
$$
取 $H_{ij}=\{\eta_{Q,ij}>e^{-c_0 l_{ij}/2}\}$，则每单位盒内格号数有界时，$r\le C_\kappa e^{-c l}$。因 $Q(H_{ij})\le C_0 e^{-c_0 l_{ij}/2}$，对任意 $\tau>0$ 有
$$
   \tau P(H_{ij})
       \le \mathcal D(V_{ij})+
                   \log(1+(\exp\tau-1) Q(H_{ij})).
$$
这是给定前缀再对事件取二值相对熵的变分式。取 $\tau=c_0 l_{ij}/4$，并用 $\widetilde a,\widetilde b\le\log(1/\kappa)$，得
$$
        L\le C_\kappa\sum_{i,j}
          \frac{\mathcal D(V_{ij})+C_0 e^{-c_0 l_{ij}/4}}{l_{ij}} .
                                                                    \tag{4}
$$
若 $A,B$ 各一枚，$d>0$ 且 $l\gg\log(1/d)$，此式使 (3) 右侧的新增误差为 $o(d)$，不需要高于二阶的真实差矩。若某个 $\alpha>1$ 下所有前缀密度比 $dP_V/dQ_V$ 的 $L^\alpha(Q_V)$ 范数不超过 $K$，可另用
$$
                     L\le C_\kappa K\min(m,n)\exp(-c_\alpha l)
$$
按距离档计数。这两项并不能直接给出任意大表、相对误差单位下的统一闭合，因 (4) 中要对格号对求和，而后一项是绝对界。
