# 无死亡时长空带的精确费用，无需另一组有效纪录

**研究推导，待复核。** 三维最近邻零场球面，$N=3,4$。在偶周期磁化率端点先取原温度周期热力学极限，假设 W。取[长空带](plain.md#三份相对读数)中的一份有效真面报告列，宽二荷纪录 $3/2<\rho<2$、严格向外幂，入口和另一外端距候选胞均留至少 $R^\eta s$ 的法向间隙。只要求该列的有效性，包括每个固定紧盒上的[双臂两次读数](gram.md)。设分离磁核 $G$ 满足
$$
                      \int_{\mathbb R^3} G(x)\,dx=\infty ,           \tag{1}
$$
即相应的换时布朗运动没有常数死亡项。这里不需要放大以后另找一列统一有效的宽纪录，也不要求 $G$ 为牛顿核或有齐次幂。证明用的远壳全部在同一份定标极限中。

## 结论与次序

在[三组相对读数](plain.md#三份相对读数)的单位 $V_q(U,F)=A_D=1$ 下，
$$
 \boxed{\quad
     h_s\longrightarrow1,\qquad a_s\longrightarrow1,\qquad
       Q_s\longrightarrow1/\alpha=\sqrt2,\qquad \alpha=1/\sqrt2 .
       \quad}                                                       \tag{2}
$$
前两项在每个紧盒上格点一致，第三项在每对紧盒上按两个格胞联合一次范数。特别按原始外腿单位，同窗双臂质量 $M$ 除以直连的定标一访 $A_D$ 趋于 $\sqrt2$。对固定有界紧支普通终窗，两枚对称真实终点的密度有上述乘积极限。

沿共同子列由[单臂的两个矩](flat.md#只用单臂的两个矩)有 $h=1$，$a$ 是非负多项式且在单位胞 $D$ 积分一。对每一固定扩大盒，[真面入口 (4)](entry.md#在真面报告上得到两向比较)的比较也成立。确实 $a_s$ 在该盒有界且有正积分极限，由[二访判据](double.md#结论)即可，常数可依赖盒。由[双槽强式](../harmonic/contact.md#结论)和[可测行的一访式 (1)](regional.md#结论)得到 $Q_s$ 的局部强一次极限 $Q$，且
$$
         q_0(x)=a(x)/\alpha\quad\text{几乎处处} .
$$
$q_0$ 是按两个小球平均取得的局部对角值。此处位移及壳的每个固定版本都先在 $s\to\infty$ 时读取；可以对可数批盒和窗取共同子列。

取任一固定有界非负紧支概率窗 $f$，令
$$
            m(x)=Q(x,f),\qquad V=Q(f,f),\qquad p(x)=(G*f)(x).
$$
由[保留一根弱腿的负型](plain.md#保留一根外端的负型)，$Q$ 在零积分空间半负，取 $x$ 的小球概率窗减 $f$，有
$$
                     2m(x)\ge q_0(x)+V .                           \tag{3}
$$
因此 $V\ge\int f q_0>0$，末步用非零多项式的零集体积为零。以下 $\mathbb M$ 表同窗双臂 $\Pi_f$ 在选定一臂后的未归一积分的极限，$\mathbb M(1)=V$。
只用有限多个时间的一、二阶积分，取共同聚点即可。它们在任意线性组合上仍满足 Cauchy。

## 有发散总权的远壳

对二进 $r_j=2^j$ 定义
$$
   H_j=\int_{|x|_2\le r_j}G(x)\,dx,\qquad
   d_j=r_j^3G(r_j),\qquad v_j=d_j/H_j .
$$
$v_j\lesssim1$，且 $\sum_{j\ge0}v_j=\infty$，因为 $H_{j+1}-H_j\lesssim d_j$，用 (1)。固定足够大 $K$，只保留
$$
                      G(r_j/8)\le K G(r_j).
$$
在删去的指标上 $v_j\le(512/K)v_{j-3}$，故保留部分权和仍发散。再取模四的一类使结论不变，去掉任意固定前段，所得集合记作 $J$。相邻保留倍率至少十六。这个选法不读终窗。

取一枚光滑概率密度 $\phi$ 支在 $1/2<|x|_2<3/4,\ x_1>1/4$，$\phi_j(x)=r_j^{-3}\phi(x/r_j)$，$I_j=\int\phi_j G$。$I_j\asymp_K G(r_j)$。在第 $j$ 壳上，若 $|y|\le r_j/8$，
$$
               G(x-y)=G(x)\big[1+O_K(|y|/r_j)\big].
$$
确实正 Yukawa 混合的对数凸性和径向单调把 $[3r_j/8,7r_j/8]$ 上的对数斜率绝对值控制为 $C_K/r_j$。
特别地 $p(x)/G(x)=1+O_{K,f}(1/r_j)$。以下 $J$ 从充分大下标开始，保证 $f$ 与各壳有法向间隙。

以 $L$ 为选中臂按 $s^3 b_s$ 定标的实际时间，置
$$
             Z_j=\alpha^{-1}L(\phi_j/p),\qquad
            m_j=\mathbb M(Z_j)=\int\phi_j(x)m(x)\,dx .
$$
末式由[一访极限](regional.md#结论)。因 (3)，$m_j\gtrsim V$。

## 同壳与跨壳用不同的配法上界

在所选指标上有
$$
 \boxed{\begin{aligned}
        \mathbb M(Z_j^2)&\lesssim_K m_j/v_j,\\
        \mathbb M(Z_i Z_j)&\le
             m_j+C_{K,f}2^{i-j}(m_i+m_j)\qquad(i<j).
 \end{aligned}}                                                     \tag{4}
$$
第一式的常数可在取 $J$ 下界以后读 $f$，以下不影响极限。

两式都用[三个同时上界 (1)](gram.md#结论)将两种次序相加。同壳时在极小值中选 $q_0(x)p(y)^2$。先对 $y$ 用
$$
     \int\phi_j(y)G(x-y)\,dy\lesssim H_{j+1}/r_j^3
                                   \lesssim I_j/v_j .
$$
含 $q_0(x)$ 的项以 $q_0(x)\le2m(x)$ 上控，得首式。此处没有对 $G(x-y)^2$ 在近对求积。

跨壳时取第一项 $G(x-y)^2V$。$x$ 在较远的第 $j$ 壳，$y$ 在第 $i$ 壳。
先标 $x$ 后标 $y$ 时，主项为
$$
        \iint\phi_j(x)\phi_i(y)
                 \frac{G(x-y)}{p(x)}m(x)\,dx\,dy .
$$
这里 $G(x-y)/p(x)=1+O_{K,f}(2^{i-j})$，故该主项至多 $(1+C_{K,f}2^{i-j})m_j$。反序主项至多 $C_K m_i I_j/I_i$。误差项总共至多 $C_K V I_j/I_i$。正 Yukawa 混合给 $rG(r)$ 不增，故 $I_j/I_i\lesssim_K 2^{i-j}$，得到 (4)。

### 加权二阶矩

下标均在 $J$ 中取，令
$$
    B_n=\sum_{j\le n} v_j,\qquad
    S_n=\sum_{j\le n}v_jm_j .
$$
把 $Z_j$ 乘 $v_j$ 求和，在质量 $V$ 的原测度上应用 Cauchy，再按 (4) 计二阶积分，得
$$
          S_n^2\le V\left[2\sum_{j\le n}v_j m_j B_{j-1}
                                            +C_{K,f}S_n\right] .   \tag{5}
$$
其中 $v_j$ 有界且 $2^{i-j}$ 可和。立得 $S_n/B_n$ 有界。

若非负多项式 $a$ 次数为 $p_*>0$，则 $\int \phi_j a\gtrsim r_j^{p_*}$，因最高齐次项在开壳上的积分为正。由 (3)，$m_j$ 必趋于无穷，与 $B_n\to\infty$ 矛盾。故 $a\equiv1$。现在令 $c=1/\alpha$，于是 $q_0=c$，$V\ge c$，$m\ge c$。

## 以趋于同点的窗消去差

对概率窗 $f,l$ 记
$$
       d(f,l)^2=2Q(f,l)-Q(f,f)-Q(l,l).
$$
这是零积分空间上 $-Q$ 半范数给出的距离平方，因而有三角不等式。用 (3) 时的小球逼近，有对几乎处处的 $x$，
$$
                d(f,l)^2
                 \le4\big[Q(x,f)-c+Q(x,l)-c\big] .                 \tag{6}
$$
这一步未用平移不变性。

设 $\delta_f=\limsup_n S_n/B_n-c$。在 (5) 中先把 $m_j$ 分为常数 $c$ 和非负余项。常数项用 $2\sum v_j B_{j-1}\le B_n^2$，余项用 $B_{j-1}\le B_n$，得到
$$
              (c+\delta_f)^2\le V(c+2\delta_f),\qquad
                         \delta_f^2\le(V-c)(c+2\delta_f).
$$
故只要 $V\downarrow c$，就有 $\delta_f\to0$，常数 $C_{K,f}$ 已在逐窗极限中消失。
同一份 $J$ 去掉任何有限首段不改变 $\delta_f$。在 (6) 按 $\sum_{j\le n} v_j\phi_j/B_n$ 积分，得
$$
                     d(f,l)^2\le4(\delta_f+\delta_l).
$$
取 $x,y$ 的小球概率窗作 $f,l$，先固定半径用上式，再沿半径趋零。对几乎处处的 $x,y$，两份自配都趋于 $c$，交叉项趋于 $Q(x,y)$，用[可分 Hilbert 行](../harmonic/facing.md#位置与截断)的向量值微分或两球平均即可。于是 $2Q(x,y)-2c=0$，证明 (2)。

以上用[局部指定臂的一访](regional.md)和[三色二访](gram.md)在同一极限上取远壳，因而去掉了[早先两次标度](constant.md)对更大有效纪录的要求。仍须给入口留出幂次间隔，且尚未把指定臂的时间上界变成直连切口以前的完整有序分布。
