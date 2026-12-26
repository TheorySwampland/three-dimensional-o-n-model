# 在大实源处校准 Laguerre 阶数

**研究推导，待复核。** 沿用[独立负源的增压](laguerre.md)的有限图和所有记号，允许任意固定平衡角表。单对的四点误差小于所用阶数的倒数时，非对角行和只需小于一个**与阶数无关**的常数。

## 上界

设 $m$ 对局部窗满足 $H_{ii}=1$。另有 $q$ 对辅助窗，不作对角要求。令 $E$ 为原表非对角二点与至少有一枚辅助标签的全部二点之和。记
$$
       D_i=1-\tfrac12\nu(X_i^2 Y_i^2)\ge0,
       \qquad n=p m+q,\quad p\in\mathbb N,\quad p\ge1.
$$
那么每个 $r\ge1$ 都有
$$
   \boxed{\qquad
   \left|\nu\left[\prod_{i=1}^m L_p(X_iY_i)
                          \prod_{j=1}^q X'_jY'_j\right]\right|
       \le (p!)^m(16/r)^n
             \exp\left(C r E+C r^2\sum_i D_i\right).
   \qquad}                                                         \tag{1}
$$
特别对任意 $B>0$，存在 $c_B>0$，使
$$
        E\le c_B m,\qquad \sum_iD_i\le c_B m/p
$$
时，右侧可以取到 $\exp(-Bpm)$。只须取 $r=C_B p$，先取 $C_B$ 充分大，再取 $c_B$ 充分小。

确实，仍取 $0\le a_i,b_j\le1$，包括辅助窗。记 $T=\sum a_i b_j H_{ij}$，$T_0=\sum_{i\le m} a_i b_i$ 只取局部对。由[增压下界 (1)](laguerre.md#增压的下界)直接在 $(r a,b)$ 处使用，再按单对实根展开，有
$$
      rT-\log Z(r a,b)
          \le \tfrac32 r E+
          \sum_{i\le m}\big[r a_i b_i-\log Z_i(r a_i b_i)\big]
          \le \tfrac32 r E+\tfrac12 r^2\sum_i D_i .
$$
辅助窗可先由非负系数舍去。与[原来的实根计费](laguerre.md#以大根和小根分别计费)相同，对 $|z|=1$，逐个逆根取
$$
    \log|1+zr\lambda|-\operatorname{Re}(z)r\lambda
                       \le C[r\lambda-\log(1+r\lambda)] .
$$
因此 $e^{-zrT_0} Z(zr a,b)$ 的模有 (1) 所示的指数上界。对 $t=zr$ 取 $n$ 次系数，再在 $a,b$ 上取总次数 $2n$ 的指定最高系数，至多再付 $16^n$。按引文恢复 $(p!)^m$ 即证。

[经验窗的证明](sample.md#重复下标)实际给 $\mathbb E D_i\le C/K$，$K$ 是每格内的抽样次数。于是 $p$ 取充分小固定倍的 $K$ 即可，不要求 $E/m$ 随 $K$ 下降。
