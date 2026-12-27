# 解析磁图保留漂移消失以前的全部阶

**研究推导，待复核。** 在[约化解析图](graph.md)、[横向检验](probe.md)及[整闭包](valuation.md)的条件下工作。取任意预留了严格参数间距的弱表空间 $X_\eta$。令 $H=\overline{I_F}=(h)R$。$H$ 可能比 $\sqrt{I_F}$ 小。

## 结论

有保持实性的全纯磁表延拓 $Z^\circ$，在 $V$ 上就是 $\mathcal Z$，并有 $Z^\circ(0)=Z(P)$，$DZ^\circ(0)=W(Z(P))$。对任一形式弧 $a$ 令 $m=\operatorname{ord} F(a)$，则
$$
     \boxed{\quad
       Z^\circ(a)=\Theta(a),\qquad
       q^\#_{Z^\circ(a)}X=\mathcal Q(a)X
                         \pmod {t^m} .
         \quad}                                                     \tag{1}
$$
$\Theta(a)$ 是[归一控制的解](order.md#用柱归一磁响应)，$X$ 是任一固定有限柱。$m=\infty$ 时为完整等式。等价地，对每个柱有
$$
                 q^\#_{Z^\circ}X-\mathcal Q X\in H
$$
作为形式级数。$Z^\circ$ 的各个坐标模 $H$ 唯一。由此，即使 $V$ 是孤点，也没有丢掉驻定厚度所允许的法向阶。

## 先取共同形式表

考虑所有满足 $F(a)=0\bmod t^{j+1}$ 的有限复弧到 $\mathbb C[t]/t^{j+1}$。这些映射在 $R$ 上的核交恰为 $H$。一向由[复弧整依赖](../weakform/jet.md#证明解析上盖)，反向将有限弧任意延成长弧再用[弧上等阶](valuation.md#结论)。特别地，取 $\mathfrak m$ 进拓扑时
$$
      R/H\longrightarrow
               \prod_{(a,j)}\mathbb C[t]/t^{j+1}
$$
是单射。每一指定有限阶的原像可由有限个弧值作线性恢复，像在右侧逐分量的形式拓扑下闭。这与[整表的有限线性恢复](graph.md#统一的形式表)相同。若某个有限阶在任何有限组上都未能恢复，将有限组共同核的这个截断取维数最小者。加上更多条件不再改变此像。对每个更高阶作同样的选择，这些最小像向下满射。逐级取原像就会给一个不为零且被全部弧杀掉的形式元素，矛盾。

在这些弧上要求整表的像为 $\Theta(a)\bmod t^{j+1}$。每枚磁维数或 $b$ 进有理分离位置的普通磁矩，均有[共同形式提升](linear.md#磁表)。无理分离位置可逐点逼近，由[形式点核的连续性](../weakform/smooth.md)及上述闭性，仍在像中。各带链图逐一作有限次运算，模板积分与恢复式在每一阶可交换，单位和逆也可直接作。取 $R/H$ 每阶相容的标准余项代表，各系数就是有限多个 $\Theta(a)$ 系数的固定线性组合，与图无关。因此得到
$$
                  \widehat Z\in X_\eta[[x]]
$$
的形式表，并且逐有限弧有 (1) 第一式。可先用比 $\eta$ 更强的表参数。这里只需每个有限阶的范数有限。

## 横向的非齐次方程

沿用[权齐次微分](probe.md#只用解析系数)，取 $Y_j=[s^j]Y$，横向控制的初值是约化解析图 $\mathcal Z$。对任何 $\lambda\in X_\eta^*$，令 $p=\lambda\widehat Z$，则对所有 $0\le j\le n$，
$$
              T_j p-\lambda Y_j\in\mathfrak a_n R_n.              \tag{2}
$$
其中 $\mathfrak a_n$ 是控制残差的收敛根式。沿任意以零为基的形式弧 $(a(t),u(t))$ 杀掉该理想时，$F(A(t,s))=0\bmod s^{n+1}$。取[高幂提升 (2)](terminal.md#高幂代入的极限)的表 $Y_N'$，以 $s=c t^N$ 代入。
代入后的 $F$ 至少有 $(n+1)N$ 阶。由上节的整表恢复，对于任一固定 $i$ 及 $j\le n$，当 $N>i$ 时比较 $t^{i+Nj}c^j$ 得
$$
          [t^i](T_j p)(a,u)=[t^i s^j]\lambda Y_N' .
$$
右端逐系数取 $N\to\infty$ 就是 $\lambda Y_j$ 在该弧上的相应 $t^i$ 系数。因而所有这些弧均杀掉 (2) 左端。由[根式与按权收缩](probe.md#从弧得到-1)得 (2)。

## 从有限模取收敛解

对固定 $\lambda$ 求解 (2)。在零阶可取 $p_0=\lambda\mathcal Z$，有 $p-p_0\in H_0^R$。设已取到 $p_{n-1}\in S$ 且 $p-p_{n-1}\in H_{n-1}^R$。需解
$$
           T_n c=\lambda Y_n-T_n p_{n-1}\pmod{\mathfrak a_n},
                  \qquad c\in H_{n-1}^S .
$$
这是[两个有限模间的线性方程](probe.md#有限检验的理想)，右边在收敛模内。形式解即 $p-p_{n-1}$，故余核中的类完成后为零，已有收敛解。令 $p_n=p_{n-1}+c$，则 $p-p_n\in H_n^R$。至[赋值门槛](valuation.md#有限个离散赋值)就得 $p$ 模 $H$ 有收敛代表。

$\widehat Z$ 的代表取为[标准余项](graph.md#选收敛的统一代表)，此处对 $(h)$ 取。标准余项保持收敛，又与 $\lambda$ 交换。故每个 $\lambda\widehat Z$ 收敛。由同一 Baire 证明得整个 $\widehat Z$ 收敛，取 $Z^\circ=\widehat Z$，必要时先取共轭平均。与 $\mathcal Z$ 在约化集相同是取商到 $\sqrt{I_F}$ 的结论。全导数由任意 $a(t)=t v\bmod t^2$ 给出，因为所有这类弧都杀掉 $I_F$。

最后，用[驻定的字母恢复](../leaf/return.md)于任一有限驻定弧，立即给出 (1) 第二式及相应的模 $H$ 断言。$X$ 的支撑经任意固定倍放大仍可用同一解析域。没有给增长盒的相对概率上盖。
