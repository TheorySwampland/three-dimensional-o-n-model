# 游程限制保留到条件角图内

**研究推导，待复核。** 固定整数 $N\ge3$。在[不截中段](all.md#哪一步还依赖分量数)的另一端，可直接处理[游程分档](../excursion.md#对高度求和)中两个标记相距很近的一部分。这里只估计以二荷作权的积分，仍没有一般分量下对混合导数的控制。

## 给定平面振幅的游程

取有限零场铁磁图，单位球面，边强及度数有固定上界。记 $z=s^1+\mathrm i s^2$。按[实际时间切口](../../traceaxis/active.md#普通链的绝对时间)取共表普通桥 $w\to i,\ f\to j$，联合测度 $\Pi_{ij}$，$i\ne j$，两非负端窗的支持任意。记余表为 $q$，$g=G_q(i,j)$，$k=K_{2,q}(i,j)$，$r=q_iq_j$，标签带实际半径。记 $R_q$ 为在这张余图上从 $i$ 到 $j$ 的普通桥中，至少走到离 $i$ 距离 $D$ 的未归一质量。

给定 $q$，按其球面场的律抽出第一平面各点的实际振幅。帽号表示给定振幅后的 XY 模型，外腿带这些振幅。特别 $\widehat R$ 是这个 XY 图的普通桥走到该距离的质量。此时
$$
       R_q=\mathbb E_{\rm amp}\widehat R,\qquad
        0\le\widehat R\le\widehat g,\qquad
       R_q^5\le r\,\mathbb E_{\rm amp}(\widehat k\,\widehat R).   \tag{1}
$$
首式只对依赖开放链步列的事件使用，不主张两种桥的实际时间相同。为证首式，把边副本逐条指派给第一平面或其余 $N-2$ 分量，实配对要求接合处指派一致。开放链一定属于第一平面。设某点两块各有 $a,b$ 次接合，积分该点平方振幅占比时，先验 $\mathrm{Beta}(1,(N-2)/2)$ 的相应单项式矩正是
$$
    \frac{(1)_a ((N-2)/2)_b}{(N/2)_{a+b}} .
$$
这将两块各自的球面配对系数合成整球面系数。每个闭圈的两种指派相加给 $2+(N-2)=N$，开放链步列始终不变。振幅律所含两块配分分别抵消两个条件归一化。故首式逐步列成立。末式由条件[双角不等式](../../stair/outer.md#不截中段的一个额外因子) $\widehat g^4\le r\widehat k$ 和 Jensen 即得。这个次序不用振幅关联不等式。

## 一根直达线与四枚外端

以下在三维最近邻图的固定倍数盒内用最大模，$G(w,u),G(f,u)\lesssim a$，$G(u,v)\lesssim(1+|u-v|)^{-\lambda}$。取 $L\le|i-j|<2L$，$D\ge32 L$，壳也在所用的固定倍数盒内。有
$$
 \begin{aligned}
       \int R_q\,d\Pi_{ij} &\lesssim a^2 D^{2-2\lambda},\\
       \int R_q^5\,d\Pi_{ij} &\lesssim a^2 L^{-\lambda}D^{2-2\lambda}.
 \end{aligned}                                                     \tag{2}
$$
第一行同[中段删步](../further/separation.md#近端拼合及最高层的费用)。第二行在 (1) 右端的条件角图中删去中段的一步 $h\to h'$，$D/4\le |h-i|\le D/2$，这样的步至少 $cD$ 枚。给两端 $i,j$ 同号，删步后的上界除去固定步权为
$\widehat{z_i z_j\bar z_h\bar z_{h'}}$，这里帽子作用于整表。乘上 $\widehat k$，在这一张 XY 图上用余弦 Ginibre 和和差公式，去掉至多为一的振幅平方，再对振幅平均。所得至多为常数乘
$$
  \langle z_i^3\bar z_j\bar z_h\bar z_{h'}\rangle_q+
  \langle z_j^3\bar z_i\bar z_h\bar z_{h'}\rangle_q .
$$
此处尚未在两块间用任何反序性。

把第一张表与 $\Pi_{ij}$ 拼回原图。有一条从 $i$ 到 $j$ 的指定链，四个外端 $h,h',w,f$ 各有指定链到 $i,j$ 之一。用[直达线比较 (1)、(5) 及 (6) 的证明](../../replica/through.md#另一组指定桥全部连同一对点)，把其中的外端数从二改为四，保留至少一条直达线，上界为
$$
 C G(i,j)
  \sum_{\xi_1,\ldots,\xi_4\in\{i,j\}}
       \langle z_{\xi_1}z_{\xi_2}z_{\xi_3}z_{\xi_4}
                                  \bar z_h\bar z_{h'}\bar z_w\bar z_f\rangle .
$$
具体而言，在 $i,j$ 解除配对，原先的 $i\to j$ 链留下至少一条直达线，四枚外端在未接表上均连往 $i,j$。按所引文记号，总量至多是 $C\sum_{n\ge1}d_{4,n}/\mathcal Z$。该和至多为 $C D_4(0) Z(1)c_1/(\mathcal Z Z(0)^2)$。$c_1/\mathcal Z\lesssim G(i,j)$，而 $D_4(0)/\mathcal Z$ 按四枚外端所接两点分类，在这两点各补相应数量的同号复腿，球面积分系数均有只依赖 $N$ 的正下界，便得到上式。第二张表相同。与真空抽对，四枚负腿只能配给 $i,j$。数 $O(D^3)$ 条壳边，除以 $cD$，得 (2)。

## 目前能覆盖的尺度

记 $U=k/r^2$。有
$$
         \int U^{5/2}\,d\Pi_{ij}\lesssim a^2 L^{-3\lambda}.
$$
由[条件角度合并 (5)](all.md)，$U^{5/2}\lesssim K_{3,q}/r^4$。这里逆幂比通常的三次多一次，但两点的余量各自含至少三枚接合再加参数 $N/2$ 的空槽，$3+N/2>4$，故 Dirichlet 逆四次矩只付总重数加一的四次幂。用[指定配对局部重数](../../reconnect/edgecount.md#有限颗星)吸收，再用[直达线比较 (6)](../../replica/through.md#另一组指定桥全部连同一对点)的三线情形及真空抽对即得。

因此 Hölder 给出
$$
 \frac{D L^3}{a^2}\int U R_q\,d\Pi_{ij}
 \le \frac{D L^3}{a^2}
      \bigg(\int U^{5/2}\,d\Pi_{ij}\bigg)^{2/5}
      \bigg(\int R_q\,d\Pi_{ij}\bigg)^{1/2}
      \bigg(\int R_q^5\,d\Pi_{ij}\bigg)^{1/10}
 \lesssim D^{11/5-6\lambda/5}L^{3-13\lambda/10}.
$$
在 $\lambda=2$ 时即 $D^{-1/5}L^{2/5}$。在 $x=1$ 的假设下可取 $\lambda$ 任意接近二，所以对每个固定 $\eta>0$，在 $L\le D^{1/2-\eta}$ 仍有严格幂次节省。这里 $D$ 对应可计的高度数，$L^3$ 对应第二处标记的位置数。对 $L\ge D^{3/4+\eta}$，另有[不截中段 (6)](all.md)的幂次节省。中间一段尺度仍缺估计，特别是 (1) 的五次幂损失不能视作原来所需的乘积比较。
