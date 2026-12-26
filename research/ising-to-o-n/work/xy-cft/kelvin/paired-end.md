# 两个未钉盒的实际总变差由一项磁协方差控制

**条件推导，待复核。** [真实小盒预测](../erasure/actual.md)在一端选递增函数。两端各有空缓冲时，可以同时对两端全部真号表取总变差，仍只在磁化上保留一项条件协方差。核心是用[给定全部振幅的偶记录](unwire.md)在读磁场的前后消去两份额外的端内开闭。

## 原格试验

三维最近邻自由 XY，$\beta_\chi$，假设 W 和标准柱曲率界 H。先取有限自由原格图。记 $Y_i=r_i\sigma_i$ 为第一分量，$r_i\ge0$，$\sigma_i=\pm1$。令 $A,B$ 为半径 $s,t$ 的两个格盒，$P,Q$ 分别为四倍盒。假设半径 $us,vt$ 的同心扩大盒均完整且互离，$u,v\ge128$。先给出全振幅 $\mathcal D$，再在两只扩大盒外读实际的同色逐点私有报告 $Z$。给定 $r$ 后每次只按本点号和私有随机数读值，可依已有资料选下一步的位置和通道。记 $\mathcal H=(\mathcal D,Z)$。例如可在中间任意位置给出同色真号、擦除号或高斯报告。

令 $p,q$ 分别为 $P,Q$ 内第一色的全部内部 FK 开闭，记
$$
       U=(p,\sigma_A),\qquad V=(q,\sigma_B),\qquad
       M_P=\sum_{i\in P}Y_i,\qquad M_Q=\sum_{i\in Q}Y_i .
$$
用 $D_{\mathcal H}(U,V)$ 表给定 $\mathcal H$ 后联合律与条件边缘积的总变差质量，再按 $\mathcal H$ 平均。可把一切端表限制在较少的符号上。设 $v_s=s^3 a_s$，$a_s$ 为全格零场单分量二点轴值的平方根，$v_t$ 同理。

有 $A_0,C,c>0,\ \delta>1$，使对每个足够大的 $s,t$ 及
$$
        (\log(2+s))^{A_0}\le n\le s^{1/2}/C,\qquad
        (\log(2+t))^{A_0}\le m\le t^{1/2}/C
$$
有
$$
  \boxed{\begin{aligned}
     D_{\mathcal H}(U,V)
       &\le C n^4m^4\left(
             \frac{E\operatorname{Cov}(M_P,M_Q\mid\mathcal H)}{v_s v_t}
                               +u^{-\delta}+v^{-\delta}\right)\\
       &\quad + C e^{-c\sqrt n}+C e^{-c\sqrt m}.
  \end{aligned}}                                                    \tag{1}
$$
没有要求两端实函数的单调性，也无须最小后验概率界。若两色都有同类报告，在给定全部振幅与报告后两色仍独立，故两端完整自旋表的距离按两色右侧相加即可。给定报告后，关于每个号的似然只是一个正场因子或钉扎，允许场的符号任意。

## 两组二值坐标

设 $X_i,Y_j$ 是一张满足 FKG 格条件的有限符号表上的两组坐标，值为 $\pm1$，两组互不交。则
$$
    \|\mathcal L(X,Y)-\mathcal L(X)\otimes\mathcal L(Y)\|_1
                           \le \sum_{i,j}\operatorname{Cov}(X_i,Y_j).
                                                                    \tag{2}
$$
此处 $Y_j$ 只在本节代表第二组号。按次序读第一组。把给定全部 $X$ 后 $Y$ 的律与原律的差按各前缀作望远镜求和，取总变差质量再平均。
给定 $X_{<i}$ 后，$X_i$ 取正负的概率为 $p_+,p_-$，相应的 $Y$ 律为 $\nu_+,\nu_-$。该步代价为 $2p_+p_-\|\nu_+-\nu_-\|_1$。两律可作坐标有序的耦合，因此
$$
     2p_+p_-\|\nu_+-\nu_-\|_1
       \le 2p_+p_-\sum_j(\nu_+ Y_j-\nu_- Y_j)
       =\sum_j\operatorname{Cov}(X_i,Y_j\mid X_{<i}).
$$
零概率时费用取零。再由 $X_i,Y_j$ 的条件均值都随前缀递增，前缀正关联给右侧的期望至多为无条件相应和。这就证明 (2)。

给定 $\mathcal H,p,q$，将开分量收成号，端内所有原边删去。其余仍为铁磁 Ising 实场图。只留下两端既碰内盒又碰四倍盒内沿的活跃分量号，其余碰内盒的号均为独立公平号。令 $\eta_C$ 为活跃号，$w_C=\sum_{i\in C}r_i$。由[实际穿越体积 (5)](../erasure/actual.md#只保留活跃号)，在概率至少 $1-C e^{-c\sqrt n}-C e^{-c\sqrt m}$ 的记录上，
$$
                 w_C\ge c n^{-4}v_s \ \ (P\text{ 端}),\qquad
                 w_C\ge c m^{-4}v_t \ \ (Q\text{ 端}).
$$
报告和振幅的揭示没有改动实际开闭边缘。由 (2) 和所有单号协方差非负，在这些记录上两端的条件总变差质量至多
$$
                \frac{C n^4m^4}{v_s v_t}
                           \operatorname{Cov}(M_P,M_Q\mid\mathcal H,p,q).
                                                                    \tag{3}
$$

## 两次撤去开闭

在没给 $Z$ 前，按[只给全部振幅的偶记录 (1)](unwire.md#结论)对半径 $2s$ 的内盒及半径 $us$ 以外、半径 $2t$ 的内盒及半径 $vt$ 以外分别使用。第一端只取 $p$，第二端取另一盒全部四倍盒号、其内部开闭和报告可使用的原号。$p$ 是偶记录。$Z$ 可用远处原号和私有种子产生，故由资料处理和条件化，
$$
     D_{\mathcal H}(p;\sigma_Q,q)\le C u^{-2\gamma},\qquad
     D_{\mathcal H}(q;\sigma_P,p)\le C v^{-2\gamma}.                \tag{4}
$$
这里分号只是两组变量的分隔。确实把两侧联合律和给定振幅后的边缘积都通过同一报告核。后者给定 $\mathcal H$ 后仍是原来的 $p$ 律乘对端给定 $\mathcal H$ 的律，二者的 $\mathcal H$ 边缘相同。再换回实际条件边缘中的 $p$ 只多计一次差。两色报告情形先在 (4) 的远端同时纳入两色原号，或给定振幅后直接模拟另一色。

一般若 $D_{\mathcal H}(q;\sigma_P,p)\le\epsilon$，可推出 $D_{\mathcal H,p}(q;\sigma_P)\le2\epsilon$，还是同一换边缘的论证。又按联合律先分出 $(p,q)$，将剩余的两表先换成各自在 $\mathcal H,p,q$ 下的条件边缘积，再依次少给对端开闭，最后把 $p,q$ 换为给定 $\mathcal H$ 的条件边缘积。因此
$$
 D_{\mathcal H}(U,V)\le D_{\mathcal H,p,q}(\sigma_A,\sigma_B)
       +D_{\mathcal H,p}(q;\sigma_A)
       +D_{\mathcal H,q}(p;\sigma_B)
       +D_{\mathcal H}(p,q).
$$
后三项合计至多 $C(u^{-2\gamma}+v^{-2\gamma})$。

还要将 (3) 中的条件协方差改回原表。令 $F=M_P/v_s,\ G=M_Q/v_t$。由自由态的 Wick 界与 W 的二点单位，$F,G$ 有每个固定阶的一致矩。写 $m_{\mathcal J}(F)=E[F\mid\mathcal J]$，全协方差分解给
$$
  E\operatorname{Cov}(F,G\mid\mathcal H,p)
      = E\operatorname{Cov}(F,G\mid\mathcal H)
          - E\big[m_{\mathcal H,p}(F)(G-m_{\mathcal H}(G))\big] .
$$
最后一项若给定 $\mathcal H$ 后按 $p,\sigma_Q$ 的边缘积取则为零。给定 $\mathcal H$ 后 $G$ 只再用 $\sigma_Q$。对真正联合律与该乘积律的差取绝对值，用 (4) 和 Hölder，得到对任意固定 $l>2$ 的上界
$$
                         C_l u^{-2\gamma(1-2/l)}.
$$
具体在总变差测度上对显示的两个因子分别取 $l$ 阶，边缘矩由条件 Jensen 给出。再给 $q$ 时使用对换的等式，用 $D_{\mathcal H,p}(q;\sigma_P)$ 上界，得到 $C_l v^{-2\gamma(1-2/l)}$。选 $l$ 使 $\delta=2\gamma(1-2/l)>1$。结合 (3)、例外上总变差至多二及两次撤去开闭，即得 (1)。

若最后再在 $U$ 与 $V$ 上各加本端私有报告，两端全表在给定新增报告后仍有 (1) 的上界，至多多固定倍数。给定 $\mathcal H$ 后对原表与条件边缘积施加同一对通道。积律在给定两份新报告后仍分解，二者的联合距离及新报告边缘距离都由原误差支付。故按真正新报告平均，实际联合后验到参考乘积的距离至多为原误差的二倍。再把参考两边缘换成真实两边缘即可。这一步保留右侧加末批报告**以前**的协方差。

(1) 中 $n,m$ 的下限含格点尺度的对数，不可在固定物理几何下将它们直接视为常数。即使这一费用常数化，仍需控制未给振幅时的附加通道。
