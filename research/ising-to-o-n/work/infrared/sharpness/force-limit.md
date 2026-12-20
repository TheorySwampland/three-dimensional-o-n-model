# 两端条件方差判据的三边障碍

[并联估计 (2)](parallel-edge.md#条件分布的一个充分条件)使用点态比较
$$
                  -V'(x)H(x)\ge d\,|A'(x)P+B'(x)Q|^2,             \tag{1}
$$
其中 $x=P\cdot Q$，$H$ 为两端角权的对数导数，$d=N-1$。以下给出 $N\ge3$ 的三边反例。它只否定充分条件，并未否定[单环上的有符号比较](loop-edge.md)。

取路径 $p,i,j,q$，边强顺次为 $L,s,L$，$s>0$ 固定。钉住 $p,q$ 为 $P,Q$，测试为 $L(\sigma_i+\sigma_j)$。条件均值写成 $A_L P+B_L Q$，条件迹方差为 $V_L$。强边归一化以后，内部未加 $L$ 场的对数角权为 $F(P,Q)=s x$，故 $H_L\to s$。由[强短边读数 (2)](angular-laplacian.md#强短边读出的算子)的梯度展开，
$$
 \begin{aligned}
 A_LP+B_L Q
    &=L\gamma_L(P+Q)+(\nabla_P+\nabla_Q)F+o(1)\\
    &=[L\gamma_L+s(1-x)](P+Q)+o(1),\\
 V_L&=2L^2(1-\gamma_L^2)+
      (\Delta_P+\Delta_Q+2\nabla_P\cdot\nabla_Q)F+o(1)\\
    &=2L^2(1-\gamma_L^2)+2s(1-x)(d-1-x)+o(1).
 \end{aligned}
$$
这里 $\gamma_L$ 是单点强场均值。极限包含所需端角导数。对固定 $-1<x<1$，$P,Q$ 线性独立，系数和其一阶导数的收敛只须作普通线性求解。于是
$$
        \lim_{x\uparrow1}\lim_{L\to\infty}
         \frac{-V_L'(x)H_L(x)}
              {|A_L'(x)P+B_L'(x)Q|^2}
                =\frac{d-2}2 .
$$
这小于 $d$。取充分靠近一的固定 $x<1$，再取足够大的有限 $L$ 即违反 (1)。特别在三分量情形，即使允许把 (1) 的系数换成任意固定正数，也不能推广至所有三边路径。
