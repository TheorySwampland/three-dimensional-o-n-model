# 借一个横向辅助点估计多项式协方差

在每个有限无自环图上，取相互独立的单位球面自旋作为参考律，把每个自旋写为 $s_i=(u_i,v_i)\in\mathbb R^d\oplus\mathbb R^e$，其中
$$
 (d,e)\in\{(1,1),(1,2),(2,2)\},\qquad N=d+e.
$$
称 $u$ 为纵向块，$v$ 为横向块。模型权重为
$$
 \exp\left(\sum_{i<j}[J_{ij}u_i\cdot u_j+A_{ij}v_i\cdot v_j]+
                     \sum_i h_i X_i\right),
 \qquad 0\le J_{ij}\le A_{ij},\quad h_i\ge0,
$$
其中 $X_i=u_i^1$。记 $Y_i=v_i^1$，$K_{ij}=\langle Y_iY_j\rangle$。两个有限窗 $S,T$ 可重合。对各窗的任意固定坐标多项式 $F,G$，有
$$
 \boxed{\qquad
 |\operatorname{Cov}(F,G)|\le C_{F,G}\sum_{i\in S,j\in T} K_{ij}.
 \qquad} \tag{1}
$$
常数只依赖两个多项式及各自窗大小，对图、耦合和场强一致。特别地对三分量普通铁磁球面及 $C_{ab}=s_a\cdot s_b$，
$$
 \begin{aligned}
 |\operatorname{Cov}(C_{ab},C_{cd})|
 &\le C(K_{ac}+K_{ad}+K_{bc}+K_{bd}),\\
 |\operatorname{Cov}(X_a,C_{cd})|
 &\le C(K_{ac}+K_{ad}).
 \end{aligned}
$$

对于 $e=2$，还允许给每个格点乘以纵向投影上的连续、非负、**径向**对数凹权 $w_i(u_i)=w_i(|u_i|)$，只需总配分函数为正。常数无需依赖这些权。以下证明使用纵向块与横向块的非负铁磁耦合和同号场，未处理变号场。

## 纵向多项式与横向奇函数

**纵向。** 当 $F,G$ 都只用纵向坐标时，由[正仿射单点权](../energy.md#仿射单点权)的论证即得 (1)。具体地，将单项式写成 $1\pm u_i^k/2$ 等因子乘积的线性组合。任意一组因子施加后，纵向两坐标的协方差绝对值仍由此时的横向二点控制。$e=2$ 时用[余维二支配](../../../ising-ii/lorentz.md#任意分量数的协方差支配)，$d=e=1$ 时用[圆周上的完整支撑仿射权](../../../ising-ii/signed.md#对裁短弦的限制)。后者也允许本页的 $J_{ij}\le A_{ij}$。给定除 $Y$ 的符号外的全部坐标后，$Y$ 的符号模型是零场铁磁 Ising。因此横向二点条件非负，有限个比值有界的纵向因子只使它增至原值的有界倍。对两个窗中依次加入的因子 $f,g$，利用
$$
 \left|\log \frac{\langle fg\rangle}{\langle f\rangle\langle g\rangle}\right|
 \le 4|\operatorname{Cov}(f,g)|,
$$
在两个前缀长度上作双重望远镜求和，再取指数即可。这个纵向估计对后面增加任意有限个纯横向耦合的图仍然有效。

**横向奇函数。** 固定横向空间内任意单位方向，仍将其坐标记为 $Y$，将翻转该坐标的反射记为 $H$。设 $F,G$ 均随窗内所有 $Y$ 同时反号而反号。设只翻转点 $i$ 时 $F$ 的变化绝对值至多为 $2L_i |Y_i|$，$G$ 有对应常数 $M_j$。则
$$
 |\langle FG\rangle|\le\sum_{i\in S,j\in T} L_i M_j K_{ij}. \tag{2}
$$
给定其它坐标后抽取 $Y$ 符号模型的 Edwards–Sokal 无符号边。再给定这些边，各簇符号独立公正，两个函数的条件均值均为零。按固定次序揭示簇符号，对簇 $D$ 的鞅差绝对值至多是 $\sum_{i\in S\cap D}L_i |Y_i|$，因给定此前资料后该符号仍公正，两个取值造成的条件期望差至多为此和的两倍。两组鞅差相乘求和并取期望，用
$\mathbb E[|Y_iY_j|\mathbf1_{i\leftrightarrow j}]=K_{ij}$ 即得 (2)。这个证明也允许以下使用的非多项式光滑奇函数。

## 振幅的同号性

取 $r_i=|u_i|^2$，$B_{ij}=v_i\cdot v_j$，允许 $i=j$，于是 $B_{ii}=1-r_i$。给定 $r$，两块单位方向相互独立，分别服从铁磁 Ising 或平面转子模型，边耦合要乘相应的两端振幅，场强要乘 $\sqrt{r_i}$。$r$ 的律满足 FKG 格条件。其相对于乘积 Beta 律的密度，是两方向配分函数和单点径向权的乘积。每个配分函数的不同坐标混合对数偏导非负，因方向耦合的不同坐标一阶导在本块同号，混合偏导非负，方向项的均值和两两协方差非负。轴向非负场相当于一条接向共同幽灵点的边。这里用 Ising 的 Griffiths 或圆周的 Ginibre 不等式，参见[振幅与单调差](../cluster.md#振幅单调差与正链权)。单点权出现零值不影响格条件，可在其正值集上使用乘积参考测度。

以下用两类实际自旋的实多项式。

* $L$ 为纵向单项式。$d=1$ 时是 $X_i$ 的乘积。$d=2$ 时取任意有限多个 $u_i^1\pm\mathrm i u_i^2$ 的乘积的实部。也允许 $|u_i|^2$。
* $P$ 是若干 $B_{ij}$ 的乘积。

两类都允许常数一。$L$ 给定 $r$ 的均值 $l$ 属于 $[0,1]$ 且递增，$P$ 给定 $r$ 的均值 $p$ 属于 $[0,1]$ 且递减。两件同类读数的条件协方差非负，异类为零。事实上平面方向中，$L$ 是非负振幅乘一个整数荷余弦，而 $P$ 是非负振幅乘若干角差余弦之积，可展开为整数荷余弦的非负线性组合。这样的余弦均值和协方差非负。由 FKG 及全协方差公式，
$$
 \operatorname{Cov}(L,L')\ge0,\qquad
 \operatorname{Cov}(P,P')\ge0,\qquad
 \operatorname{Cov}(L,P)\le0. \tag{3}
$$
这些结论只涉及没有额外仿射因子的模型。仿射因子仅在上一节纵向估计的内部使用。

## 辅助点消去任意横向点积乘积

固定非空窗 $S$，令
$$
 V_S=\sum_{i\in S}v_i,\qquad D_S=|V_S|^2=\sum_{i,j\in S}B_{ij}.
$$
加入一个新单位球面自旋 $a$，取无场且无单点权，仅用项 $\lambda v_a\cdot V_S$ 与原图相连。记原图期望为 $\langle\cdot\rangle$、增广图为 $\langle\cdot\rangle_+$。取 $\lambda>0$ 为只依赖 $|S|$ 的小常数。

先积分 $a$。对 $D=D_S$，用 $ds_a$ 表示归一化均匀球面测度，有
$$
 \begin{aligned}
 z(D)&=\int e^{\lambda v_a\cdot V_S}ds_a
       =\sum_{n\ge0} z_n D^n,\qquad
 z_n=\frac{\lambda^{2n}}{(2n)!}\int Y_a^{2n}ds_a>0,\\
 \int r_a e^{\lambda v_a\cdot V_S}ds_a
       &=\sum_{n\ge0} z_n\frac{d}{N+2n}\,D^n.
 \end{aligned} \tag{4}
$$
第二式用球面偶矩，乘 $Y_a^{2n}$ 后每个不同坐标的平方均值为 $1/(N+2n)$。令 $\bar r=\langle r_a\rangle_+$。因为 $0\le D\le |S|^2$，可取 $\lambda$ 使
$$
 \bar r\ge\frac12\left(\frac dN+\frac d{N+2}\right)>\frac d{N+2}
$$
一致成立。比如由 $\bar r\ge(d/N)e^{-2\lambda |S|}$ 即可选择。

对任意原图上的 $H$，有精确恒等式
$$
 \langle z(D)\rangle\operatorname{Cov}_+(r_a,H)
 =\sum_{n\ge1} z_n\left(\frac{d}{N+2n}-\bar r\right)
                     \operatorname{Cov}(D^n,H). \tag{5}
$$
确实，(4) 给出的第二行减去 $\bar r z(D)$ 在原图的期望为零，遂可把 $H$ 换为 $H-\langle H\rangle$。这一步消去了常数项。其余每个系数严格为负。

若 $H$ 是任一 $L$ 或 $P$，则 (3) 保证所有 $\operatorname{Cov}(D^n,H)$ 同号，且每个单项展开中也同号。故对 $S$ 内任意 $m\ge1$ 个横向点积的乘积 $P_S$，在 (5) 只取 $n=m$ 的其中一项，得到
$$
 |\operatorname{Cov}(P_S,H)|
 \le C_{S,m}|\operatorname{Cov}_+(r_a,H)|. \tag{6}
$$
常数可取 $e^{\lambda |S|}/[z_m(\bar r-d/(N+2))]$ 的一致上界。假如 $H$ 为另一个窗 $T$ 的横向点积乘积，在已经含 $a$ 的图上再添一个只与 $T$ 相连的辅助点 $b$，以 $r_a$ 充当纵向读数再用 (6)。于是原来的协方差受两辅助点的 $r_a,r_b$ 协方差控制。若 $H$ 为纵向读数，一次即够。每次使用 (6) 都相对于实际增广图和它的直接前一步图进行，不需要对原图乘上的 $z(D)$ 取逆。

### 比较横向核

设 $j$ 是原图上一点。对 $a$ 积分，定义
$$
 U_S=\frac{2}{\lambda} z'(D_S)\sum_{i\in S} Y_i,\qquad
 K^+_{aj}=\frac{\langle U_S Y_j\rangle}{\langle z(D_S)\rangle}.
$$
这是对 $V_S$ 的第一分量求导所得。若有两个辅助点，分别使用自己的参数和级数，便有
$$
 K^{++}_{ab}=\frac{\langle U_S U_T\rangle}
                    {\langle z_S(D_S) z_T(D_T)\rangle}.
$$
分母均至少为一。$U_S$ 是 $Y$ 反射奇函数，在乘积单位球上有只依赖窗大小及 $\lambda$ 的一致一阶偏导界。由 (2)，
$$
 K^+_{aj}\le C_S\sum_{i\in S}K_{ij},\qquad
 K^{++}_{ab}\le C_{S,T}\sum_{i\in S,j\in T}K_{ij}. \tag{7}
$$
把纵向多项式估计用于 (6) 的右侧，再用 (7)，便证明了每一对纯块读数 $L,L'$、$L,P'$、$P,P'$ 的 (1)。这里的常数对目标窗原来是否有直接边、边耦合是否很小均一致。

## 乘积与横向旋转

先考虑 $F=LP$，$G=L'P'$。给定 $r$ 后的协方差是
$$
 \operatorname{Cov}(L,L'\mid r)\,\mathbb E(PP'\mid r)
 +l l'\operatorname{Cov}(P,P'\mid r).
$$
其绝对值的期望至多是 $\operatorname{Cov}(L,L')+\operatorname{Cov}(P,P')$。对条件均值部分，记 $U=l-p$，$U'=l'-p'$。因 $l,p\in[0,1]$ 且单调方向相反，$U\pm lp$ 和 $U'\pm l'p'$ 全部递增。用 FKG 取两个同号组合的协方差并相加，再对两个异号组合做同样处理，得到
$$
 |\operatorname{Cov}(lp,l'p')|\le \operatorname{Cov}(U,U').
$$
展开右边，四项分别由 (3) 对应完整读数协方差的绝对值控制。故此类乘积也满足 (1)。

最后对一般多项式作横向正交群平均，记平均算子为 $\Pi$。先说明
$$
 |\operatorname{Cov}(F,G)-\operatorname{Cov}(\Pi F,\Pi G)|
 \le C_{F,G}\sum_{i\in S,j\in T}K_{ij}. \tag{8}
$$
由群不变性，左边是 $|\langle(F-\Pi F)G\rangle|$。任意横向正交变换均为至多两个反射之积。按反射逐次作差，每项可写成 $F_0-F_0\circ H$，其中 $F_0$ 是 $F$ 作过正交变换后的多项式，$H$ 是一个横向反射。这一项关于 $H$ 为奇，因而 $G$ 可替换为 $(G-G\circ H)/2$。在所取反射的法向应用 (2)，再作群平均。所有多项式的偏导界在这些正交变换下一致，便得 (8)。

对 $e=1$，$\Pi F$ 的横向单项式均为偶数次，因而是 $B_{ij}$ 的乘积。对 $e=2$，先写成 $v_i^1\pm\mathrm i v_i^2$ 的乘积，旋转平均只保留正负次数相等的项。把正负因子成对乘起，每一对为一个 $B_{ij}$ 加上带符号的 $\mathrm i\det(v_i,v_j)$。反射平均只保留偶数个行列式，两两用
$$
 \det(v_i,v_j)\det(v_k,v_l)= B_{ik}B_{jl}-B_{il}B_{jk}
$$
消去。纵向多项式在 $d=1$ 时已属所需类型。$d=2$ 时若含 $u^2$ 的总次数为偶数，也可展开为上述 $L$ 的实线性组合。

还须处理 $d=2$ 且一窗含奇数个 $u^2$ 的情况。记 $M$ 和 $M'$ 为两个纵向坐标单项式，均关于 $u^2$ 为奇。给定 $r$ 时
$$
 0\le \mathbb E(MM'\mid r).
$$
事实上再给定纵向平面两个坐标的绝对值，两组符号独立，第一组是非负场铁磁 Ising，第二组是零场铁磁 Ising，故两者的任意单项式均值均非负。对已平均的横向读数 $P,P'$，给定 $r$ 后两块独立，且 $|\mathbb E(PP'\mid r)|\le1$。因此
$$
 |\operatorname{Cov}(MP,M'P')|\le\mathbb E(MM')=\operatorname{Cov}(M,M'),
$$
右侧适用最初的纵向多项式估计。若仅一窗为奇，则协方差为零。以上给出 (1) 的全部情形。

## 允许的局部改动

设两个窗不交，各自在模型指数中作一组改动 $U_S,U_T$，由 $X_i$、$u_i\cdot u_j$ 和 $v_i\cdot v_j$ 的实线性组合给出。只要求把改动分别乘以 $s,t\in[0,1]$ 时，所有中间模型仍符合本文的耦合及场强假设。则
$$
 |\operatorname{Cov}(e^{U_S},e^{U_T})|
 \le C_{U_S,U_T}\sum_{i\in S,j\in T}K_{ij}. \tag{9}
$$
为证此式，中间模型的横向二点在 $i\in S,j\in T$ 时为
$$
 K_{ij}^{s,t}=
 \frac{\langle(Y_i e^{sU_S})(Y_j e^{tU_T})\rangle}
      {\langle e^{sU_S+tU_T}\rangle}.
$$
两个括号内的函数都对同一横向反射为奇，故用原模型的 (2) 控制分子，分母有一致正下界。以 (1) 估计 $\log\langle e^{sU_S+tU_T}\rangle$ 的混合二阶导数，积分后取指数即得 (9)。这里没有要求窗内原来有任何正耦合，也没有用原耦合度或原场强的上界。
