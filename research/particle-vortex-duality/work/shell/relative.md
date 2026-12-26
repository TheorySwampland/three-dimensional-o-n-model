# 通量误差相对于磁词自身的比较

**有限图推导，待复核。** 沿用[指定整数通量](sector.md)的 $T,Q,C_Q(\sigma)$，允许任意重复顶点及两种符号，总荷由端点 $U$ 补齐。这里保留词长 $n$。记 $B(\varphi)$ 为两端角取 $0,\varphi$ 时的 $\prod z_{i_a}^{\sigma_a}$ 矩。写 $B=B(0)$，$B_*=C_0(\sigma)$，即 $B_*$ 由两个自由端点算出。

## 词长和通量的共同范围

固定 $0<\delta<2$，存在绝对常数 $c>0$ 和仅依赖 $\delta$ 的 $C_\delta$。若
$$
     n\ge1,\qquad n^2\log(2+T)\le cT,\qquad
          1\le |Q|\le(2-\delta)T,\qquad n|Q|\le T ,
$$
则
$$
 \boxed{\begin{aligned}
    0\le B-B_* &\le C n^2 B/(1+T),\\
    0\le \tfrac12[C_Q(\sigma)+C_{-Q}(\sigma)]-B_*
                        &\le C_\delta (nQ/T)^2 B_* ,\\
    |C_Q(\sigma)-B_*| &\le C_\delta n|Q| B_*/T .
 \end{aligned}}                                                     \tag{1}
$$
实际常数可使第一行右侧不超过 $B/2$。若 $B=0$，全部读数为零。对任意固定词长，$T$ 充分大时，前一篇的整个通量范围都适用，撤去 $n|Q|\le T$ 后常数还依赖 $n$。

## 按取向选择插入路

用[指定方向的配偶展开 (8)](sector.md#保留全部外腿的方向)，取正测度 $d\lambda=w\,d\nu_I$，$l$ 为接到 $V$ 的符号和，$|l|\le n$，$a$ 表插入路之后的振幅。记
$$
     d=T-T_a,\qquad D_a=r^a_0/r_0 .
$$
由[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$d\ge0,D_a\ge1$。按相同展开，
$$
     B(\varphi)=\int e^{\mathrm i l\varphi}
           \frac{H_a(\cos\varphi)}{H(\cos\varphi)}\,d\lambda ,
     \qquad B=\int d\lambda.                                        \tag{2}
$$
在实角模型上添加余弦插入，其相位可任取，故 $\operatorname{Re} B(\varphi)\le B$，也有 $B_*\le B$。在零角求实部二阶导数即得
$$
                       \int d\,d\lambda\le\int l^2\,d\lambda\le n^2 B.
                                                                        \tag{3}
$$
注意这里将实际插入方向及其全部相容配对保留了下来。下文 $d$ 用作数值时始终是曲率差。

选 $\varphi=1/(2n)$。对所有路有 $\cos(l\varphi)\ge1/2$。在 $T_a\le T/4$ 上，[角乘积的同一估计](sector.md#接场腿权下的大幅降损)给
$$
           H_a(\cos\varphi)/H(\cos\varphi)\ge e^{c_1 T/n^2}.
$$
故 $\lambda\{T_a\le T/4\}\le2B e^{-c_1T/n^2}$。在该坏集上 $D_a\le C\sqrt{1+T}$，好集上 $D_a\le C$。令 (1) 条件中的 $c$ 足够小，得到
$$
      \int \frac{D_a}{(1+T_a)^j}\,d\lambda
                    \le C B/(1+T)^j\qquad(j=0,1,2).                \tag{4}
$$

## 去掉不相容配偶的代价

由 $B_*=\int D_a R_l^a\,d\lambda$ 和 $1-R_l^a\le 2l^2/(T_a+2)$，
$$
      \int (D_a-1)\,d\lambda+(B-B_*)
            =\int D_a(1-R_l^a)\,d\lambda
            \le C n^2 B/(1+T).                                     \tag{5}
$$
两项都非负，得 (1) 第一行。另两行重复[指定通量的方向比较](sector.md#保留全部外腿的方向)，这里说明词长常数。$R^a_j\le R_j$ 对每个整数成立。由对数凹的上切线，
$$
 \begin{aligned}
    R_{Q+l}/R_Q-1&\le C_\delta n |Q|/T,\\
    (R_{Q+l}+R_{Q-l})/(2R_Q)-1&\le C_\delta(nQ/T)^2.
 \end{aligned}
$$
用到 $|l|\log(r_{|Q|-1}/r_{|Q|})\le C_\delta n |Q|/T\le C_\delta$。第二式给对称部分的上界再加 (5) 的 $Cn^2 B/(1+T)$，当 $Q^2\ge T$ 时足够。若 $Q^2<T$，用余图真实角协方差和 (4) 的 $j=2$，得所需上界。第一式给方向上界时所需的 $n^2/T$ 不总能吸收，故如下保留非对称部分。

当 $Q^2\ge T$ 时有 $n\le|Q|$，(5) 可吸收，下界用反向及对称差非负。若 $Q^2<T$，由 $R_Q\ge c_\delta$ 和真实角积分，
$$
 \begin{aligned}
 \left|\frac{R^a_{Q+l}-R^a_{Q-l}}{2R_Q}\right|
   &=\frac{|\mathbb E_a[\sin(Q\varphi)\sin(l\varphi)]|}{R_Q}\\
   &\le C_\delta |Ql|/(1+T_a).
 \end{aligned}
$$
这里 $\mathbb E_a$ 的角密度相对均匀角为 $H_a/r^a_0$。积分后用 (4)，再加对称部分即得最后一行。以上论证没有逐点比较两个非对称荷矩的符号。

特别地，若 $T\to\infty$，$n=o(\sqrt{T/\log T})$，$1\le|Q|=o(T/n)$，那么在该图的**所有**长度不超过 $n$ 的普通磁词上，定通量读数同时为零通量读数的 $1+o(1)$ 倍。只对按基底磁词非负展开的测试可以直接相加取相对误差。角流涉及相减，不能据此令它的相对误差也趋零。
