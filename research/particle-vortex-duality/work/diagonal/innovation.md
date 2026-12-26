# 外部调和回归和消失的一阶矩

**研究推导，待复核。** 这里给一条只用二阶矩的引理，用于[逃逸的方差](rare.md)。概率律无须平移不变、反射正或高斯。

## 命题

固定 $\mathbb R^3$ 内一个有界闭坐标盒 $Q$。实线性随机泛函 $X$ 满足
$$
          \|X(f)\|_{L^2(\mathbb P)}
                      \le C\|f\|_{-1},\qquad
     \|f\|_{-1}^2=(f,(-\Delta)^{-1}f).
$$
对任意实光滑紧支测试，有
$$
 \begin{aligned}
 E[X(-\Delta u)e^{iX(f)}]&=0
             &&\text{若 }\operatorname{supp}u
                        \cap(Q\cup\operatorname{supp} f)=\varnothing,\\
 E|X(\tau_z f)|&\longrightarrow0 &&(|z|\to\infty).
 \end{aligned}                                                       \tag{1}
$$
则几乎必然在整个盒外调和，即对所有支在 $\mathbb R^3\setminus Q$ 的 $u$ 有
$$
                         E|X(-\Delta u)|^2=0 .                       \tag{2}
$$
对复线性读数的实、虚部可分别应用。

## 一段的方差由另一段控制

对任一 $f$，写 $D_f$ 为 $Q\cup\operatorname{supp} f$ 补集的无界连通分量。由[对角回归的证明](regression.md#外部的二次响应)，有一个复数 $a(f)$，使
$$
            E[X(-\Delta u)X(v)e^{iX(f)}]=a(f)\int u v ,
                 \qquad \operatorname{supp}u\subset D_f .           \tag{3}
$$
确实以 $f+s v$ 代入 (1) 后求导，当 $u,v$ 互离时配对为零；负一范数上界及相反振荡排除对角全部正阶导数。两次 $-\Delta$ 的交换用局部常数与一次函数检验，迫使系数在 $D_f$ 恒定。取 $f=0$ 得到常数 $a\ge0$。若 $a=0$，已得 (2)。

选一枚盒外固定的紧支光滑 $w$，$\int|\nabla w|^2=1$，置 $W=X(-\Delta w)$。若一组测试 $f_j$ 的支撑之并与 $Q$ 的共同外部无界连通分量同时含 $u,w$ 的支撑，则
$$
   E[X(-\Delta u)^2\mathbf1_E]
       = \|\nabla u\|_2^2 E[W^2\mathbf1_E]
                       \qquad(E\in\sigma(X(f_j))) .                 \tag{4}
$$
把 $u,w$ 各自代入 (3)，第二槽取相应负 Laplace，外源取各 $f_j$ 的任意线性组合，再用 Fourier 唯一性。特别，当 $E$ 的概率趋零，只要 $W$ 固定，右端除去能量就趋零。没有要求全部移动的 $X(-\Delta u)^2$ 一致可积。

在下节还用 (4) 的片上版本。允许 $f_j=\delta_{t_j}\otimes h_j$，$h_j\in C_c^\infty(\mathbb R^2)$；它们在负一范数中有界，因为片上平方核在横向 Fourier 表示为 $1/(2|p|)$。允许 $u$ 是片间开板内的零边界一阶 Sobolev 函数，其紧支撑可以碰到片。先将 $u$ 从内部光滑逼近，对每个这样的测试再将片读数由小邻域光滑逼近。用 (3) 的特征函数等式过两次极限，再用 Fourier 唯一性，得 (4)。只需每个内部逼近与 $w$ 在上述无界连通分量中。盒外消失的一阶矩由同一范数逼近传给片读数。

## 远处的一段短增量

取非零实 $h\in C_c^\infty(\mathbb R^2)$，把 $h$ 沿横向第一轴平移 $n$ 得 $h_n$。时间坐标写 $s$，置
$$
    X_s=X(\delta_s\otimes h_n),\quad
    \Delta_1=X_l-X_0,\quad\Delta_2=X_{2l}-X_l,\quad
    D=X_{2l}-X_0,\qquad 0<l<1/2 .
$$
$w$ 取在 $Q$ 的反向远侧。对充分大 $n$，两片附近的小板可沿横向离开到无穷远，不穿过 $Q$ 或片上的测试。故 (4) 对下述各板成立。对固定 $l$，$\Delta_j,D$ 随 $n\to\infty$ 皆依概率趋零。

在 $(0,2l)$ 内置 $p(s)=\min(s,2l-s)/2$，外部延零。则
$$
       \Delta_1-D/2=X(-\Delta(p\otimes h_n))+O_{L^2}(l^2).
$$
确实 $-p''=\delta_l-(\delta_0+\delta_{2l})/2$，余项用
$\int|p|=O(l^2)$ 及 $\|\delta_s\otimes\Delta h_n\|_{-1}\le C$。
用 (4) 及 $E=\{|D|>\eta\}$，任意 $\eta>0$，得
$$
       \limsup_{n\to\infty}
       E[(\Delta_1-D/2)^2\mathbf1_{\{|D|>\eta\}}]\le C l^4.         \tag{5}
$$

再在 $(-1,0)$ 上置 $q_l(s)=-l(s+1)$，在 $(0,l)$ 上置 $q_l(s)=s-l$，外部延零。则
$$
    -q_l''=\delta_l-(1+l)\delta_0+l\delta_{-1},\qquad
       \Delta_1=X(-\Delta(q_l\otimes h_n))+O_{L^2}(l).
$$
这次用 (4) 及 $E=\{|\Delta_2|>\eta/4\}$，得到
$$
        \limsup_{n\to\infty}
        E[\Delta_1^2\mathbf1_{\{|\Delta_2|>\eta/4\}}]\le C l^2 .   \tag{6}
$$
在 $|D|>\eta$ 上，或 $|\Delta_1-D/2|\ge|D|/4$，或 $|\Delta_1|,|\Delta_2|>|D|/4$。由 (5)–(6) 得
$$
        \limsup_{n\to\infty} E D^2\le \eta^2+C l^2 .
$$
先送 $\eta\downarrow0$。另一方面，将 $q_l$ 的公式用于 $q_{2l}$ 并取 (3) 的 $f=0$，有
$$
        \|D\|_{L^2}\ge \sqrt a\,\|\nabla(q_{2l}\otimes h_n)\|_2-C l
                         \ge \sqrt{2a l}\,\|h\|_2-C l .
$$
让 $l\downarrow0$ 即得 $a=0$。常数均对 $l,n$ 一致。这个两次分割借用了[短增量证明](normal.md#短增量不能包含跳跃方差)，此处只为排除远处仍有固定正的局部方差，不求条件律。
