# 通过增剂与降剂取得条件磁预测

**研究推导，待复核。** 三维最近邻零场 XY，取自由磁化率阈值的全格自由态。本页在固定有界观测区和固定精度下证明[局部擦场](../screen/lattice.md)用的正负矩估计，不要求正边界磁化上界。代价是常数可依赖整个观测区与归一精度，先验也没有任意钉扎。先证明全区负矩，再给局部张量界。

取格距 $a$，格点自旋场在格胞中常值延拓为 $\phi_a=z_a s_i$，在固定盒 $D$ 中用格胞正交坐标 $U_i=a^{3/2}z_a s_i$，两个实分量。$A=\mathbb E UU^{\mathsf T}$。整盒报告为 $Y_t=\sqrt t\,U+Z$，$Z$ 为独立标准高斯，律为 $\gamma$。固定正数 $T$，所有界一致于 $0\le t\le T$ 和足够小的 $a$。

## 整盒报告的负矩

写 $f_t$ 为真实报告对参考的密度。考虑以下两种情形。

* 取纯噪声参考 $\gamma$。假设协方差核在每个固定稍大盒上 $L^2$ 强收敛，或只要求平方积分一致有界且一致绝对连续。由[薄带的精度凸性与镜像](../pressure/report.md#一薄带给出大精度下的一点可积性增益)，全区 $f_t$ 对某个 $r_T>1$ 有一致的 $r_T$ 阶矩。
* 取匹配参考 $\Gamma_t=\mathcal N(0,I+tA)$。假设 $0\le\mathbb E[\phi_a(x)\cdot\phi_a(y)]\le C(|x-y|+a)^{-31/20}$。此时 $\|A\|_{\rm op}\le C_D$，由[匹配镜像 (6)](../pressure/mirror.md)仍有上述某个 $r_T>1$ 的界。这包括[方差归一全列](../normalization.md)的 $\Delta=3/4$ 端点。

两种正矩输入均可对任意固定精度上限重取，指数不必固定。用 $\Gamma_t$ 统记所选参考。则
$$
 \sup_{a,\,0\le t\le T}\int f_t^{-h}\,d\Gamma_t<\infty                 \tag{1}
$$
对纯噪声参考的任意固定 $h>0$ 成立，对匹配参考的充分小的 $h=h(D,T)>0$ 成立。报告可任意删减，也可将 $\sqrt t\,U$ 换成任意线性像 $LU$，$L^{\mathsf T}L\preceq TI$，匹配参考相应取 $\mathcal N(0,I+LAL^{\mathsf T})$。后一点由整盒加独立噪声的压缩模拟和条件 Jensen 得到。

证明如下。取 $T'>T$，先读 $Y_{T'}$，再把它乘 $\sqrt{t/T'}$ 并补独立噪声到单位噪声。这同时从较高精度的参考产生较低者。分别按两参考白化之后，$f_t$ 是 $f_{T'}$ 通过高斯通道的条件平均。纯噪声参考的通道相关系数平方至多 $T/T'$。匹配时白化矩阵都是 $A$ 的函数，故最大相关系数的平方至多
$$
        \rho^2=\frac{T/T'+T\|A\|_{\rm op}}{1+T\|A\|_{\rm op}}<1 .
$$
对纯噪声任意指定 $h$ 后放大 $T'$，对匹配参考取 $T'=2T$ 后缩小 $h$，使 $u=1-(1+h)\rho^2>0$，其中 $\rho$ 取各自一致上界。由[高斯反超收缩](../screen/erase.md#将高矩化为一次混合范数)，
$$
         \|f_t\|_{-h}\ge\|f_{T'}\|_u
               \ge \|f_{T'}\|_{r_{T'}}^{-r_{T'}(1-u)/(u(r_{T'}-1))}.
$$
范数均对相应参考，负阶仍以 $\|f\|_v=(\int f^v)^{1/v}$ 定义。相关系数不等时可先在每一轴作多余的压缩，再用统一的系数。末步从 $\int f_{T'}=1$ 作 Hölder 插值，得 (1)。

特别，若实际输入律 $Q$ 对同一参考满足某个 $1+\eta$ 阶密度矩界，则对模型报告律 $P$ 有
$$
              \|dQ/dP\|_{L^{1+\delta}(P)}\le C                        \tag{2}
$$
其中 $\delta>0$ 可依赖 $h,\eta$。的确积分 $(dQ/d\Gamma_t)^{1+\delta}f_t^{-\delta}$，先取 $0<\delta<\eta$，再使 $\delta(1+\eta)/(\eta-\delta)\le h$ 即可。对任意报告子表也成立。格距、网格和输入先验可以不同，只要共用同一参考并有相应矩界。

## 在纯噪声参考下放大一小格

以下先用第一种情形。已有观测 $b=LU+Z_0$，$L^{\mathsf T}L\preceq TI$，模型观测律为 $P$。给定模型观测后，在子集 $B\subset D$ 另用独立噪声读
$$
               y=\lambda U_B+Z_1.
$$
把对纯噪声的模型条件密度记作 $p^\lambda(y\mid b)$。允许 $B$ 与原观测相交。记 $H_B=\|A_{BB}\|_{\rm HS}$，跳过 $H_B=0$。实际使用的 $b$ 可服从任意满足 (2) 的律 $Q$。

**结论。** 对任意固定 $P_0\ge2$，有常数 $c,C>0$ 使得对 $1\le j\le P_0$，
$$
 \begin{split}
   &\mathbb E_Q\int (p^\lambda)^{\pm j}\,d\gamma_B\le C
                            \qquad (\lambda^2 H_B\le c),             \tag{3}\\
   &\left\|\ \left\|\mathbb E_{\rm mod}
             [U_B^{\otimes n}\mid b]\right\|_{\rm HS}\right\|_{L^j(Q)}
           \le (C\sqrt{H_B})^n\sqrt{n!},\qquad n\ge1 .              \tag{4}
 \end{split}
$$
(3) 也允许用不超过给定精度的线性像。特别，当 $B$ 的物理体积充分小时可取任意事先指定的固定振幅。没有限制已有报告的数目，常数仍依赖它们所在的整个盒 $D$。

取 $u=c_0/H_B$，$c_0$ 是充分小的数值常数。在 $y$ 上先取 $\lambda=\sqrt u$。联合报告 $(b,y)$ 对相应纯噪声乘积的密度记作 $f$，断言有 $r>1$ 与 $B$ 无关，使 $\|f\|_r\le C$。先把 $b$ 加强到整盒精度 $T$，最后再做压缩模拟。由[逐坐标精度凸性 (3)](../../non-gaussianity/curvature/renyi.md#有限维精度凸性)，只需界两项，一项单独读整盒精度 $2T$，另一项单独读 $B$ 上精度 $2u$。第一项已有正矩界。对第二项，密度的二次积分等于独立副本的 $\mathbb E\exp(2u U_B\cdot U'_B)$。由[逐颜色 Wick 上界](../../os/cluster.md)，逐项至多为同协方差高斯量，
$$
     \det(I-4u^2 A_{BB}^2)^{-1/2}\le \exp(Cu^2H_B^2)\le C.
$$
取两者共同的 $1<r\le2$ 即得。不同报告中同一位置的重复读数可看作带独立噪声的两次测量，凸性也直接适用。

写 $F_b=p^{\sqrt u}(\cdot\mid b)$，$K_b=\|F_b\|_{L^r(\gamma_B)}\ge1$。这是在给定 $b$ 后计算的随机范数。积分掉模型边缘密度得
$$
         \mathbb E_P K_b=\int\|f(b,\cdot)\|_r\,d\gamma_0(b)\le C,
        \qquad \mathbb E_Q K_b^\kappa\le C,\quad
                      \kappa=\delta/(1+\delta),                     \tag{5}
$$
末式用了 (2)。对 $v=\pm j$，令 $w=1+(v-1)\lambda^2/u$。将 $\sqrt u$ 降到 $|\lambda|$ 等价于 Ornstein–Uhlenbeck 平滑，负振幅可另作反射。由[正反超收缩与插值](../screen/erase.md#将高矩化为一次混合范数)，只要 $0<w\le r$，
$$
       \int(p^\lambda)^v d\gamma_B
           \le K_b^{|v|r|w-1|/(w(r-1))} .
$$
取 $c$ 足够小保证指数不超过 $\kappa$，(5) 即给 (3)。

为得 (4)，对 $\lambda^2=c/H_B$ 用 (3) 的 $P_0$ 阶界。给定 $b$ 时，第 $n$ 阶 Hermite 投影的 $L^2(\gamma_B)$ 范数为
$|\lambda|^n\|\mathbb E_{\rm mod}[U_B^{\otimes n}\mid b]\|_{\rm HS}/\sqrt{n!}$。以全密度二范数控制该项，按 $Q$ 取矩即得。更小的 $|\lambda|\sqrt{H_B}$ 还给
$$
       \|p^\lambda-1\|_{L^{P_0}(Q\otimes\gamma_B)}
                   \le C |\lambda|\sqrt{H_B} .
$$
确实对各齐次项用高斯超收缩，付 $(P_0-1)^{n/2}$ 后按 (4) 求几何级数。对倒数偏差可再用二倍阶的 (3) 和 Hölder。

## 转回单点与空间求和

在 $a=1/R$，$U_i=s_i/\sqrt{X_R}$，$X_R=\sum_{|i|_\infty\le R}\mathbb E(s_i\cdot s_0)$ 的单位下，若已有[全格距二点正则变化](../normalization.md)，且 $\Delta<3/4$，则对边长 $m\le R$ 的格点立方体 $B$ 有 $H_B\lesssim X_m/X_R$。这是对固定 $2\Delta<q<3/2$ 用 $G(x)\lesssim (X_m/m^3)(m/(1+|x|))^q$ 并求平方和。故
$$
 \left\|\left(\sum_{i_1,\ldots,i_n\in B}
     |\mathbb E_{\rm mod}[s_{i_1}\otimes\cdots\otimes s_{i_n}\mid b]|^2
                       \right)^{1/2}\right\|_{L^j(Q)}
               \le (C\sqrt{X_m})^n\sqrt{n!}.                           \tag{6}
$$
这里包括重合点与所有实颜色。对任意固定 $T$，取 $m/R$ 足够小，(3) 即得固定精度的单格擦场。若输入为另一套满足纯噪声正矩假设的报告，允许先对其任意线性压缩并补标准噪声，(2) 依旧适用。配合[同场双副本的两次 Hölder](../screen/lattice.md#同场双副本的擦除)，在此范围内可作双副本事件的两向比较。

匹配时，任意 $i$ 距原观测区最远点为 $O(R)$，还有
$$
       \mathbb E_P|\mathbb E[s_i\mid b]|^2\le C_{D,T} X_R/R^3 .         \tag{7}
$$
把原观测连同 $i$ 平移 $R^3$ 次，平移像均在一个固定放大盒内，且目标点两两不同。给出这个放大盒的全部等精度 $T$ 报告，每个目标点的预测平方均值只会增大。对放大盒使用 (4) 的 $n=1$ 项并求平均即可。单点界用了平移不变与模型自身的平均，(6) 的错配结论则不需要这两项。

此处没有把 (7) 推到任意遥远的报告、无噪声的六面外部或正边界。直接用整盒证明会让 $r-1$ 随盒的放大或精度增大退化，从而在 (3) 中要求更小的 $c$。
