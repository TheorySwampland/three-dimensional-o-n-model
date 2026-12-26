# 单点能量空间给出楔内的高斯场

**研究推导，待复核。** 用[单点投影及四次和](atom.md)的设定。记 $E$ 为 $\mathcal M$ 在真空处的标准实空间，$\Pi$ 为 $p=P_v>0$ 上 $\widehat R=0$ 的投影。$\Pi$ 与模共轭和模群交换，见[光面测度](../action/moment.md)和[实结构](shape.md#实结构的一个充分条件)。故 $E_*=\Pi E$ 是 $\Pi\mathcal H$ 内的标准实空间。

## 结论

对每一 $\eta\in E_*$，存在酉 $W(\eta)\in\mathcal M$，满足
$$
 \boxed{\begin{aligned}
      W(\eta)W(\xi)&=e^{-i\Im\langle\eta,\xi\rangle}W(\eta+\xi),\\
      \omega(W(\eta))&=e^{-\|\eta\|^2/2}.
 \end{aligned}}                                                     \tag{1}
$$
映射对 $\eta$ 强连续。写 $W(t\eta)=e^{it\Phi(\eta)}$，则 $\Phi(\eta)\Omega=\eta$，且 $\Phi(\eta)$ 是具有该真空向量及真空高斯律的唯一隶属 $\mathcal M$ 的自伴算子。若 $\eta=\mathbf1_K(Y)\eta$，则 $W(\eta)\in\mathcal M_K$。这里 $K$ 为横区间，$Y$ 为能量测度的均值。

对任意保真空且 $U\mathcal M U^*\subset\mathcal M$ 的酉 $U$，只要 $U\eta\in E_*$，就有
$$
                     U W(\eta) U^*=W(U\eta).                         \tag{2}
$$
特别对 $U=e^{-iP_f}$，$f\ge0$ 为有界连续剖面或有限常数，单点空间上的作用为 $e^{-ip f(Y)}$。不要求整个磁空间是这些高斯场的 Fock 空间。

## 取横向等分的和

取有界横区间 $K$ 和中心化、自伴的模整解析元 $X$。记第 $n$ 层各段的 $Z_I=E_I(X)$，$S_n=\sum_I Z_I$，以及
$$
                       \eta=\mathbf1_K(Y)\Pi X\Omega .
$$
由[四次和 (1)](atom.md#测度集中于单点的投影)，$S_n\Omega\to\eta$。先证明对每个整数 $d\ge1$，$S_n^d\Omega$ 强收敛。取该页[平方和的证明](atom.md#平方和的强极限)中的 $S_n'\in\mathcal M'$，满足 $S_n'\Omega=S_n\Omega$。两组各自任意固定阶的真空矩一致有界。记 $D=S_n-S_m$。用幂差逐项相减，只须证明
$$
                 S_n^a(S_m')^b D\Omega\longrightarrow0
                           \qquad(a,b\ge0).
$$
这是因为 $S_m^b\Omega=(S_m')^b\Omega$，可将右侧因子移至左边。上式范数平方至多为
$$
          \|S_n^{2a}D\Omega\|\,
                       \|(S_m'^*)^b(S_m')^b D\Omega\| .
$$
第一因子一致有界，因为可将 $D\Omega$ 换成 $(S_n'-S_m')\Omega$，对两对易侧用 Cauchy 不等式。第二因子平方至多为
$$
            \|D\Omega\|\cdot
                     \|\big((S_m'^*)^b(S_m')^b\big)^2 D\Omega\| ,
$$
末因子仍由对易和矩界一致有界。

又对每个 $t>0$，
$$
           \omega(e^{t|S_n|})
             \le \prod_I\omega(e^{t Z_I})+\prod_I\omega(e^{-t Z_I})
             \le 2\exp\big(c_{t,\|X\|}\|X\Omega\|^2\big).
$$
利用各段真空独立、$\omega(Z_I)=0$ 和 $|Z_I|\le\|X\|$ 即得。故 $e^{iS_n}\Omega$ 及其负号版本的 Taylor 级数在向量范数上一致收敛，可由任意更大固定指数的绝对矩控制余项。因此 $e^{i S_n}$ 在 $\mathcal M_K$ 中强星收敛至某个酉。

## 有次序的真空矩

对同一 $K$ 取有限多个 $X_j$ 及相应 $\eta_j$。由[四次和消失](atom.md)，对任意两份有
$$
              \sum_I\|Z_{j,I} Z_{k,I}\Omega\|^2\longrightarrow 0 .
$$
事实上对每项用模 KMS 写成
$\omega(\sigma_i(Z_{k,I}) Z_{k,I} Z_{j,I}^2)$，再对 $\sigma_i(Z_{k,I}) Z_{k,I}$ 与 $Z_{j,I}^2$ 用 Cauchy 不等式。前一组伴随作用于真空的平方和至多为
$\|X_k\|^2\|\sigma_i(X_k)^*\Omega\|^2$，后一组由四次和控制。

令 $S_{j,n}=\sum_I Z_{j,I}$。按原次序先对独立段分组，再将每段内指数的乘积展开，有
$$
       \omega\left(\prod_j e^{i S_{j,n}}\right)
         \longrightarrow
       \exp\left(-\tfrac12\sum_j\|\eta_j\|^2
                        -\sum_{j<k}\langle\eta_j,\eta_k\rangle\right).
                                                                    \tag{3}
$$
具体地，每段的一阶为零，二阶为
$-\sum_j\|Z_{j,I}\Omega\|^2/2-\sum_{j<k}\langle Z_{j,I}\Omega,Z_{k,I}\Omega\rangle$。
总和按 (1) 所用的投影收敛，最大单段趋零。三阶及以上每一单项在各段上的绝对值和，用首因子的真空平方和、末两因子乘积的真空平方和及其余算子范数上盖，故趋零。余项按指数级数有共同可和上界，因此总误差也趋零，给出 (3)。

公式 (3) 和 $\Omega$ 对 $\mathcal M$ 的分离性说明上述强极限只依赖于 $\eta$。比较两酉的真空向量即可。同样比较乘积和按 (1) 合成的酉，得到 Weyl 关系。固定 $K$ 时，这些 $\eta$ 在 $\mathbf1_K(Y) E_*$ 中实稠密，由模群的高斯平滑和实空间定义得到，减去真空期望不影响 $\Pi$。由 (3) 算出两酉及伴随的真空向量距离，可按强星连续性延至这个实空间。先对 $K=[-2^j,2^j]$ 作此事。不同 $j$ 相容，因较小区间的 $X$ 可在较大区间改用 $E_K(X)$，当细分对齐时，段内条件期望由嵌套性不变，段外为零。最后按同样的真空向量距离延至 $E_*$。这里 $Y$ 的实谱投影与两模对象都交换，所以这些横向截断保持 $E_*$。

## 生成元与协变

由强连续性及 (1)，$W(t\eta)$ 的生成元 $\Phi(\eta)$ 在真空中的分布是方差 $\|\eta\|^2$ 的中心高斯。对最初的 $\eta$，$S_n$ 换成 $tS_n$ 给同一群的值。因二阶向量范数一致有界，
$$
       \|(e^{it S_n}-1-itS_n)\Omega\|
                     \le (t^2/2)\|S_n^2\Omega\| .
$$
取极限再求导即得 $\Phi(\eta)\Omega=\eta$。该界由高斯律在极限群上保持，得一般 $\eta$ 的结论。

若两份自伴算子均隶属 $\mathcal M$ 并满足上述真空向量及分布条件，则在 $\mathcal M'\Omega$ 上一致。这个子空间对每一份都由解析向量组成，因为 $Z'\Omega$ 的任意阶幂向量范数至多为 $\|Z'\|$ 乘高斯的相应矩平方根。由解析向量定理该限制本质自伴，故两者相同。应用于 $U\Phi(\eta)U^*$ 即得 (2)。若 $\eta$ 支在 $Y\in K$，则 $e^{-itp_{K^c}}\eta=\eta$，在 (2) 取 $t\ge0$ 即得 $W(\eta)\in\mathcal M_K$。这也包含任意未对齐的区间。

特别，任意有限个 $E_*$ 向量各自作任意实数的 $v$ 平移后，对应酉仍有 (1)、(3) 的公式。证明只须再将全部向量共同沿负 $v$ 平移，使每一个净位移都非正，再用 (2) 和真空平移不变性。因此可在递增的实并集
$$
                \bigcup_{t\ge0}e^{itp}E_*
$$
上相容地定义这些酉。这里仅断言每个固定平移楔上的强连续性。没有证明跨过楔缘后，所得酉与反楔中由模共轭给出的酉相同。特别没有把它们作为有界双锥中的局部算子使用。
