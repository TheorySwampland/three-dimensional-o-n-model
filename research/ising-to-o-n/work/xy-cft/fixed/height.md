# 两块抛物线把有界角读数送到真实双锥

**研究推导，待复核。** 采用[有界逆剖面的取等](ceiling.md)的网和两项输入。固定同一未来锥尖。以下证明所有从有界表裁剪所得的角标量都满足角度排序，且在正二次剖面处等于实际双锥的模形式。另给裁剪在该处的代数交公式。证明改写自 [Ising 的两次换盘](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Sector/Transfer/Panel.lean#L72)和[裁剪极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Sector/Transfer/Clip.lean#L27)。不使用 W。

## 标量和代数

用 $A_X,p_X,H_X,C(F),S(F,b),k(F)$ 表[逆坐标](ceiling.md#逆坐标与结论)的量。若 $F$ 连续且有正下界，允许无上界，写
$$
                   k^*(F)=\lim_{n\to\infty} k(F\wedge n).
$$
固定向量 $\xi$，要求所有常数剖面 $c>0$ 的模对数在其上有有限绝对一阶矩，见[截锥的一阶矩](../armmotion/moment.md)。则在 $k^*$ 有限的共同带上，
$$
      k^*(F)+k^*(G)=k^*(F\vee G)+k^*(F\wedge G),\qquad
                  F\le G\ \Longrightarrow\ k^*(F)\ge k^*(G).       \tag{1}
$$
事实上在每次共同裁剪时即有[有界式 (1)](ceiling.md#逆坐标与结论)。若 $F$ 又由一只剖面 $Q$ 上盖，且 $k(Q)$ 有限绝对一阶矩，那么所有裁剪读数都不低于 $k(Q)$，故极限有限。对
$$
                  Q(y)=c+\beta(y-y_0)^2,\qquad c,\beta>0,
$$
有
$$
       \boxed{\qquad k^*(Q)=k(Q),\qquad
                 \bigcap_{n\ge1}\mathcal F(C(Q\wedge n))
                                   =\mathcal F(C(Q)).\qquad}       \tag{2}
$$
标量式在 $Q$ 的模对数也有有限绝对一阶矩时读取。没有先假设开区代数对外递减连续。

## 一块区间的改变

固定方向 $\sigma=1$ 或 $-1$，写 $w=\sigma(y-y_0)$，取 $m>0$。在 $w$ 坐标定义
$$
  \begin{aligned}
     Q&=c+\beta w^2,&
       R&=c+\beta(2m-w)^2,\\
     P&=Q\wedge R,&
       B&=(c+\beta w_+^2)\wedge R,\\
     T&=c+\beta\min(w_+,(2m-w)_+)^2,&
       a&=\beta\min(w_+,(m-w)_+)^2 .
  \end{aligned}
$$
$T\le B\le P\le Q$，$T=Q$ 于 $[0,m]$，$T-a\ge c$。下文仅用这区间内的改变。所有原坐标中所需剖面都在 $[c,Q]$ 内，故两界的绝对一阶矩足够。将角方向翻号可用物理空间镜像，所有换坐标均先用于模群关系，再将其搬回原向量上求导。

第一步有
$$
                   k(Q-a)-k(Q)=k(P-a)-k(P).                         \tag{3}
$$
用 $w=m-1/r$，对各剖面 $F$ 令 $F^\#(r)=r^2 F(m-1/r)$，在零点取连续值。矩阵换元同[倒数换图](ceiling.md#两个方向的分离改动)。这次各表在 $r=0$ 可有正值，非零角上的约束仍由连续性延至零。写
$$
   D=c+\beta m^2,\quad r_0=\beta m/D,\quad c_0=c\beta/D .
$$
则
$$
      Q^\#=c_0+D(r-r_0)^2,\qquad R^\#=c_0+D(r+r_0)^2 .
$$
取 $P^\#$ 只改 $r<0$，扣去 $a^\#$ 只改 $r>1/m$。两者在 $r_0$ 的不同侧，因为 $0<r_0<1/m$。扣除后仍处于 $c_0$ 与 $Q^\#$ 之间。只须对 $r>1/m$ 核实
$$
             a^\#(r)=\beta\min(mr-1,1)^2
                         \le\beta m^2(r-1/m)^2
                         \le D(r-r_0)^2 .
$$
所有四表在无穷远都有同一二次首项 $D r^2$，相应的 $C$ 内必有 $H_X<1/D$。事实上 $H_X>1/D$ 违反远角约束，等号因取开内部排除。故[圆盘四角 (8)](../armmotion/end.md#从稠密半径到任意角区)可直接用于完整的四份开区。返回原坐标求导得 (3)。

第二步有
$$
          k(P-a)-k(P)=k(B-a)-k(B)=k(T-a)-k(T).                      \tag{4}
$$
先以 $w=0$ 为分界，$P$ 换成 $B$ 只改左侧，扣除 $a$ 只改右侧。以 $Q$ 作上盖，四表均有右端二次首项 $\beta w^2$，故完整锥已经满足高度 $H_X<1/\beta$。再以 $w=2m$ 为分界，$B$ 换成 $T$ 只改右侧，扣除 $a$ 只改左侧。以 $R$ 作上盖，$B,B-a$ 的高度照旧，$T,T-a$ 有界，可用[有上界的剖面去掉高度 (2)](ceiling.md#任一有上界的剖面都可去掉高度)。对两组四角分别求导即得 (4)。

对 $n\ge c+\beta m^2$，有 $T\le Q\wedge n$，在 $a$ 非零处相等。用 (1) 的有界版比较 $(Q\wedge n)-a$ 和 $T$，两者的最大值为 $Q\wedge n$，最小值为 $T-a$。故
$$
       k((Q-a)\wedge n)-k(Q\wedge n)
                        =k(T-a)-k(T)=k(Q-a)-k(Q).                   \tag{5}
$$

## 两侧一起恢复

将两个方向的 $a$ 记作 $a_+,a_-$，置 $Q_m=Q-a_+-a_-$。由 $Q$ 上的圆盘四角，分别扣除两处再同时扣除，读数增量相加，因为远端仍为 $Q$。裁剪后用 (1) 有界版得到同一性质，故
$$
       k(Q_m\wedge n)-k(Q\wedge n)=k(Q_m)-k(Q)
                                 \qquad(n\ge c+\beta m^2).          \tag{6}
$$
现在 $Q_m\downarrow c$，且在 $|y-y_0|\le m/2$ 处等于 $c$。有
$$
                      \bigcup_{m\ge1} C(Q_m)=S(c,1/\beta).
$$
左向包含的理由是每条尾仍为 $Q$。反向，对右边任一紧内片，$H_X$ 的上界严格小于 $1/\beta$，故远角一致由 $p_X$ 的二次项控制。有限角最终只剩常数 $c$。因此按[递增图及去高](ceiling.md#有界带下的连续性)，$k(Q_m)\uparrow k(c)$。由于 $k(Q_m\wedge n)\le k(c)$，(6) 得
$$
        0\le k(Q\wedge n)-k(Q)\le k(c)-k(Q_m)
                              \qquad(n\ge c+\beta m^2).
$$
先送 $n$ 再送 $m$，得 (2) 首式。

再证代数式。取固定一只闭包严格在 $C(Q)$ 的开双锥，内有[推进及平移光滑的物理局部制备](../armmotion/moment.md)，其真空像复张成稠密。具体地在更小的双锥内取任意有界算子，用支在单位附近的光滑 Poincaré 群核平均，仍在原双锥内。它们有全部常数剖面的模对数绝对一阶矩，$Q$ 的这一项由内侧制备和外部平楔的夹逼得到。令 $D$ 为 (2) 所示的交。$D$ 含 $\mathcal F(C(Q))$ 且在某个常数切口的代数内，故有循环分离真空。由预解单调性，$D$ 与 $\mathcal F(C(Q))$ 两图的非负预解式差在上述每根向量上的积分均为零。由连续性及稠密性所有预解式相同，遂有相同模群。由真空分离及小开盒循环，保真空条件期望是恒等，证明 (2) 次式。

## 圆周上的逆半径

对 $A_X$ 用 $(t,x,z)$ 坐标，令
$$
      n(y)=\frac{(2y,y^2-1)}{1+y^2}\in S^1,\qquad
      F_\ell(y)=(1+y^2)\ell(n(y)).
$$
若 $\ell(n)=\tau-p\cdot n$，$\tau>|p|$，则 $F_\ell$ 为正二次剖面。具体地
$$
      F_\ell(y)=(1,y)
        \begin{pmatrix}\tau+p_z&-p_x\\-p_x&\tau-p_z\end{pmatrix}
                 (1,y)^{\mathsf T}.
$$
该矩阵的逆恰为 $A_{(\tau,p)/(\tau^2-|p|^2)}$，故 $C(F_\ell)$ 是由原锥尖到 $(\tau,p)/(\tau^2-|p|^2)$ 的真实开双锥。每个方向的边缘参数为半径 $1/(2\ell(n))$，由上尖同该射线点的光状间隔直接验证。

固定 $0<\mu<M$，对 $\mu\le\ell\le M$ 的全部连续圆周剖面定义
$$
                  K(\ell)=k^*(F_\ell).
$$
这里只要求复向量 $\xi$ 对全部常数剖面 $c>0$ 和一只 $C(M(1+y^2))$ 有模对数绝对一阶矩。由 $\mu\le F_\ell\le M(1+y^2)$ 和 (1) 前后的比较，所有值都有限。特别允许[来自别处的热探针](../armmotion/heat.md)，无需在这只盘内制备。$K$ 反单调，满足
$$
          \boxed{\qquad
            K(\ell)+K(\ell')=K(\ell\vee\ell')+K(\ell\wedge\ell').
                   \qquad}                                         \tag{7}
$$
在所有仿射剖面上，$K$ 是真实双锥的模读数，由 (2) 即得。非仿射处只使用裁剪极限，不必将其认成未裁剪开区域上的读数。

例如对实时间的实磁窗 $\xi=\phi^1(f)\Omega$，$\operatorname{supp} f\subset\{|t|+|(x,z)|<R\}$，取过去尖端 $(-a,0)$，$a>R$，并用相对此尖端的坐标。令 $M<1/(a+R)$，则这些窗在直径 $1/M$ 的竖直双锥内，且 Poincaré 光滑。用实图向量代替有界制备时，负谱尾有同样的 Tomita 上界，见[截锥一阶矩](../armmotion/moment.md)。故 (7) 可用于[角排序](../equality/angle.md#从有空隙到任意有限次排序)。由[物理压缩 (4)](lift.md#连通开区的单次压缩)及紧群平均，物理双锥的真空实图在磁空间约化到磁外网的图，后者包含原磁场的同区自伴真空实空间。这给[单向角检验](../equality/mean.md#读数和一条充分条件)所需的真实磁下界。
