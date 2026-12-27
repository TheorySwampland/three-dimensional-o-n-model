# 正壁短缝带热步的迹范数和两次进入稀有集

**原格推导，待复核。** 用[完整终场的分账](price.md)、[正壁热对角 (2)–(3)](../mask/pillar.md#在正侧壁下取热对角)与[两缝检验](../twoleg/pillar.md)。考虑固定比例正壁柱。每层横截面矩形，两边与 $n$ 同阶，轴向一格为 $1/n$。记首值一的实际对称转移为 $S$，正单位首向量为 $\omega$，$c=\langle1,\omega\rangle$，$a_j=S^j1/c$。端层只取半权。凡所用热步 $j$，下文若未另指，均假定 $j/n$ 在固定正紧区间内。

在 $m$ 步中间，$m/n$ 也在此类区间，将 $I$ 中若干层上的任意部分侧壁场撤去，每层距两端至少 $rn$，$r>0$ 固定。活动图与边不变。改后的核乘一个正常数，记作 $V$，取 $\langle\omega,V\omega\rangle=1$。令 $\varepsilon=\# I/n$。不要求这批改动关于时间反射对称。

## 结论

有 $C,C'>0$ 一致于 $n,I$ 和各层撤去的剂量，使
$$
 \boxed{\begin{aligned}
       D&=V-e^{-C\varepsilon} S^m\ \ge0
                           &&\text{按逐点核},\\
       0&\le (S^j D S^k)(x,y)
                   \le C'\varepsilon\, a_{\lfloor j/2\rfloor}(x)
                                      a_{\lfloor k/2\rfloor}(y),\\
       \|S^j(V-S^m)S^k\|_1&\le C'\varepsilon .
 \end{aligned}}                                                  \tag{1}
$$
范数为迹范数。按逐点核的正性不蕴含自伴二次型正性。此处不需要无限柱真空测度支配全部有限能带。

将改动前的核记作 $W_1=S^m$。改动后先不归一，记作 $W_0$，仍用原来的首值及层权约定。给两端真角 $x,y$，
$$
                  R(x,y)=W_1(x,y)/W_0(x,y)
$$
是把缺失场全部补回的条件指数矩。最大值在两端均为零角，记 $R_*$。对任一非负场铁磁封帽给出的独立端数据 $b,b'$，有
$$
       R_* e^{-C\varepsilon}\le
         \frac{\langle b,W_1 b'\rangle}{\langle b,W_0 b'\rangle}
                                      \le R_* .                    \tag{2}
$$
场、边、端权等均取非负铁磁增量，所用 $b,b'$ 可以是 $\omega$ 或任意 $a_l$。事实上 (2) 左端是[终图上盖 (1)](price.md#在完整终图上分账)在全正输出上的应用，取 $A$ 为两端全部角。用[齐次方向 (2)](price.md#一条齐次方向)分成固定个局部直筒。封帽取原截面的直柱时，图和费用完全符合该页。对一般铁磁端图，因所问混合角导数已在两端硬钉，端外的部分无影响。无限柱可由有限封帽取极限。

用 $b=b'=\omega$ 的 (2) 归一后，即得 $V\ge e^{-C\varepsilon} S^m$。再取 $b=a_u,b'=a_v$，由 (2) 两次相除，
$$
         0\le\langle a_u,D a_v\rangle
              \le (e^{C\varepsilon}-e^{-C\varepsilon})
                         \langle a_u,S^m a_v\rangle
              \le C'\varepsilon.                                 \tag{3}
$$
最后一步用正壁柱的热估计给出的 $\|a_l\|_2\le C$。

令 $p=\lfloor j/2\rfloor,\ q=\lfloor k/2\rfloor$。由热对角及核 Cauchy，
$$
              S^j(x,z)\le C a_p(x)a_{j-p}(z),\qquad
              S^k(w,y)\le C a_{k-q}(w)a_q(y).
$$
将 (3) 用在夹积中给 (1) 第二行。再按
$$
          S^j D S^k=
             \int D(z,w)\,|S^j(\cdot,z)\rangle
                           \langle S^k(\cdot,w)|\,dz\,dw
$$
作秩一积分，$dz,dw$ 为截面乘积 Haar 概率。两向量的范数分别由 $C a_j(z), C a_k(w)$ 上盖，故迹范数至多 $C\langle a_j,D a_k\rangle$。再加回 $(1-e^{-C\varepsilon})S^{j+m+k}$，用热迹估计得 (1)。

## 两侧各开窗

在无限柱的时间零层读 $0\le f\le1$，记无缝均值 $p(f)=\langle\omega,M_f\omega\rangle$。两边各放一份上述改动，以朝向零层的一端作输出，允许转置。各自距零层固定热隙。写 $\varepsilon_-,\varepsilon_+$ 为两边的相应层数比，改后的均值为 $p_I(f)$。则
$$
  \boxed{\quad
     p_I(f)\le C(\sqrt{p(f)}+\varepsilon_-)
                         (\sqrt{p(f)}+\varepsilon_+).
           \quad}                                                 \tag{4}
$$
确实两侧各自给零层一枚向量 $u=S^j V\omega$。由 (1)，$\|u-\omega\|_2\le C\varepsilon$，且 $u\ge e^{-C\varepsilon}\omega$。因此归一化分母有共同正下界，分子用 $M_{\sqrt f}$ 分两边再 Cauchy 即得 (4)。每侧在距零层有余量且全长有界时，可在任意多层上各改任意一部分，仍只收一次 $\varepsilon$。

回到[带一块有限外图的两条短缝 (1)](../twoleg/pillar.md#几何与结论)。两缝宽 $2h+1$，$h=\lceil\delta n\rceil$。先断开每条缝旁新增的外图到内柱的全部边。得到的正是 (4) 的图，且 $m$ 可取固定比例的长段包住每一份缝，留出余量。恢复两侧接入键时按[分离费用 (2)](../twoleg/pillar.md#分离改动的费用)对时间零真层作增边上盖，常数与 $\delta$ 无关。故对原来保留外图的两缝律有
$$
          \boxed{\qquad
       p_\delta^{(2)}(f)
             \le C(\sqrt{p(f)}+\delta+1/n)^2 .
                       \qquad}                                    \tag{5}
$$
对计算 (5) 时的 $C$，只需固定柱截面和端距的物理上、下界。改用 $p_\delta^{(2)}$ 的标记时应将原页的 $R$ 当作这里的 $n$。不需要在薄缝本身的尺度上分片。

若正壁自由端柱的零层事件满足 $p(f)\to0$ 且 $\liminf q_m(f)>0$，则对每个固定的充分小 $\delta>0$，
$$
              0<\liminf_n p_\delta^{(2)}(f)
                 \le \limsup_n p_\delta^{(2)}(f)\le C\delta^2 .
$$
左式由该页检验对任意子列应用，右式由 (5)。上界给两侧同时激活时的定量损失，仍须控制左侧对 $\delta$ 的依赖。
