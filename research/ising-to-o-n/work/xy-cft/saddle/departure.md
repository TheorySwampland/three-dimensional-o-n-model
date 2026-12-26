# 按最后一个覆盖点分配正源

**有限图定理，研究推导待复核。** [顶点覆盖](cover.md)和[稠密内边](gaussian.md)中的常数都可以改为线性。有限自由零场铁磁 XY，$T=J/2$，$G$ 表点积二点。固定一个有源分量 $D$，外侧记为 $S$，只在 $S$ 中与 $D$ 有正边的点集 $F$ 放补偿。选 $A\subset D$，$|A|=r$，令 $B=D\setminus A$。若
$$
               T_{ij}=\sum_{l=1}^k c_l(i)c_l(j)
                       \qquad(i,j\in B,\ i\ne j),\qquad c_l\ge0 ,
$$
则每个 $D$ 上非负源 $u$ 有确定非负表 $w$ 支于 $F$，满足
$$
 \boxed{\begin{aligned}
    G(u,v)&\le G(w,v)&& (v\ge0\text{ 支在 }S),\\
    G(w,g)&\le
        (2r+C k)G(u,g)+\tfrac{13}{10}G(u\mathbf1_B,g)
                         &&(g\ge0),\\
    C&=2(2+\sqrt\pi)\frac{1+e^{-1}}{(1-e^{-1})^2}<26 .
 \end{aligned}}                                                      \tag{1}
$$
特别地，没有稠密方向时只需 $2r+13/10$。覆盖点本身的注入只付 $2r$。每个有源分量独立作表，最后相加时上界用各分量中最大的常数即可。不限制 $D,S$ 之间割秩、边强、点数和 $A$ 内的边。

本页先估计一条普通桥最后离开指定点时走出一段规定路线的质量。再将每个稠密方向只在对应那一项里改为一个高斯点，避免多点一起替换的乘法损失。

## 规定最后离开时的两步

先在任意一张有限图中固定一点 $o\notin S$，一组中间点 $B$ 与 $o,S$ 不交。此处允许 $B$ 内有任意边。记
$$
   t_i=\sum_{s\in S} T_{is}\delta_s,\qquad
   m_i=\sum_j T_{ij}G(i,j),\qquad
   P_o=t_o+\sum_{b\in B}\frac{T_{ob}}{1+m_b}t_b,\qquad
   p_o=\frac{2 P_o}{1+G(o,P_o)} .
$$
对一条从 $x$ 到 $y\in S$ 的普通桥，事件 $E_o$ 要求确实访问 $o$，并且**全程最后一次**离开 $o$ 时，直接走到 $S$，或经某个 $b\in B$ 下一步就走到 $S$。允许在更早时刻已经访问 $S$。则
$$
   \boxed{\qquad
       \mu_{xy}(E_o)\le G(x,o)G(p_o,y),\qquad
                G(p_o,g)\le 2G(o,g)\quad(g\ge0).
          \qquad}                                                   \tag{2}
$$

写 $K$ 为避开 $o$ 的普通桥核，$K_{b\to S}(y)$ 只留从 $b$ 第一步走到 $S$ 的部分。用[固定一点的端点比较 (4)](pinned.md#从横向核的两端读同一条路)，有
$$
 \begin{aligned}
 G(t_b,g)-G(t_b,o)G(o,g)&\le(1+m_b)K(b,g),\\
 (1+m_b)K_{b\to S}(y)&\le 2G(t_b,y)-G(t_b,o)G(o,y).
 \end{aligned}                                                       \tag{3}
$$
第一式只去掉若干非负项。第二式在该文 (6) 上从零积分到一时，只读入 $S$ 的步。无当场停止项，因为 $b\ne y$。对这些步直接使用该文 (8) 的同一 Cauchy 不等式和单变量界。对直达项，$G(s,g)-G(s,o)G(o,g)\le K(s,g)$ 和 $K(s,y)\le G(s,y)\le 2G(s,y)-G(s,o)G(o,y)$ 即可。

在指定步前切开，留下 $x\to o$ 与从第一步落点到 $y$ 的两条桥。后者避开 $o$。先抽后者，剩余的 $G^*(x,o)$ 含实际半径，至多 $G(x,o)$。这是[普通桥同表时间 (4)](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)，不要求切开的两条桥互不相交。于是
$$
       \mu_{xy}(E_o)\le G(x,o)\,U_o(y),\qquad
       U_o(y)=\sum_{s\in S}T_{os} K(s,y)+
                             \sum_{b\in B} T_{ob} K_{b\to S}(y).
$$
用旋转恒等式给 $U_o(y)\le G(o,y)$。又由 (3)，
$$
  G(P_o,g)-G(P_o,o)G(o,g)\le G(o,g),\qquad
         U_o(y)\le2G(P_o,y)-G(P_o,o)G(o,y).
$$
所以 $(1+G(P_o,o))U_o(y)\le 2G(P_o,y)$，得到 (2)。当 $x=o$ 时也无需改变。

## 只含顶点覆盖

假定 $k=0$，先取 $u=\delta_x$。从 $x$ 到 $y\in S$ 的桥上，若经过 $A$，选全程最后经过的 $o\in A$。若还走到 $B$，由于 $B$ 内无边，此后立刻要走到 $S$。故必属 $E_o$。若完全不碰 $A$，则 $x\in B$，第一步就到 $S$。按[实际首步](second.md#有限图的两步算子)，后一部分质量至多为 $G(p_*,y)$，其中
$$
        p_*=\mathbf1_{x\in B}\,t_x
                 \int_0^1\frac{\mathcal Z_x(q)}{\mathcal Z_x(1)}\,dq
$$
且 $\mathcal Z_x(q)$ 把 $x$ 的平方半径改为 $q$。由[单点的两侧比较](site.md#两个局部比较)与[实际停留的上界](return.md#两次局部比较)，
$G(p_*,g)\le\tfrac{13}{10}\mathbf1_{x\in B}G(x,g)$。因而只要取
$$
                    w=p_*+\sum_{o\in A} G(x,o)p_o .
$$
用 $G(x,o)G(o,g)\le G(x,g)$ 及 (2)，再对起点混合，即得 (1)。

## 每个稠密方向各自打开一次

现在有 $k$ 个非负方向。用 $c_l$ 在 $A$ 上延零。在原图添加 $k$ 个独立标准复高斯点 $o_l$，将 $B$ 内边全部去掉，第 $l$ 个点以半耦合 $c_l(i)$ 接到 $i\in B$。半耦合在这里乘实际高斯自旋。积分这些点，恢复原图和常数 $\exp(\sum_l\sum_i c_l(i)^2)$。在普通桥上用 $A\cup\{o_1,\ldots,o_k\}$ 代替上一节的 $A$。

可以在普通桥上撤去任意若干高斯点。明确地，给定某一高斯点有 $n$ 枚正腿和 $n$ 枚负腿，复高斯矩给 $n!$，在该点再均匀配对后，每种接法的局部因子是一。用 $i\to o_l\to j$ 的每次通过恢复一枚带第 $l$ 个标记的 $i\to j$ 箭头，权为 $c_l(i)c_l(j)$。两边各有 $n$ 个编号的展开分母各为 $n!$，按双射合并后只剩普通 $n!$ 分母。$i=j$ 的项为常数自环。在单位点删去一枚自环并贯通原接合后，配对仍均匀，因为每种剩余双射有相同数目的插回方式，包括自成一圈。对原步列，这只删掉自步。归一化后所有余箭头及配对服从恢复图的律。

若桥完全不碰这些点及 $A$，或最后的指定点为原来的 $o\in A$，撤掉所有高斯点后，第一步直达或事件 $E_o$ 仍成立。用上一节相同的上界。最后访问的是 $o_l$ 时，撤去其它高斯点，所要求的 $o_l\to b\to S$ 仍在，且这仍是最后一次离开 $o_l$。故只需在**单个高斯点**的图中估计 (2) 对应的事件。

## 将高斯点的表移回原图

固定当前的 $o_l=o$，令 $s$ 表它的平方半径，取[单个高斯辅助点](gaussian.md#一个高斯辅助点及其确定长度)的分布 $\nu$，均值 $c>0$。给定 $s$ 后角图为普通 XY，$T_{ob}(s)=\sqrt s\, c_l(b)$，$G_s$ 以单位角读取 $o$。记 $P_s,p_s$ 为 (2) 中该图的表，$M_s=G_s(o,P_s)$。置
$$
         d=1-e^{-1},\qquad D_0=1+e^{-1},\qquad
         w_l=\frac1d\int\max(1,s/c) G_s(x,o)p_s\,d\nu(s).
$$
由同处 (2) 及其证明，对原点 $i,j$ 有
$$
      G_s(i,j)\le\max(1,s/c) G_c(i,j),\qquad
                          d G_c(i,j)\le G(i,j)\le D_0 G_c(i,j).
$$
所以该高斯点所需的质量由 $G(w_l,y)$ 支付。

在 $s\ge c$ 时按 (2)，
$$
      G_s(x,o)G_c(p_s,g)\le 2 G_s(x,g)\le 2(s/c)G_c(x,g).
$$
在 $s<c$ 时，入射能量满足 $m_b(s)\ge(s/c)m_b(c)$。对于不含高斯点的边用[一点削弱 (7)](pinned.md#b-的削弱对其它二点的影响)，含高斯点的边用端点磁化随入射边缩小的倍数至少为 $\sqrt{s/c}$，见[端点的径向导数 (1)](../../non-gaussianity/fock/mass.md#端点的径向导数)。因此
$$
        P_s\le\sqrt{c/s}\,P_c,\qquad G_c(o,P_s)\le\sqrt{c/s}\,M_s .
$$
第一式用 $t_o=0$。因为 $G_c(j,g)-G_c(j,o)G_c(o,g)$ 逐项非负，沿用 (3) 的求和即得
$$
      G_c(P_s,g)\le \big[G_c(o,P_s)+\sqrt{c/s}\big]G_c(o,g).
$$
故 $G_s(x,o)G_c(p_s,g)\le 2\sqrt{c/s}\,G_c(x,g)$。

前述单点分布与同均值指数律的比较给 $\int (s-u)_+\,d\nu\le c e^{-u/c}$。两者均值相同，故对 $(u-s)_+$ 也有同方向比较。将 $t^2$ 与 $t^{-1/2}$ 分别以 $2\int_0^\infty (t-u)_+du$ 及 $\tfrac34\int_0^\infty (u-t)_+u^{-5/2}du$ 表示，得到
$$
          \int (s/c)^2 d\nu\le 2,\qquad
                    \int (s/c)^{-1/2}d\nu\le\sqrt\pi .
$$
合并给 $G(w_l,g)\le C G(x,g)$，其中 $g$ 可在任一原点上。对每个高斯点相加完成 (1)。

最后离开一枚指定点的比较没有深度限制。近邻立方格的实心盒通常仍需随体积增长的覆盖点数。本页未使那里的常数一致。
