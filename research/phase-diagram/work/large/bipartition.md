# 按任意两组窗口控制混合累积量

研究推导，待复核。对[保留一条远腿](cumulant.md)作扩展，两组都可各有多条腿。主要用途是一个磁窗在同一累积量里出现三次时，仍能提取一次局部点与磁窗的二点，而不会被磁窗与自身的二点掩盖。

## 结论

任意有限零场铁磁单位球面图，$N\ge2$。沿用该页记号，窗口 $f_l\ge0$，$h_l=\|f_l\|=\langle |s_{f_l}|^2\rangle^{1/2}$，$g_{ab}=\langle s_a\cdot s_b\rangle$ 允许两窗。将 $2k$ 个窗口的标签任意分成两个非空组 $A,B$，写
$$
             \mathcal M(A,B)=\sum_{i\in A,j\in B}
                   g_{f_i f_j}\prod_{l\ne i,j}h_l .
$$
对每个单位向量 $u_l$ 取 $S_l=u_l\cdot s_{f_l}$。则
$$
   \boxed{\quad
    |\kappa(S_1,\ldots,S_{2k})|\le C_k N^{1-2k}\mathcal M(A,B).
            \quad}                                                   \tag{1}
$$
对 $k$ 个点积，将每一对标签视为一条边。只要以下条件之一成立，
* $A,B$ 各自有奇数个标签；
* 每条边都在组内，且两组非空，

就有
$$
    \boxed{\quad
      |\kappa(C_{f_1 f_2},\ldots,C_{f_{2k-1} f_{2k}})|
                     \le C_k N^{1-k}\mathcal M(A,B).
            \quad}                                                   \tag{2}
$$
这里按列出的位置配对，其余情况重排即可。实有符号权可在右侧取绝对值权。

## 两个正半定方向

取两张实锥方向表 $u,v$，时间分量分别为 $a,b$，每点时间分量不小于空间分量的模。用[实锥方向的极点](cumulant.md#实锥方向的极点)中的 $Z$。对任意 $r,s\ge1$，$r+s=2k$，有
$$
  |[x^r y^s]\log Z(xu+yv)|
           \le 2^{2k}\frac{2g_{ab}}N
                 \left(\frac{C\|a\|}N\right)^{r-1}
                 \left(\frac{C\|b\|}N\right)^{s-1}.                 \tag{3}
$$
先取两方向均在开锥。在[稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md)中保留第三个齐次化变量 $z$，用[三元 Lax 定理](https://arxiv.org/abs/math/0304104)写成
$$
                  P(x,y,z)=c_P\det(xU+yV+zD),
           \qquad U,V\succeq0,\qquad U+V=I .
$$
确实以 $u+v$ 为双曲方向归一化，$u,v$ 在同一双曲锥内，沿正组合矩阵不能越过奇异点。这里无须一个方向表是纯时间的。常数项非零，故 $D$ 可逆。令 $B_U=U^{1/2}, B_V=V^{1/2}$，写
$$
                    T_{ij}=B_i D^{-1} B_j
                         \qquad(i,j=U,V).
$$
按[锥方向无根圆盘 (3)](cumulant.md#实锥方向的极点)，对充分靠后的逼近
$$
  \|T_{UU}\|_{\rm op}\le C\|a\|/N,\qquad
  \|T_{VV}\|_{\rm op}\le C\|b\|/N .
$$
同样有 $\|T_{UV}\|_{\rm op}\le C\sqrt{\|a\|\|b\|}/N$。为此对方向 $u/\|a\|+v/\|b\|$ 用同一估计，其非零特征值等价地由下式读出，
$$
         \begin{pmatrix}
           T_{UU}/\|a\| & T_{UV}/\sqrt{\|a\|\|b\|}\\
           T_{VU}/\sqrt{\|a\|\|b\|} & T_{VV}/\|b\|
         \end{pmatrix}.
$$
只须使用矩阵乘积换序的非零谱恒等式。另一方面，
$$
       \|T_{UV}\|_2^2=-[xy]\log P(x,y,1)
           \longrightarrow \frac1N\sum_{i,j}g_{ij}
                          (a_i b_j-u'_i\cdot v'_j)
                    \le\frac{2g_{ab}}N ,
$$
下标 $2$ 表示 Hilbert–Schmidt 范数，撇号表示空间部分。

将 $\log\det$ 在常数项展开，每个 $x^r y^s$ 项都是循环字对应的 $T$ 乘积的迹，另有系数模 $1/(2k)$。循环字必有至少一处 $UV$ 和一处 $VU$，这两处用 Hilbert–Schmidt 范数，其余用算子范数。各位置共给 $U,V$ 的窗口范数各 $r-1,s-1$ 次方。对所有循环字求和，传极限给 (3)。闭锥由连续性。

按组分别把每条腿除以自身窗口范数，作容斥极化。两组非负窗口的总范数各至多 $2k$，$g_{ab}$ 只含跨组和。还原范数并将实际单腿写成至多三份锥读数的线性组合，即得 (1)。含零窗口时直接成立。

## 收缩

对点积用[连通分划计数](cumulant.md#收缩成点积)。各单腿块均为偶数大小。若两组各有奇数个标签，至少一个块跨组。若每条边在组内，所有块均不跨组则整张图不连通。故两种情形都能挑一个跨组块用 (1)，其它块只用各腿范数的乘积。颜色求和及 $N$ 的幂次与前文相同，得到 (2)。

有限图上一个直接例子是传递图的全盒平均 $m=n^{-1}\sum_i s_i$。写 $v=\mathbb E|m|^2$，则 $\mathbb E(m\cdot s_i)=v$。取三枚 $m$ 为一组，三枚单点为另一组，有
$$
 N^2|\kappa(|m|^2,m\cdot s_i,s_j\cdot s_l)|\le C v^2 .
$$
直接只留窗口范数会给 $C v^{3/2}$。这里 $i,j,l$ 任意，包括相邻。
