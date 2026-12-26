# 分离量子因子的互信息极限

**条件定理，研究推导待复核。** 三维最近邻自由 XY 的 $\beta_\chi$ 真平面。沿格距 $1/R$ 的同一自由超滤，取[带权压强](direct.md#几何与参数) $\mathcal P_R=O(1)$。将[联合算子的张量表示](../modular/transport.md#任意联合读数)接到 Ising II 的 [Kosaki 二次式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Kosaki/Sylvester.lean)。这里先给出对任意原格读数子代数的夹逼。混合的量子和经典记录也允许，只需确定两侧**各自**的压缩，毋须在条件态上证明类似核估计。

## 矩形与测试代数

取轴向开矩形 $F\Subset W$，$B=W^c$。在各自格点量子因子内任取冯诺依曼子代数 $X_R,Y_R$。允许在有限片上只读交换代数，记录可为连续值。取[全部有限能量闭包](../modular/duality.md#全部有限能量) $\mathcal K$，记单次压缩为 $b$，真空 $\Omega$。令 $M,N$ 分别由 $F,B$ 的全部压缩生成。乘积表示
$$
             \pi:M\bar\otimes N\to M\vee N,\qquad
                            \pi(x\otimes y)=xy
$$
正规，见[从单次压缩到单位球](../modular/transport.md#从单次压缩到单位球)。在空间张量积上记
$$
           \rho=\omega_\Omega\pi,\qquad
           \mu=\omega_\Omega|_M\otimes\omega_\Omega|_N,\qquad
           I(S:T)=D(\rho|_{S\bar\otimes T}\Vert\mu|_{S\bar\otimes T})
$$
其中 $S\subset M,T\subset N$。

设 $X^-\subset X^+\subset M, Y^-\subset Y^+\subset N$ 为冯诺依曼代数，满足以下两项。

* 每一列 $X_R$ 内收缩的单次压缩都在 $X^+$ 内，另一侧同理。
* $X^-$ 内的酉及伴随可以在任意固定有限向量表上用 $X_R$ 的算子同时强实现，另一侧同理。实现指在完整 Hilbert 超积中的向量逼近，只需任意精度的收缩。对一组生成酉有此性质也足够。

以 $I_R$ 表真空的原格量子互信息，得到
$$
           \boxed{\qquad I(X^-:Y^-)\ \le\
              \lim_{\mathscr U} I_R(X_R:Y_R)
                         \ \le\ I(X^+:Y^+)<\infty .\qquad}           \tag{1}
$$
这里取上界代数为 $M,N$ 时也有有限性。两侧的选择相互独立，不需要 $X_R,Y_R$ 的中心为零。

特别取 $F=Q(s), W=Q(t)$，$0<s<t$，$Q$ 为任一固定轴向矩形的一参数同心伸缩。对两边的完整因子，用[两侧矩形对偶](../modular/duality.md#收缩和放大)有
$$
        I(M_-(s):N_+(t))
        \le \lim_{\mathscr U} I_R(Q(s):Q(t)^c)
        \le I(M_+(s):N_-(t)).                                      \tag{2}
$$
要把 (1) 中的 $M,N$ 扩至这里的上界代数，只须在 $s,t$ 间各略扩一次内外支撑，保留严格间隙。沿任一使 $s$ 严格增大、$t$ 严格减小的参数族，两端除了至多可数多个参数外相同。确实早一参数的上界不超过晚一参数的下界，中间非空开区间两两不相交。特别两参数几乎处处有同一公式。对沿此参数移动的任意连续密度平均，也可先按单调函数的上下和传至超滤极限。

## 相对熵二次式

对正规态 $f,g$ 置
$$
   Q_u(f,g)=\sup_Z
       \{2\operatorname{Re}f(Z)-f(ZZ^*)-u g(Z^*Z)\},
                                  \qquad u>0 .
$$
用自然对数。Kosaki 公式为
$$
          D(f\Vert g)=\int_0^\infty
                      [Q_u(f,g)-(1+u)^{-1}]\,\frac{du}{u}.           \tag{3}
$$
即取相对模算子 $\Delta_{g,f}$ 和 $f$ 的标准向量 $\xi_f$，在二次型核心 $Z^*\xi_f$ 上极大化，得到
$Q_u=\langle\xi_f,(1+u\Delta_{g,f})^{-1}\xi_f\rangle$。非忠实时可将 $Z$ 左乘 $f$ 的支撑，只降低末项。对谱变量积分
$\int_0^\infty[(1+u x)^{-1}-(1+u)^{-1}]\,du/u=-\log x$，负部用 $x$ 上界，谱的一阶矩至多一。该证明也说明可在有界强星稠密的子代数中取上确界。

取 $Z=(1+u)^{-1}1$ 和配方有
$(1+u)^{-1}\le Q_u\le1$。若 $f\le Cg$，还可由 $|f(Z)|^2\le Cg(Z^*Z)$ 得 $Q_u\le C/u$。在任意冯诺依曼代数上，$f\le Cg$ 时，上确界只需
$$
                             \|Z\|\le\frac12\sqrt{C/u} .             \tag{4}
$$
先取任一 $Z=V|Z|$，把 $|Z|$ 的谱按有限区间分组，作范数逼近。对任一谱投影 $e$ 包含在 $V^*V$ 中，令 $a=f(VeV^*)$，$b=g(e)$。有
$$
        |\operatorname{Re} f(Ve)|\le\sqrt{a f(e)}
                         \le\sqrt{C a b}
                         \le\tfrac12\sqrt{C/u}\,(a+u b).
$$
在值为 $x$ 的这一段上，二次式贡献为 $2x\operatorname{Re} f(Ve)-x^2(a+u b)$。把超过 (4) 的谱值截到该上限只会增加贡献。范数极限给一般算子。这里每段都在所测子代数内运算。

## 双侧联合测试

若 $Z_R\in X_R\bar\otimes Y_R$ 一致有界，令 $\widehat Z$ 为其在 $\mathcal K\otimes\mathcal K$ 上的两份独立压缩。准确地说，把两份物理向量的张量积送到两份原格空间张量积的超积，把 $X_R$ 放在第一份、$Y_R$ 放在第二份，压回该等距像。于是
$$
   \widehat Z\in X^+\bar\otimes Y^+,\quad
   \lim_{\mathscr U}\rho_R(Z_R)=\rho(\widehat Z),\quad
   \lim_{\mathscr U}\mu_R(Z_R)=\mu(\widehat Z).                       \tag{5}
$$
这里 $\rho_R$ 是真空在两因子上的联合态，$\mu_R$ 是其边缘乘积。第一项由切片判定，因为用固定物理向量在第二侧取矩阵元，得到第一侧真实 $X_R$ 上的一列有界算子。两侧切片各落入指定代数，于是 $\widehat Z$ 与 $(X^+)'\otimes1$、$1\otimes(Y^+)'$ 都对易。第三项由真空的两份代表直接成立。

第二项须另外证明。令 $\widetilde Z$ 为[两侧 Hilbert–Schmidt 超积的联合压缩](../energy/product.md#先压缩再提升)，$\beta_i$ 为[单侧的正规完全正映射](../modular/transport.md#任意联合读数)。有
$$
         \widehat Z=(\beta_1\bar\otimes\beta_2)(\widetilde Z),
                  \qquad b(Z)=\pi(\widehat Z).
$$
第一式可用任意一对乘积向量检验，在两个因子取到两列迹类泛函，作左右平方根分解即得到等式。第二式用[直接核分解 (8)](direct.md#相邻两级相减)给出的有限项逼近，已在上述联合压缩中证明。取真空矩阵元给 (5)。特别对 $Z_R Z_R^*$ 和 $Z_R^*Z_R$ 也有 (5)，而且
$$
       \widehat{ZZ^*}\ge\widehat Z\widehat Z^*,\qquad
       \widehat{Z^*Z}\ge\widehat Z^*\widehat Z .
$$
由此可把二次式的负项从上放大。只在单张量上比较真空态和边缘乘积不足以直接用这一步。

## 上下界

下界对 $Q_u$ 先取 $X^-\odot Y^-$ 中任意有限张量多项式。按有限表强星实现其各生成元，表中只需加入各词的有限个后缀作用真空所得向量。实际真空和两份独立真空上的一次、二次项同时逼近目标。故原格 $Q_u$ 的超极限至少为极限侧的 $Q_u$。在正轴的任意紧子区间上，这些函数都凸、在零和一之间，因而局部一致等度连续。可先在紧区间上传超极限再用 (3) 的被积函数非负扩大区间，得到下界。

在上界中，格点联合态未必受其边缘乘积的固定倍支配。由[正乘积上盖 (9)](direct.md#低能向量的正乘积支配)，有正规态 $a_R,b_R$ 和一致常数 $C$ 使
$\rho_R\le C a_R\otimes b_R$。限制到任意两侧子代数后仍成立。写 $\rho_{i,R}$ 为边缘，对固定 $0<\lambda<1/2$ 取
$$
     g_R=[(1-\lambda)\rho_{1,R}+\lambda a_R]
               \otimes[(1-\lambda)\rho_{2,R}+\lambda b_R].
$$
于是 $g_R\ge(1-\lambda)^2\mu_R$，$\rho_R\le C\lambda^{-2}g_R$。互信息至多为 $D(\rho_R\Vert g_R)$，由到乘积参考的相对熵分解。后者在 (3) 中有一致可积的上盖，零端用 $Q_u\le1$，无穷端用 $Q_u\le C\lambda^{-2}/u$。每个 $u$ 取满足 (4) 的近极大测试。用 (5) 和压缩的两个不等式，得
$$
       \lim_{\mathscr U} Q_u(\rho_R,g_R)
                  \le Q_{(1-\lambda)^2u}
                       (\rho|_{X^+\bar\otimes Y^+},
                        \mu|_{X^+\bar\otimes Y^+}).
$$
在 (3) 传极限，右侧换元后多 $-2\log(1-\lambda)$。送 $\lambda\downarrow0$ 得到 (1) 的上界。最后 $I(M:N)$ 本身有限，因为两侧生成元都可在仍留有间隙的稍大物理矩形及稍大外部中强实现，见[矩形对偶](../modular/duality.md#收缩和放大)。对该对扩大的格点因子用刚证的下界和 (9) 即可。

证明所用几何集中在两处。第一处是 (5) 的联合压缩，第二处是对整个分离对的正乘积上盖。这两项如在其它形状上成立，(1) 就同样成立。这里尚未把任意斜向的两个长矩形化为一对轴向分离矩形，也未假设完整低能空间等于磁场生成的空间。
