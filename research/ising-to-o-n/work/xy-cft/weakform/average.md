# 由平均收缩得到确定的极限平移

**算子引理，研究推导待复核。** 设 $W_s$ 为 Hilbert 空间 $\mathcal H$ 上强连续等距半群，$s\ge0$。$H$ 为非负自伴算子。$\mu$ 是 $[0,T]$ 上的一个概率，$T>0$，支撑为整个区间。只设[平均收缩](focus.md#一个有限比值的检验)
$$
       \int H[W_s v]\,d\mu(s)\le H[v]
                           \qquad (v\in\operatorname{Dom}\sqrt H).
                                                                    \tag{1}
$$
形式域外的能量记为无穷。不要求任一固定正时间的能量收缩。

## 结论

用[归纳极限](onto.md#归纳极限中的固定元)的连续参数版本，写
$$
       i_t:\mathcal H\to\widetilde{\mathcal H},\qquad
       i_t=i_{t+s}W_s,\quad D_s i_t=i_{t+s}\qquad(s,t\ge0).
$$
$D_s$ 延拓为全实轴强连续酉群。记 $R=(1+H)^{-1},\ R_t=i_t R i_t^*$，后者在第 $t$ 层正交补上取零。令 $S_n$ 为 $n$ 个独立 $\mu$ 步长之和。存在一个确定的非负自伴算子 $\widetilde H$，与 $D_s$ 强交换，使对每个固定 $x\in\widetilde{\mathcal H}$ 及实参数 $a$，
$$
 \boxed{\begin{aligned}
      \mathbb E\|(R_{S_n}-(1+\widetilde H)^{-1})x\|^2&\longrightarrow0,\\
      \mathbb E\|(i_{S_n}e^{iaH}i_{S_n}^*-e^{ia\widetilde H})x\|^2
                                                     &\longrightarrow0 .
 \end{aligned}}                                                     \tag{2}
$$
两式可将 $S_n$ 换成 $S_n+u$，在每个固定有界正时间区间的 $u$ 上一致。若原有酉群与 $H$ 及 $W_s$ 都交换，其逐层延拓也与 $\widetilde H$ 交换。$W_s$ 的共同固定向量空间约化 $H$，在其上每层的 $H$ 与 $\widetilde H$ 作用相同。

## 预解式的变分余项

对 $z\in\mathcal H$，$y\in\operatorname{Dom}\sqrt H$，有
$$
   \langle z,Rz\rangle-
          \big(2\Re\langle z,y\rangle-\|y\|^2-H[y]\big)
                     =\|y-Rz\|^2+H[y-Rz].
$$
用 $z=W_s v,\ y=W_s Rv$，在 $s$ 上平均并用 (1)，得
$$
 \boxed{\quad
    \int\|(R W_s-W_s R)v\|^2\,d\mu(s)
       \le\int\langle W_s v,R W_s v\rangle\,d\mu(s)
                                       -\langle v,R v\rangle .
       \quad}                                                       \tag{3}
$$
对固定向量 $v$，右侧为零，故 $Rv$ 也固定，由强连续及支撑条件。这就给 $H$ 的约化性。迭代 (1) 并用非负性，(3) 对任意卷积幂 $\mu^{*n}$ 也成立。

各层的并稠密，$D_s$ 在其上按定义为满等距。强连续性用
$\|i_{t+s}v-i_t v\|=\|v-W_s v\|$。记 $P_t=i_t i_t^*$。对任意 $x$，因 $P_t\to1$ 强收敛，$\|(1-P_{S_n})x\|$ 在均方趋零；这里 $S_n\to\infty$ 几乎必然，因为每一步大于某个正常数的概率严格为正。

## 在同一条随机路径上比较两次读数

设 $m<n$，在 $S_m=t$ 给定下对增量 $s=S_n-S_m$ 用 (3)，取 $v=i_t^*x$。在第 $t+s$ 层上，
$$
       (R_{t+s}-R_t)P_t x
                       =i_{t+s}(R W_s-W_s R)v .
$$
故
$$
 \mathbb E\|(R_{S_n}-R_{S_m})x\|^2
   \le \mathbb E\langle x,(R_{S_n}-R_{S_m})x\rangle
                +C\|x\|\,\mathbb E\|(1-P_{S_m})x\| .                \tag{4}
$$
最后一项只用两份收缩，先在 $P_t x$ 上计算，再换回 $x$。设 $a_n=\mathbb E\langle x,R_{S_n}x\rangle$，则 (4) 给 $a_n\ge a_m-o_m(1)$，余项对全部 $n>m$ 一致。因此有界序列 $a_n$ 收敛。再用一次 (4)，得 $R_{S_n}x$ 在向量值 $L^2$ 中 Cauchy。

所得极限其实为常向量。对任意有限个步长作置换，从某个 $n$ 起 $S_n$ 完全不变，所以极限也不变。可将极限在均方上用只看前 $k$ 个步长的函数逼近，把这 $k$ 个步长换到随后互不相交的 $k$ 个位置上，得到独立同分布的第二个逼近，误差相同。两个逼近间的均方距离等于各自方差的两倍，故极限方差为零。记该常向量为 $\widetilde R x$。由线性、有界性和正性，得到一个确定的正收缩 $\widetilde R$。

## 群不变性和零核

由 $R_{t+u}=D_u R_t D_u^*$，多走一个独立步长与原来有同一极限，得
$$
                  \int\|(D_u\widetilde R D_u^*-\widetilde R)x\|^2
                                                d\mu(u)=0 .
$$
这里对每个固定 $u$ 先在 $D_u^* x$ 上用均方收敛，再用有界收敛。由强连续性及 $\mu$ 的支撑，$\widetilde R$ 与全部 $D_u$ 交换。对紧段上 $D_u^*x$ 的紧性用有限覆盖，即得 (2) 第一行所说的一致性。

不能只由每层压缩的零核推断全空间零核。取 $x=i_0 v,\ v\in\operatorname{Dom}\sqrt H$，每个 $n$ 有
$$
      \mathbb E\|\mathbf1_{[0,\epsilon]}(R_{S_n})x\|^2
          \le\epsilon\big(\|v\|^2+\mathbb E H[W_{S_n}v]\big)
          \le\epsilon\big(\|v\|^2+H[v]\big).
$$
确实 $x=i_{S_n}W_{S_n}v$。连续函数演算保留均方强收敛，先在多项式上逐项相减即可。所以用连续截止再令 $\epsilon\to0$，$\ker\widetilde R$ 的投影消去第零层。由 $D_u$ 不变性消去每一层，故 $\widetilde R$ 零核，令 $\widetilde H=\widetilde R^{-1}-1$。在零附近作连续截止后用 $e^{ia(1/r-1)}$ 的函数演算，再以极限零核撤去截止，得到 (2) 第二行。任一固定酉的交换关系也由均方强极限得到。

最后，若 $v$ 为共同固定向量，(3) 已得 $Rv$ 也是如此，所以 $R_s i_0v=i_s Rv=i_0 Rv$ 对全部 $s$ 成立。于是 $i_0$ 在该共同固定空间上交织 $H,\widetilde H$，每一层的嵌入在其上都相同。
