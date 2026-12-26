# 在内外分离时把整格的正场压强传给自由盒

**条件推导，待复核。** 三维临界自由 XY，$\beta_\chi$。假设[标准柱曲率有界](../../os/vector/twist.md)。令
$$
       A=Q_s,\qquad B=\partial Q_{8s},\qquad D=Q_{10s}.
$$
$w\ge0$ 为支于 $Q_{6s}\setminus Q_{2s}$ 的任意纵场，允许强度随 $s$ 变化。$p$ 是全格自由态，$q$ 是 $D$ 的自由态，$p_w,q_w$ 表纵场改权。在任一图 $G$ 上记
$$
 F_G(A,B\mid w)=
         \log\frac{\Pr_{G,w}(A+,B+)}
                        {\Pr_{G,w}(A+)\Pr_{G,w}(B+)},
$$
仍按固定为第一轴正向的 Haar 密度。任意一列 $s\to\infty$ 上有
$$
        \boxed{\qquad
           F_p(A,B\mid w)\to0
                      \quad\Longleftrightarrow\quad
           F_q(A,B\mid w)\to0 .
               \qquad}                                             \tag{1}
$$
不假定 $w$ 的剂量有界。因而在柱曲率假设下，[整格正场检验 (1)](../wall.md)足以得到[硬端替换 (2)](replace.md#结论)，宏观盒命中估计也照旧。这里不把正场检验换成有内洞的命题。

## 对任意内场有同一增权比较

只读 $B$。$p,q$ 在此层的边缘互相一致绝对连续，其中 $p\le C q$，见[自由盒反向一致可积性 (1)](../smoothing/box.md#定理)。记 $W=\sum w_x X_x$，则
$$
                      L(\omega)=E(e^W\mid z_B=\omega)
$$
在两图相同，且
$$
            E_q e^W\le E_p e^W
                   \le L(+)\le C_0 E_q e^W .                       \tag{2}
$$
首步用 Ginibre 补边，第二步用[任意角与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。最后一步由[混合压强与标准柱](../../os/vector/twist.md#把三维环带压到一个标准柱体)对相互有固定比例空隙的两组非负源比较，内场按固定比例分片，外层可全钉。常数与 $w$ 无关。

写 $l=L/E_q e^W$，$0\le l\le C_0$，于是 $dq_w=l\,dq$，$dp_w=l\,dp/E_p l$，后一个常数 $1\le E_p l\le C_0$。若 $0\le f_s\le1$，且 $E_{p_w} f_s\to0$，则 $E_p(l f_s)\to0$，由自由盒反向一致绝对连续即得 $E_{q_w}f_s=E_q(l f_s)\to0$。反方向用 $p_w\le Cq_w$。所以任意强正场后的两个边缘仍互相一致绝对连续。

## 压强是一个有界读数的缺损

两图有相同的条件密度 $J(\omega)=\Pr_w(A+\mid z_B=\omega)$。由全正比较 $0\le J/J(+)\le1$。对 $G=p,q$，有
$$
             1-e^{-F_G(A,B\mid w)}
                    = E_{G,w}[1-J/J(+)] .
$$
以右侧读数应用上节即得 (1)。同理，给定任意 $\epsilon>0$，存在 $\eta>0$ 及 $s_0$，使对 $s\ge s_0$ 和任意 $w$，只要 $F_p\le\eta$ 就有 $F_q\le\epsilon$，由反例列立即看出。

## 保留任意外部图的硬端替换

按[换一次的证明](replace.md#环内换一次)，式 (1) 中的自由盒 $q$ 外再加任意非负边和非负场，只要改变只经 $B$ 的外侧，不越过 $B$，则 $F$ 不会增加。因此一次换端只要求当前完整空间为 $Q_{10s}$，外部图及外源任意，外源须在完整空间以外。对固定最大腿数选所需门槛 $\epsilon$ 和对应 $\eta$，按整格检验取固定 $T$ 下的可行 $w$ 即得。其余[缩盒论证](replace.md#可缩小的待处理盒)原样适用，可以预留 $Q_{16s}$。
