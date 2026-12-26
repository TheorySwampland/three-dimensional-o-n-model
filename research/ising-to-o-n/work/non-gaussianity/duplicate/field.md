# 固定实背景时余图的实根多项式

**研究推导，待复核。** 任意有限铁磁球面图，确定半径可依格点而异，含在实际自旋 $s_i$ 中。至少留三根空轴，故 $N\ge3$。其余轴上给任意固定实磁场 $h_i$，方向可随位置改变，允许变号。此图的期望写作 $\langle\cdot\rangle_h$。以下比较都在有限图精确成立，场强不限。应用于强场时，旧场可以远高于零场第一磁零点的模。此时需要一根非零场轴，故要求 $N\ge4$。

## 额外的零方向

记 $X^a=\sqrt2\,s^a$，前三个坐标为空轴，置
$$
       z_i=s_i^1+\mathrm i s_i^2,\qquad
       A_i=X_i^1+\mathrm i X_i^3 .
$$
固定 $d$ 枚腿 $C_j$，每枚取一份 $z_f$ 或 $\bar z_f$，$f$ 是非负实窗，各腿窗可不同且可重合。则
$$
       \boxed{\qquad
        P(t)=\left\langle\prod_{j=1}^d C_j
                         \exp\left(\sum_i t_i A_i\right)\right\rangle_h
             \quad\text{为总次数至多 }d\text{ 的右半平面稳定多项式或零}.
        \qquad}                                                    \tag{1}
$$
各系数实且非负，次数与 $d$ 同奇偶。还可保留更多可选腿，每枚插入 $1+u_j C_j$，$u_j$ 用独立右半平面变量，此时次数限制中的 $d$ 按全部腿数算，奇偶性按该项实际选取的腿数算。也可对若干指定腿分别插入 $1+\lambda_j C_j^2$，$\lambda_j\ge0$ 固定实数。

稳定性来自[实铁磁图的锥管](../../continuity/cone-source.md#实铁磁图)。在第一轴加小正实场，所有 $t_i$ 和各 $C_j$ 的独立源在开右半平面内，每个零方向的纵向实部等于横向虚部的模，原有 $h_i$ 不贡献纵向也不贡献虚部。故总场严格在锥内。对固定腿作微分，对可选腿作一次截取，对平方因子用
$$
     1+\lambda_j\partial_j^2=
          (1+\mathrm i\sqrt{\lambda_j}\partial_j)
          (1-\mathrm i\sqrt{\lambda_j}\partial_j).
$$
以上保稳定性见[带平方因子的证明](../larger/pair.md#两个二次因子的判别式)及[零方向的实根计算](../nullcone/diagram.md#实根的平方和)。也可据后者从 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1) 的无零域出发。最后消去小正场，边界代入由 Hurwitz 定理处理。

配对时 $A_i$ 与每个旧场腿、所有新增 $A_k$ 的双线性内积都为零，因而只能接到固定或选中的 $C_j$。去掉全部这样的有标记路径后，留在余图的实场配分严格正。于是 (1) 是有限多项式，没有随 $t$ 改变的磁场配分分母。各剩余端收缩系数非负，给出所述符号和奇偶性。这里必须把旧场实际留在余图的配分里，不能在任意方向的有号场上逐项使用旧场腿的正性。

更具体地，若所有 $h_i\cdot h_j\ge0$，则可按非负展开把初图的所有旧场路先读完，扣去其实际时间，记余表为 $a$，场路概率为 $\nu_h$。于是
$$
      P(t)=\mathbb E_{\nu_h}
                 \left\langle\prod_{j=1}^d C_j e^{\sum_i t_i A_i}
                                                    \right\rangle_a .
                                                                    \tag{2}
$$
右端余图内部无场，所有腿带余表半径。这是因为旧场腿和所有新腿正交，旧场路不得接到任何新腿，余图配分比按[绝对时间](../traceaxis/active.md#普通链的绝对时间)消去。特别 (1) 给出这一份平均以后的稳定性，不能由任意稳定多项式的混合推出。若旧场允许负内积，(1) 仍成立，以下带 $h$ 读数也都成立，(2) 的展开不再称作概率平均。

## 两处位置

沿用[逐点的两次标记](../larger/pair.md#有限图上按磁端接法分开)的单位，$f\ge0$ 任意，$\mu_{ff}^h,\Pi_{ff,ff}^h$ 为一条、两条指定桥测度，端点为 $f$，每根腿用 $\sqrt2$ 实轴，余图保留固定背景 $h$。写
$$
 \begin{gathered}
 K_{ij}=\langle z_i^2\bar z_j^2\rangle_h,\qquad
 b_i=\int T_i^\gamma\,d\mu_{ff}^h(\gamma),\\
 l_{ij}=\int T_i^\gamma T_j^\gamma\,d\mu_{ff}^h(\gamma),\qquad
 W_{ij}=\int T_i^\gamma T_j^{\gamma'}\,d\Pi_{ff,ff}^h(\gamma,\gamma').
 \end{gathered}
$$
用 (2) 时这些就是各项在同一余表下的读数对旧桥取平均。精确地
$$
    \boxed{\quad
          W_{ij}\le b_i b_j,\qquad K_{ij}W_{ij}\le l_{ij}^2 .
      \quad}                                                       \tag{3}
$$

在 (1) 中取 $t_i=t f_i$。有
$$
  \langle z_i^2 e^{tA_f}\rangle_h=\tfrac12 t^2 b_i,\qquad
  \langle z_i^2\bar z_j^2 e^{tA_f}\rangle_h
             =K_{ij}+t^2 l_{ij}+\tfrac14 t^4 W_{ij}.                 \tag{4}
$$
每根接到新源的腿乘 $t/\sqrt2$。两枚切口各落在一条指定桥上时为 $W_{ij}$，在同一桥上时两种访问次序合为 $l_{ij}$，接法数同[场腿展开 (2)](../larger/pair.md#有限图上按磁端接法分开)。不同的是这里新源腿不互接，故所有三项均在相同的原背景中计算。$i=j$ 也按[同点切口](../traceaxis/active.md#普通链的绝对时间)保留标号和顺序。

取 $x=t^2$，由 (1) 在两处插入 $1+\lambda z_i^2,1+\mu\bar z_j^2$，所得
$$
      1+\lambda\mu K_{ij}
        +\left(\frac{\lambda b_i+\mu b_j}2+\lambda\mu l_{ij}\right)x
        +\frac{\lambda\mu W_{ij}}4 x^2
$$
的根全在负实轴。令 $\lambda,\mu$ 按固定比值同时趋零，判别式非负给
$W_{ij}\le(\lambda b_i+\mu b_j)^2/(4\lambda\mu)$，再对比值取下确界得 (3) 第一项。第二项直接由 (4) 的判别式得出。

## 保留只有一根腿的端点

还有不使用 $W_{ij}$ 作分母的形式。记
$$
      B=\tfrac12\langle z_i z_f\bar z_j^2\rangle_h,\qquad
      C=\tfrac1{3!}\langle z_i z_j^2\bar z_f^3\rangle_h.
$$
若 $B,C>0$，则
$$
          \boxed{\quad K_{ij}\le4\,\frac B C l_{ij}
                                   -4\,\frac{B^2}{C^2}W_{ij}.\quad}   \tag{5}
$$
确实由接到新源的腿数
$$
        \langle z_i\bar z_j^2 e^{tA_f}\rangle_h
                           =\sqrt2 t(B+t^2 C/4).
$$
对左边再加一条可选 $z_i$，(1) 给 (4) 的第二个多项式除以此式在 $\Re t>0$ 有非负实部。分母在 $t=2\mathrm i\sqrt{B/C}$ 的导数为 $-2\sqrt2 B$，故分子在这里非正。代入即得 (5)。也可交换 $i,j$ 另取一份。

例如在[强场余图的所有分量](../largefield/row.md#结论)中，取一根旧场轴和三根空轴，$K_{ij}$ 是对旧桥取平均的横向二荷。此时 (3) 可在 $W_{ij}$ 接近 $b_i b_j$ 的点对上保留一条桥双访的平方。还需要控制分母很小的点对以及平方积分。逐点的稳定性没有被替换成 $\sum_{ij}v_i v_j P_{ij}(t)$ 的稳定性。
