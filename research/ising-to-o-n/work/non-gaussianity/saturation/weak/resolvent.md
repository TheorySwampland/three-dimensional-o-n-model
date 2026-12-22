# 只对全程标量势检验一访方向

**条件归约，待复核。** 沿用[末端壳](shell.md)的 $D,\nu,L,h,\lambda$，$N=3,4$，$p=1+\eta$ 的长段纪录。可先缩小 $D$ 到任意紧包在原测试区内的开球。本页给出足以恢复[长段锥势](../../growth/cone.md)所用整条单臂时间律的两个检验。不同于[以前的停后有序矩](../../radius/renewal.md)，本页不在任意前缀作检验，也不用三枚及更高枚的有序标记，允许检验时把弱端以外的格点变量全部平均。

令 $v\ge0$ 连续紧支于 $D$，$G_v$ 如[额外普通桥 (1)](column.md)，$p_l^v=G_v l$，$\tau=L(v)$。置
$$
         h_v(l)=\int l(B)e^{-\tau}\,d\nu,\qquad
         A_v(dx;l)=\int l(B)e^{-\tau}L(dx)\,d\nu.
$$
先作如下**一访方向假设**，即对每个 $v$ 有同一非负测度 $\lambda_v$ 使
$$
                  A_v(dx;l)=p_l^v(x)\lambda_v(dx)                  \tag{R}
$$
同时对所有连续紧支于 $D$ 的实终点权 $l$ 成立。只需在稠密族上作检验，用一份固定非负非零 $l_0$ 将两边除以 $p_{l_0}^v$ 来定义 $\lambda_v$。当 $v=0$ 时已由[一访](pair.md)建立。

## 结论

若 (R) 成立，则对所有这些 $v,l$，
$$
  \boxed{\begin{aligned}
       \lambda_v &=\lambda-\alpha G_v(v\lambda),\\
       h_v(l)&=h(l)-\int \lambda(dx)\,v(x)p_l^v(x).
        \end{aligned}}                                             \tag{1}
$$
用 $dx$ 读右边的核势。令 $d=h-\lambda/\alpha$，则 $0\le d\le h/2$。对终点落在 $D$ 的局部测度，恰有
$$
      \boxed{\quad
          \mathbf1_{\{L(D)=0\}}d\nu \text{ 的终点边缘}=d,\qquad
          Z=\mathbf1_{\{L(D)>0\}}\quad \nu\text{ 几乎处处}. \quad}   \tag{2}
$$
这里 $Z$ 是[壳平均](shell.md#只有壳标记靠后的一项留下)。若再有
$$
      \liminf_{t\to\infty}\big[\lambda_{tv}(l)-c_{v,l}h_{tv}(l)\big]
             \ \ge0,\qquad c_{v,l}>0,\quad
             0\le l\in C_c(\{v>0\}),                                \tag{S}
$$
即知 $d=0$。只需取在任意内球上为一的部分 $v$。常数允许因内球而异，所用 $\lambda_{tv}$ 不含末端势 $p_l^{tv}$。也可直接要求每个终点小球有正时间。若 $d=0$，
$$
       \boxed{\quad h_v(l)= h(l-\alpha vG_v l) . \quad}             \tag{3}
$$
与参考从终点反读的占用公式完全一致。后续[三访与端点壳](visible.md)已将 (2) 的前提 (R) 去掉。以上结论没有替代两外端切口的另一臂比较。

## 混合微分

$G_v$ 是[带死亡的全空间过程](../../growth/cone.md#常数项与首个时间标记)再以 $v$ 杀死的势核除以 $\alpha$。在紧区它由 $G$ 上控，且 $p_{l_0}^v$ 连续并有严格正的下界。事实上 $v$ 有界，故可用常数势作下比较，正时间从一点到任意开球有正积分。连续性亦可由 $p_l^v=G(l-\alpha v p_l^v)$ 及 $G$ 局部可积直接得出。对固定连续窗 $\psi\ge0$，有
$$
                    D_\psi p_l^v=-\alpha G_v(\psi p_l^v).
$$
在 $v$ 的非负边界取右导数。只需核在对角外有局部有界密度，因为 $G_v\le G$。此外 $G_v(x,y)$ 在 $y$ 接近 $x$ 时无界，且在离开 $x$ 的紧区有界。前一句也可不用点态的核版本，以下只需把 $l$ 取为逼近点质量的窗。由 $G_v\ge G_{\|v\|_\infty}$，对常数势的 Yukawa 混合核用一段有限质量谱，短距至少有 $c_v/|x-y|$。这一比较亦可由
$G_v\ge G-\alpha GvG$ 的短距卷积得到，在本页 $3-p<2$ 下紧区卷积的发散严格慢于 $1/|x-y|$。

设 $D_\psi\lambda_v(dx)=\int D\lambda_v(dx,dy)\psi(y)$。由 (R) 取 $l_0$ 作商，
$$
 \begin{aligned}
 p_{l_0}^v(x)D\lambda_v(dx,dy)
     ={}&-\int l_0(B)e^{-\tau}L(dx)L(dy)\,d\nu\\
       &+\alpha\lambda_v(dx)G_v(x,y)p_{l_0}^v(y)\,dy .
 \end{aligned}
$$
故这是局部有限有号测度，且没有对角质量。第一项用[最大胞时间](extra.md#一致性与高矩)，第二项用核的局部可积性。对任意 $l$，代回 (R) 并用左侧的二次时间矩对称，得到
$$
    p_l^v(x)\,M(dx,dy)=p_l^v(y)\,M(dy,dx),\qquad
    M(dx,dy)=D\lambda_v(dx,dy)+\alpha G_v(x,y)\lambda_v(dy)\,dx.
$$
$\lambda_v\ll\lambda\ll dx$，因用 $l_0$ 取商即可。以 $|M|$ 和转置变差之和为控制测度，同时取可数稠密族，两点 $x\ne y$ 的 $l\mapsto p_l^v(x),p_l^v(y)$ 并不成比例，由上述小窗比较即可。因此 $M=0$。使用常数势核比较时，可先对每个小窗按连续版本作比较，故这里无需 $M$ 对六维体积绝对连续。

沿 $t v$ 积分，
$$
      \partial_t \lambda_{tv}=-\alpha G_{tv}(v\lambda_{tv}),\qquad
      \partial_t h_{tv}(l)=-\int v p_l^{tv}\,d\lambda_{tv} .
$$
在 $\operatorname{supp}v$ 上，第一个线性方程的算子在有限测度全变差范数下局部一致有界，由 $G$ 的局部行和。解唯一，代入预解式就得到 $\lambda_{tv}=\lambda-t\alpha G_{tv}(v\lambda)$，再将右端放回区外亦然。第二式右端是 $-t\int v p_l^{tv}\,d\lambda$ 的导数，得 (1)。特别各阶无序时间矩都由 (R) 确定，在每一固定阶仅需沿正实方向微分。

## 零时间和壳平均

若 $l$ 的支撑包含在 $\{v>0\}$ 的一个紧子集，则
$$
                         \lim_{t\to\infty}\lambda_{tv}(l)=0 .        \tag{4}
$$
由 (1) 只须证 $l(x)-\alpha t v(x) G_{tv}l(x)$ 与 $\lambda(dx)$ 配对趋零。记 $a=l/v$，在 $v=0$ 处延为零，则 $\alpha G_{tv}(tv a)$ 是从 $x$ 出发在死亡前第一次按 $tv$ 响铃时的 $a$ 值的期望，未响铃取零。若 $v(x)>0$，由起点右连续，响铃时随 $t\to\infty$ 趋于零。于是 $v(x)[a(x)-\alpha G_{tv}(tv a)(x)]$ 逐点趋零且有紧支一致界。对 $h_{tv}(l)$ 则用 (1) 中同一配对，知其极限为 $d(l)$。故 $\{L(v)=0\}$ 在这些终点上的质量为 $d$。取 $v$ 正集逐步穷竭 $D$ 即得 (2) 第一式。$L(D)=0$ 时 $Z=0$，而 $\int l(B)Z\,d\nu=\int l(B)Z^2\,d\nu=\int l(B)\mathbf1_{\{L(D)>0\}}\,d\nu$，故 (2) 第二式成立。(4) 和 (S) 给 $d(l)=0$，已证 (3)。

## 与锥势的接口

在 (3) 下，给定 $l$ 紧支于 $D$、$v_0\ge0$ 连续，所有 $\operatorname{supp}l+\operatorname{supp}v_0$ 仍留在 $D$。则
$$
      \int l(B)e^{-L(v_0(\cdot-B))}\,d\nu
         =H_l(0)-\mathbb E_0[H_l(Z_\sigma);\ \sigma<\partial],
        \qquad H_l(y)=\int l(b-y)h(db),
$$
右侧 $Z$ 在此仅表示[长段所用的过程](../../growth/cone.md#常数项与首个时间标记)，$\partial$ 是死亡时间，$\sigma$ 是按 $v_0$ 首次响铃的时刻。先对 (3) 从零点取各阶导数，多窗极化并按连续逼近放入 $B$ 的平移。由核行和所得阶乘上界允许先在小剂量求和，再按[移动势](../../height/chain.md#可用的移动时间势)延拓。若只有 (R)，则是同一公式把第二项中的 $h$ 换成 $\lambda/\alpha$。这时 $d$ 的那份质量没有锥势损失。
