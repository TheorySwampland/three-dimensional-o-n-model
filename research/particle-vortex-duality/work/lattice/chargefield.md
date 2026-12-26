# 中性归属、整数磁荷的合成及局部场网

**研究定理，推导待复核。** 在[小盒强交换](strong.md#结论)的配平点及同一前提下工作。这里尤其使用[真空等式](../radial/rotation.md#结论) $\mathcal H_0=\mathcal V$、[对偶网的逐扇区表示](dhr.md#结论)和[局部酉换荷](../bound/unitary.md#结论)。不要求互离小盒中的场一般保持有限能量域。

记 $\gamma_\theta=\operatorname{Ad}e^{i\theta\boldsymbol Q}$，$\mathfrak A$ 为全空间上由实线性磁热场酉群生成的原网，$\mathfrak A_v$ 是其真空限制。直立开双锥 $D$ 上用
$$
     \mathfrak A(D)\subset\mathfrak F(D),\qquad
     \mathfrak B(D)=\mathfrak A_v(D')',\qquad
     \pi=\bigoplus_b\pi_b .
$$
$\mathfrak F$ 取所有紧含于该双锥的齐荷场多项式闭包的有界生成元和原网。一般开区的场代数取内置双锥生成，故 $\mathfrak F$ 局域。特别 $\mathfrak F(D')$ 表开类空补上局部生成的代数。各 $D$ 选一个荷一的局部酉 $V_D$，用 $D$ 内更小的开盒即可，$V_D\mathcal H_b=\mathcal H_{b+1}$。

## 中性部分

有
$$
 \boxed{\quad
   \mathfrak A(D)
       \subset \mathfrak F(D)^\gamma
       \subset (\mathfrak F(D')')^\gamma
       =\pi(\mathfrak B(D))
       \subset\mathfrak A(W) \qquad(D\subset W).
       \quad}                                                      \tag{1}
$$
$W$ 为任一包含 $D$ 的楔。事实上 $\pi(\mathfrak B(D))$ 与所有 $\mathfrak F(D')$ 的生成元交换，由[点场的外部交换](dhr.md#为点场保留的外部交换)即得。它保荷。另一方向，若 $X\in(\mathfrak F(D')')^\gamma$，则 $X$ 逐扇区作用，$X_0\in\mathfrak B(D)$，因其对易 $\mathfrak A_v(D')$。取 $D'$ 内一只小双锥 $P$。可用
$$
            L_{b,P}=V_P^b|_{\mathcal H_0}:\mathcal V\to\mathcal H_b
$$
作为[对偶网的外部交织酉元](dhr.md#由外部等价延到对偶网)。因 $X$ 与 $V_P$ 交换，$X_b=L_{b,P} X_0 L_{b,P}^*=\pi_b(X_0)$。这给等号。最后一项由[真空楔对偶](wedge.md#结论)及取 $P\subset W'$ 实现。

例如 $B,C$ 支在 $D$ 内、荷相同，可取任意两个相近时间移位。设 $Z_B=\bar B(1+\bar B^*\bar B)^{-1/2}$ 及类似的 $Z_C$。则
$$
                  Z_B^* Z_C\in \pi(\mathfrak B(D)).
$$
模长的有界函数及极部分作相同中性组合也成立。未截断的 $\bar B^*\bar C$ 稠定可闭，因为 $\mathcal E$ 在该乘积和反向伴随乘积的域中。其闭包从属于 $\mathfrak F(D)$，因为交换代数的任意酉元保持自然乘积域并交织，可传入闭包。模长谱和极部分均中性，故该闭包从属于 $\pi(\mathfrak B(D))$。若只闭合共同域上的形式乘积 $B^\natural C$，则结论亦然，由它作为齐荷场词生成的代数即可。没有假设两种闭包相同。(1) 所给任意包含楔的归属已足以让另一侧局部通道固定这些有界元及其时间差商。未据此断言任一稍大双锥中的原网等于对偶网。

## 对偶网上真正的荷加法

令 $\mathcal B$ 为双锥对偶网的拟局部 $C^*$ 代数，$\pi$ 忠实。定义
$$
      \pi(\rho_{b,D}(X))=V_D^{-b}\pi(X)V_D^b .
                                                                    \tag{2}
$$
对 $X\in\mathfrak B(L)$，取双锥 $K$ 同时包含 $D,L$，右侧属于 $(\mathfrak F(K')')^\gamma$，故按 (1) 的确在 $\pi(\mathfrak B(K))$。荷 $-b$ 给其逆。于是 $\rho_{b,D}$ 是局部正规自同构，在 $D'$ 上恒等，且
$$
      \rho_{b,D}\rho_{c,D}=\rho_{b+c,D},\qquad
      \rho_{b,D}(X)=L_{b,D}^* \pi_b(X)L_{b,D}.
                                                                    \tag{3}
$$
末式只取 (2) 的真空块，故所得组合就是原来的物理表示。

两只不同的锥 $D,P$ 中，$V_P^{-b}V_D^b$ 是中性，属于包住二者的任意 $\pi(\mathfrak B(K))$，给出改变定位的交织酉元。故 (3) 的合成等价不依赖定位。若 $D,P$ 严格类空分离，该交织酉元由 $\rho_{c,D}$ 固定，因 $V_P$ 与 $V_D$ 交换。特别把同类荷的一枚搬到远处再互换时，统计因子是 $1$。这是对这族整数荷的结论，未分类其它可能表示。

## 完成带荷的局部代数

令 $\mathfrak C(D)=\mathfrak F(D')'$，一般开区仍按内置双锥生成。则
$$
    \mathfrak C(D)=\pi(\mathfrak B(D))\vee\{V_D\}'',\qquad
                \mathfrak C(D')'=\mathfrak C(D).
                                                                    \tag{4}
$$
确实 $\mathfrak C(D)$ 在总荷的作用下不变。任一 $X$ 的第 $b$ 个圆周 Fourier 分量 $X_b$ 乘 $V_D^{-b}$ 是中性，在 (1) 的等号内。Fejér 和强收敛即得第一式。由对偶网局域性、外部交换和两处 $V$ 的强交换，$\mathfrak C$ 是局域网。再以 $\mathfrak F\subset\mathfrak C$ 及定义得到双锥对偶。

楔上还可得到
$$
    \mathfrak F(W')'=\mathfrak F(W)=\mathfrak C(W),\qquad
                 \mathfrak F(W)^\gamma=\mathfrak A(W).
$$
因为任一 $\mathfrak F(W')'$ 中性元，真空限制在 $\mathfrak A_v(W)$，再用 $P\subset W'$ 的 $V_P$ 提升至全空间，就在 $\mathfrak A(W)$。反向由局域性。各荷分量乘 $W$ 内同一小双锥的反荷酉即可还原到中性。最后 $\mathfrak F(W)\subset\mathfrak C(W)\subset\mathfrak F(W')'$。这一步对楔使用的是内置双锥生成的场代数，不需把分片涂抹的无界和的图闭包预先认成分块图之和。
