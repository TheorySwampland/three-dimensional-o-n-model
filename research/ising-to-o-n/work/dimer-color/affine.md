# 一般加法四元组的判别障碍

[标签一致性](../walsh/label.md)提出一个自然问题。若均匀加法四元组的三种分拆几乎总给出同一个标签，能否只看四个元素中的一个就恢复该标签？本页给出一个反例。它不是图的定向集合，故不排除使用图结构的证法。此外，例子在频率空间仍有良好的分离。

## 定义

取有限初等阿贝尔二群 $G$，$A\subset G$，$f=1_A$。令

$$
p_s=(f*f)(s)=|A\cap(A+s)|,
\qquad
\mathcal Q=\{(a,b,c,d)\in A^4:a+b+c+d=0\}.
$$

于是 $|\mathcal Q|=\sum_s p_s^2$。给差 $s$ 染蓝或红。四元组给出三个差 $a+b,a+c,a+d$。记 $M$ 为三差不同色的四元组总数，即至少出现两种颜色。固定 $a$，将 $a+b$ 蓝、红的数量分别记为 $b_a,r_a$。那么只看 $a$ 预测 $a+b$ 的颜色时，最小错误数为 $E=\sum_{a\in A}\min(b_a,r_a)$。

## 两种标签重叠

令 $n=2^m$，$k=n^2$，取 $G=\mathbb F_n\times\mathbb F_k^2$ 的加法群。对 $i\in\mathbb F_n$ 选 $\mathbb F_k^2$ 中 $n$ 条相异过零直线 $H_i$，令

$$
A=\bigcup_i \{i\}\times H_i.
$$

按第一个坐标是否为零把所有差染成蓝、红。两条不同直线直和为整个平面，故

$$
p_{(u,v)}=
\begin{cases}
n,&u\ne0,\\
nk,&u=0,\ v=0,\\
k,&u=0,\ v\ne0,\ v\in\bigcup_i H_i,\\
0,&\text{其他}.
\end{cases}
$$

给定 $a\in A$，每个 $b\in A$ 的完成数为 $p_{a+b}$。与 $a$ 同层的 $k$ 个 $b$ 中恰一项取 $nk$，其余取 $k$。异层的 $(n-1)k$ 项都取 $n$。因此

$$
b_a=nk+(k-1)k,\qquad r_a=(n-1)kn,
\qquad E=nk(n-1)kn.
$$

若三差混色，则四元组的层指标是两个不同值各出现两次。每层两点的平面差相等，且属于两条不同直线的交，只能为零。反之任取两个异层点各重复两次即给出这样的四元组。故

$$
M=6\binom n2 k^2,\qquad E/M=n/3.
$$

在均匀加法四元组下，混色概率趋零，但最佳单点预测的错误概率趋于 $1/2$。这不同于[有向图上的反例](directed.md)，后者的向量确为图的定向，但只反驳逐个定向的比较。

## 频率空间

取 $D_s=p_s$ 在蓝差上，$D_s=-p_s$ 在红差上。对特征 $(\alpha,\beta)$，令 $m_\beta$ 为 $\beta$ 在其上平凡的直线数。非平凡 $\beta$ 时 $m_\beta\le1$。采用无归一化 Walsh 变换，得到

$$
X=\widehat p=\widehat f^2
=k^2\left|\sum_{i:\ \beta|_{H_i}=1}\alpha(i)\right|^2,
\qquad \widehat D=2k^2m_\beta-X.
$$

于是 $\beta\ne0$ 时 $|\widehat D|=X$。若 $\beta=0$，则 $X=0$ 或 $n^2 k^2$，均有 $|X-|\widehat D||=2nk^2$。对全特征均匀平均即得

$$
\mathbb E_{\alpha,\beta}(X-|\widehat D|)^2=4n^2k^2=O(M).
$$

因此单点标签预测失败在本例中并不破坏频率平均控制。若能直接估计频率空间的误差，可能绕开单点判别。
