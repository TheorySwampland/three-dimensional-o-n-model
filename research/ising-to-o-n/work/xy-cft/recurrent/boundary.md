# 四点的正测度分解在跨组接触处只留下两项

**研究推导，待复核。** 沿用[两种重叠](cross.md)的三维自由 XY、$\beta_\chi$、普通过去 $X_s/X_R\lesssim (s/R)^{3-\rho}$、$1<\rho<3/2$ 及 $D_R\to0$。重叠的一阶前件见[稀疏窗](../virial/thin.md)。本页和[薄球壳](star.md)、[两座小球](chain.md)在同一极限测度上运算。

## 分解及尺度

固定有界开盒 $K$。对支于 $K$ 内的测试 $f_i$，记 $H_i=G f_i$ 和
$$
                M_{ij}=f_i H_j+f_j H_i .
$$
由[同组接触的正测度分解 (1)](../virial/subtract.md#结论)，有较大紧盒 $L$ 上的有限非负测度 $\mu,\nu$ 及全空间的局部有限非负测度 $D$，
$$
 \begin{aligned}
    \mathcal A(f_1,f_2;f_3,f_4)
       ={}&\int \prod_i H_i(v_i)\,d\mu(\mathbf v)\\
        &+\int [M_{12}(a)H_3(b)H_4(c)+M_{34}(a)H_1(b)H_2(c)]
                                                   \,d\nu(a,b,c)\\
        &+\int M_{12}(a)M_{34}(b)\,dD(a,b).
 \end{aligned}                                                       \tag{1}
$$
这里 $\nu$ 的后两槽及 $D$ 均已对称化。将所引公式的 $1/2,1/4$ 吸收进 $\nu,D$。$D$ 共同平移不变，可写成 $da\,\sigma(d(b-a))$，$\sigma$ 是偶测度。由 (1) 在连续窗上的恒等式即知是 $K^4$ 上的测度恒等式，故也可用有界可测窗。以下的球和立方窗亦可由光滑逼近并在平移中心上平均。

采用欧氏球 $B_s$，记
$$
  a_s=|B_s|^{-1}\int_{B_s} G,\qquad
    P_s=\left(|B_s|^{-1}\int_{B_{10s}}G^2\right)^{1/2}.
$$
由[协方差的正质量谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)，$G(x)>0$ 在 $x\ne0$ 径向，$rG(r)$ 不增，$G$ 对数凸。这里只用三维正质量混合 $G(r)=\int e^{-mr}\,d\omega(m)/r$，不要求该页用于特殊尺度的 Wick 反设或谱端点结论。当前历史给 $G(r)\lesssim r^{-\rho}$ 于 $0<r\le1$，没有接触项。取 $\rho<p<3/2$，取[小胞](cross.md#两个重叠可单独读取)的正规序列 $h\downarrow0$，即
$$
          a_t\lesssim (h/t)^p a_h\qquad(0<t\le h).
$$
由此
$$
 \begin{gathered}
       P_t\lesssim(h/t)^p a_h\quad(0<t\le h),\qquad
       G(c h)\asymp_c a_h\asymp A_h\gtrsim h^{-1}\quad(0<c<\infty),
           \qquad A_h=G(p_z,p_z),\quad p_z=h^{-3}\mathbf1_{z+[0,h)^3}.
                                                                    \tag{2}
 \end{gathered}
$$
第一项在 $t$ 以下逐壳平方求和，$2p<3$，$h$ 以上的固定倍数仅用单调性。第二项的下界先取小固定 $c$，因 $B_{c h}$ 占 $B_h$ 的 $G$ 质量至多 $C c^{3-p}$，再由 $G(c h/2)\lesssim_c a_h$ 和对数凸性推到任意固定倍数。$A_h$ 与 $a_h$ 的比较也可直接按格胞差集求积。

## 最后一项的质量

充分小的 $s$ 满足
$$
       \boxed{\quad \sigma(B_s)\lesssim s^3 P_s .\quad}              \tag{3}
$$
特别 $D$ 在对角线上没有质量。取固定非零非负光滑窗 $F$，在任一固定内盒有 $GF\ge c>0$。取 $q_z$ 为 $z+B_{2s}$ 的均匀概率窗。由[三次幂比较](../virial/critical.md#结论)以及[一对相同窗的界](../virial/near.md#有一对测试窗相同)，
$$
       \mathcal A(q_z,F;q_z,F)=S(F,F;q_z,q_z)
                  \lesssim d(q_z)^{1/3}\lesssim P_s .
$$
第一处不等式也可直接由
$S(F,F;q_z,q_z)^2\le4 S(F,F;F,q_z)S(q_z,q_z;q_z,F)$ 和
$S(q_z,q_z;q_z,F)^2\le d(q_z)S(F,F;q_z,q_z)$ 得出。$S(F,F;F,q_z)$ 由平移和固定窗上界一致有界。球窗可用固定倍立方窗上界，扩大固定倍的 $P_s$ 只改常数。按 (1) 只留 $D$ 项中的 $q_z(a)q_z(b)GF(a)GF(b)$，而在 $|e|\le s$ 时 $\int q_z(a)q_z(a+e)\,da\gtrsim s^{-3}$，故得 (3)。

## 一枚接触必在全对角

再选子列使[跨组秩一式 (1)](cross.md#结论)成立。则 $\nu$ 在 $a\in K$、$a=b$ 或 $a=c$ 的部分具有形式
$$
           \alpha\,da\,\delta_a(db)\delta_a(dc),\qquad
                        0\le 2\alpha\le\lambda .                  \tag{4}
$$
这部分在 (1) 中正好给出
$$
    \mathcal A_\star(f_1,f_2;f_3,f_4)
           =\alpha\int\sum_i f_i(a)\prod_{j\ne i} H_j(a)\,da.
                                                                    \tag{5}
$$

将 (1) 用在 $(p_z,F;p_z,H)$，除以 $A_h$，再在 $z$ 取局部弱极限。对 $u\in L$，
$$
     \sup_{u,z}(G p_z)(u)\lesssim A_h,\qquad
                 \sup_u\int_{K} (G p_z)(u)^2\,dz\lesssim1           \tag{6}
$$
由局部行和及平方可积性。因而含两个 $G p_z$ 的项均消失，包含 $\mu$ 的全部贡献。对固定的 $a,b$，有
$$
            A_h^{-1}\int p_z(a)(G p_z)(b)\,dz
                  \longrightarrow \mathbf1_{\{a=b\}} .
$$
$a=b$ 时左边恰等于一，由平移和 $A_h$ 定义直接得到；$a\ne b$ 时只须 $A_h\to\infty$。该量由 (6) 一致上控。积分中加一个连续的紧支权 $v(z)$ 只多出极限因子 $v(a)$。于是来自 $\nu$ 的两项恰在 (4) 所指对角被检测，来自 $D$ 的这类项因 (3) 消失。$D$ 尚有
$$
                \zeta_h=A_h^{-1}\int p_z(a)p_z(b)\,dD(a,b),
$$
与 $z$ 无关，由 (2)、(3) 可再选子列使其收敛至 $\zeta$。两个光滑势 $GF(a),GH(b)$ 可换为 $GF(z),GH(z)$，因为支撑距离至多 $O(h)$。

记 $\omega(da,dc)=\nu(da,\{a\},dc)$。对所有非负光滑窗，跨组秩一式变为
$$
    (\lambda-\zeta) (GF)(z)(GH)(z)\,dz
      =(GF)(z)\int(GH)(c)\,\omega(dz,dc)
       +(GH)(z)\int(GF)(c)\,\omega(dz,dc).
                                                                    \tag{7}
$$
取 $F=H$ 非零，$GF$ 在 $L$ 上有严格正下界，故 $\omega$ 的第一边缘在 $K$ 内对体积绝对连续。写 $\omega(dz,dc)=dz\,\omega_z(dc)$，则
$$
                  \int (GF)(c)\,\omega_z(dc)
                  =\tfrac12(\lambda-\zeta)(GF)(z)
$$
几乎处处对全部光滑紧支 $F$ 成立，先对稠密族取交。固定这样的 $z$，让 $F$ 为中心 $z$、半径 $t\downarrow0$ 的径向不增光滑概率窗。$(GF)(c)/(GF)(z)$ 在 $c=z$ 等于一，在 $c\ne z$ 趋于零，且因径向不增至多为一。故 $\omega_z$ 在 $z$ 的原子已占满右端系数。再用一枚固定非零非负测试，知不可能另有质量。用 $b,c$ 对称性得 (4)，其中
$$
                          2\alpha+\zeta=\lambda .
$$
关于 $\sigma$ 并未预设密度，也未从 (7) 假定它有确定的点态幂律。
