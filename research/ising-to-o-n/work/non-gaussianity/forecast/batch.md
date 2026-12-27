# 由分离同号表控制全部大圈的总量

**研究推导，待复核。** 下面给同时选多枚圈的一条指数界。只对每枚圈单独有指数尾时，直接对圈数和最大时间作 Hölder，不能保证得到指数一。这里还用允许两组同号标签分开着色的高阶矩。核心是让分色的空间精度取决于所估计的尾概率。

## 假设

在三维有界闭盒上有可数族随机有限正测度 $L_\gamma$，可补零。设 $3/2<\rho<2$，写
$$
            d=3-\rho,\qquad \beta=2\rho-3,\qquad 0<\beta<d .
$$
任取盒中边长 $r$ 的立方体 $Q$，写 $\mu_\gamma=r^{-d}L_\gamma|_Q$，$l_\gamma=\mu_\gamma(Q)$。假设常数在 $Q,r$ 上一致，且
$$
    \mathbb E\Big(\sum_\gamma l_\gamma^4\Big)^p\le C_p
                                          \qquad (p\ge1).            \tag{1}
$$
只需充分高的一个固定阶。可仅取二进子盒并固定归属边界。给定 $0<\epsilon<1/8$ 和 $a>0$，定义
$$
  Z_{Q,\epsilon}(a)=
    \sum_{m\ge0}\frac{a^{2m}}{(2m)!}
       \sum_{\gamma_1,\ldots,\gamma_{2m}}^{\rm even}
       \int\mathbf1_{\{\min_{i<j}|x_i-x_j|_\infty>\epsilon r\}}
                                  \prod_{i=1}^{2m}\mu_{\gamma_i}(dx_i).
$$
这里每个出现的编号须出现偶数次，允许相同编号多于两次。零次项为一。第二项假设是对某个固定 $a>0$，
$$
          \mathbb E Z_{Q,\epsilon}(a)
                     \le C\exp(C\epsilon^{-\beta}) .                \tag{2}
$$
下文从两组相隔的高阶二荷表得到 (2)。

## 结论

设 $\Phi(x)=\min(x,x^3)$，$x\ge0$。则存在一致的 $c>0$，
$$
        \boxed{\qquad
            \sup_Q\mathbb E\exp\!\left(c\sum_\gamma\Phi(l_\gamma)\right)
                 <\infty .
          \qquad}                                                   \tag{3}
$$
没有要求 $\sum l_\gamma^2$ 有限。所有假设及结论均可只在格距极限检验。

## 局部时间很大

先给单圈最大值的指数界。写 $F(k)=\sup_Q\Pr(\sup_\gamma l_\gamma\ge k)$。取固定
$$
               1<\sigma<d/\beta .
$$
按 $k$ 选二进倍数 $\epsilon\asymp k^{-\sigma/d}$，将 $Q$ 分为边长 $\epsilon r$ 的格胞。若有一枚圈时间至少 $k$ 且每胞上的 $\mu_\gamma$ 质量至多 $b$，则从此圈依次抽取 $2m$ 枚标记。前 $j$ 枚排除的 $\epsilon r$ 邻域至多用 $Cj$ 个格胞，总质量损失至多 $Cjb$。取 $m=\lfloor c_1 k\rfloor$，$c_1>0$ 依赖 $a,b$ 充分小，每步可用质量至少 $k/2$。故 $Z_{Q,\epsilon}(a)\ge(ak/2)^{2m}/(2m)!\ge e^{c_2 k}$。固定 $b>0$，若不满足每胞上界，对坏胞重用 $F$。用 (2) 及 $\sigma\beta/d<1$ 得到
$$
          F(k)\le C e^{-c k}+C k^{3\sigma/d} F(c' k^\sigma)
                                                         \quad(k\gg1).       \tag{4}
$$
这里及以后 $c,c',C$ 可随行变。由 (1)，$F(k)=O_p(k^{-p})$ 对任意固定 $p$ 成立，故 (4) 给 $F(k)\le C e^{-c k}$。具体地沿 $k_{j+1}=c'k_j^\sigma$ 迭代，初值充分大时 $k_{j+1}\ge k_j^{(1+\sigma)/2}$，到第 $j$ 项以前的多项式系数乘积至多 $k_j^{C'}$。最后余项取 $p>C'$，其余指数项可求和。

## 成批抽取相隔的点对

固定 $0<u\le1$。置
$$
       M_Q(u)=\sum_{l_\gamma\ge u} l_\gamma,\qquad
       F_u(k)=\sup_Q\Pr(M_Q(u)\ge k/u).
$$
仍取上一节的格胞。若一枚圈已超过 $k/u$ 就单独按 (4) 后的结论支付。否则在所计事件上取出有限批 $l_\gamma\ge u$ 的圈，使其总量在 $[k/u,2k/u]$。因 (1) 这样的候选编号几乎处处有限。先设在每一格胞 $J$ 有
$$
       \max_{\rm 所取}\mu_\gamma(J)\le b u,\qquad
       \sum_{\rm 所取}\mu_\gamma(J)\le b/u ,                        \tag{5}
$$
其中 $b>0$ 是小常数。这两种门槛不同。

将每枚所取的测度拆成质量在 $[u,2u]$ 的若干份，允许按比例拆分。总份数至少 $k/(2u^2)$。每份至多用一次，使用时恰取两个标签。取前 $j$ 对以后，已用份的总量至多 $2ju$，其余份因已选位置的禁区损失合计至多 $Cjb/u$。只要 $j<c_3 k$，其中 $c_3>0$ 足够小，就仍有至少 $c_4 k/u^2$ 份各保留 $u/2$ 以上。对每一这样的份选第一点，随它再删去的本份质量由 (5) 第一项至多 $Cb u$，取 $b$ 小到使其至多 $u/4$。故下一对的积分合计至少 $c_5 k$。于是对 $m=\lfloor c_6 k\rfloor$，
$$
                Z_{Q,\epsilon}(a)
                       \ge\frac{(c_5 a^2 k)^m}{2^m m!}
                       \ge e^{c_7 k}.                              \tag{6}
$$
这里 $c_6<c_3$ 足够小。核对计数，将 $Z$ 中的每枚测度按上述份展开，保留每份出现两次或不出现的项，必满足对原编号的偶数限制。给定所用的 $m$ 份，分派 $(2m)!/2^m$ 种，顺序选择这 $m$ 份则重复 $m!$ 次。这解释了 (6) 的分母。无须规定一对标签在轨迹上相邻。

第一种坏胞由最大值界支付。对第二种，在该胞自身单位下，所取至多 $2k/u^2$ 枚圈中小于 $u$ 的部分至多 $2k/u$。故
$$
            \sum_{\rm 所取}\mu_\gamma(J)
                  \le\epsilon^d(M_J(u)+2k/u).
$$
由 (2)、(6) 及坏胞并界，得
$$
   F_u(k)\le C e^{-c k}
     + C k^{3\sigma/d}\left(e^{-c u k^\sigma}
                               +F_u(c' k^\sigma)\right).            \tag{7}
$$
取 $1/\sigma<\eta<1$。当 $k\ge C_0 u^{-\eta}$ 时，(4) 的迭代同样给
$$
         F_u(k)\le C \exp[-c\min(k,u k^\sigma)]
$$
且常数与 $u$ 无关。确实对初值以上任一迭代点 $k_j$，$u k_j^\sigma\gtrsim k_j^{\sigma-1/\eta}$，故此指数吸收全部前置多项式后仍可求和。最后余项用 $M_J(u)\le u^{-3}\sum l_\gamma^4$，允许先固定 $u$ 再送迭代深度。

取 $u=1,1/2,1/4,\ldots$，有
$$
         \sum_\gamma\Phi(l_\gamma)\le
                       C\sum_u u^2 M_Q(u).
$$
对 $k\ge C_0$ 同时要求 $M_Q(u)< k/u^{1+\eta}$，失效概率由 (7) 的结论至多 $\sum_u C e^{-c k/u^{\min(\eta,\eta\sigma-1)}}\le C'e^{-c'k}$。成功时右端至多 $C k\sum_u u^{1-\eta}$，得 (3)。

## 从同号二荷到 (2)

用[无色圈时间](../nullcone/wide.md#高次和)。四分量可以在非负窗 $v$ 上另乘两平面势 $t v\operatorname{diag}(1,1,-1,-1)$，$t\ge0$，取相应的**无色**圈律。$D=(s^1+\mathrm i s^2)^2/b_R$ 放在优待的平面内。以下是 (2) 的充分条件，零势时也可取任意固定有限 $N\ge3$。

用体积元 $R^{-3}$。假设每一固定 $m$ 的物理表在两组互离的有限盒并 $A,B\subset Q$ 上有
$$
   \limsup_R\int_{A^m\times B^m}
         \left\langle\prod_i D(x_i)\prod_j\overline{D(y_j)}\right\rangle_t
       \le C^m\int_{A^m\times B^m}\big(\operatorname{per}
                                    [|x_i-y_j|^{-\rho}]\big)^2 .
                                                                  \tag{8}
$$
左侧包含先去体积。也允许先删去全表彼此靠近的项，再对所限的互异点使用此界。这里 $C$ 对 $m,Q$ 及两组间距一致。零势时 (8) 的互异点版本由 [W 下的永久式界 (1)](../frequency/permanent.md#一侧全用磁腿另一侧的二荷阶乘界) 给出。确实将矩阵的行列分别复制两次，永久式至多为原永久式平方乘 $4^m$，因为得到的二正则二分图可分解为两张匹配，给定边重数时给带号腿分派至多 $2^{2m}$ 种。$G$ 的点界用宽纪录。正势的 (8) 在本节是条件。

在 $Q$ 内以边长 $\epsilon r/4$ 的格胞分色，各胞独立标记为正、负、空，概率各 $1/3$。只保留自己非空且相邻格胞全空者，包括角点邻居。两色并集分别为 $A,B$，相距至少 $c\epsilon r$。给彼此在最大模下相距大于 $\epsilon r$ 的 $2m$ 处位置，任意指定符号同时得到保留的概率至少 $c_0^{2m}$。分色另取独立平移以避开格胞边界上的质量。

在格点乘积中，每条有标记的圈若正负交替，所有腿的收缩都为正。具体由[有序矩阵 (3)](../blocktilt/ordered.md#不同位置的矩阵次序)，在正负处分别读 $w w^\top,\bar w\bar w^\top$，$w=(1,\mathrm i,0,0)^\top$。在一枚圈上的 $j\ge2$ 枚交替标记，其归一迹为 $2^j/4$，另乘
$e^{t L_\gamma(v)}/\cosh(t L_\gamma(v))\ge1$。
非交替给零。零势一般分量把分母四换成 $N$。因此至少付每枚标记固定常数，就可在每圈偶数且各点相隔的表上，先按圈内次序给出一种交替染法，再利用分色概率。每份表的全部交替染法中正负总数相同。故将 (8) 乘 $C_1^m a^{2m}r^{-2md}/(m!)^2$ 求和即控制 (2) 左侧。分母来自 $\binom{2m}{m}/(2m)!$。若只用互异点版本，物理侧也先留上述间距限制；移入极限只需对 $Z$ 左侧取有限编号和有限阶数，再按开集下半连续性及非负性放开。这样即使只给极限空间占用，不另给各圈的顺序，也足够。

将 $Q$ 换回单位盒，尺度因子正好消去。设 $K$ 为从 $B$ 到 $A$ 的算子，核取 $|x-y|^{-\rho}$，均按单位盒坐标。则 $\|K\|_{\rm op}\le C$，$\|K\|_{\rm HS}^2\le C\epsilon^{3-2\rho}$。两份置换的相对置换分解成圈，长度 $j$ 的圈给 $\operatorname{tr}((KK^*)^j)$。因此对充分小的固定 $a$，上述和至多
$$
      \exp\left(\sum_{j\ge1}
           \frac{(C_2 a^2)^j}{j}\operatorname{tr}((KK^*)^j)\right)
                   \le\exp(C\epsilon^{-\beta}),
$$
其中用 $\operatorname{tr}((KK^*)^j)\le
\|K\|_{\rm HS}^2\|K\|_{\rm op}^{2j-2}$。这证明了 (2)。特别在零势的 W 和宽纪录上，(1) 由所引高次和给出，故全部固定有限分量都有 (3)。
