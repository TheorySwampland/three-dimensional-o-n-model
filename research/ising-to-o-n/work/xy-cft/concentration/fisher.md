# 从严格小于体积的 Fisher 信息到表面积界

**研究推导，待复核。** 以下为平移不变报告的一阶得分引理，不用磁混合、Markov 性或空间分隔的密度。用于[任意正幂的支链预测](surface.md)。关键是对信息本身使用逐级矩形消去，先从无穷处求回体积系数，再把同一项改进用于边界。

## 引理

在三维整数网格的每个有限长方体 $J$ 上有平方可积实得分 $S_J$。设 $I\subset J$ 时，$E[S_J\mid\mathcal F_I]=S_I$，且 $\mathcal I(J)=E S_J^2$ 只依赖三个边长。取[矩形算子 $T_K$](rotation.md#区间求和的乘法)。若有 $a<3,\eta>0$，使对所有大二幂 $K$ 和边长均在 $[2K,4K]$ 的矩形 $J$，
$$
       \mathcal I(J)\le C K^a,\qquad
       \|S_J-(T_K S)_J\|_2\le C K^{1-\eta},                          \tag{1}
$$
则相同形状有 $\mathcal I(J)\le C' K^2$。

事实上，嵌套给
$$
 \begin{aligned}
    D_K(J)&=\mathcal I(J)-(T_K\mathcal I)_J
                 = E[S_J(S_J-(T_K S)_J)],\\
    |D_K(J)|&\le C K^{1-\eta}\sqrt{\mathcal I(J)}.                   \tag{2}
 \end{aligned}
$$
故引理也适用于只给出平移不变的非负数表，直接满足 (2) 及首个上界的情况。若 (1) 在一列有限高度的模型中逐个覆盖越来越大的固定尺寸且常数一致，只须让全部固定尺寸的信息数值沿一条共同子列收敛。极限满足 (2)，无须构造无限高度的报告律。

## 体积密度

写 $b(J)$ 为任意只依赖矩形边长的数表，置
$$
          f_K(b)=\lim_{n\to\infty} n^{-3}(T_K b)_{[1,n]^3}.
$$
若在各边长 $[K,2K]$ 的矩形上有 $|b|\le B$，则极限存在，且对各边长位于 $[n,2n]$、$n\ge2K$ 的 $J$，
$$
 \begin{aligned}
       |f_K(b)|&\le C K^{-3} B,\\
       |(T_K b)_J-|J| f_K(b)|&\le C (n/K)^2 B .                    \tag{3}
 \end{aligned}
$$
确实，一维长 $m\ge2K$ 上，对只依赖长度的输入 $\varphi$，[长度平均公式](../mirror/rectangle.md#一维消去与三维乘积)给
$$
 \frac1K\left[(m-2K+1)\varphi(2K)
             -(m-K)\varphi(K)+2\sum_{l=K+1}^{2K-1}\varphi(l)\right].
$$
这是 $m$ 倍的线性泛函加一个不依赖 $m$ 的线性泛函。前者总变差至多 $2/K$，后者至多常数。三个坐标的系数相乘，取三次项，各余项至多 $C (n/K)^2 B$。此处没有对取负的系数使用单调性。

## 从无穷取回体积项

置 $f_K=f_K(\mathcal I)$，先令 $2<a<3$，必要时增大原指数。由 (3)，$f_K\to0$。又有 $T_{2K}T_K=T_K$，故
$$
        f_{2K}-f_K=f_{2K}(D_K),\qquad
        |f_{2K}-f_K|\le C K^{a/2-2-\eta}.
$$
从无穷处沿二幂求和，
$$
                          |f_K|\le C K^{a/2-2-\eta}.               \tag{4}
$$

取二幂 $M$，令 $J$ 三边在 $[2M,4M]$。从固定的 $K_0$ 开始，
$$
    (T_M\mathcal I)_J=(T_{K_0}\mathcal I)_J+
              \sum_{K_0\le K<M}(T_{2K}D_K)_J ,
$$
只对二幂求和。各项分别扣去体积项，体积系数恰好相加为 $f_M$。再用 (2) 加回 $D_M(J)$，由 (3)、(4) 得
$$
       \mathcal I(J)
       \le C M^{1+a/2-\eta}
          + C M^2\left(1+\sum_{K_0\le K<M} K^{a/2-1-\eta}\right).
$$
若 $a/2-1-\eta>0$，可将 $a$ 更新为 $1+a/2-\eta$；若严格小于零，已得二次幂。等于零时多一个对数，先放宽到 $2+\eta$ 次幂即可。每次只用新上界改进 (2)，原始余得分条件不变。有限步后得到表面积界。
