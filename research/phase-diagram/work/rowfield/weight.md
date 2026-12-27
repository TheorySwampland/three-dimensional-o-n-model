# 真有场表上任意小漏点的二荷横向行和

研究推导，待复核。取[真实齐次场](../enhancement/spar.md#结论)、[有场端因子](../enhancement/pier.md#结论)的三、四分量模型与前提。用 $E$ 表真实有场表律 $\lambda_{q,h}$ 的期望。$P_i=X_i+\mathrm iY_i$ 包含实际半径，$m=E\langle X_i\rangle_{a,h},\ U=E\langle P_i^2\rangle_{a,h},\ \lambda=hm$。在最大弱磁化尺度 $s$ 有 $m\asymp\sqrt{g_s}$、$U\asymp b_s$。本页假设 $\lambda s^3\le1$。记
$$
      L_{ij}(a,h)=
          \langle\operatorname{Im}(P_i^2)\operatorname{Im}(P_j^2)
                                                   \rangle_{a,h}
$$
为整格给定半径的真实横向核。

## 结论

任取 $\varepsilon>0$，在充分小 $h>0$ 有平移协变的可测点权 $w_i=w_i(a,h)\in\{0,1\}$，只读 $i$ 周围半径 $\lceil h^{-10}\rceil$ 的表，使
$$
    \boxed{\quad
           E(1-w_0)\le\varepsilon,\qquad
           \frac{\lambda}{U^2}\sum_j E[w_0w_j L_{0j}(a,h)]
                                        \lesssim_\varepsilon 1 .
         \quad}                                                     \tag{1}
$$
可同时要求在保留点 $m_i\asymp_\varepsilon m,\ U_i\lesssim_\varepsilon U$，其中两个左端读数均为条件角均值。对场导数使用时权在当前 $h$ 冻结，有
$$
       E\left[(1-w_0)
           \big(U_0+h|\partial_h U_0|\big)\right]
                                      \lesssim \varepsilon^{1/2} U . \tag{2}
$$
这里的导数只改变给定表后的齐次场，(2) 用[角词斜率 (2)](../passage/slope.md#一枚磁词的复参数)及[条件正矩 (2)](../enhancement/pier.md#结论)。权未对场微分，表律与场共同变动时仍需另用真斜率的结果。没有推出不删点的整行上界，也未断言给定表后的平移不变性。

本组稿依次使用以下结果。

* [保留点和坏组](support.md)给普通行的高于平方可积性，以及可同时使用短辅助偶极的有限位置组。
* [匹配上的横向核](label.md)只假设剩余点集的每行至多 $R$。两端转移后每个横向核至多用掉两个标记，故 $M$ 阶上盖只付 $R^{M/2}$，全局的稀疏体积幂仍接近 $M/2$。
* [稀疏时间](sparse.md)在停后余图上兼顾局部和全局，单端稀疏幂可选在 $p/3$ 与 $1/2$ 之间。
* [加权损失及场路](measure.md)用初始横向核的平方和替代固定图的平移平均，真模型的反射只用于同根出盒。
* [普通桥和同根](trace.md#同根桥)给剩余点上截后行和的**表及体积均值**至多 $C R^{2/3}$，所以下面的反复删点损失可求和。

## 删点

在 $\Lambda$ 的有场自由角图内作全部选取，用上标 $\Lambda$ 指有限图。先把[初始漏点](support.md#点集和少量例外位置组)取至多 $\varepsilon V/16$ 的期望个数。对 $A\subset A_0$ 记
$$
       r_i(A)=\frac{\lambda}{U^2}\sum_{j\in A} L_{ij}^\Lambda.
$$
用 $R_0=\max(2,\lambda V/U^2)$ 的确定上界开始。取 $2/3<\beta<1$，$R_{k+1}=R_k^\beta$。若 $R_k>K$，令
$$
                       A_{k+1}=\{i\in A_k:r_i(A_k)\le R_{k+1}\}.
$$
因为所有项非负，下一步在 $A_{k+1}$ 的行确实至多 $R_{k+1}$。由[次线性行和 (1)](trace.md#普通终点核的三阶矩与同根的一次时间)，
$$
                E |A_k\setminus A_{k+1}|
                                \le C V R_k^{-(\beta-2/3)}.
$$
在首次 $R_k\le K$ 时停止。由末个大于 $K$ 的档往回数，除回 $V$ 的总损失不超过
$$
             C\sum_{j\ge0} K^{-(\beta-2/3)\beta^{-j}} .
$$
故固定 $K$ 充分大，使该项至多 $\varepsilon/16$。所得 $A'$ 的期望漏点至多 $\varepsilon V/8$，保留点的有限图截后行上盖逐表为 $K$。若起始图为空也可原样使用。所有选择只读这座盒的表，门槛及有限步次序确定。

## 平移分块与整格

以 $\Lambda$ 的各平移分块铺满格子，取一个均匀偏移，在各座盒上分别使用 $A'$。记所得指标为 $v_i$。联同表读数后平移不变，且 $E\,\mathbb E_{\rm shift}(1-v_0)\le\varepsilon/8$。固定一座盒与 $i\in A'$。同盒的 $L_{ij}$ 在保留点之间与 $L^\Lambda_{ij}$ 的差小于 $h$ 的任意幂，因两点均在深处，见[角词截断 (3)](../passage/local.md#磁词对边的响应)。盒体积只有固定多项式。异盒的 $j$ 距 $i$ 至少 $h^{-2}$，用 $0\le L_{ij}\le4K_{ij}$ 及[步数尾 (1)](../passage/local.md#按步数的指数尾)求和，仍只有任意幂小误差。故不论别盒上的选取如何，整格截后行逐点至多 $K+o(1)$。条件磁化和二荷也由同一截断换回整格。

令 $w_i=\mathbf1_{\{\mathbb E_{\rm shift}v_i\ge 3/4\}}$。由 Markov 漏点至多 $\varepsilon/2$，且 $w_iw_j\le2\mathbb E_{\rm shift}(v_i v_j)$，故 (1) 成立。实际上在 $w_i=1$ 时也有逐表
$$
                 \frac{\lambda}{U^2}\sum_j w_j L_{ij}
                                  \le 2K+o(1).
$$
此处并不要求平移分块后的不同盒独立。
