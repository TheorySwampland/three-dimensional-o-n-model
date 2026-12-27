# 固定枚数的共同交换只付移动枚数

**研究推导，待复核。** 设 $f$ 是 $2k$ 个变量的多重仿射、$k$ 次齐次、实稳定多项式，系数 $C(S)=[t^S]f\ge0$。取互补的 $k$ 元集 $A,B$，$I\subset A$，$m=|I|$。有
$$
 \boxed{\quad
   \sqrt{C(A)C(B)}
      \le e^m\sum_{\substack{J\subset B\\ |J|=m}}
            \sqrt{C(A-I+J)C(B-J+I)} .
        \quad}                                                     \tag{1}
$$
特别适用于[两种角荷表的共同交换](../../xy-cft/endpoint/groups.md#标签多项式)，允许任意固定背景及重复位置。零场铁磁球面任意整数 $N\ge2$。此处保留平方根和，未将该文 (1) 的乘积和常数直接改为 $e^{2m}$。$m=1$ 可直接采用该文常数一的 (3)。

## 两个同边缘的实稳定分布

设 $p,q$ 为同一有限集合上的 $m$ 次齐次多重仿射实稳定多项式，系数非负，$p(\mathbf1)=q(\mathbf1)=1$。设
$$
      r_i=\partial_i p(\mathbf1)=\partial_i q(\mathbf1).
$$
写 $p_J,q_J$ 为单项式系数。则
$$
     \sum_J\sqrt{p_J q_J}
         \ \ge\ \sum_J\frac{p_Jq_J}{\prod_{i\in J} r_i}
         \ \ge\ \prod_i(1-r_i)^{1-r_i}
         \ \ge\ e^{-m}.                                          \tag{2}
$$
零指数零底数取一，$r_i=0$ 的变量直接删去。第一步因 $p_J,q_J$ 各至多为分母。事实上逐次对已选标签求偏导，在全一处用两变量 Rayleigh，下一枚的条件出现概率不超过原边缘。最后一步用 $(1-u)\log(1-u)\ge-u$，并用 $\sum r_i=m$。

证明中间一步。取 $F(z,w)=p(z)q((w_i/r_i)_i)$，于是 $F(z,-w)$ 稳定，由 $q$ 实系数及共轭可知。每次收缩一对 $x=z_i,y=w_i$。写
$$
         F=a+b x+c y+dxy,\qquad \mathcal C_i F=a+d .
$$
收缩后系数非负，且在全部剩余 $w$ 取负时仍稳定或恒零。确实在 $F(z,-w)$ 中代 $x=-1/u,y=u$ 再乘 $u$，开上半平面保持，取 $u$ 的一次系数即为所求。另在其余变量正实固定时，
$$
                              ad\ge bc
$$
由 $a+bx-cy-dxy$ 的两变量判据得到。

对任意 $0\le r\le1$ 有
$$
      a+d\ \ge\ r^r(1-r)^{1-r}
                    \inf_{x,y>0}\frac{F(x,y)}{(xy)^r}.
                                                                    \tag{3}
$$
固定 $xy=t^2$，分子下确界不超过 $(\sqrt a+t\sqrt d)^2$，因 $bc\le ad$。右侧下确界因而不超过 $a^{1-r}d^r/(r^{2r}(1-r)^{2(1-r)})$。再用加权算术几何平均即得 (3)，零系数及端点直接取极限。

以 $r=r_i$ 逐对应用 (3)，所有变量消失后左边为 $\sum_J p_Jq_J/\prod_{i\in J}r_i$。而由系数分布的 Jensen，
$$
          F(z,w)\ge\prod_i(z_i w_i/r_i)^{r_i}
                    \quad (z,w>0).
$$
下界中的 $\prod_i r_i^{-r_i}$ 恰抵消 (3) 的相应因子，得到 (2)。

## 分配到待交换标签

只须考虑 $C(A)C(B)>0$，$1\le m<k$。记
$$
    P(z)=\sum_{|J|=m} C(A-I+J) z^J,\qquad
    Q(z)=\sum_{|J|=m} C(B-J+I) z^J .
$$
$P$ 是取系数，$Q$ 是取系数后对 $B$ 上的变量作补集反演。二者皆为 $m$ 次实稳定。由[逐枚 Rayleigh (2)](../../xy-cft/endpoint/groups.md#共同交换)，任意 $z>0$ 有
$$
                   C(A)C(B)\le P(z)Q(1/z) .
$$
先设 $P,Q$ 支集均为全部 $m$ 元集。在 $\sum_{i\in B}\log z_i=0$ 上取右端最小值，记极小点为 $z^*$。确实当对数向量无界，最大与最小的 $m$ 元子集对数和之差趋于无穷。定义
$$
     p(t)=P(z^*t)/P(z^*),\qquad q(t)=Q(t/z^*)/Q(1/z^*) .
$$
乘除逐坐标。极小条件及齐次性正是 (2) 的同边缘假设，代入 (2) 得
$$
    \sqrt{P(z^*)Q(1/z^*)}
       \le e^m\sum_J\sqrt{C(A-I+J)C(B-J+I)} .
$$

最后说明一般支集。可以先用 $P_\epsilon,Q_\epsilon$ 逼近 $P,Q$，保持逐项系数不减于原系数，且具有全支集。对 $P$ 作如下操作，$Q$ 相同。将每个变量 $z_i$ 替为 $z_i+\epsilon\sum_j z_j$，然后在每个变量只保留零次和一次，得到所求逼近。线性代换保持上半平面，对一变量取零次和一次保持稳定或恒零，见[一次截断](../armmass/commonthird.md#同时添腿和撤去辅助腿)，也可固定其余变量于上半平面，以对数导数的虚部非正直接验证。原系数非负，任一已有的非零项在替换后贡献全部 $m$ 元集。因此在各 $\epsilon>0$ 上仍有 $C(A)C(B)\le P_\epsilon(z)Q_\epsilon(1/z)$，应用上一段再送 $\epsilon\downarrow0$ 得 (1)。
