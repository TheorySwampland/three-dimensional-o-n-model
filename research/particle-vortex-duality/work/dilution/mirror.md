# 一团同号源的自由球费用

**分析引理，研究推导待复核。** 研究直径远小于团距的同号端团。团内源不必球对称，也不要求各团有相同形状。下文同时适用于原 GG 的[连续磁密度费用](../match/part.md#单点减除)和 XY 的[实际温度净流费用 (4)](../thermal/warmflow.md#费用空间和上界)。

用 $B$ 表归一化后的径向费用，$B(1)=1$，有限凸非降、$B(0)=0$。设有 $1<p\le2$ 和正数 $c_0,C_0$ 使
$$
         c_0 s^p\le B(s)\le C_0(s+s^p),\qquad s\ge0.
$$
另设
$$
             B(us)\le K\max(u,u^2)B(s),\qquad s,u\ge0 .             \tag{1}
$$
以下常数只依赖 $K$，不依赖 $c_0,C_0$。对 GG 取 $p=2$，(1) 来自[归一增长界](spine.md)，可在任意密度重选归一。对 XY 取 $p=3/2$，由上述双边幂界 $I(s)\asymp s^{3/2}+\mu s$，重选密度后保有固定 $K$。

设 $\nu\ge0$ 为质量 $b>0$ 的有限测度，支撑于 $\overline B_a$，球心一律为原点。假定在每个所用开球中有 $\operatorname{div}v=\nu$ 的 $L^p$ 解。例如任意紧支面积增长源可用[有界散度解](../insertion/frost.md#两种散度解)，先在球外加总量相反的光滑源。

## 结论

对 $R>a$ 记
$$
    m(R)=\min_{\operatorname{div} v=\nu\text{ 于 }B_R}\int_{B_R} B(v),
 \qquad q(s)=\frac b{4\pi s^2},\qquad
    W(r,R)=4\pi\int_r^R s^2 B(q(s))\,ds .
$$
边界通量自由。对 $R>r>6a$，
$$
      \boxed{\quad
         0\le m(R)-m(r)-W(r,R)\le C a r^2 B(q(r)) .
      \quad}                                                       \tag{2}
$$
任意极小场 $v_*$ 在团外满足
$$
        v_*(x)\cdot\frac x{|x|}\ge
           \sqrt{1-\frac{a^2}{|x|^2}}\,|v_*(x)|
                                  \qquad (a<|x|<R).                \tag{3}
$$
本页点态不等式都按几乎处处理解。以下还有不依赖任何内核费用的质量界。任意满足散度约束的 $v$，写 $D(v)=\int_{B_R}B(v)-m(R)$，则
$$
           \boxed{\quad
                \int_{B_R}|v|\le C\big(bR+s_0 R^3\big)+\frac{D(v)}{B'_+(s_0)}.
           \quad}                                                  \tag{4}
$$
式 (4) 中 $s_0>0$ 任意，可取 $s_0=1$ 而使 $B'_+(s_0)\ge1$。同号负团只需将所有量反号并改用荷模作 $b$。

## 对偶势和极化

写 $G=B^*$，按径向函数取凸共轭，$p'=p/(p-1)$。有
$$
       m(R)=\max_{\psi\in W^{1,p'}_0(B_R)}
                  \left\{\langle\nu,\psi\rangle-\int_{B_R}G(\nabla\psi)\right\},
             \qquad -\nabla\psi\in\partial B(v_*) .                 \tag{5}
$$
源作用连续，因为有 $L^p$ 散度解。原极小值由弱紧和下半连续性取得。在任一极小点，$\int B$ 作为 $L^p$ 上的连续凸泛函，其方向导数是连续次线性函数，在无散方向非负。将无散子空间的零泛函按此函数支配作 Hahn–Banach 延拓，得一个次梯度。它是 $L^{p'}$ 中支在球内光滑梯度的闭包中的元素，即一份 $-\nabla\psi$，用 Poincaré 即知。次梯度关系逐点成立，可在任意可测集上换成有理常向量检验。于是 Fenchel 取等，得 (5)。所有原、对偶极值组合都满足同一等号。

对 $\psi$ 取正部不会减小目标。这里对非负 Sobolev 测试有 $\langle\nu,\psi\rangle\ge0$，先乘支在球内且在源附近为一的非负切口，再取非负卷积逼近即可。类似地，凡定义于源附近的两个测试在此处按几乎处处有序，其源作用也有序。选择极大势中 $L^{p'}$ 范数最小者。存在性由 $G(z)\ge c|z|^{p'}-C$，而唯一性由严格凸范数及极大集凸性。所选 $\psi$ 非负。

把 $\psi$ 延零，在任一平面 $x\cdot n=d>a$ 作镜像匹配，$|n|=1$。每对把较大值放在靠原点一侧，较小值放在远侧。所得非负势仍属于 $W^{1,p'}_0(B_R)$，因为近侧点更靠球心，两侧在镜面上迹相合，处理后仍在球外为零。各半空间用最大最小函数的梯度公式，$\int G$ 及 $L^{p'}$ 范数不变。源所在一侧的值只增，因此目标不减。由唯一性，原势已满足这些次序。

特别地，在 $\psi$ 的 Lebesgue 点 $x,y$，若
$$
              |y|^2-|x|^2>2a|x-y| ,
$$
则 $\psi(x)\ge\psi(y)$。用交换两点的镜面对小球取平均即可。这包含 $|y|>|x|+2a$，也给出在 $x\cdot n>a$ 上 $\nabla\psi(x)\cdot n\le0$，后者可沿方向 $n$ 正向差分以后在分布中取极限。选可数稠密的 $n$，得到 $-\nabla\psi$ 与径向的夹角至多 $\arcsin(a/|x|)$，零向量除外。$B$ 径向且在原点以外严格递增，故 $v_*\ne0$ 时与 $-\nabla\psi$ 正向平行。由此得 (3)。

## 外环代价

半径 $s>a$ 的截面总通量为 $b$。故 (2) 下界是截面 Jensen。对 $s\ge2a$ 写 $\bar\psi(s)$ 为球面平均，则由 (3)
$$
           \fint_{S^2}|v_*(s\omega)|\,d\omega\le2q(s).
$$
对任意 $q>0$，由凸性和 (1)，
$$
          B'_+(z)\le C\frac{B(q)}q(1+z/q)\qquad(z\ge0).
$$
在 $z\le q$ 用 $B'_+(q)$，在 $z>q$ 用 $B(2z)/z$。代 (5) 得
$$
             |\bar\psi'(s)|\le C\, B(q(s))/q(s) \qquad(s\ge2a).
                                                                    \tag{6}
$$

在 $(r-3a,r-5a/2)$ 中取一份 Lebesgue 截面 $s$。由镜像次序，$\psi$ 在 $|x|\ge r-a/3$ 上至多为 $\bar\psi(s)$。所以 $(\psi-\bar\psi(s))_+$ 是 $B_r$ 内的零边界势。以此对偶试验得
$$
       m(R)\le m(r)+b\bar\psi(s)
                                -\int_{B_R\setminus B_r}G(\nabla\psi).
$$
这里 $\bar\psi(R)=0$，故 $b\bar\psi(r)$ 是 $-\nabla\psi$ 与外环径向场的配对。由 Fenchel，
$$
           b\bar\psi(r)-\int_{B_R\setminus B_r}G(\nabla\psi)
                                     \le W(r,R).
$$
再按 (6) 和 (1) 控制 $\bar\psi(s)-\bar\psi(r)$，即得 (2)。

## 任意超额下的一阶质量

令 $Q=-\nabla\psi$，$q=|Q|$，本节 $q$ 只作此用。置
$$
            H=B(v)+G(Q)-Q\cdot v\ge0,\qquad
                 \int_{B_R} H=D(v).
$$
对任意 $z\ge s_0>0$ 记 $\lambda=B'_+(z)>0$。由 $B(v)\ge\lambda(|v|-z)$ 及 $G\ge0$，逐点有
$$
                      |v|\le Q\cdot v/\lambda + z+H/B'_+(s_0) .           \tag{7}
$$
在带 $D=\{\alpha<\psi<\beta\}$，$0\le\alpha<\beta<\infty$，令 $\delta=\beta-\alpha$，$P=\int_D q$。用 $(\psi-\alpha)_+\wedge\delta$ 作散度测试，得
$$
      \int_D Q\cdot v=\int_D q\,|v_*|\le b\delta,
      \qquad
      P\ge c\,\delta\,|\{\psi\ge\beta\}|^{2/3}.
$$
末式用延零后 $W^{1,1}$ 到 $L^{3/2}$ 的 Sobolev 不等式。前式用 $v,v_*$ 的散度相同、极小场与 $Q$ 的方向相同。设右式非平凡，选择
$$
                     z=s_0+\frac{2b\delta}P .
$$
在 $|v_*|>z$ 处积分 $q$ 至多得 $P/2$，其余处由 (5) 有 $q\le\lambda$，所以 $P\le 2\lambda |D|$。将 (7) 在该带上积分得
$$
        \int_D |v|\le
           C\left(s_0+\frac b{|\{\psi\ge\beta\}|^{2/3}}\right)|D|
                      +\frac{\int_D H}{B'_+(s_0)} .
$$
取 $t_j$ 为 $\psi$ 的上分位数，使
$$
        |\{\psi>t_j\}|\le 2^{-j}|B_R|
                                \le |\{\psi\ge t_j\}|\qquad(j\ge0),
$$
第二项集限于球内，$t_0=0$。逐个非空带 $(t_j,t_{j+1})$ 求和，$b$ 项至多 $C bR\sum_j 2^{-j/3}$。未计的有限层值集合以及有限上端层都满足 $\nabla\psi=0$ 几乎处处，直接用 (7) 取 $z=s_0$。所得正是 (4)。

因此即使源团自身的自由费用趋于无穷，也可只用**超额**控制它对光滑窗的贡献。证明中对极化选势需要同号，(4) 单独使用时则可把 $b$ 改成源的总变差。对有号源取正负两侧势值分别分带，用 $(-\psi-\alpha)_+\wedge\delta$ 的负值在负带检验，仍有相同的上界。未由此推出有号团的 (2) 或 (3)。
