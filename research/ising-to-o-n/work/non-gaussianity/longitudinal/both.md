# 大场下任意两端的真实时间律

**研究推导，待复核。** 采用[总阶归纳](../driven/total.md)的假设，$N\ge3$，$1<\rho<3/2$，$t X_f$ 为纵场。现在两枚普通端窗 $g,h$ 均可取**任意固定**非负光滑紧支窗，不要求与 $f$ 相交。普通桥 $\mu^t$ 为[带纵场的真实路径](../polar/field.md)，终点项有物理半径，仍按 $X,Y$ 含 $\sqrt2$ 的规范。取非负光滑紧支时间窗 $v$，$l=\sum_i T_i v(i/R)/m_R$。则对 $j\ge0$ 和 $\lambda\ge0$，
$$
 \boxed{\begin{aligned}
          \int l^j\,d\mu^t_{gh}&\longrightarrow
                 M_j(g,h):=j!\alpha^j\langle g,G(vG)^j h\rangle,\\
          \int e^{-\lambda l}\,d\mu^t_{gh}&\longrightarrow
                                    \langle g,G_{\lambda v} h\rangle .
 \end{aligned}}                                                       \tag{1}
$$
箭头表示绝对误差先取格距上极限再送 $t\to\infty$ 为零。$G_{\lambda v}$ 见[势核公式](../polar/field.md#从实际矩到势核)。这里的 $f$ 固定，以下估计对 $G*f$ 非常小的窗**未给出统一速率**。

## 只用一枚切口的证明

先取 $h$ 非负，写 $\phi=h/p_f$，$p_f=G*f$。由[总阶归纳 (9)](../driven/total.md#普通端与任意固定时间阶)，(1) 第一行的左侧乘 $\alpha$ 与
$$
      \int d\mu_{gf}^t\int \phi(I_r)U_r(v)^j\,dr
$$
之差趋零。$r$ 为定标时间，$I_r$ 为定标位置，$U_r$ 是切口以前的占用。由[只有一端受控](../driven/free.md#结论)，这个积分趋于 $\alpha M_j(g,p_f\phi)$，即得首式。第二式见下文。不用把额外的磁窗限制在大场窗正下界区域。

## 一对纵横切口

下面另证对角值并处理删圈后平方的 Laplace 极限。只需 $g=h$，最后用极化。记 $p_f=G*f$，$\phi=g/p_f$，这是固定非负光滑紧支窗。取[有号时间矩 (5)](../driven/total.md#总阶归纳)的空表，$N\ge4$ 时也可用[两组横向源的消去](erasure.md#逐阶消去余图闭圈)。展开 $H^2$，从 $Y_g,Y_g$ 两端来的项是
$\alpha^2\int l^j\,d\mu^t_{gg}$。每个交叉项除了系数 $-\alpha$ 给出
$$
     \int d\mu^t_{gf}\int\phi(I_r)\,U_r(v)^j\,dr
                      \longrightarrow \alpha M_j(g,p_f\phi).
                                                                    \tag{2}
$$
确实 $D_{XY}$ 中的 $X$ 腿只能接纵源，取一枚 $X_f$ 带来的 $t$ 消掉原分母。按[单枚切口](../twoplane/cut.md#一段的精确余图实验)接成 $g\to f$ 的桥，$Y$ 所占段为切口以前，$r$ 用定标时间，$I_r$ 用定标位置，$U_r$ 是此前占用。用[一端任意的强场公式 (2)](../driven/free.md#结论)及其固定矩版本即可，后段没有势。端窗 $g$ 已在使用一次切口的结论中允许。

两个 $D_{XY}$ 的项分两种。若两枚 $X$ 标签分别接纵源，两份 $t$ 均消去。两个切口都有编号，从第一个标签所接的 $f$ 端开始走到第二个标签所接的 $f$ 端，得
$$
    \int d\mu^t_{ff}
       \int_{r<s}\phi(I_r)\phi(I_s)
                    (U_s(v)-U_r(v))^j\,dr\,ds
                       \longrightarrow\alpha^2 M_j(p_f\phi,p_f\phi).
                                                                    \tag{3}
$$
两枚编号标签指定次序，所以没有再乘二。$N\ge4$ 可直接从[三色横向段占时 (1)](../polar/segment.md#标记和颜色)取首色一、终色三、两条换色边 $\{1,2\},\{2,3\}$，只在中段计时。所有 $N\ge3$ 可取[两枚指定切口](../polar/twice.md)。在参考段上先积分两端到切口的时长，得到 $(G*f)(x)$ 与 $(G*f)(y)$，中间积分即是 $M_j$，每枚切口给一个 $\alpha$。

若两枚 $X$ 互连，仍有 $t^{-2}$。在 $j=0$ 把这条指定连接改成 $Z$ 轴，就得到
$t^{-2}\langle D_{ZY}(\phi)^2\rangle_t$，它趋于零，因为张量全属横向。任意固定 $j$ 的贡献也趋零，按[正项时间矩](../driven/total.md#余圈权与每份图的正性)以更高阶矩插值。所有项均用先扣除已读链时间的同一余图。切口落在同点时仍对停留作有序分拆，当作不同时间的切口。

因此空表的第 $j$ 阶极限给
$$
        0\ \longleftarrow\
             \alpha^2\left[\int l^j\,d\mu^t_{gg}
                                   - M_j(g,g)\right].
$$
这证明 (1) 首式。把 $g$ 改成 $g+h$ 并用反向对称即得两窗式。

## 回到有界指数

对每一对窗，紧支内势核的行和给 $M_j(g,h)\le C^{j+1}j!$。按下一阶矩截尾，任意对角子列上的聚点都保留全矩；这里只需沿该列使每个预定阶数的误差趋零。参考律有正指数矩，故聚点由矩唯一确定。用[参考过程](../polar/jordan.md#参考段及相互奇异)即得 (1) 的第二式。也可先作近零 Laplace 展开，再在开右半平面唯一延拓。

同一论证适用于空表的 $I_{0,+}$。由 (2)、(3) 和 (1)，其 $j$ 阶极限是 $4\alpha^2 M_j(g,g)$，所有正项分别有固定矩极限。故 $I_0[e^{-\lambda l}]$ 趋于零。这补完了[删圈后的结论 (1)](erasure.md#结论)。在 $t$ 尚未送大时，或试图同时令 $\inf_{\operatorname{supp}g}p_f$ 趋零时，不能据本页直接对任意一列 $f$ 使用 (1)。
