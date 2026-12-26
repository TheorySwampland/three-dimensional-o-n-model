# 只用两种单位点表检验磁平台

**研究推导，待复核。** 取[共线多点公式](collinear.md#结论)的一份真实 GG 连续律。每个标号都是 $+1$ 或 $-1$，相同轴上逐次间距为 $R$。采用同一份逐点乘子。给 $k\ge1$，记
$$
 \begin{aligned}
    F_k(R)&=[\,\underbrace{+\cdots+}_{k}\,
                       \underbrace{-\cdots-}_{k}\,],\\
    U_k(R)&=[\,\underbrace{+-\cdots+-}_{k\ {\rm 对}}\,].
 \end{aligned}
$$
方括号表示点表配对，保留所有库仑交叉项。记
$$
    L_k=\lim_{D\to\infty}-\frac2{3D}\int_1^2\log F_k(Du)\,du,
       \qquad
    Z_k=\lim_{D\to\infty}-\frac2{3D}\int_1^2\log U_k(Du)\,du .
$$
两表的比值不读任何单点乘子。每种比较先固定 $k$ 取连续和长距离极限，此后才送 $k\to\infty$。

## 结论

有
$$
  \boxed{\begin{aligned}
     Z_k&=k m_1,\qquad L_k=2\sum_{j=1}^{k-1}m_j+m_k,\\
     \max\{Z_k,k m_k\}&\le L_k\le k Z_k,\\
     h_*&=\lim_{k\to\infty} L_k/k^2
                           =\inf_{k\ge1} L_k/k^2 .
  \end{aligned}}                                                     \tag{1}
$$
第一行来自每段的累积荷。由[次可加性](../mass/addition.md#结论)，$m_j+m_{j+1}\ge m_1$，$m_j+m_{k-j}\ge m_k$，$m_j\le j m_1$。分别对 $j=0,\ldots,k-1$ 求和或用最后一项逐个上控，得第二行。由[平台宽度](../current/width.md#结论)，$m_k/k\to h_*$，按权重 $2j$ 的 Cesàro 平均得到极限。因 $L_k/k^2\ge m_k/k\ge h_*$，下确界也取此值。

每个固定 $k\ge2$ 的下列取等有不同含义。

* $L_k=Z_k$ 当且仅当 $m_2=0$。确实须有 $m_1+m_2=m_1$，反向由零质量子群及平移得 $m_{2j}=0,m_{2j+1}=m_1$。
* $L_k=k m_k$ 当且仅当每个分解 $k=j+(k-j)$ 都有 $m_j+m_{k-j}=m_k$。
* $L_k=k Z_k$ 当且仅当 $j=1,\ldots,k$ 都有 $m_j=j m_1$。

可令 $L_0=0$，则 $L_{k+1}-L_k=m_{k+1}+m_k$，可以从这一份序列恢复全部 $m_k$。数值上也可只将 $F_k$ 的正负两块之间的**单个**间隔改为 $2R$。按相同方式读其代价并减 $L_k$，所得恰为 $m_k$，不用递推。组内各点同时送远，故没有同点高荷的余因子。

## 单位级与面积级

当 $m_1>0$ 时，正平台成立的一个充要条件为存在 $c>0$ 使
$$
                              L_k\ge c k Z_k
$$
对全部充分大 $k$ 成立。最佳的下极限常数为 $h_*/m_1$。若反而 $h_*=0$，(1) 仍给 $k m_1\le L_k=o(k^2)$。有 $L_k=O(k)$ 当且仅当所有 $m_j$ 一致有界。后一种增长本身不说明有某个非零荷的质量为零。

还可用所有平衡排列的等权平均 $\bar L_k$。每个排列仍使用上面同一个对数平均。则
$$
           \boxed{\qquad
               \lim_k \frac{\bar L_k}{k^{3/2}}
                              =\frac{\sqrt\pi}{2} h_* .
                 \qquad}                                           \tag{2}
$$
在一个混合排列中，令 $X_i$ 为前 $i$ 个标号的和。按[多点读法](collinear.md#结论)，$\bar L_k=\sum_{i<2k}\mathbb E\,m_{X_i}$。对任意 $\eta>0$，
$0\le m_j-h_*|j|\le C_\eta+\eta|j|$。又
$$
     \mathbb E X_i^2=\frac{i(2k-i)}{2k-1},\qquad
     \Pr(X_i=x)=
         \frac{\binom{i}{(i+x)/2}\binom{2k-i}{(2k-i-x)/2}}
                      {\binom{2k}{k}}
$$
取允许的奇偶性。对 $i/(2k)\to v\in(0,1)$，由 Stirling 公式在 $|x|\le C\sqrt k$ 上代入，$X_i/\sqrt{2k}$ 的质量等于网距 $2/\sqrt{2k}$ 乘方差 $v(1-v)$ 的正态密度加一致 $o(k^{-1/2})$。二阶矩控制截断外的绝对一阶矩。因此
$$
  k^{-3/2}\sum_{i<2k}\mathbb E|X_i|
        \to \frac4{\sqrt\pi}\int_0^1 \sqrt{v(1-v)}\,dv
        =\frac{\sqrt\pi}2 .
$$
这里可对阶梯函数用支配收敛。令 $\eta\downarrow0$ 得 (2)。每张表仍有单独下界 $k m_1$，因为每一对连续段的累计荷只差一，可把 $X_0=0$ 前置配对。

## 热读数

将 $L_k,Z_k,\bar L_k$ 换成它们在 $s-$ 与有序开半轴上某一 $v-$ 的差，数值不变，按[全部荷的平台](../match/phase.md#点荷的有序判据)。每一份差都可以读为对应表在 $[s,v]$ 的带荷热场与真空的**总剂量**，先按[有限域耗尽](border.md#同一份稀疏阵列的两次极限)，再在上述尺度区间对数平均。于是
$$
       \lim_{k\to\infty}\frac{\bar L_k}{k^{3/2}}
                 =\frac{\sqrt\pi}2
                   \lim_{B\downarrow0}
                        \frac1B\int_s^\infty \theta_t(B)\,dt .
$$
若 $s>t_{\rm C}$，右端为零，而在假定 $m_1(s-)>0$ 时每张长链仍有上述单位级下界。现有推导没有将 $Z_k$ 的严格正性放大为 $k Z_k$ 阶的 $L_k$，也未从 (2) 的零值排除单位率严格正。
